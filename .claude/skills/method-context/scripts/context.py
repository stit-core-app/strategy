#!/usr/bin/env python3
"""context.py — общая часть утилит слоёв методов (xpm.py, hm.py, swot.py, sim.py): схема и проверка файлов общего
контекста приложений методов — комментариев, журнала правок, меток и находок аудита рядом с файлом карты или разбора
(.claude/rules/method-layers.md §4, «Общий контекст»). Утилита метода зовёт проверку из своего check, показывает коды
CTX-… в своём rules и снимает свои предупреждения и подсказки, решённые человеком в файле находок; аудиты методов
сливают здесь находки прогона с файлом находок. Это не скилл: у папки нет SKILL.md.

Схема — ../schemas/context.schema.json. Запуск — Python с PyYAML и jsonschema (окружение любой утилиты метода) и
всегда с -I: файлы — данные, а не код.
  ~/.cache/xpm-deep-dive/venv/bin/python -I .claude/skills/method-context/scripts/context.py <команда> …

  check ПУТЬ… [--index ФАЙЛ] [--json]   файлы общего контекста: ПУТЬ — файл слоя, файл общего контекста или папка
                                         (с вложенными папками)
  merge ФАЙЛ --run RUN.json [--map АДРЕС] [--index ФАЙЛ] [--write]
                                         слить находки прогона аудита с файлом находок ФАЙЛ: печатает новый YAML,
                                         --write пишет его, а файл без записей удаляет
  rules [--json]                         реестр правил CTX-…: код, тяжесть, что проверяет, пункт канона
  selftest                               фикстуры scripts/fixtures/ и сверка списков модуля со схемой

Индекс слоя — адрес карты, её статус и элементы с полями первого уровня, статусом и записью-владельцем — даёт утилита
метода (--index — файл JSON или YAML: одна карта {map, status, elements, links} или вывод утилиты по файлам карт, как у
sim.py index --json). Без него проверка знает то, что выводится без слоя: код метода — ключ версии в корне файла слоя,
записи, на которые карта ссылается, — значения ref в файле слоя, номера правок — из файла правок. Тогда не сверяются
имя карты в map, есть ли элемент своего метода и его поле, статусы закрытия (CTX-K04).

Коды выхода: 0 — без ошибок (предупреждения не мешают); 1 — есть находки error, самопроверка нашла расхождения;
2 — ошибка вызова или окружения (нет файла, нет PyYAML и jsonschema, находки прогона не по форме).
"""
import argparse
import contextlib
import dataclasses
import datetime
import io
import json
import os
import re
import shutil
import sys
import tempfile
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOME = HERE.parent
REPO = HOME.parents[2]
SCHEMA = HOME / "schemas" / "context.schema.json"
FIXTURES = HERE / "fixtures"
VENVS = tuple(Path.home() / ".cache" / name / "venv" / "bin" / "python"
              for name in ("xpm-deep-dive", "hypothesis-map-deep-dive", "swot-deep-dive", "interface-deep-dive",
                           "design-deep-dive"))
EXIT_OK, EXIT_FINDINGS, EXIT_USAGE = 0, 1, 2


def _reexec():
    """Без PyYAML и jsonschema — перезапуск в Python окружения утилиты метода (с -I), если оно есть."""
    try:
        import jsonschema  # noqa: F401
        import yaml  # noqa: F401
        return
    except ImportError:
        pass
    if os.environ.get("CONTEXT_NOVENV") != "1":
        for py in VENVS:
            if py.exists():
                os.environ["CONTEXT_NOVENV"] = "1"
                os.execv(str(py), [str(py), "-I", str(Path(__file__).resolve()), *sys.argv[1:]])
    sys.stderr.write("context.py: нет PyYAML и jsonschema — запустите Python окружения утилиты метода (его ставит "
                     "scripts/install.sh утилиты, например .claude/skills/xpm-deep-dive/scripts/install.sh)\n")
    sys.exit(EXIT_USAGE)


if __name__ == "__main__":
    _reexec()
import yaml  # noqa: E402
from jsonschema import Draft202012Validator  # noqa: E402


class UsageError(Exception):
    """Ошибка вызова или окружения — код выхода 2."""


class MergeError(ValueError):
    """Находки прогона или его границы не по форме: слияние не идёт."""

    def __init__(self, problems):
        self.problems = list(problems)
        super().__init__("; ".join(self.problems))


# ------------------------------------------------------------------ правила

@dataclass(frozen=True)
class Rule:
    severity: str      # error · warning — тяжесть находки
    checks: str        # что проверяет — строка реестра для rules утилиты метода
    canon: str         # пункт канона, на котором правило стоит


RULES = {
    "CTX-SCHEMA": Rule("error", "файл читается как YAML и проходит схему context.schema.json: в корне context: 1, "
                                "адрес map и один список своего вида, записи — по форме канона, at — настоящая дата",
                       "§4 «Общий контекст»: записи и поля"),
    "CTX-F01": Rule("error", "файл лежит рядом с файлом карты или разбора — имя её файла с суффиксом вида; записи "
                             "дополнения слоя (ia.yaml) и подготовки идут в файлы карты", "§4 «Выгрузка»"),
    "CTX-F02": Rule("error", "список в корне — того вида, что суффикс имени файла", "§4 «Выгрузка»"),
    "CTX-F03": Rule("warning", "в файле есть записи: файла нет, пока ему нечего держать", "§4 «Выгрузка»"),
    "CTX-M01": Rule("error", "map — адрес этой карты или разбора; без индекса утилиты — адрес метода её файла",
                    "§4 «Выгрузка», «Элемент»"),
    "CTX-R01": Rule("warning", "ref — элемент этой карты: сущность, карта, подготовка или запись дополнения по "
                               "индексу слоя либо запись другого слоя или метода, на которую карта ссылается; у "
                               "открытой ветки и метки — и запись соседней карты того же метода, у находки — нет: её "
                               "место в файлах той карты; у правки — элемент самой карты или подготовки, а исчезнувший "
                               "добавлен или удалён в журнале",
                    "§4 «Элемент», «Комментарий», «Правка», «Метка», «Находка аудита»"),
    "CTX-R02": Rule("warning", "field — поле первого уровня элемента по схеме слоя", "§4 «Элемент»"),
    "CTX-C01": Rule("error", "номера веток растут по порядку файла и не повторяются; записи ветки — по порядку "
                             "времени", "§4 «Комментарий», «Выгрузка»"),
    "CTX-N01": Rule("error", "номера правок — 1, 2, 3… по порядку файла, без пропусков и повторов",
                    "§4 «Правка», «Выгрузка»"),
    "CTX-N02": Rule("error", "статус правки — по автору и действию: у правки агента он есть, кроме переноса pull; "
                             "правка человека допущением не бывает; перенос — без статуса; разбирает правку только "
                             "человек — confirm, reject и decided от человека", "§4 «Правка», «Выгрузка»"),
    "CTX-N03": Rule("warning", "элемент неразобранной правки (допущение, столкновение) меняет только её разбор — и у "
                               "разобранной, пока её не разобрали (до decided.n): другая запись в нём — столкновение, "
                               "правка агента дописывается в неразобранную; элемент без field — сущность целиком и "
                               "пересекается с любым её полем", "§4 «Правка», «Элемент»"),
    "CTX-N04": Rule("error", "разбор правки: decided.n — правка confirm или reject этого журнала, сделанная позже; "
                             "confirm — у подтверждённой, reject — у отклонённой; by — автор разбора", "§4 «Правка»"),
    "CTX-N05": Rule("warning", "формулировки правки агента приходят допущением: в after правки агента, кроме переноса "
                               "pull, нет новой формулировки «подтверждено» — в claim и значениях claims по всему "
                               "значению, у изменения — там, где в before на том же пути её не было; подтверждает их "
                               "разбор человека", "§4 «Правка», §3"),
    "CTX-K01": Rule("error", "на элементе одна метка вида", "§4 «Метка»"),
    "CTX-K02": Rule("error", "from метки — номер правки журнала", "§4 «Метка»"),
    "CTX-K03": Rule("warning", "метка по каскаду согласована со своей правкой: by — автор правки; отклонили правку — "
                               "её меток нет; перенос pull каскадных меток не ставит", "§4 «Метка», «Выгрузка»"),
    "CTX-K04": Rule("error", "открытая метка не даёт закрыть (stable) карту или разбор, а у слоя со статусом записи — "
                             "и её элемент", "§4 «Метка»"),
    "CTX-A01": Rule("error", "ключ находки code + ref + field не повторяется", "§4 «Находка аудита»"),
    "CTX-A02": Rule("warning", "решение «принята» или «ложная» по машинной находке снимает только предупреждение и "
                               "подсказку: ошибку утилиты решением не снимают",
                    "§1 «Проверки», §4 «Находка аудита»"),
    "CTX-A03": Rule("warning", "решение по машинной находке — утилиты слоя этой карты: audit — <код карты>.py",
                    "§4 «Находка аудита»"),
}
SEV_ORDER = {"error": 0, "warning": 1}
SEV_WORD = {"error": "ошибка", "warning": "предупреждение", "info": "подсказка", "hint": "подсказка"}
# ↑ тяжесть утилиты словом записи находки: третий уровень у xpm.py, hm.py и swot.py — info, у sim.py — hint

# ------------------------------------------------------------------ слова канона

KINDS = ("comments", "changes", "marks", "findings")          # вид файла: суффикс имени и список в корне
KIND_ORDER = {k: i for i, k in enumerate(KINDS)}
KIND_WORD = {"comments": "комментарии", "changes": "журнал правок", "marks": "метки", "findings": "находки аудита"}
SUPPLEMENTS = ("ia",)          # ключи дополнений слоя (§1): их записи идут в файлы основной карты
NOT_CODES = SUPPLEMENTS + ("context",)                        # целые ключи в корне, которые не код метода
AGENT = "агент"
COMMENT_STATE = ("открыт", "решён")
CHANGE_OP = ("добавление", "изменение", "удаление", "перестановка")
CHANGE_STATE = ("допущение", "столкновение", "подтверждено", "отклонено")
UNRESOLVED = ("допущение", "столкновение")
RESOLVED = ("подтверждено", "отклонено")
REVIEW = ("confirm", "reject")
PULL = "pull"
MARK_KIND = ("перепроверить",)
SEVERITY = ("ошибка", "предупреждение", "подсказка")
FINDING_STATE = ("открыта", "править", "принята", "ложная")
LIVE = ("открыта", "править")          # прогон их обновляет, а не найденные в границах убирает
SETTLED = ("принята", "ложная")        # прогон их не поднимает; уходят, когда элемента нет
DECIDED = ("править", "принята", "ложная")
AUDITS = ("xpm-audit", "hypothesis-map-audit", "swot-audit", "interface-audit", "cross-audit")
CHECK_LENS = "check"
FINDING_FIELDS = ("ref", "field", "audit", "lens", "code", "severity", "title", "risk", "suggestion", "evidence",
                  "at")
RECORD_ORDER = FINDING_FIELDS + ("state", "decided")
ENUMS = (   # (указатель в схеме, список модуля) — selftest сверяет их
    ("#/$defs/comment/properties/state/enum", COMMENT_STATE),
    ("#/$defs/change/properties/state/enum", CHANGE_STATE),
    ("#/$defs/changeItem/properties/op/enum", CHANGE_OP),
    ("#/$defs/mark/properties/kind/enum", MARK_KIND),
    ("#/$defs/finding/properties/severity/enum", SEVERITY),
    ("#/$defs/finding/properties/state/enum", FINDING_STATE),
    ("#/$defs/finding/properties/audit/anyOf/0/enum", AUDITS),
    ("#/$defs/finding/allOf/0/if/properties/state/enum", DECIDED),
    ("#/$defs/finding/allOf/1/if/properties/state/enum", SETTLED),
)
ADDRESS = re.compile(r"^([a-z]+):([a-z][a-z0-9-]*)(?::(\S+))?$")       # та же форма, что address в схеме
MAP_ADDRESS = re.compile(r"^[a-z]+:map:\S+$")
CODE = re.compile(r"^[a-z]+$")
TOOL = re.compile(r"^[a-z]+\.py$")                      # утилита слоя <код>.py в audit решения по машинной находке
AT = re.compile(r"^[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]"
                r"(\.[0-9]+)?(Z|[+-]([01][0-9]|2[0-3]):[0-5][0-9])$")


# ------------------------------------------------------------------ данные

def as_list(x):
    return x if isinstance(x, list) else []


def as_dict(x):
    return x if isinstance(x, dict) else {}


def sstr(x):
    """Непустая строка или None."""
    return x if isinstance(x, str) and x.strip() else None


def num(x):
    """Целое (не да/нет) или None."""
    return x if isinstance(x, int) and not isinstance(x, bool) else None


def code_of(address):
    m = ADDRESS.match(address) if isinstance(address, str) else None
    return m.group(1) if m else None


def parse_at(x):
    """Дата и время записи — datetime с поясом; не по форме — None (форму называет схема)."""
    if not isinstance(x, str) or not AT.match(x):
        return None
    try:
        t = datetime.datetime.fromisoformat(x.replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else None


def el(ref, field=None) -> str:
    """Элемент словами: «адрес», поле."""
    return f"«{ref}»" + (f", поле {field}" if field else "")


def overlap(a, b) -> bool:
    """Элементы (ref, field) сводятся: тот же ref и то же поле, или одна из записей — без field, о сущности целиком."""
    return a[0] == b[0] and (a[1] is None or b[1] is None or a[1] == b[1])


def claim_states(value, field=None) -> dict:
    """{путь: state} статусов формулировок в значении поля или сущности: каждый claim и значения claims; у поля claim
    значение — сам статус, у claims — словарь статусов. Путь — ключи словарей, у элемента списка — его id, у связи —
    ref и род (rel), иначе номер: перестановка и вставка в списке путь не сдвигают."""
    out = {}

    def key(v, i):
        if isinstance(v, dict) and v.get("id") is not None and not isinstance(v.get("id"), (dict, list)):
            return f"id={v['id']}"
        if isinstance(v, dict) and sstr(v.get("ref")):
            return f"ref={v['ref']}" + (f",rel={v['rel']}" if sstr(v.get("rel")) else "")
        return str(i)

    def walk(x, path):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == "claim" and isinstance(v, dict):
                    out[path + ("claim",)] = v.get("state")
                elif k == "claims" and isinstance(v, dict):
                    out.update({path + ("claims", str(kk)): vv.get("state") for kk, vv in v.items()
                                if isinstance(vv, dict)})
                else:
                    walk(v, path + (str(k),))
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, path + (key(v, i),))

    if field == "claim" and isinstance(value, dict):
        out[()] = value.get("state")
    elif field == "claims" and isinstance(value, dict):
        out.update({(str(k),): v.get("state") for k, v in value.items() if isinstance(v, dict)})
    else:
        walk(value, ())
    return out


def load_yaml(path: Path):
    """→ (данные, None) или (None, что не так словами)."""
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return None, "не в UTF-8 — пересохраните файл в UTF-8"
    except OSError as e:
        return None, f"не читается: {e.strerror or e}"
    try:
        return yaml.safe_load(text), None
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        where = f" (строка {mark.line + 1}, столбец {mark.column + 1})" if mark is not None else ""
        problem = getattr(e, "problem", None) or str(e).splitlines()[0]
        return None, f"не читается как YAML{where}: {problem}"


def show(p) -> str:
    """Путь для сообщений: от текущей папки, иначе от корня репозитория, иначе как есть."""
    p = Path(p).resolve()
    for base in (Path.cwd(), REPO):
        try:
            return str(p.relative_to(base.resolve())) or "."
        except ValueError:
            continue
    return str(p)


def dump(doc) -> str:
    return yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=120, default_flow_style=False)


# ------------------------------------------------------------------ файлы

def context_kind(name: str):
    """Вид файла общего контекста по суффиксу имени: comments · changes · marks · findings; иначе None."""
    for k in KINDS:
        tail = f".{k}.yaml"
        if name.endswith(tail) and len(name) > len(tail):
            return k
    return None


def is_context_file(path) -> bool:
    """Файл общего контекста по имени — утилите, чтобы не принять его за карту (story-map.<имя>.yaml)."""
    return context_kind(Path(path).name) is not None


def layer_name(name: str, kind: str) -> str:
    """Имя файла слоя по имени файла общего контекста: map.comments.yaml → map.yaml."""
    return name[: -len(f".{kind}.yaml")] + ".yaml"


def context_paths(layer) -> dict:
    """Пути четырёх файлов общего контекста рядом с файлом слоя — есть они или нет: {вид: путь}."""
    layer = Path(layer)
    stem = layer.name[:-5] if layer.name.endswith(".yaml") else layer.name
    return {k: layer.parent / f"{stem}.{k}.yaml" for k in KINDS}


def version_key(data):
    """Код метода — ключ версии формата в корне файла карты или разбора (§1): латиница с целым значением."""
    for k, v in as_dict(data).items():
        if isinstance(k, str) and CODE.match(k) and k not in NOT_CODES and num(v) is not None:
            return k
    return None


def layer_problem(layer: Path):
    """Почему рядом с этим файлом не бывает файлов общего контекста; None — это карта или разбор, либо файл слоя не
    читается (его находки даёт утилита слоя)."""
    if not layer.is_file():
        return (f"рядом нет файла «{layer.name}» — файл общего контекста лежит рядом с файлом своей карты или разбора, "
                "имя — её файла с суффиксом вида; без карты записи никому не принадлежат: перенесите файл к карте или "
                "удалите его вместе с картой")
    data, err = load_yaml(layer)
    if err or not isinstance(data, dict) or version_key(data):
        return None
    sup = next((k for k in SUPPLEMENTS if num(data.get(k)) is not None), None)
    if sup:
        return (f"«{layer.name}» — дополнение слоя (ключ {sup}): его записи идут в файлы основной карты — перенесите "
                "записи туда")
    if any(isinstance(k, str) and k.endswith("-prep") and num(v) is not None for k, v in data.items()):
        return f"«{layer.name}» — подготовка к сессии: её правки и ветки идут в файлы её карты — перенесите записи туда"
    return (f"«{layer.name}» — не карта и не разбор: в его корне нет ключа версии с кодом метода — файлы общего "
            "контекста лежат только рядом с картой или разбором")


def refs_of(data) -> set:
    """Адреса, на которые ссылается файл слоя: значения ref во всём файле — поле refs у сущности и другие связи по
    форме §2."""
    out = set()

    def walk(x):
        if isinstance(x, dict):
            r = x.get("ref")
            if isinstance(r, str) and ADDRESS.match(r):
                out.add(r)
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(data)
    return out


def folder_supplements(folder: Path) -> set:
    return {k for k in SUPPLEMENTS if (folder / f"{k}.yaml").is_file()}


# ------------------------------------------------------------------ схема

_SCHEMA = None
_VALIDATORS = {}


def schema() -> dict:
    global _SCHEMA
    if _SCHEMA is None:
        try:
            _SCHEMA = json.loads(SCHEMA.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise UsageError(f"схема {show(SCHEMA)} не читается: {e}") from e
        Draft202012Validator.check_schema(_SCHEMA)
    return _SCHEMA


def validator(defn=None):
    """Валидатор всего файла или одного определения схемы ($defs/<defn>)."""
    if defn not in _VALIDATORS:
        s = schema()
        sub = s if defn is None else {"$schema": s["$schema"], "$defs": s["$defs"], "$ref": f"#/$defs/{defn}"}
        _VALIDATORS[defn] = Draft202012Validator(sub)
    return _VALIDATORS[defn]


def schema_at(pointer: str):
    node = schema()
    for part in pointer.removeprefix("#/").split("/"):
        node = node[int(part)] if isinstance(node, list) else node[part]
    return node


def fmt_path(path) -> str:
    out = ""
    for p in path:
        out += f"[{p}]" if isinstance(p, int) else (f".{p}" if out else str(p))
    return out or "(корень)"


TYPE_WANT = {"string": "строка", "integer": "целое число", "number": "число", "boolean": "да/нет (true/false)",
             "array": "список", "object": "словарь", "null": "пусто"}
REQUIRED_HINT = {
    ("", "context"): "версия формата: context: 1",
    ("", "map"): "адрес карты или разбора, к которым относятся записи: <код>:map:<карта>",
    ("comments", "resolved"): "у решённой ветки — кто и когда её решил: resolved: {by, at}",
    ("changes", "decided"): "у разобранной правки — кто, когда и какой правкой её разобрал: decided: {by, at, n}",
    ("changes", "before"): "значение до правки есть у удаления, изменения и перестановки (у перестановки — id соседа "
                           "слева, пусто — первое место)",
    ("changes", "after"): "значение после правки есть у добавления, изменения и перестановки (у перестановки — id "
                          "соседа слева, пусто — первое место)",
    ("findings", "decided"): "у решения по находке — кто, когда и почему: decided: {by, at, why}",
    ("findings", "why"): "у «принята» и «ложная» пояснение обязательно: почему так задумано или в чём аудит ошибся",
    ("marks", "why"): "пояснение метки обязательно: что изменилось и что проверить",
}
NOT_HINT = {
    ("comments", "resolved"): "поле «resolved» — только у решённой ветки (state: решён): уберите его или решите ветку",
    ("changes", "decided"): "поле «decided» — только у разобранной правки (state: подтверждено или отклонено): уберите "
                            "его или поставьте статус разбора",
    ("changes", "before"): "у добавления — только after: значения до правки у новой сущности или поля нет — уберите "
                           "before",
    ("changes", "after"): "у удаления — только before: значения после правки у удалённого нет — уберите after",
    ("findings", "decided"): "поле «decided» — только у решения по находке (state: править, принята или ложная): "
                             "уберите его или поставьте решение",
}
ENUM_HINT = {
    DECIDED: "; машинная находка без решения в файл не идёт — она живёт в базе приложения",
    ("предупреждение", "подсказка"): "; ошибку утилиты решением не снимают",
}
MIN_ITEMS_HINT = {"posts": "первая запись ветки — вопрос, сомнение или поправка",
                  "items": "правка меняет хотя бы один элемент"}


def _type_word(x) -> str:
    if isinstance(x, bool):
        return "да/нет"
    if isinstance(x, (int, float)):
        return "число"
    if isinstance(x, str):
        return "строка"
    if isinstance(x, list):
        return "список"
    if isinstance(x, dict):
        return "словарь"
    return "пусто" if x is None else type(x).__name__


def _pattern_hint(pattern: str, inst) -> str:
    d = schema()["$defs"]
    if pattern == d["address"]["pattern"]:
        return (f"«{inst}» — не адрес: сущность карты — <код>:<вид>:<карта>/<id>, карта целиком — <код>:map:<карта>, "
                "запись слоя — <слой>:<вид>:<slug>")
    if pattern == d["mapAddress"]["pattern"]:
        return f"«{inst}» — не адрес карты: <код>:map:<карта>, например xpm:map:clinic"
    if pattern == d["at"]["pattern"]:
        return f"«{inst}» — не дата и время: ГГГГ-ММ-ДДTчч:мм:сс с поясом (Z или +03:00), строкой в кавычках"
    if pattern == d["field"]["pattern"]:
        return f"«{inst}» — не ключ поля: поле элемента — ключ первого уровня схемы слоя латиницей (goal)"
    if pattern == d["token"]["pattern"]:
        return f"«{inst}» — с пробелом: код правила и имя луча — одним словом"
    if pattern == d["text"]["pattern"]:
        return "пустая строка — напишите текст или уберите поле"
    if pattern == d["change"]["properties"]["action"]["pattern"]:
        return f"«{inst}» — не slug действия: латиница, цифры и дефисы (move-below)"
    if pattern == TOOL.pattern:
        return (f"«{inst}» с лучом check: check — луч решения по машинной находке, а audit у него — утилита слоя "
                "<код>.py; у находки аудита — свой луч")
    return f"«{inst}» — не по форме: {pattern}"


def schema_message(e) -> str:
    v, inst, path = e.validator, e.instance, list(e.absolute_path)
    section = path[0] if path and isinstance(path[0], str) else ""
    last = path[-1] if path else None
    if v == "required":
        m = re.search(r"'(.+?)' is a required property", e.message)
        name = m.group(1) if m else "?"
        if (section, name, last) == ("changes", "n", "decided"):
            return ("нет обязательного поля «n» — номер правки confirm или reject, которой человек разобрал эту "
                    "правку: decided: {by, at, n}")
        return f"нет обязательного поля «{name}» — {REQUIRED_HINT.get((section, name), 'допишите его')}"
    if v == "additionalProperties":
        tail = e.message.split("(", 1)[1] if "(" in e.message else ""
        extra = ", ".join(f"«{x}»" for x in re.findall(r"'([^']+)'", tail))
        return (f"лишнее поле {extra} — в схеме такого нет, а своих полей приложение к записям не добавляет: уберите "
                "его или назовите по схеме")
    if v == "enum":
        allowed = ", ".join(f"«{x}»" for x in e.validator_value)
        hint = ENUM_HINT.get(tuple(e.validator_value), "")
        if last == "severity" and inst in SEV_WORD:
            hint += f"; тяжесть утилиты пишется словом: {inst} — «{SEV_WORD[inst]}»"
        return f"значение {json.dumps(inst, ensure_ascii=False, default=str)} не из списка — возьмите одно из: " \
               f"{allowed}{hint}"
    if v == "const" and path == ["context"]:
        if num(inst) is not None and inst > e.validator_value:
            return f"формат {inst}, а модуль знает формат {e.validator_value} — обновите модуль из шаблона стратегии"
        return f"здесь должно быть context: {e.validator_value} — версия формата файлов общего контекста"
    if v == "const" and last == "lens":
        return "у решения по машинной находке луч — check: поставьте lens: check"
    if v == "const":
        return f"здесь должно быть {json.dumps(e.validator_value, ensure_ascii=False)}, а стоит " \
               f"{json.dumps(inst, ensure_ascii=False, default=str)}"
    if v == "type":
        want = e.validator_value
        if isinstance(inst, datetime.datetime):
            return (f"время {inst.isoformat()} без кавычек YAML читает своим типом, а нужна строка: возьмите в "
                    f"кавычки — \"{inst.isoformat()}\"")
        if isinstance(inst, datetime.date):
            return (f"дата {inst.isoformat()} без кавычек читается датой, а нужна строка с датой и временем в "
                    "кавычках")
        if want == ["string", "null"]:
            return "у перестановки before и after — id соседа слева строкой, пусто — первое место"
        if want == "string" and num(inst) is not None:
            return f"значение {inst} — число, а нужна строка: возьмите в кавычки — \"{inst}\""
        if want == "integer" and isinstance(inst, str) and inst.strip().isdigit():
            return f"номер «{inst}» — строка, а нужно целое число: уберите кавычки"
        words = " или ".join(TYPE_WANT.get(w, w) for w in (want if isinstance(want, list) else [want]))
        return f"здесь нужен тип «{words}», а стоит «{_type_word(inst)}»"
    if v == "minLength" and last in ("before", "after"):
        return "у перестановки id соседа слева — непустая строка, первое место — пусто (null)"
    if v == "minLength":
        return "пустая строка — напишите текст или уберите поле"
    if v == "minItems":
        hint = MIN_ITEMS_HINT.get(last, "")
        return "список пуст — нужна хотя бы одна запись" + (f": {hint}" if hint else "")
    if v == "minimum":
        return f"значение {inst} меньше {e.validator_value} — номера идут с {e.validator_value}"
    if v == "pattern":
        return _pattern_hint(e.validator_value, inst)
    if v == "oneOf" and not path:
        have = [k for k in KINDS if isinstance(inst, dict) and k in inst]
        if not have:
            return "в корне нет списка записей — нужен один список по виду файла: comments, changes, marks или findings"
        return (f"в корне несколько списков ({', '.join(have)}) — у файла один вид: оставьте список его вида, "
                "остальные записи — в файлы своего вида")
    if v == "anyOf" and last == "audit":
        return (f"«{inst}» — не аудит и не утилита слоя: скилл аудита ({', '.join(AUDITS)}) или утилита <код>.py у "
                "решения по машинной находке")
    if v == "not":
        req = as_list(as_dict(e.validator_value).get("required"))
        name = req[0] if req else "?"
        return NOT_HINT.get((section, name), f"поле «{name}» здесь лишнее — уберите его")
    return e.message


def bad_times(data, path=()):
    """→ [(путь, сообщение)]: at по форме, а такой даты или времени нет (тридцатое февраля) — схема держит форму,
    календарь сверяет datetime.fromisoformat. before и after правки — значения слоя: их не трогаем."""
    out = []
    if isinstance(data, dict):
        for k, v in data.items():
            if k == "at" and isinstance(v, str) and AT.match(v) and parse_at(v) is None:
                out.append((list(path) + [k], f"«{v}» — такой даты или времени нет: число месяца вне календаря — "
                                              "поправьте at"))
            elif k not in ("before", "after"):
                out += bad_times(v, path + (k,))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            out += bad_times(v, path + (i,))
    return out


def schema_errors(data, defn=None):
    """→ [(путь, сообщение)] по схеме: весь файл или одно определение ($defs/<defn>); у at — ещё календарь."""
    errs = sorted(validator(defn).iter_errors(data), key=lambda e: [str(p) for p in e.absolute_path])
    out = [(list(e.absolute_path), schema_message(e)) for e in errs] + bad_times(data)
    return sorted(out, key=lambda x: [str(p) for p in x[0]])


# ------------------------------------------------------------------ индекс слоя

@dataclass
class Element:
    """Элемент индекса слоя. Нет статуса и владельца — элемент закрытию не мешает и сам не закрывается."""
    fields: frozenset = None      # поля первого уровня по схеме слоя; None — поля не сверяются
    status: str = None            # draft · stable — у записи со статусом закрытия
    owner: str = None             # адрес записи, закрытию которой элемент мешает


def as_element(v) -> Element:
    if isinstance(v, Element):
        return v
    if isinstance(v, dict):
        f = v.get("fields")
        return Element(frozenset(str(x) for x in f) if isinstance(f, (list, tuple, set, frozenset)) else None,
                       sstr(v.get("status")), sstr(v.get("owner")))
    if isinstance(v, (list, tuple, set, frozenset)):
        return Element(frozenset(str(x) for x in v))
    return Element()


@dataclass
class Index:
    """Индекс слоя одной карты или разбора — то, что утилита метода передаёт проверке."""
    map: str = None               # адрес карты: xpm:map:clinic; None — имя карты утилите неизвестно
    status: str = None            # статус карты или разбора целиком: draft · stable
    elements: dict = None         # адрес элемента → Element; None — элементы не сверяются
    links: frozenset = None       # записи других слоёв и методов, на которые карта ссылается; None — из файла слоя
    code: str = None              # код метода; None — из map
    own: frozenset = None         # коды своих адресов; None — метод карты и коды элементов индекса

    def __post_init__(self):
        if self.elements is not None:
            self.elements = {str(k): as_element(v) for k, v in dict(self.elements).items()}
            if self.map and self.map not in self.elements:
                self.elements[self.map] = Element()
        if self.links is not None:
            self.links = frozenset(str(x) for x in self.links)
        if self.own is not None:
            self.own = frozenset(self.own)
        if self.code is None and self.map:
            self.code = code_of(self.map)

    @classmethod
    def of(cls, obj, layer=None):
        """Индекс из Index, из словаря одной карты {map, status, elements, links} или из вывода утилиты по файлам карт
        {<файл слоя>: {…}} (sim.py index --json) — по имени файла слоя layer."""
        if obj is None or isinstance(obj, Index):
            return obj
        d = as_dict(obj)
        if not {"map", "status", "elements", "links"} & set(d):
            v = d.get(layer) if layer else None
            if isinstance(v, Index) or v is None:
                return v
            d = as_dict(v)
        links = d.get("links")
        return cls(map=sstr(d.get("map")), status=sstr(d.get("status")),
                   elements=d.get("elements") if isinstance(d.get("elements"), dict) else None,
                   links=links if isinstance(links, (list, tuple, set, frozenset)) else None)

    def codes(self) -> frozenset:
        if self.own is not None:
            return self.own
        out = {self.code} if self.code else set()
        out |= {c for c in map(code_of, self.elements or ()) if c}
        return frozenset(out)


def derive_index(layer) -> Index:
    """Индекс, который выводится без слоя: код метода — ключ версии файла слоя, ссылки — значения ref в нём, свои
    коды — ещё дополнения слоя рядом."""
    layer = Path(layer)
    data, err = load_yaml(layer) if layer.is_file() else (None, "нет файла")
    if err or not isinstance(data, dict):
        return Index(own=frozenset(folder_supplements(layer.parent)))
    code = version_key(data)
    return Index(code=code, links=frozenset(refs_of(data)),
                 own=frozenset(({code} if code else set()) | folder_supplements(layer.parent)))


def index_for(indexes, name):
    """Индекс файла слоя name из того, что передали: Index, словарь одной карты, словарь по файлам карт или он же под
    одним ключом папки (вывод sim.py index --json по одной папке)."""
    if indexes is None:
        return None
    if isinstance(indexes, Index):
        return indexes
    d = as_dict(indexes)
    if len(d) == 1 and name not in d and not {"map", "status", "elements", "links"} & set(d):
        inner = next(iter(d.values()))
        if isinstance(inner, dict) and name in inner:
            d = inner
    return Index.of(d, name)


def complete(index=None, layer=None):
    """Индекс карты для проверки и слияния: переданный индекс утилиты, дополненный тем, что выводится из файла слоя
    layer, — ссылками карты (у индекса без links) и кодом метода; без индекса — то, что выводится без слоя.
    → (индекс, коды своих адресов)."""
    layer = Path(layer) if layer is not None else None
    base = derive_index(layer) if layer is not None else Index()
    ix = index_for(index, layer.name if layer is not None else None)
    if ix is None:
        ix = base
    else:
        ix = dataclasses.replace(ix, links=ix.links if ix.links is not None else base.links,
                                 code=ix.code or base.code)
    own = ix.codes()
    if ix.elements is None and ix.own is None and layer is not None:
        own = own | folder_supplements(layer.parent)
    return ix, own


ELEMENT, LINKED, UNKNOWN = "элемент", "ссылка", "неизвестно"   # запись на своём месте или индекс этого не знает


def place(ref, ix: Index, own, kind: str) -> str:
    """Чем адрес ref записи вида kind (comments · changes · marks · findings) приходится этой карте — одна мерка для
    проверки и слияния. На своём месте: ELEMENT — элемент карты по индексу (сущность, карта, подготовка, запись
    дополнения слоя); LINKED — запись другого слоя или метода, на которую карта ссылается, а у ветки и метки — и запись
    соседней карты того же метода; UNKNOWN — индекс этого не знает. Не на своём: missing — своего элемента в карте
    нет; neighbor — запись соседней карты того же метода у находки или правки: её место — в файлах той карты;
    supplement — запись дополнения слоя не этой карты; foreign — запись другого слоя, на которую карта не ссылается;
    other — правка записи другого слоя: правка меняет только эту карту и подготовку."""
    code = code_of(ref)
    links = ix.links
    if code in own:
        if ix.elements is None:
            return UNKNOWN
        if ref in ix.elements:
            return ELEMENT
        if links is not None and ref in links:
            return LINKED if kind in ("comments", "marks") else "neighbor"
        return "missing"
    if kind == "changes":
        return "other"
    if code in SUPPLEMENTS:
        return "supplement"
    if links is None:
        return UNKNOWN
    return LINKED if ref in links else "foreign"


# ------------------------------------------------------------------ проверка

@dataclass
class Finding:
    code: str              # CTX-…
    severity: str          # error · warning
    file: str              # имя файла общего контекста рядом с файлом слоя
    message: str           # что нарушено — чем грозит: как исправить
    item: str = None       # запись: «ветка 3», «правка 5», «метка …», «находка …»; у находки о файле — None


MISSING_FIX = {
    "open": "элемент удалили или адрес с ошибкой; ветка ждёт решения: решите её или поправьте адрес",
    "mark": "метке не к чему относиться: снимите её или поправьте адрес",
    "finding": "находка без элемента карты остаётся только в отчёте аудита: следующий прогон её уберёт, или поправьте "
               "адрес",
    "machine": "решению не к чему относиться: уберите решение или поправьте адрес",
}
POLICY_KIND = {"open": "comments", "settled": "comments", "mark": "marks", "finding": "findings",
               "machine": "findings", "journal": "changes"}


def fields_words(fields) -> str:
    names = sorted(fields)
    return ", ".join(names[:12]) + (" …" if len(names) > 12 else "") if names else "полей нет"


class Checker:
    def __init__(self, layer: Path, index=None):
        self.layer = Path(layer)
        self.folder = self.layer.parent
        self.paths = {k: p for k, p in context_paths(self.layer).items() if p.is_file()}
        self.ix, self.own = complete(index, self.layer)
        self.items = []
        self._seen = set()
        self.lists = {}                                   # вид → записи-словари по порядку файла
        self.numbers = None if "changes" in self.paths else {}   # n → правка; None — журнал не прочитан
        self.lifecycle = set()                            # адреса, добавленные или удалённые в журнале

    def add(self, code, file, message, item=None):
        key = (code, file, message, item)
        if key in self._seen:
            return
        self._seen.add(key)
        self.items.append(Finding(code, RULES[code].severity, file, message, item))

    def run(self):
        problem = layer_problem(self.layer)
        for kind in KINDS:
            if kind in self.paths:
                if problem:
                    self.add("CTX-F01", self.paths[kind].name, problem)
                self.load(kind, self.paths[kind])
        if not problem:
            self.k_changes()          # журнал — до меток: метки ссылаются на правки
            self.k_comments()
            self.k_marks()
            self.k_findings()
        return sorted(self.items, key=lambda f: (SEV_ORDER[f.severity], KIND_ORDER.get(context_kind(f.file), 9)))

    # --- файл

    def load(self, kind, p: Path):
        f = p.name
        data, err = load_yaml(p)
        if err:
            self.add("CTX-SCHEMA", f, f"файл {err}; пока он не читается, его записи не проверяются")
            return
        if not isinstance(data, dict):
            self.add("CTX-SCHEMA", f, f"файл пуст или не словарь — в корне нужны context: 1, адрес карты map и список "
                                      f"{kind}")
            return
        for path, msg in schema_errors(data):
            self.add("CTX-SCHEMA", f, f"{fmt_path(path)}: {msg}")
        self.k_map(f, data.get("map"))
        lists = [k for k in KINDS if k in data]
        if kind not in lists:
            if lists:
                self.add("CTX-F02", f, f"по имени файла это {KIND_WORD[kind]} (список {kind}), а в корне — список "
                                       f"{', '.join(lists)}: приложение записей не найдёт — переименуйте файл по виду "
                                       "списка или перенесите записи в файл своего вида")
            return
        recs = data.get(kind)
        if isinstance(recs, list) and not recs:
            self.add("CTX-F03", f, f"список {kind} пуст — файла нет, пока ему нечего держать: удалите файл")
        self.lists[kind] = [r for r in as_list(recs) if isinstance(r, dict)]
        if kind == "changes":
            self.numbers = {}

    def k_map(self, f, m):
        if not isinstance(m, str) or not MAP_ADDRESS.match(m):
            return                                        # форму называет схема
        want = self.ix.map
        if want and m != want:
            self.add("CTX-M01", f, f"в map стоит «{m}», а это файл карты «{want}» — записи лягут не той карте: "
                                   f"поставьте map: {want}")
        elif not want and self.ix.code and code_of(m) != self.ix.code:
            self.add("CTX-M01", f, f"в map стоит «{m}» — адрес метода «{code_of(m)}», а карта рядом — метода "
                                   f"«{self.ix.code}»: поставьте адрес этой карты {self.ix.code}:map:<карта>")

    def name(self, kind) -> str:
        return self.paths[kind].name

    # --- элемент записи

    def check_ref(self, f, item, who, ref, field, policy):
        """policy: open — открытая ветка, settled — решённая ветка, mark, finding, machine — решение по машинной
        находке, journal — элемент правки. Место записи решает place — та же мерка, что у слияния."""
        if not isinstance(ref, str) or not ADDRESS.match(ref):
            return                                        # форму называет схема
        field = sstr(field)
        where = place(ref, self.ix, self.own, POLICY_KIND[policy])
        if where == ELEMENT:
            e = self.ix.elements[ref]
            if field and e.fields is not None and field not in e.fields:
                verb = "меняет поле" if policy == "journal" else "у поля"
                self.add("CTX-R02", f, f"{who} {verb} «{field}» элемента «{ref}», а такого поля у элемента нет — "
                                       "запись не ляжет на поле: возьмите ключ первого уровня по схеме слоя — "
                                       f"{fields_words(e.fields)}", item)
            return
        if where in (LINKED, UNKNOWN) or policy == "settled":
            return                     # решённая ветка у исчезнувшего элемента законна: находкой идёт только открытая
        if where == "missing" and policy == "journal":
            if ref not in self.lifecycle:
                self.add("CTX-R01", f, f"{who} меняет {el(ref, field)}, а такого элемента в карте нет и журнал не "
                                       "говорит, куда он делся, — ни добавления, ни удаления: журнал не сводится с "
                                       "картой — поправьте адрес элемента", item)
        elif where == "missing":
            self.add("CTX-R01", f, f"{who} у {el(ref, field)}, а такого элемента в карте нет — {MISSING_FIX[policy]}",
                     item)
        elif where in ("other", "neighbor") and policy == "journal":
            self.add("CTX-R01", f, f"{who} меняет «{ref}» — запись другой карты, слоя или метода, а правка меняет "
                                   "только эту карту, разбор или подготовку: поправьте адрес", item)
        elif where == "neighbor":
            self.add("CTX-R01", f, f"{who} у «{ref}» — записи соседней карты того же метода: находке и решению место в "
                                   "файлах той карты, чей элемент они называют, — перенесите запись туда", item)
        elif where == "supplement":
            self.add("CTX-R01", f, f"{who} у «{ref}» — записи дополнения слоя лежат в файлах основной карты: "
                                   "перенесите запись туда", item)
        else:
            self.add("CTX-R01", f, f"{who} у «{ref}», а карта на эту запись другого слоя не ссылается — в файлах карты "
                                   "лежат записи о её элементах и о записях, на которые она ссылается: поправьте адрес "
                                   "или свяжите карту с записью", item)

    # --- комментарии

    def k_comments(self):
        if "comments" not in self.lists:
            return
        f, seen, top = self.name("comments"), set(), None
        for c in self.lists["comments"]:
            i = num(c.get("id"))
            item = f"ветка {i if i is not None else '?'}"
            if i is not None:
                if i in seen:
                    self.add("CTX-C01", f, f"номер ветки {i} повторяется — ветки не различить: новой ветке — следующий "
                                           "свободный номер", item)
                elif top is not None and i < top:
                    self.add("CTX-C01", f, f"ветка {i} стоит после ветки {top} — новое идёт в конец, номера растут по "
                                           "порядку файла: верните ветку на её место", item)
                seen.add(i)
                top = i if top is None else max(top, i)
            last = None
            for k, p in enumerate(as_list(c.get("posts")), 1):
                t = parse_at(as_dict(p).get("at"))
                if t is None:
                    continue
                if last is not None and t < last:
                    self.add("CTX-C01", f, f"запись {k} ветки {i if i is not None else '?'} раньше предыдущей — "
                                           "записи ветки идут по порядку: первая — вопрос, дальше ответы; поправьте "
                                           "время или порядок записей", item)
                    break
                last = t
            policy = "open" if c.get("state") == "открыт" else "settled"
            self.check_ref(f, item, item, c.get("ref"), c.get("field"), policy)

    # --- журнал правок

    def k_changes(self):
        if "changes" not in self.lists:
            return
        f, recs = self.name("changes"), self.lists["changes"]
        expected, seen = 1, set()
        whole = all((num(c.get("n")) or 0) >= 1 for c in recs)   # номер не по форме называет схема
        for c in recs:
            n = num(c.get("n"))
            if n is None or not whole:
                if n is not None:
                    self.numbers.setdefault(n, c)
                continue
            item = f"правка {n}"
            if n in seen:
                self.add("CTX-N01", f, f"номер правки {n} повторяется — версия карты и столкновения считаются по "
                                       "номеру: у каждой правки свой номер по порядку", item)
            elif n > expected:
                gap = f"нет правки {expected}" if n == expected + 1 else f"нет правок {expected}–{n - 1}"
                head = f"журнал начинается с правки {n}" if expected == 1 else f"после правки {expected - 1} идёт {n}"
                self.add("CTX-N01", f, f"{head}: {gap} — журнал выгружается весь, по порядку с 1, иначе история "
                                       "пропадёт на другом устройстве: верните пропущенные правки", item)
            elif n < expected:
                self.add("CTX-N01", f, f"правка {n} стоит после правки {expected - 1} — журнал идёт по порядку n: "
                                       "верните правку на её место", item)
            seen.add(n)
            expected = max(expected, n + 1)
            self.numbers.setdefault(n, c)
        for c in recs:
            for it in as_list(c.get("items")):
                if isinstance(it, dict) and it.get("op") in ("добавление", "удаление") and sstr(it.get("ref")):
                    self.lifecycle.add(it["ref"])
        pending = []        # (n, элементы, правка разбора): неразобранная — до сих пор, разобранная — до decided.n
        for c in recs:
            n = num(c.get("n"))
            who = f"правка {n if n is not None else '?'}"
            self.k_status(f, who, c)
            self.k_review(f, who, n, c)
            self.k_claims(f, who, c)
            els = []
            for it in as_list(c.get("items")):
                if not isinstance(it, dict):
                    continue
                self.check_ref(f, who, who, it.get("ref"), it.get("field"), "journal")
                if sstr(it.get("ref")):
                    els.append((it["ref"], sstr(it.get("field"))))
            if c.get("action") not in REVIEW and c.get("state") != "столкновение":
                for un, uels, until in pending:
                    if until is not None and (n is None or n >= until):
                        continue                          # правку уже разобрали
                    hit = next((x for x in els for y in uels if overlap(x, y)), None)
                    if hit:
                        whose = f"неразобранной правки {un}" if until is None else \
                            f"правки {un}, пока её не разобрали (разбор — правка {until})"
                        self.add("CTX-N03", f, f"{who} меняет {el(*hit)} — элемент {whose}: такой элемент правят "
                                               "только разбором — подтвердить, отклонить или подтвердить и "
                                               "поправить, — а новая правка агента дописывается в неразобранную", who)
            state, dn = c.get("state"), num(as_dict(c.get("decided")).get("n"))
            if state in UNRESOLVED:
                pending.append((n if n is not None else "?", els, None))
            elif state in RESOLVED and n is not None and dn is not None and dn > n:
                pending.append((n, els, dn))

    def k_claims(self, f, who, c):
        """Формулировки правки агента приходят допущением: в after нет новой формулировки «подтверждено» — ни в claim,
        ни в значениях claims, по всему значению; у изменения — там, где в before на том же пути её не было."""
        if sstr(c.get("by")) != AGENT or c.get("action") in (PULL, *REVIEW):
            return                     # перенос несёт claim файлов, разбор агента называет CTX-N02
        for it in as_list(c.get("items")):
            if not isinstance(it, dict) or "after" not in it:
                continue
            field = sstr(it.get("field"))
            after = claim_states(it.get("after"), field)
            before = {} if it.get("op") == "добавление" else claim_states(it.get("before"), field)
            hits = [p for p, st in after.items() if st == "подтверждено" and before.get(p) != "подтверждено"]
            if hits:
                where = ", ".join(".".join(p) or "claim" for p in hits[:3]) + (" …" if len(hits) > 3 else "")
                self.add("CTX-N05", f, f"{who} агента несёт в {el(it.get('ref'), field)} формулировку «подтверждено» "
                                       f"({where}) — правка агента приходит допущением, подтверждает её человек "
                                       "разбором: confirm ставит «подтверждено» с by разбора — поставьте claim.state: "
                                       "допущение", who)

    def k_review(self, f, who, n, c):
        """decided.n разобранной правки — её разбор: confirm или reject этого журнала, позже неё, от того же
        человека."""
        state, d = c.get("state"), as_dict(c.get("decided"))
        dn = num(d.get("n"))
        if state not in RESOLVED or dn is None or dn < 1:
            return                                        # форму разбора называет схема
        r = self.numbers.get(dn)
        want = "confirm" if state == "подтверждено" else "reject"
        if r is None:
            self.add("CTX-N04", f, f"{who} разобрана правкой {dn}, а такой правки в журнале нет — разбор не найти: "
                                   "поправьте decided.n", who)
        elif r.get("action") not in REVIEW:
            self.add("CTX-N04", f, f"{who} разобрана правкой {dn}, а это не разбор, а {r.get('action') or '?'} — "
                                   "правку разбирают правкой confirm или reject: поправьте decided.n", who)
        elif r.get("action") != want:
            self.add("CTX-N04", f, f"{who} — «{state}», а правка {dn} — {r.get('action')}: подтверждает confirm, "
                                   "отклоняет reject — поправьте state или decided.n", who)
        elif n is not None and dn <= n:
            self.add("CTX-N04", f, f"{who} разобрана правкой {dn}, а разбор идёт после разобранной правки: поправьте "
                                   "decided.n", who)
        elif sstr(d.get("by")) and sstr(r.get("by")) and d.get("by") != r.get("by"):
            self.add("CTX-N04", f, f"{who}: в decided by «{d.get('by')}», а разбор {dn} сделал «{r.get('by')}» — "
                                   "разобрал тот, чья правка confirm или reject: поправьте by", who)

    def k_status(self, f, who, c):
        by, action, state = sstr(c.get("by")), sstr(c.get("action")), sstr(c.get("state"))
        agent = by == AGENT
        if action in REVIEW and agent:
            self.add("CTX-N02", f, f"{who} — {action} от агента, а разбирает правку только человек: confirm и reject — "
                                   "правки человека", who)
        elif action == PULL and state:
            self.add("CTX-N02", f, f"{who} — перенос pull со статусом «{state}», а перенос идёт без статуса: допущения "
                                   "в нём — по claim файлов; уберите state", who)
        elif agent and not state and action != PULL:
            self.add("CTX-N02", f, f"{who} агента без статуса — правка агента приходит допущением и ждёт разбора "
                                   "человека: поставьте state: допущение", who)
        if not agent and state == "допущение":
            self.add("CTX-N02", f, f"{who} человека со статусом «допущение» — правка человека вносится сразу и "
                                   "допущением не бывает: уберите state", who)
        if sstr(as_dict(c.get("decided")).get("by")) == AGENT:
            self.add("CTX-N02", f, f"{who} разобрана агентом — разбирает правку только человек: в decided — подпись "
                                   "человека", who)

    # --- метки

    def k_marks(self):
        if "marks" not in self.lists:
            return
        f, seen = self.name("marks"), set()
        for m in self.lists["marks"]:
            ref, field, kind = sstr(m.get("ref")), sstr(m.get("field")), sstr(m.get("kind"))
            item = f"метка {ref or '?'}" + (f" · {field}" if field else "")
            who = f"метка «{kind or '?'}»"
            if ref and kind:
                if (ref, field, kind) in seen:
                    self.add("CTX-K01", f, f"на {el(ref, field)} — вторая метка вида «{kind}»: на элементе одна метка "
                                           "вида, повторный каскад её обновляет — оставьте одну", item)
                seen.add((ref, field, kind))
            frm = num(m.get("from"))
            if frm is not None and frm >= 1 and self.numbers is not None:
                c = self.numbers.get(frm)
                if c is None:
                    self.add("CTX-K02", f, f"метка у {el(ref, field)} от правки {frm}, а такой правки в журнале нет — "
                                           "метку не снять вместе с её правкой: поправьте from, у ручной метки его "
                                           "нет", item)
                else:
                    self.k_cascade(f, item, ref, field, m, frm, c)
            self.check_ref(f, item, who, ref, field, "mark")
            if ref:
                self.k_closed(f, item, ref, field)

    def k_cascade(self, f, item, ref, field, m, frm, c):
        cby, mby = sstr(c.get("by")), sstr(m.get("by"))
        if c.get("action") == PULL:
            self.add("CTX-K03", f, f"метка у {el(ref, field)} от переноса pull (правка {frm}) — перенос каскадных "
                                   "меток не ставит: снимите метку или поставьте её вручную, без from", item)
        elif c.get("state") == "отклонено":
            self.add("CTX-K03", f, f"метка у {el(ref, field)} от правки {frm}, а правку отклонили — с отклонённой "
                                   "правкой уходят и её метки: снимите метку", item)
        elif cby and mby and cby != mby:
            self.add("CTX-K03", f, f"метка у {el(ref, field)} от правки {frm} с by «{mby}», а автор правки — "
                                   f"«{cby}»: у метки по каскаду by — автор её правки", item)

    def k_closed(self, f, item, ref, field):
        whole = self.ix.status or as_element((self.ix.elements or {}).get(self.ix.map)).status
        if whole == "stable":
            self.add("CTX-K04", f, f"карта закрыта (stable), а на {el(ref, field)} открытая метка — открытая метка не "
                                   "даёт закрыть карту: проверьте элемент и снимите метку или верните карту в работу "
                                   "(draft)", item)
            return
        els, cur, guard = self.ix.elements or {}, ref, set()
        while cur and cur not in guard:
            guard.add(cur)
            e = els.get(cur)
            if e is None:
                return
            if e.status == "stable":
                if cur == ref:
                    self.add("CTX-K04", f, f"на {el(ref, field)} открытая метка, а элемент закрыт (stable) — открытая "
                                           "метка не даёт закрыть элемент: проверьте его и снимите метку или верните "
                                           "элемент в работу (draft)", item)
                else:
                    self.add("CTX-K04", f, f"на {el(ref, field)} открытая метка, а запись «{cur}», закрытию которой "
                                           "элемент мешает, закрыта (stable) — открытая метка не даёт её закрыть: "
                                           "проверьте элемент и снимите метку или верните запись в работу (draft)",
                             item)
                return
            cur = e.owner

    # --- находки

    def k_findings(self):
        if "findings" not in self.lists:
            return
        f, seen = self.name("findings"), set()
        for r in self.lists["findings"]:
            code, ref, field = sstr(r.get("code")), sstr(r.get("ref")), sstr(r.get("field"))
            item = f"находка {code or '?'} · {ref or '?'}" + (f" · {field}" if field else "")
            if code and ref:
                if (code, ref, field) in seen:
                    self.add("CTX-A01", f, f"находка {code} у {el(ref, field)} повторяется — по code, ref и field "
                                           "прогон узнаёт ту же находку: оставьте одну запись", item)
                seen.add((code, ref, field))
            audit = sstr(r.get("audit"))
            machine = bool(audit and TOOL.match(audit))
            if machine and self.ix.code and audit != f"{self.ix.code}.py":
                self.add("CTX-A03", f, f"решение по находке {code or '?'} утилиты {audit}, а карта — метода "
                                       f"«{self.ix.code}»: утилита {self.ix.code}.py решений чужой утилиты не "
                                       f"читает, и решение не сработает — поправьте audit на {self.ix.code}.py или "
                                       "уберите решение", item)
            who = f"решение по машинной находке {code or '?'}" if machine else f"находка {code or '?'}"
            self.check_ref(f, item, who, ref, field, "machine" if machine else "finding")


def check(layer, index=None) -> list:
    """Файлы общего контекста карты или разбора рядом с файлом слоя layer: схема и правила CTX-…. index — индекс слоя
    (Index, словарь одной карты или вывод утилиты по файлам карт); без него — то, что выводится без слоя."""
    return Checker(Path(layer), index).run()


def strays(folder) -> list:
    """Файлы общего контекста в папке, которые лежат не рядом с картой или разбором: файла слоя нет, это дополнение
    слоя или подготовка (CTX-F01)."""
    out = []
    for p in sorted(Path(folder).iterdir()):
        k = context_kind(p.name) if p.is_file() else None
        why = layer_problem(p.parent / layer_name(p.name, k)) if k else None
        if why:
            out.append(Finding("CTX-F01", RULES["CTX-F01"].severity, p.name, why))
    return out


def map_layers(folder) -> list:
    """Файлы карт и разборов папки, рядом с которыми есть файлы общего контекста."""
    folder, names = Path(folder), []
    for p in sorted(folder.iterdir()):
        k = context_kind(p.name) if p.is_file() else None
        if k and layer_name(p.name, k) not in names:
            names.append(layer_name(p.name, k))
    return [n for n in names if layer_problem(folder / n) is None]


def check_folder(folder, indexes=None) -> list:
    """Все файлы общего контекста папки: у каждой карты рядом — check по её индексу из indexes ({<файл слоя>: индекс},
    как у sim.py index --json), без него — то, что выводится без слоя; остальные — strays."""
    out = []
    for name in map_layers(folder):
        out += check(Path(folder) / name, index_for(indexes, name))
    return out + strays(folder)


# ------------------------------------------------------------------ решения по машинным находкам

@dataclass(frozen=True)
class Decision:
    state: str             # править · принята · ложная
    by: str = None
    at: str = None
    why: str = None
    severity: str = None   # тяжесть в записи на момент решения


def decisions(layer, tool: str) -> dict:
    """Решения человека по машинным находкам утилиты tool (sim.py) из файла находок карты: {(code, ref, field):
    Decision}. Запись решения — audit: tool, lens: check; первая запись ключа — в силе."""
    p = context_paths(layer)["findings"]
    data, err = load_yaml(p) if p.is_file() else (None, "нет файла")
    out = {}
    for r in as_list(as_dict(data).get("findings")) if not err else []:
        if not isinstance(r, dict) or r.get("audit") != tool or r.get("lens") != CHECK_LENS:
            continue
        code, ref, state = sstr(r.get("code")), sstr(r.get("ref")), r.get("state")
        if code and ref and state in DECIDED:
            d = as_dict(r.get("decided"))
            out.setdefault((code, ref, sstr(r.get("field"))),
                           Decision(state, sstr(d.get("by")), sstr(d.get("at")), sstr(d.get("why")),
                                    sstr(r.get("severity"))))
    return out


def finding_parts(f):
    """(код, тяжесть, ref, field) находки утилиты: атрибуты объекта или ключи словаря."""
    get = f.get if isinstance(f, dict) else (lambda k: getattr(f, k, None))
    return get("code"), get("severity"), get("ref"), get("field")


def apply_decisions(found, layer, tool: str, key=None):
    """Находки утилиты tool по карте layer без решённых человеком предупреждений и подсказок. found — все находки, чьи
    записи лежат в файлах этой карты; key(f) → (код, тяжесть, ref, field), по умолчанию — finding_parts. Тяжесть —
    та, что у находки сейчас: у закрытой записи утилита её поднимает. → (что показать и считать, находки CTX-A02):
    решение «принята» или «ложная» на ошибке не действует — ошибка остаётся, а рядом — CTX-A02."""
    dec = decisions(layer, tool)
    if not dec:
        return list(found), []
    file = context_paths(layer)["findings"].name
    kept, extra = [], []
    for f in found:
        code, sev, ref, field = (key or finding_parts)(f)
        d = dec.get((code, ref, sstr(field))) if code and ref else None
        if d is None or d.state not in SETTLED:
            kept.append(f)
            continue
        if sev in ("error", "ошибка"):
            kept.append(f)
            extra.append(Finding("CTX-A02", RULES["CTX-A02"].severity, file,
                                 f"находка {code} у {el(ref, sstr(field))} — ошибка утилиты, а в файле находок решение "
                                 f"«{d.state}»: ошибку утилиты решением не снимают — исправьте карту или поменяйте "
                                 "решение на «править»",
                                 f"находка {code} · {ref}" + (f" · {field}" if sstr(field) else "")))
    return kept, extra


# ------------------------------------------------------------------ слияние находок прогона

@dataclass(frozen=True)
class Bounds:
    """Границы прогона: аудит, лучи (углы) и элементы, которые прогон проходил; refs None — вся карта."""
    audit: str
    lenses: tuple
    refs: frozenset = None

    @classmethod
    def of(cls, obj):
        """Границы из Bounds или словаря {audit, lenses, refs}. Прогон — у скилла аудита из AUDITS: утилита слоя
        прогона не делает, её решения пишет человек, поэтому audit утилиты и луч check в границах — MergeError."""
        if isinstance(obj, Bounds):
            obj = {"audit": obj.audit, "lenses": list(obj.lenses), "refs": None if obj.refs is None else list(obj.refs)}
        d, problems = as_dict(obj), []
        audit, lenses, refs = d.get("audit"), d.get("lenses"), d.get("refs")
        if not sstr(audit):
            problems.append("границы прогона: нет audit — скилл аудита, чей это прогон")
        elif audit not in AUDITS:
            problems.append(f"границы прогона: «{audit}» — не скилл аудита: прогон бывает у {', '.join(AUDITS)}; "
                            "решения по машинным находкам утилиты пишет человек, прогон их не трогает")
        if not isinstance(lenses, (list, tuple)) or not all(sstr(x) for x in lenses):
            problems.append("границы прогона: lenses — список лучей или углов, которые прогон проходил")
        elif CHECK_LENS in lenses:
            problems.append("границы прогона: луч check — у машинных находок утилиты, а не у прогона аудита: уберите "
                            "его из lenses")
        if refs is not None and (not isinstance(refs, list) or not all(sstr(x) for x in refs)):
            problems.append("границы прогона: refs — список адресов элементов, которые прогон проходил; без refs — "
                            "вся карта")
        if problems:
            raise MergeError(problems)
        return cls(audit, tuple(lenses), None if refs is None else frozenset(refs))


@dataclass
class Merged:
    doc: dict = None                                     # новый документ файла находок; None — файла нет
    added: list = dataclasses.field(default_factory=list)      # ключи (code, ref, field) добавленных
    updated: list = dataclasses.field(default_factory=list)
    removed: list = dataclasses.field(default_factory=list)
    report: list = dataclasses.field(default_factory=list)     # находки прогона без элемента карты — только в отчёт
    taken: list = dataclasses.field(default_factory=list)      # находки прогона, чей ключ занят записью другого
    #                                                            аудита, луча вне прогона или решением утилиты
    neighbor: list = dataclasses.field(default_factory=list)   # находки прогона у записи соседней карты того же
    #                                                            метода: им место в файлах той карты


def record_key(r):
    return sstr(r.get("code")), sstr(r.get("ref")), sstr(r.get("field"))


def ordered(r: dict) -> dict:
    out = {k: r[k] for k in RECORD_ORDER if k in r}
    out.update((k, v) for k, v in r.items() if k not in out)
    return out


ON_PLACE = (ELEMENT, LINKED, UNKNOWN)


def merge(doc, found, bounds, index=None, map=None, layer=None) -> Merged:  # noqa: A002 — map — ключ записи канона
    """Слить находки прогона аудита с документом файла находок (§4, «Находка аудита»). doc — текущий документ или None;
    found — находки прогона в форме записи §4 без state и decided; bounds — Bounds или {audit, lenses, refs};
    index — индекс слоя; layer — файл слоя: из него индекс дополняется ссылками карты, как у check; map — адрес карты
    нового файла (иначе — из doc или индекса). Прогон трогает только записи своего аудита в своих границах — лучи и
    элементы прогона. Среди них по ключу code + ref + field: открытую и «править» — обновить, state и decided не трогая;
    новую — в конец со state: открыта; «принята» и «ложная» — не поднимать; открытые и «править», которых прогон не
    дал, уходят, «принята» и «ложная» — когда элемент записи уже не этой карты. Ключ занят записью другого аудита,
    луча вне прогона или решением утилиты — находка прогона в taken, файл не трогается. Находка прогона у записи
    соседней карты того же метода — в neighbor: ей место в файлах той карты; без элемента карты — в report: только в
    отчёт аудита. Машинная находка (луч check) в прогоне, audit утилиты или луч check в границах — MergeError; индекс
    по файлам карт без layer — тоже."""
    bounds = Bounds.of(bounds)
    if layer is None and isinstance(index, dict) and not {"map", "status", "elements", "links"} & set(index):
        raise MergeError(["индекс по файлам карт ({<файл слоя>: …}, как у sim.py index --json) — передайте layer: "
                          "по файлу слоя слияние выбирает индекс карты и дополняет его ссылками карты"])
    ix, own = complete(index, layer)
    problems, run, keys = [], [], set()
    for k, f in enumerate(found if isinstance(found, list) else [], 1):
        if not isinstance(f, dict):
            problems.append(f"находка прогона {k}: не словарь")
            continue
        if f.get("lens") == CHECK_LENS:
            problems.append(f"находка прогона {k}: луч check — машинная находка; без решения она живёт в базе "
                            "приложения, а в файле находок бывают только решения человека — уберите её из прогона")
            continue
        extra = sorted(set(f) - set(FINDING_FIELDS))
        if extra:
            problems.append(f"находка прогона {k}: лишние поля {', '.join(extra)} — state и decided ставит слияние")
        rec = {x: f[x] for x in FINDING_FIELDS if x in f}
        if rec.get("audit") != bounds.audit:
            problems.append(f"находка прогона {k}: аудит «{rec.get('audit')}», а прогон — «{bounds.audit}»")
        for path, msg in schema_errors({**rec, "state": "открыта"}, "finding"):
            problems.append(f"находка прогона {k}: {fmt_path(path)}: {msg}")
        if record_key(rec) in keys:
            problems.append(f"находка прогона {k}: ключ code + ref + field повторяется")
        keys.add(record_key(rec))
        run.append(rec)
    if not isinstance(found, list):
        problems.append("находки прогона — список записей")
    if problems:
        raise MergeError(problems)
    res = Merged()
    keep = []
    for rec in run:
        where = place(rec["ref"], ix, own, "findings")
        (keep if where in ON_PLACE else res.neighbor if where == "neighbor" else res.report).append(rec)
    lenses = set(bounds.lenses) | {r["lens"] for r in keep}
    refs = None if bounds.refs is None else set(bounds.refs) | {r["ref"] for r in keep}

    def inside(r) -> bool:
        return (isinstance(r, dict) and r.get("audit") == bounds.audit and r.get("lens") in lenses
                and (refs is None or r.get("ref") in refs))

    old = list(as_list(as_dict(doc).get("findings")))
    mine, held = {}, set()
    for i, r in enumerate(old):
        if isinstance(r, dict):
            if inside(r):
                mine.setdefault(record_key(r), i)
            else:
                held.add(record_key(r))
    out, given = list(old), set()
    for rec in keep:
        key = record_key(rec)
        i = mine.get(key)
        if i is None and key in held:
            res.taken.append(rec)                         # ключ занят чужой записью: её не трогаем
            continue
        given.add(key)
        if i is None:
            out.append(ordered({**rec, "state": "открыта"}))
            res.added.append(key)
        elif old[i].get("state") not in SETTLED:
            out[i] = ordered({**old[i], **rec})
            res.updated.append(key)
    drop = set()
    for i, r in enumerate(old):
        if not inside(r):
            continue                                      # вне границ прогона ничего не трогаем
        state, key = r.get("state"), record_key(r)
        if (state in LIVE and key not in given) or \
                (state in SETTLED and place(r.get("ref"), ix, own, "findings") not in ON_PLACE):
            drop.add(i)
            res.removed.append(key)
    records = [r for i, r in enumerate(out) if i not in drop]
    address = map or sstr(as_dict(doc).get("map")) or ix.map
    if records and not address:
        raise MergeError(["адрес карты нужен новому файлу находок: map индекса или --map"])
    res.doc = {"context": 1, "map": address, "findings": records} if records else None
    return res


def read_doc(path):
    """Документ файла общего контекста или None, если файла нет; не читается — MergeError."""
    p = Path(path)
    if not p.is_file():
        return None
    data, err = load_yaml(p)
    if err or not isinstance(data, dict):
        raise MergeError([f"{p.name}: файл {err or 'пуст или не словарь'}"])
    return data


def write_doc(path, doc) -> str:
    """Записать документ (через временный файл) или удалить файл, когда записей нет; → что сделано словами."""
    p = Path(path)
    if doc is None:
        if p.exists():
            p.unlink()
            return "файл удалён: записей не осталось"
        return "файла нет: записей не осталось"
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(dump(doc), encoding="utf-8")
    os.replace(tmp, p)
    return "файл записан"


def merge_file(path, found, bounds, index=None, map=None, write=False) -> Merged:  # noqa: A002
    """merge для файла находок path (<файл слоя>.findings.yaml): индекс — переданный, дополненный ссылками из файла
    слоя, или тот, что выводится без слоя, — как у check; write — записать результат или удалить файл без записей."""
    p = Path(path)
    if context_kind(p.name) != "findings":
        raise MergeError([f"{p.name}: нужен файл находок — <файл слоя>.findings.yaml"])
    layer = p.parent / layer_name(p.name, "findings")
    res = merge(read_doc(p), found, bounds, index, map, layer=layer)
    if write:
        write_doc(p, res.doc)
    return res


# ------------------------------------------------------------------ CLI

def load_index_file(path):
    p = Path(path)
    try:
        text = p.read_text(encoding="utf-8")
        data = json.loads(text) if p.suffix == ".json" else yaml.safe_load(text)
    except OSError as e:
        raise UsageError(f"индекс {path} не читается: {e.strerror or e}") from e
    except (ValueError, yaml.YAMLError) as e:
        raise UsageError(f"индекс {path} не разбирается: {e}") from e
    if not isinstance(data, dict):
        raise UsageError(f"индекс {path} — словарь: {{map, status, elements, links}} одной карты или "
                         "{<файл слоя>: {…}} по файлам карт, как у sim.py index --json")
    return data


def collect(args, indexes):
    """→ ([(папка, находки)], файлы карт, проверенные без индекса утилиты) по аргументам check."""
    groups, bare = [], []
    for a in args:
        p = Path(a)
        if not p.exists():
            raise UsageError(f"«{a}» не найден: нужен файл слоя, файл общего контекста или папка")
        if p.is_dir():
            for d in sorted({x.parent for x in p.rglob("*.yaml") if x.is_file() and is_context_file(x)}):
                bare += [d / n for n in map_layers(d) if index_for(indexes, n) is None]
                groups.append((d, check_folder(d, indexes)))
            continue
        k = context_kind(p.name)
        layer = p.parent / layer_name(p.name, k) if k else p
        why = layer_problem(layer)
        if why:
            files = [p] if k else [x for x in context_paths(p).values() if x.is_file()]
            groups.append((p.parent, [Finding("CTX-F01", RULES["CTX-F01"].severity, x.name, why) for x in files]))
        else:
            bare += [layer] if index_for(indexes, layer.name) is None else []
            groups.append((p.parent, check(layer, index_for(indexes, layer.name))))
    return groups, bare


def cmd_check(args, index_path, as_json) -> int:
    indexes = load_index_file(index_path) if index_path else None
    groups, bare = collect(args, indexes)
    found = [f for _, items in groups for f in items]
    if as_json:
        print(json.dumps([{"path": show(d / f.file), **asdict(f)} for d, items in groups for f in items],
                         ensure_ascii=False, indent=1))
    else:
        if not groups:
            print("файлов общего контекста нет")
        for d, items in groups:
            print(f"Файлы общего контекста — {show(d)}")
            for f in items:
                print(f"  {SEV_WORD[f.severity]:<14}  {f.file} · {f.message} ({f.code})")
            c = Counter(f.severity for f in items)
            print("  находок нет" if not items else
                  f"  итог: ошибок {c['error']} · предупреждений {c['warning']}")
        if bare:
            names = ", ".join(show(x) for x in bare[:6]) + (" …" if len(bare) > 6 else "")
            print(f"Без индекса утилиты метода: {names} — не сверялись имя карты в map, элементы своего метода и их "
                  "поля, статусы закрытия (CTX-K04); полная проверка — check утилиты метода или --index.")
    return EXIT_FINDINGS if any(f.severity == "error" for f in found) else EXIT_OK


def cmd_merge(path, run_path, map_address, index_path, write) -> int:
    try:
        run = json.loads(Path(run_path).read_text(encoding="utf-8"))
    except OSError as e:
        raise UsageError(f"прогон {run_path} не читается: {e.strerror or e}") from e
    except ValueError as e:
        raise UsageError(f"прогон {run_path} — не JSON: {e}") from e
    if not isinstance(run, dict):
        raise UsageError(f"прогон {run_path} — словарь {{audit, lenses, refs, findings}}")
    index = load_index_file(index_path) if index_path else None
    try:
        res = merge_file(path, run.get("findings"), run, index, map_address, write)
    except MergeError as e:
        raise UsageError("слияние не идёт:\n  " + "\n  ".join(e.problems)) from e
    if write:
        print(f"{show(path)}: {'файл записан' if res.doc else 'записей не осталось — файла нет'}")
    elif res.doc:
        print(dump(res.doc), end="")
    print(f"добавлено {len(res.added)} · обновлено {len(res.updated)} · убрано {len(res.removed)} · только в отчёте "
          f"{len(res.report)} · соседней карте {len(res.neighbor)} · ключ занят {len(res.taken)}"
          + ("" if res.doc else " · файла нет: записей не осталось"), file=sys.stderr)
    for why, recs in (("только в отчёте — элемента нет в этой карте", res.report),
                      ("в файлы соседней карты того же метода — её элемент", res.neighbor),
                      ("ключ занят записью другого аудита, луча вне прогона или решением утилиты", res.taken)):
        for r in recs:
            print(f"  {why}: {r.get('code')} · {r.get('ref')}" + (f" · {r['field']}" if r.get("field") else ""),
                  file=sys.stderr)
    return EXIT_OK


def cmd_rules(as_json) -> int:
    if as_json:
        print(json.dumps([{"code": k, "severity": r.severity, "rule": r.checks, "canon": r.canon}
                          for k, r in RULES.items()], ensure_ascii=False, indent=1))
        return EXIT_OK
    print("| код | тяжесть | что проверяет | канон |")
    print("|---|---|---|---|")
    for k, r in RULES.items():
        print(f"| {k} | {r.severity} | {r.checks} | {r.canon} |")
    return EXIT_OK


# ------------------------------------------------------------------ selftest

def quiet(fn, *a):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = fn(*a)
    return rc, out.getvalue(), err.getvalue()


def selftest() -> int:
    problems, seen = [], set()
    expected = yaml.safe_load((FIXTURES / "expected.yaml").read_text(encoding="utf-8"))
    indexes = yaml.safe_load((FIXTURES / "index.yaml").read_text(encoding="utf-8"))

    def compare(label, items, want):
        got = Counter(x.code for x in items)
        want = Counter({k: int(v) for k, v in as_dict(want).items()})
        for code in sorted(set(got) | set(want)):
            if got[code] != want[code]:
                problems.append(f"{label}: {code} — ждём {want[code]}, нашлось {got[code]}")
        for x in items:
            if x.code not in RULES:
                problems.append(f"{label}: код {x.code} вне реестра RULES")
            elif x.severity != RULES[x.code].severity:
                problems.append(f"{label}: {x.code} с тяжестью {x.severity}, а по реестру — {RULES[x.code].severity}")
        seen.update(got)

    # списки модуля — те же, что в схеме, и в том же порядке
    try:
        schema()
    except Exception as e:  # noqa: BLE001 — самопроверка называет любую причину
        print(f"схема не проходит метасхему Draft 2020-12: {e}")
        return EXIT_FINDINGS
    for pointer, values in ENUMS:
        try:
            got = tuple(schema_at(pointer))
        except (KeyError, IndexError, TypeError, ValueError):
            got = None
        if got != tuple(values):
            problems.append(f"схема, {pointer}: в схеме {got}, у модуля {tuple(values)}")
    if tuple(k for k in schema()["properties"] if k not in ("context", "map")) != KINDS:
        problems.append("схема: списки в корне — не те, что виды файлов KINDS")

    with tempfile.TemporaryDirectory(prefix="context-selftest-") as td:
        fx = Path(td) / "fx"
        shutil.copytree(FIXTURES, fx, ignore=shutil.ignore_patterns("expected.yaml", "index.yaml"))
        for name, text in as_dict(expected.get("unreadable")).items():   # YAML в репозитории читается: битый — здесь
            (fx / name).write_text(text, encoding="utf-8")

        for name, want in as_dict(expected.get("check")).items():
            compare(f"фикстура {name}", check_folder(fx / name, as_dict(indexes.get(name))), want)
        for name, want in as_dict(expected.get("cli")).items():
            compare(f"фикстура {name} без индекса", check_folder(fx / name), want)
        for name, needles in as_dict(expected.get("messages")).items():
            text = "\n".join(f.message for f in check_folder(fx / name, as_dict(indexes.get(name))))
            problems += [f"фикстура {name}: нет сообщения «{s}»" for s in as_list(needles) if s not in text]

        # решения по машинным находкам
        for name, spec in as_dict(expected.get("decisions")).items():
            kept, extra = apply_decisions(as_list(spec.get("found")), fx / name / "map.yaml", spec.get("tool"))
            if [f.get("code") for f in kept] != as_list(spec.get("kept")):
                problems.append(f"решения {name}: остаются {[f.get('code') for f in kept]}, ждём {spec.get('kept')}")
            compare(f"решения {name}", extra, spec.get("extra"))

        # слияние находок прогона
        mx = fx / "merge"
        merge_index = Index.of(as_dict(indexes.get("merge")), "map.yaml")
        for case in as_list(expected.get("merge")):
            run = json.loads((mx / case["run"]).read_text(encoding="utf-8"))
            before, layer = mx / case.get("before", "map.findings.yaml"), mx / case.get("layer", "map.yaml")
            try:
                res = merge(read_doc(before), run.get("findings"), run, Index.of(as_dict(indexes.get("merge")),
                                                                                 layer.name), layer=layer)
            except MergeError as e:
                problems.append(f"слияние {case['run']}: {e}")
                continue
            want_doc = yaml.safe_load((mx / case["after"]).read_text(encoding="utf-8"))
            if res.doc != want_doc:
                problems.append(f"слияние {case['run']}: документ не тот, что {case['after']}")
            problems += [f"слияние {case['run']}: {fmt_path(p)}: {m}" for p, m in schema_errors(res.doc or {})]
            for k in ("added", "updated", "removed", "report", "neighbor", "taken"):
                if len(getattr(res, k)) != case.get(k, 0):
                    problems.append(f"слияние {case['run']}: {k} — ждём {case.get(k, 0)}, вышло {len(getattr(res, k))}")
            if "recheck" in case:                         # check по результату слияния — та же мерка места
                before.write_text(dump(res.doc), encoding="utf-8")
                compare(f"check после слияния {case['run']}", check(layer, as_dict(indexes.get("merge"))),
                        case["recheck"])
        base = read_doc(mx / "map.findings.yaml")
        live = next(r for r in base["findings"] if r.get("state") == "открыта")
        lone = {"context": 1, "map": base["map"], "findings": [live]}
        res = merge(lone, [], {"audit": live["audit"], "lenses": [live["lens"]]}, merge_index)
        if res.doc is not None or len(res.removed) != 1:
            problems.append("слияние: открытая находка в границах без находки прогона не ушла или файл остался")
        fresh = {k: v for k, v in live.items() if k in FINDING_FIELDS}
        res = merge(None, [fresh], {"audit": live["audit"], "lenses": [live["lens"]]}, merge_index)
        if not res.doc or res.doc.get("map") != merge_index.map or res.doc["findings"][0].get("state") != "открыта":
            problems.append("слияние: новый файл — без адреса карты из индекса или без state: открыта")
        for bad, why in (({**fresh, "audit": "xpm-audit"}, "другой аудит"), ({**fresh, "title": ""}, "пустой title"),
                         ({**fresh, "state": "открыта"}, "state от прогона"), ({**fresh, "lens": "check"}, "луч check"),
                         ({**fresh, "at": fresh["at"][:5] + "02-30" + fresh["at"][10:]}, "дата вне календаря")):
            try:
                merge(base, [bad], {"audit": live["audit"], "lenses": [live["lens"]]}, merge_index)
                problems.append(f"слияние: находка прогона «{why}» прошла")
            except MergeError:
                pass
        for bounds, why in (({"audit": live["audit"]}, "границы без lenses"),
                            ({"audit": "fx.py", "lenses": ["check"]}, "границы утилиты с лучом check"),
                            ({"audit": live["audit"], "lenses": ["check"]}, "луч check в границах аудита")):
            try:
                merge(base, [], bounds, merge_index)
                problems.append(f"слияние: {why} прошли")
            except MergeError:
                pass
        try:                                              # индекс по файлам карт без layer — не молча
            merge(base, [], {"audit": live["audit"], "lenses": [live["lens"]]}, as_dict(indexes.get("merge")))
            problems.append("слияние: индекс по файлам карт без layer прошёл молча")
        except MergeError:
            pass

        # CLI: merge с --index и --write; файл без записей удаляется
        idx = Path(td) / "index.json"
        idx.write_text(json.dumps(as_dict(indexes.get("merge")), ensure_ascii=False), encoding="utf-8")
        first = as_list(expected.get("merge"))[0]
        rc, _, err = quiet(cmd_merge, str(mx / "map.findings.yaml"), str(mx / first["run"]), None, str(idx), True)
        if rc != EXIT_OK or read_doc(mx / "map.findings.yaml") != yaml.safe_load((mx / first["after"]).read_text(
                encoding="utf-8")):
            problems.append(f"merge --write: код {rc}, файл не тот, что {first['after']} — {err.strip()}")
        empty = Path(td) / "empty.json"
        lenses = sorted({r["lens"] for r in base["findings"] if r.get("audit") == live["audit"]})
        empty.write_text(json.dumps({"audit": live["audit"], "lenses": lenses, "findings": []}), encoding="utf-8")
        solo = mx / "solo.findings.yaml"
        shutil.copyfile(mx / "map.yaml", mx / "solo.yaml")
        solo.write_text(dump(lone), encoding="utf-8")
        rc, _, _ = quiet(cmd_merge, str(solo), str(empty), None, None, True)
        if rc != EXIT_OK or solo.exists():
            problems.append("merge --write: файл без записей не удалён")

        tool_run = Path(td) / "tool-run.json"              # пустой прогон от имени утилиты: CLI — код 2, файл цел
        tool_run.write_text(json.dumps({"audit": "fx.py", "lenses": ["check"], "findings": []}), encoding="utf-8")
        held = (mx / "map.findings.yaml").read_text(encoding="utf-8")
        rc, _, err = quiet(main, ["merge", str(mx / "map.findings.yaml"), "--run", str(tool_run), "--write"])
        if rc != EXIT_USAGE or (mx / "map.findings.yaml").read_text(encoding="utf-8") != held:
            problems.append(f"merge --run от имени утилиты: код {rc}, ждём 2 и нетронутый файл — {err.strip()[:160]}")

        # CLI: check — коды выхода и JSON
        rc, out, _ = quiet(cmd_check, [str(fx / "seeded")], None, True)
        want = sum(int(v) for v in as_dict(as_dict(expected.get("cli")).get("seeded")).values())
        try:
            got = len(json.loads(out))
        except ValueError:
            got = None
        if rc != EXIT_FINDINGS or got != want:
            problems.append(f"check --json: код {rc}, находок {got}, ждём код 1 и {want}")
        rc, out, _ = quiet(cmd_check, [str(fx / "clean")], None, False)
        if rc != EXIT_OK or "находок нет" not in out:
            problems.append(f"check clean: код {rc} — {out.strip()[:200]}")

    lost = sorted(set(RULES) - seen)
    if lost:
        problems.append(f"правила без посева в фикстурах: {', '.join(lost)}")
    rc, out, _ = quiet(cmd_rules, False)
    if any(f"| {k} |" not in out for k in RULES):
        problems.append("rules: в таблице не все коды реестра")
    if problems:
        print(f"расхождений: {len(problems)}")
        for line in problems:
            print(f"  {line}")
        return EXIT_FINDINGS
    print("ок")
    return EXIT_OK


# ------------------------------------------------------------------ CLI

def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="context.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", metavar="команда")
    p = sub.add_parser("check", help="схема и правила CTX-… файлов общего контекста")
    p.add_argument("paths", nargs="+", metavar="ПУТЬ")
    p.add_argument("--index", metavar="ФАЙЛ", help="индекс слоя от утилиты метода: JSON или YAML")
    p.add_argument("--json", action="store_true", help="находки списком JSON: path, code, severity, file, message, "
                                                       "item")
    p = sub.add_parser("merge", help="слить находки прогона аудита с файлом находок")
    p.add_argument("path", metavar="ФАЙЛ", help="файл находок <файл слоя>.findings.yaml; его может ещё не быть")
    p.add_argument("--run", required=True, metavar="RUN.json",
                   help="прогон: {audit, lenses, refs, findings} — границы и находки в форме записи §4")
    p.add_argument("--map", dest="map_address", metavar="АДРЕС", help="адрес карты нового файла: <код>:map:<карта>")
    p.add_argument("--index", metavar="ФАЙЛ", help="индекс слоя от утилиты метода: JSON или YAML")
    p.add_argument("--write", action="store_true", help="записать результат; файл без записей — удалить")
    p = sub.add_parser("rules", help="реестр правил CTX-…")
    p.add_argument("--json", action="store_true", help="реестр списком JSON: code, severity, rule, canon")
    sub.add_parser("selftest", help="самопроверка на фикстурах")
    return ap


def main(argv=None) -> int:
    ap = parser()
    a = ap.parse_args(argv)
    if not a.cmd:
        ap.print_help()
        return EXIT_USAGE
    try:
        if a.cmd == "check":
            return cmd_check(a.paths, a.index, a.json)
        if a.cmd == "merge":
            return cmd_merge(a.path, a.run, a.map_address, a.index, a.write)
        if a.cmd == "rules":
            return cmd_rules(a.json)
        if a.cmd == "selftest":
            return selftest()
    except UsageError as e:
        print(f"context.py: {e}", file=sys.stderr)
        return EXIT_USAGE
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
