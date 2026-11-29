#!/usr/bin/env python3
"""sim.py — утилита скилла interface-deep-dive: машинная проверка папки interface поверхности — Карты реализации
историй story-map.yaml и информационной архитектуры со сценариями ia.yaml, — сборка их читаемого вида story-map.md,
заведение папки поверхности из заготовок, реестр машинных правил и самопроверка.

Папка поверхности — docs/projects/<проект>/interface/<поверхность>/, канон — docs/projects/_template/interface/README.md:
story-map.yaml по схеме schemas/story-map.schema.json, ia.yaml по схеме schemas/ia.schema.json, рядом — story-map.md,
его собирает build. Вторая карта поверхности, другого масштаба, — story-map.<имя>.yaml со своим story-map.<имя>.md.

Запуск — Python окружения скилла (ставит scripts/install.sh) и всегда с -I: файлы карт — данные, а не код.
  ~/.cache/interface-deep-dive/venv/bin/python -I .claude/skills/interface-deep-dive/scripts/sim.py <команда> …

  check [ПУТЬ…] [--json] [--repo PATH]   схема и машинные правила; без ПУТИ — все папки docs/projects/*/interface/*/
  build [ПУТЬ…] [--repo PATH]            собрать story-map.md рядом со story-map.yaml; без ПУТИ — все папки
  new ПРОЕКТ ПОВЕРХНОСТЬ [--repo PATH]   завести docs/projects/<проект>/interface/<поверхность>/ из заготовок
  rules [--json]                         реестр машинных правил: код, тяжесть, что проверяет
  selftest                               check, build и new на фикстурах scripts/fixtures/ и на примерах examples/

ПУТЬ — папка поверхности или её файл, «<проект>/<поверхность>», «<проект>» (все его поверхности) или имя примера из
examples/. Корень репозитория — --repo, иначе репозиторий, в котором лежит скилл. Связи в Карту процесса-опыта утилита
сверяет с docs/xpm/<карта>/map.yaml (у примеров — с примерами скилла xpm-deep-dive), связи в продукт и AJTBD — с user.md,
object.md и capability/<поверхность>.md проекта и docs/ajtbd/job.md, когда эти файлы есть; связи в Карту гипотез —
/cross-audit. Форма связи, адреса и статус формулировки — канон слоёв методов .claude/rules/method-layers.md.

Коды выхода: 0 — без ошибок (предупреждения и подсказки не мешают); 1 — есть находки error, файл не проходит схему,
самопроверка нашла расхождения; 2 — ошибка вызова или окружения (нет папки, нет PyYAML и jsonschema).
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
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
SKILL = HERE.parent
SKILLS = SKILL.parent
REPO = SKILL.parents[2]
SCHEMAS = SKILL / "schemas"
FIXTURES = HERE / "fixtures"
EXAMPLES = SKILL / "examples"
XPM_EXAMPLES = SKILLS / "xpm-deep-dive" / "examples"
STATES = SKILLS / "design-deep-dive" / "kb" / "ux" / "06-feedback-states-motion" / "screen-states.yaml"
DOCS_PROJECTS = Path("docs") / "projects"
DOCS_XPM = Path("docs") / "xpm"
TEMPLATE = DOCS_PROJECTS / "_template" / "interface" / "_template"
MAP_FILE, IA_FILE, MD_FILE = "story-map.yaml", "ia.yaml", "story-map.md"
SECONDARY = re.compile(r"^story-map\.([a-z0-9]+(?:-[a-z0-9]+)*)\.yaml$")
IF_HOME = Path(os.environ.get("INTERFACE_HOME") or (Path.home() / ".cache" / "interface-deep-dive"))
VENV_PY = IF_HOME / "venv" / "bin" / "python"
EXIT_OK, EXIT_FINDINGS, EXIT_USAGE = 0, 1, 2


def _reexec():
    """Без PyYAML и jsonschema — перезапуск Python окружения скилла (с -I), если оно есть."""
    try:
        import jsonschema  # noqa: F401
        import yaml  # noqa: F401
        return
    except ImportError:
        pass
    if os.environ.get("INTERFACE_NOVENV") != "1" and VENV_PY.exists():
        os.environ["INTERFACE_NOVENV"] = "1"
        os.execv(str(VENV_PY), [str(VENV_PY), "-I", str(Path(__file__).resolve()), *sys.argv[1:]])
    sys.stderr.write("sim.py: нет PyYAML и jsonschema — поставьте окружение: "
                     ".claude/skills/interface-deep-dive/scripts/install.sh\n")
    sys.exit(EXIT_USAGE)


_reexec()
import yaml  # noqa: E402
from jsonschema import Draft202012Validator  # noqa: E402


class UsageError(Exception):
    """Ошибка вызова или окружения — код выхода 2."""


# ------------------------------------------------------------------ реестр правил

RULES = {   # код: (тяжесть, тяжесть у закрытой записи или None, что проверяет)
    "SIM-SCHEMA": ("error", None, "story-map.yaml читается как YAML и проходит схему story-map.schema.json"),
    "SIM-S01": ("error", None, "id не повторяются в карте, id историй — во всех картах поверхности"),
    "SIM-S02": ("error", None, "ссылки внутри карты целы: этап, носитель, пара, объекты и схема карточки О, история "
                               "формы реализации, история и источники блока, блоки группы, объекты схемы и пробела; "
                               "отказы — ключи групп «отказ» и «доступ и правила» словаря состояний экрана"),
    "SIM-S03": ("warning", None, "паспорт заполнен: инструмент, контекст изменений, рамка, масштаб, глубина, авторы"),
    "SIM-S04": ("warning", None, "story-map.md собран из текущих story-map.yaml и ia.yaml"),
    "SIM-C01": ("error", None, "опущенная цель или носитель наследует карточку слева: у первой истории их не опускают"),
    "SIM-C02": ("error", None, "у закрытой истории все пять карточек на месте и выяснены"),
    "SIM-C03": ("warning", None, "у закрытой истории названа частота, у закрытой истории с блоками — отказы (пустой "
                                 "список — «отказов нет»)"),
    "SIM-C04": ("warning", None, "статус формулировки: у закрытой истории нет «допущений» в карточках, формах "
                                 "реализации и связях; у «подтверждено» назван кто"),
    "SIM-C05": ("warning", None, "цель — не переход к следующему шагу и не доступ к системе: «чтобы продолжить», "
                                 "«чтобы войти», «доступ к системе»"),
    "SIM-C06": ("hint", None, "«зачем именно так» названо — в цели (this-way) или в способе действия («…, чтобы …»)"),
    "SIM-C07": ("warning", None, "над чертой нет интерфейса, ИТ и каналов: кнопок, экранов, нажатий, фильтров, "
                                 "авторизации, СМС, серверов, сайта, приложения"),
    "SIM-C08": ("warning", None, "носитель — роль, позиция, группа или часть системы, а не «пользователь», «любой» или "
                                 "разработчик; у инверсии названа причина"),
    "SIM-C09": ("warning", None, "объекты меняются: у карточки О есть объекты на входе, у «преобразуя» — и на выходе, "
                                 "и выход не равен входу"),
    "SIM-C10": ("hint", None, "алиас — 1–3 слова"),
    "SIM-D01": ("error", None, "глубина: у закрытой истории есть формы реализации (глубина «реализация» и "
                               "«интерфейс») и блоки (глубина «интерфейс», носитель — не машина)"),
    "SIM-R01": ("warning", None, "варианты различимы: у истории с вариантами их не меньше двух"),
    "SIM-R02": ("warning", None, "работа идёт только по решённой форме: у отложенной и отклонённой формы нет work"),
    "SIM-R03": ("warning", None, "в формах реализации нет облика — цвета, шрифта, размеров, primary, hex: облик живёт в "
                                 "слое дизайна"),
    "SIM-U01": ("warning", "error", "у блока есть источник — объект или форма реализации; у блока закрытой истории — "
                                    "error"),
    "SIM-U02": ("warning", None, "источник блока — из своей истории: объект — из её карточки О, форма — её"),
    "SIM-U03": ("hint", None, "блок стоит в одной смысловой группе"),
    "SIM-U04": ("warning", None, "у группы есть узел навигации (её называет узел ia.yaml) или пометка «отложено»; "
                                 "отложенная группа не стоит в узле"),
    "SIM-M01": ("warning", None, "этапы: истории этапа идут подряд и в порядке этапов; когда этапы названы, у каждой "
                                 "истории есть этап"),
    "SIM-M02": ("hint", None, "у этапа и носителя есть истории; объект участвует в историях, блоках или схемах"),
    "SIM-M03": ("warning", None, "пара: история не в паре сама с собой, встречные пары согласованы"),
    "SIM-M04": ("hint", "warning", "открытые пробелы; у закрытой карты — warning"),
    "SIM-O01": ("hint", None, "у данных назван первоисточник — вещь мира, копией которой они служат"),
    "SIM-L01": ("warning", None, "связь: адрес известного вида и по форме, сущность связывается с ним этим родом"),
    "SIM-L02": ("error", None, "рода «проверяет» у сущностей карты нет: гипотезу проверяет задача Карты гипотез"),
    "SIM-L03": ("error", None, "возможность в связи — своего проекта и поверхности"),
    "SIM-L04": ("warning", None, "связь в КПО ведёт в карту и её узел, этап или дорожку, которые есть"),
    "SIM-L05": ("error", None, "связь в продукт и AJTBD ведёт в пользователя, возможность, объект или атрибут, работу, "
                               "которые есть (когда их файлы есть)"),
    "IA-SCHEMA": ("error", None, "ia.yaml читается как YAML и проходит схему ia.schema.json"),
    "IA-S01": ("error", None, "id зон, узлов навигации и сценариев не повторяются"),
    "IA-S02": ("error", None, "ссылки целы: родитель зоны, зона узла, переходы, входящие зоны, носители и группы узла, "
                              "участники и шаги сценария, ветвления, ошибки и ходы по номерам шагов; ключ ошибки — из "
                              "словаря состояний экрана"),
    "IA-S03": ("error", None, "возможность сценария и объект зоны есть в продукте (когда его файлы есть)"),
    "IA-Z01": ("error", None, "у зон нет цикла по родителю"),
    "IA-Z02": ("warning", None, "дерево зон не глубже рабочего потолка приложения (ux 02/01 §3.3)"),
    "IA-Z03": ("error", None, "дерево зон не глубже предела каркаса (ux 02/01 §3.3)"),
    "IA-Z04": ("warning", None, "корневых разделов в навигации не больше нормы (ux 02/01 §3.2)"),
    "IA-Z05": ("warning", None, "имя зоны — не свалка: «Разное», «Прочее», «Другое», «Ещё», «More», «Hub», «Insights», "
                                "«Workspace»"),
    "IA-Z06": ("warning", None, "у соседних зон одного родителя order не повторяется"),
    "IA-P01": ("warning", None, "у узла навигации есть группы и носители"),
    "IA-P02": ("warning", None, "явный переход ведёт в узел другой зоны: внутри зоны узлы достижимы и так"),
    "IA-P03": ("error", None, "у поверхности с узлами навигации есть стартовый узел (entry)"),
    "IA-P04": ("warning", "error", "узел достижим от стартового: своя зона, переход, входящая зона или зона навигации; "
                                   "у закрытой архитектуры — error"),
    "IA-P05": ("warning", None, "группа живёт в одном узле навигации"),
    "IA-N01": ("error", None, "у закрытого сценария заполнены возможность, участники, цель, частота, опыт, точки входа, "
                              "обратимость, основной путь, ветвления, ошибки, что меняется, приёмка"),
    "IA-N02": ("warning", None, "у закрытого сценария у каждого шага основного пути есть строка ошибок"),
    "IA-N03": ("error", None, "у закрытого сценария пять исходов, у каждого — действия дальше или причина, почему "
                              "исход невозможен"),
    "IA-N04": ("warning", None, "сценарий с двумя и больше участниками описывает, чей ход"),
    "IA-N05": ("warning", None, "носитель истории-шага — среди участников сценария"),
}
SEV_ORDER = {"error": 0, "warning": 1, "hint": 2}
SEV_WORD = {"error": "ошибка", "warning": "предупреждение", "hint": "подсказка"}

IA_NORMS = {   # число и правило — у владельца нормы по адресу; правка здесь — только вслед за нормой
    "zone_depth_warn": (3, "ux 02/01 §3.3: три уровня — рабочий потолок приложения"),
    "zone_depth_error": (4, "ux 02/01 §3.3: четыре уровня — предел каркаса"),
    "root_zones_max": (25, "ux 02/01 §3.2: больше 25 пунктов верхнего уровня — архитектура не доделана"),
}

STATUS = {"draft": "в работе", "stable": "закрыта"}
SCENARIO_STATUS = {"draft": "в работе", "stable": "закрыт"}
CARDS = ("carrier", "when", "method", "objects", "goal")            # порядок чтения НСДОЦ
LETTER = {"goal": "Ц", "carrier": "Н", "when": "С", "method": "Д", "objects": "О"}
CARD_WORD = {"goal": "цель", "carrier": "носитель", "when": "ситуация", "method": "способ действия",
             "objects": "объекты"}
CARD_GEN = {"goal": "цели", "carrier": "носителя", "when": "ситуации", "method": "способа действия",
            "objects": "объектов"}
PLACEHOLDER = {"goal": "⟨Чтобы что?⟩", "carrier": "⟨Некто⟩", "when": "⟨Всегда⟩", "method": "⟨Делает что-то⟩",
               "objects": "⟨? → ?⟩"}
OMITTABLE = ("goal", "carrier", "when")
CARD_STATES = ("заполнена", "опущена", "не выяснено")
SHOW_TYPES, MANAGE_TYPES = ("инфо", "список"), ("команда", "ввод", "выбор")
FREQ = {"hours-daily": "несколько раз в день", "daily": "ежедневно", "weekly": "еженедельно",
        "monthly": "ежемесячно", "rare": "редко", "once": "однажды"}
DEPTH_RANK = {"истории": 0, "реализация": 1, "интерфейс": 2}
OUTCOMES = ("success", "rejected", "deferred", "partial", "cancelled")
OUTCOME_WORD = {"success": "успех", "rejected": "отказ", "deferred": "результат позже", "partial": "частично",
                "cancelled": "отмена"}
EXPERTISE = {"novice": "новичок", "intermediate": "уверенный", "expert": "эксперт"}
REVERSIBILITY = {"undo": "отмена действия", "soft-delete": "мягкое удаление", "confirm": "подтверждение",
                 "irreversible": "необратимо"}
COLLS = ("stages", "carriers", "stories", "realizations", "data-items", "schemes", "ui-blocks", "ui-groups", "gaps")
COLL_WORD = {"stages": "этап", "carriers": "носитель", "stories": "история", "realizations": "форма реализации",
             "data-items": "объект", "schemes": "схема", "ui-blocks": "блок", "ui-groups": "группа", "gaps": "пробел"}
ZONE_DUMPS = {"разное", "прочее", "другое", "ещё", "еще", "more", "hub", "insights", "workspace"}
REFUSAL_GROUPS = ("отказ", "доступ и правила")

SLUG_RE = r"[a-z0-9]+(?:-[a-z0-9]+)*"
SLUG = re.compile(rf"^{SLUG_RE}$")
STORY_ID = re.compile(r"^РИ-[1-9][0-9]*$")
STAGE_ID = re.compile(r"^Э-[1-9][0-9]*$")
REAL_ID = re.compile(r"^(РИ-[1-9][0-9]*)\.Р[1-9][0-9]*$")
MD_HASH = re.compile(r"sha256:([0-9a-f]{64})")
REF = re.compile(r"^([a-z]+):([a-z][a-z-]*):(\S+)$")
GOAL_TRANSIT = re.compile(r"чтобы\s+(?:продолжить|перейти|открыть|войти|зайти|попасть\s+(?:на|в)\s+(?:экран|страниц|"
                          r"раздел|систем|кабинет))|доступ\w*\s+к\s+(?:систем|экран|раздел|кабинет|приложени|сайт)",
                          re.I)
IT_WORDS = re.compile(r"(?<!\w)(кнопк\w*|экран\w*|вкладк\w*|иконк\w*|клик\w*|нажим\w*|нажат\w*|фильтр\w*|авториз\w*|"
                      r"логин\w*|смс|sms|пуш\w*|push|сервер\w*|тсд|api|oauth|браузер\w*|сайт\w*|приложени\w*|"
                      r"баз\w+\s+данных)(?!\w)", re.I)
CARRIER_BAD = {"пользователь", "любой", "любой пользователь", "кто угодно", "все", "система", "разработчик",
               "программист", "команда разработки"}
LOOK = re.compile(r"(?<![\w-])(primary|secondary|hex|xs|sm|md|lg|xl)(?![\w-])|#[0-9a-f]{3,8}\b|(?<!\w)(цвет\w*|"
                  r"шрифт\w*|размер\w*|иконк\w*)|(?<!\w)ui:\w+", re.I)

LINK_KINDS = {   # вид адреса: (что это, форма id, форма словами) — адреса по канону слоёв методов
    "xpm:point": ("точка КПО", rf"^{SLUG_RE}/\S+$", "<карта>/<узел>"),
    "xpm:stage": ("этап КПО", rf"^{SLUG_RE}/\S+$", "<карта>/<этап>"),
    "xpm:lane": ("дорожка КПО", rf"^{SLUG_RE}/\S+$", "<карта>/<дорожка>"),
    "xpm:map": ("карта КПО", rf"^{SLUG_RE}$", "<карта>"),
    "hm:goal": ("цель Карты гипотез", rf"^{SLUG_RE}/\S+$", "<карта>/<id>"),
    "hm:hypothesis": ("гипотеза Карты гипотез", rf"^{SLUG_RE}/\S+$", "<карта>/<id>"),
    "hm:task": ("задача Карты гипотез", rf"^{SLUG_RE}/\S+$", "<карта>/<id>"),
    "sim:story": ("история другой карты КРИ", rf"^{SLUG_RE}\.{SLUG_RE}/РИ-[1-9][0-9]*$", "<проект>.<поверхность>/РИ-<N>"),
    "ajtbd:job": ("работа AJTBD", rf"^{SLUG_RE}$", "<slug>"),
    "project:capability": ("возможность продукта", rf"^{SLUG_RE}/{SLUG_RE}/{SLUG_RE}$", "<проект>/<поверхность>/<slug>"),
    "project:user": ("пользователь продукта", rf"^{SLUG_RE}/{SLUG_RE}$", "<проект>/<slug>"),
    "project:object": ("объект глоссария", rf"^{SLUG_RE}/{SLUG_RE}(?:\.{SLUG_RE})?$", "<проект>/<объект>[.<атрибут>]"),
}
LINK_FIT = {   # сущность: {вид адреса: допустимые роды}
    "map": {"xpm:map": ("раскрывает", "источник"), "hm:goal": ("служит", "источник"), "hm:hypothesis": ("источник",),
            "hm:task": ("воплощает", "источник")},
    "stage": {"xpm:stage": ("раскрывает",), "xpm:point": ("раскрывает",)},
    "carrier": {"xpm:lane": ("соответствует",), "project:user": ("соответствует",)},
    "story": {"xpm:point": ("раскрывает",), "hm:goal": ("служит",), "hm:task": ("воплощает",), "ajtbd:job": ("служит",),
              "project:capability": ("воплощает",), "sim:story": ("раскрывает",)},
    "realization": {"hm:task": ("воплощает",), "xpm:point": ("источник",), "project:capability": ("воплощает",)},
    "data-item": {"project:object": ("соответствует",)},
    "gap": {"hm:hypothesis": ("возвращает",), "hm:goal": ("возвращает",), "xpm:map": ("возвращает",),
            "xpm:point": ("возвращает",)},
}
ENTITY_WORD = {"map": "карта", "stage": "этап", "carrier": "носитель", "story": "история",
               "realization": "форма реализации", "data-item": "объект", "gap": "пробел"}


# ------------------------------------------------------------------ данные

def as_list(x):
    return x if isinstance(x, list) else []


def as_dict(x):
    return x if isinstance(x, dict) else {}


def txt(x) -> str:
    return " ".join(x.split()) if isinstance(x, str) else ""


def sid(x):
    """id как строка: число из YAML без кавычек приводится к строке (схема его всё равно отметит)."""
    if x is None or isinstance(x, bool):
        return None
    if isinstance(x, (str, int, float)):
        return str(x)
    return None


def texts(x) -> list[str]:
    return [txt(t) for t in as_list(x) if txt(t)]


def norm(s) -> str:
    return re.sub(r"\s+", " ", txt(s).lower().replace("ё", "е")).strip(" .,;:!?«»\"'")


def short(s, n=60) -> str:
    s = txt(s)
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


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


def _canon(x):
    if isinstance(x, dict):
        return {str(k): _canon(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_canon(v) for v in x]
    return x


def source_hash(data) -> str:
    """Хэш содержимого: разобранный YAML без комментариев и форматирования."""
    blob = json.dumps(_canon(data), ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def show(p: Path, repo: Path | None = None) -> str:
    """Путь для сообщений: от корня репозитория, иначе от текущей папки, иначе как есть."""
    p = Path(p).resolve()
    for base in ([repo] if repo else []) + [REPO, Path.cwd()]:
        try:
            return str(p.relative_to(Path(base).resolve()))
        except ValueError:
            continue
    return str(p)


def yq(s: str) -> str:
    """Строка YAML в двойных кавычках (JSON-строка — валидный YAML)."""
    return json.dumps(s, ensure_ascii=False)


def card(s: dict, k: str):
    c = s.get(k)
    return c if isinstance(c, dict) else None


def card_state(c) -> str:
    """Состояние карточки: заполнена · опущена · не выяснено; карточки нет — «нет» (то же, что не выяснено)."""
    if c is None:
        return "нет"
    v = c.get("card")
    return v if v in CARD_STATES else "заполнена"


def real_story(rid) -> str | None:
    m = REAL_ID.match(rid or "")
    return m.group(1) if m else None


def claims_of(x) -> list[dict]:
    return [c for c in [as_dict(x).get("claim")] if isinstance(c, dict)]


# ------------------------------------------------------------------ схемы

_VALIDATORS = {}


def validator(kind: str):
    if kind not in _VALIDATORS:
        path = SCHEMAS / f"{kind}.schema.json"
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise UsageError(f"схема {show(path)} не читается: {e}") from e
        Draft202012Validator.check_schema(schema)
        _VALIDATORS[kind] = Draft202012Validator(schema)
    return _VALIDATORS[kind]


def fmt_path(path) -> str:
    out = ""
    for p in path:
        out += f"[{p}]" if isinstance(p, int) else (f".{p}" if out else str(p))
    return out or "(корень)"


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


TYPE_WANT = {"string": "строка", "integer": "целое число", "number": "число", "boolean": "да/нет (true/false)",
             "array": "список", "object": "словарь"}
CARD_KEYS = {"goal", "carrier", "when", "method", "objects"}


def schema_message(e) -> str:
    v, inst, path = e.validator, e.instance, list(e.absolute_path)
    last = path[-1] if path else None
    if v == "required":
        m = re.search(r"'(.+?)' is a required property", e.message)
        field = m.group(1) if m else "?"
        if last in CARD_KEYS and field in ("text", "ref", "verb"):
            return (f"у заполненной карточки {CARD_GEN[last]} нет поля «{field}» — допишите его или отметьте "
                    f"card: не выяснено")
        if field == "reason" and isinstance(inst, dict) and inst.get("decision") == "отклонено":
            return "у отклонённой формы реализации нет причины — допишите reason: почему форму не берут"
        return f"нет обязательного поля «{field}» — допишите его"
    if v == "additionalProperties":
        tail = e.message.split("(", 1)[1] if "(" in e.message else ""
        extra = ", ".join(f"«{x}»" for x in re.findall(r"'([^']+)'", tail))
        return f"лишнее поле {extra} — в схеме такого нет: уберите его или назовите по схеме"
    if v == "enum":
        allowed = ", ".join(str(x) for x in e.validator_value)
        if last == "rel" and inst == "проверяет":
            return ("род «проверяет» у сущностей карты не бывает: гипотезу проверяет задача Карты гипотез, а история "
                    "или форма реализации её воплощает — возьмите «воплощает»")
        if last == "card" and inst == "опущена":
            return "способ действия и объекты не опускаются: опускают только цель, носителя и ситуацию"
        return f"значение {json.dumps(inst, ensure_ascii=False)} не из списка — возьмите одно из: {allowed}"
    if v == "const":
        if last == "kind" and len(path) >= 2 and path[0] == "carriers":
            return "инверсия бывает только у носителя-машины — поставьте kind: машина или снимите inversion"
        return (f"здесь должно быть {json.dumps(e.validator_value, ensure_ascii=False)}, а стоит "
                f"{json.dumps(inst, ensure_ascii=False, default=str)}")
    if v == "type":
        want = e.validator_value
        if want == "string" and isinstance(inst, (int, float)) and not isinstance(inst, bool):
            return f"значение {inst} — число, а нужна строка: возьмите в кавычки — \"{inst}\""
        want = want if isinstance(want, str) else "/".join(want)
        return f"здесь нужен тип «{TYPE_WANT.get(want, want)}», а стоит «{_type_word(inst)}»"
    if v == "minLength":
        return "пустая строка — напишите текст или уберите поле"
    if v in ("minItems", "minProperties"):
        return "пусто — нужен хотя бы один элемент"
    if v == "pattern":
        pat = str(e.validator_value)
        if "|" in pat and "РИ-" in pat:
            return f"«{inst}» — не id записи карты: slug, история РИ-<N>, этап Э-<N> или форма РИ-<N>.Р<k>"
        if "\\.Р" in pat:
            return f"«{inst}» — не id формы реализации: РИ-<N>.Р<k> — история и номер формы в ней"
        if "РИ-" in pat:
            return f"«{inst}» — не id истории: РИ-<N>, номер выдаётся раз и не меняется"
        if "Э-" in pat:
            return f"«{inst}» — не id этапа: Э-<N>"
        if pat.startswith("^[a-z][a-z-]*:"):
            return f"«{inst}» — не адрес связи: <код метода или слой>:<вид>:<id>, например xpm:point:<карта>/<узел>"
        if "[0-9]{4}" in pat:
            return f"«{inst}» — не дата: ГГГГ-ММ-ДД"
        return f"«{inst}» — не slug: латиница, цифры и дефисы (kebab-case)"
    if v == "uniqueItems":
        return "в списке повторы — оставьте по одному"
    if v == "minimum":
        return f"значение {inst} меньше {e.validator_value}"
    if v == "not" and last in CARD_KEYS:
        return (f"у опущенной карточки {CARD_GEN[last]} нет текста: она повторяет левую или значит «всегда» — уберите "
                f"текст или снимите card: опущена")
    if v == "oneOf" and last == "estimate":
        return "оценка — число или словарь «специальность: число», числа не меньше нуля"
    return e.message


def schema_errors(kind: str, data):
    """→ [(путь, сообщение)] по схеме kind (story-map · ia)."""
    errs = sorted(validator(kind).iter_errors(data), key=lambda e: [str(p) for p in e.absolute_path])
    return [(list(e.absolute_path), schema_message(e)) for e in errs]


# ------------------------------------------------------------------ соседние слои

_STATES = None


def screen_states():
    """→ (все ключи, ключи отказов) словаря состояний экрана; словаря нет — None."""
    global _STATES
    if _STATES is None:
        data, _ = load_yaml(STATES) if STATES.is_file() else (None, None)
        states = as_dict(as_dict(data).get("states"))
        keys = {txt(as_dict(v).get("key")) for v in states.values()} - {""}
        refusals = {txt(as_dict(v).get("key")) for v in states.values()
                    if as_dict(v).get("group") in REFUSAL_GROUPS} - {""}
        _STATES = (keys, refusals) if keys else ()
    return _STATES or None


def md_tables(path: Path) -> list[tuple[list[str], list[list[str]]]]:
    """Таблицы markdown файла: (заголовок, строки) — ячейки без обратных кавычек."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return []
    out, block = [], []
    for line in lines + [""]:
        if line.strip().startswith("|"):
            block.append(line.strip())
            continue
        if len(block) >= 2:
            rows = [[c.strip().strip("`").strip() for c in r.strip("|").split("|")] for r in block]
            body = [r for r in rows[1:] if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in r)]
            out.append((rows[0], body))
        block = []
    return out


def table_slugs(path: Path, head: tuple[str, ...]) -> set:
    found = set()
    for header, rows in md_tables(path):
        if tuple(header[: len(head)]) == head:
            for r in rows:
                key = tuple(r[: len(head)])
                if all(SLUG.match(k or "") for k in key):
                    found.add(key if len(head) > 1 else key[0])
    return found


def product_index(repo: Path, project: str, surface: str) -> dict:
    """Пользователи, объекты, атрибуты и возможности поверхности из продуктового слоя; нет файла — None."""
    base = repo / DOCS_PROJECTS / project
    user, obj, cap = base / "user.md", base / "object.md", base / "capability" / f"{surface}.md"
    return {"user": table_slugs(user, ("slug",)) if user.is_file() else None,
            "object": table_slugs(obj, ("slug",)) if obj.is_file() else None,
            "attribute": table_slugs(obj, ("object", "slug")) if obj.is_file() else None,
            "capability": table_slugs(cap, ("slug",)) if cap.is_file() else None,
            "files": {"user": user, "object": obj, "capability": cap}}


# ------------------------------------------------------------------ модели

class StoryMap:
    """Карта, приведённая к безопасной форме: правила и сборка не падают на битых данных."""

    def __init__(self, data):
        d = as_dict(data)
        self.data = d
        self.passport = as_dict(d.get("map"))
        self.c = {k: [x for x in as_list(d.get(k)) if isinstance(x, dict)] for k in COLLS}
        self.by = {k: {} for k in COLLS}
        for k in COLLS:
            for x in self.c[k]:
                i = sid(x.get("id"))
                if i is not None and i not in self.by[k]:
                    self.by[k][i] = x
        self.stories = self.c["stories"]
        self.reals, self.blocks, self.groups_of = {}, {}, {}
        for r in self.c["realizations"]:
            st = real_story(sid(r.get("id")))
            if st:
                self.reals.setdefault(st, []).append(r)
        for b in self.c["ui-blocks"]:
            self.blocks.setdefault(sid(b.get("story")), []).append(b)
        for g in self.c["ui-groups"]:
            for bid in as_list(g.get("blocks")):
                self.groups_of.setdefault(sid(bid), []).append(sid(g.get("id")))
        self.eff = {}       # (номер столбца, карточка) → (действующая карточка, унаследована ли)
        left = {"goal": None, "carrier": None}
        for n, s in enumerate(self.stories):
            for k in left:
                c = card(s, k)
                if card_state(c) == "опущена":
                    self.eff[(n, k)] = (left[k], True)
                else:
                    self.eff[(n, k)] = (c, False)
                    left[k] = c

    def any_kind(self, i):
        for k in COLLS:
            if i in self.by[k]:
                return k
        return None

    def word(self, s: dict) -> str:
        i, alias = sid(s.get("id")), txt(s.get("alias"))
        if i and alias:
            return f"{i} «{alias}»"
        return i or f"«{alias or '?'}»"

    def item_name(self, i) -> str:
        return txt(as_dict(self.by["data-items"].get(i)).get("name")) or str(i)

    def carrier_of(self, n: int):
        c, _ = self.eff.get((n, "carrier"), (None, False))
        return self.by["carriers"].get(sid(as_dict(c).get("ref"))) if c else None

    def goal_of(self, n: int):
        return self.eff.get((n, "goal"), (None, False))[0]

    def depth_of(self, s: dict):
        st = as_dict(self.by["stages"].get(sid(s.get("stage"))))
        d = st.get("depth") or self.passport.get("depth")
        return d if d in DEPTH_RANK else None

    def object_items(self, s: dict) -> set:
        o = as_dict(card(s, "objects"))
        return {sid(as_dict(x).get("item")) for side in ("in", "out") for x in as_list(o.get(side))} - {None}


class IAModel:
    def __init__(self, data):
        d = as_dict(data)
        self.data = d

        def coll(key):
            return [x for x in as_list(d.get(key)) if isinstance(x, dict)]

        self.zones, self.places, self.scenarios = coll("zones"), coll("places"), coll("scenarios")
        self.zone, self.place = {}, {}
        for x in self.zones:
            self.zone.setdefault(sid(x.get("id")), x)
        for x in self.places:
            self.place.setdefault(sid(x.get("id")), x)
        self.children = {}
        for z in self.zones:
            p = sid(z.get("parent"))
            if p is not None:
                self.children.setdefault(p, []).append(sid(z.get("id")))

    def depth(self, zid) -> int | None:
        """Уровень зоны: корневая — 1; цикл — None."""
        seen, k, z = set(), 0, zid
        while z is not None:
            if z in seen:
                return None
            seen.add(z)
            k += 1
            z = sid(as_dict(self.zone.get(z)).get("parent"))
            if z is not None and z not in self.zone:
                break
        return k

    def nav_zones(self) -> set:
        roots = {sid(z.get("id")) for z in self.zones if sid(z.get("parent")) is None and isinstance(z.get("order"), int)}
        kids = {sid(z.get("id")) for z in self.zones if sid(z.get("parent")) in roots and isinstance(z.get("order"), int)}
        return roots | kids


# ------------------------------------------------------------------ папка поверхности

@dataclass
class Folder:
    path: Path
    repo: Path
    project: str | None     # проект, когда папка — docs/projects/<проект>/interface/<поверхность>/
    surface: str
    example: bool           # пример скилла

    @property
    def label(self) -> str:
        return f"{self.project}/{self.surface}" if self.project else self.surface

    def map_paths(self) -> list[Path]:
        main = [self.path / MAP_FILE] if (self.path / MAP_FILE).is_file() else []
        rest = sorted(p for p in self.path.glob("story-map.*.yaml") if SECONDARY.match(p.name) and p.is_file())
        return main + rest

    def md_for(self, map_path: Path) -> Path:
        return map_path.with_suffix(".md")

    def ia_path(self) -> Path:
        return self.path / IA_FILE


def folder_for(path: Path, repo: Path) -> Folder:
    p = path.resolve()
    docs = (repo / DOCS_PROJECTS).resolve()
    project = p.parent.parent.name if p.parent.name == "interface" and p.parent.parent.parent == docs else None
    return Folder(p, repo, project, p.name, p.parent == EXAMPLES.resolve())


def is_surface_dir(p: Path) -> bool:
    return p.is_dir() and ((p / IA_FILE).is_file() or (p / MAP_FILE).is_file()
                           or any(SECONDARY.match(x.name) for x in p.glob("story-map.*.yaml")))


def resolve_folders(args: list[str], repo: Path) -> list[Folder]:
    base = repo / DOCS_PROJECTS
    if not args:
        found = sorted(p for p in base.glob("*/interface/*") if p.parent.parent.name != "_template"
                       and is_surface_dir(p)) if base.is_dir() else []
        return [folder_for(p, repo) for p in found]
    out = []
    for a in args:
        hit = []
        for c in (Path(a), repo / a):
            if c.is_file() and (c.name in (MAP_FILE, IA_FILE) or SECONDARY.match(c.name)):
                hit = [c.parent]
                break
            if is_surface_dir(c):
                hit = [c]
                break
        parts = a.strip("/").split("/")
        if not hit and len(parts) == 2 and all(SLUG.match(x) for x in parts) \
                and is_surface_dir(base / parts[0] / "interface" / parts[1]):
            hit = [base / parts[0] / "interface" / parts[1]]
        if not hit and SLUG.match(a) and (base / a / "interface").is_dir():
            hit = sorted(p for p in (base / a / "interface").iterdir() if is_surface_dir(p))
        if not hit and SLUG.match(a) and is_surface_dir(EXAMPLES / a):
            hit = [EXAMPLES / a]
        if not hit:
            raise UsageError(f"папка interface «{a}» не найдена: нет файла или папки со story-map.yaml или ia.yaml, "
                             f"нет {show(base / a / 'interface', repo)}/ и примера {show(EXAMPLES / a, repo)}")
        out += [folder_for(p, repo) for p in hit]
    return out


# ------------------------------------------------------------------ check

@dataclass
class Finding:
    surface: str
    file: str
    code: str
    severity: str
    message: str
    item: str | None = None


class MapFile:
    def __init__(self, path: Path):
        self.path, self.name = path, path.name
        self.data, self.error = load_yaml(path)
        self.m = StoryMap(self.data)
        self.main = path.name == MAP_FILE


class Checker:
    def __init__(self, folder: Folder):
        self.f = folder
        self.items: list[Finding] = []
        self._seen = set()
        self.maps = [MapFile(p) for p in folder.map_paths()]
        self.ia_file = folder.ia_path() if folder.ia_path().is_file() else None
        self.ia_data, self.ia_error = load_yaml(self.ia_file) if self.ia_file else (None, None)
        self.ia = IAModel(self.ia_data)
        self.u_stories, self.u_carriers, self.u_groups = {}, {}, {}
        for mf in self.maps:
            for key, dest in (("stories", self.u_stories), ("carriers", self.u_carriers),
                              ("ui-groups", self.u_groups)):
                for i, x in mf.m.by[key].items():
                    dest.setdefault(i, (mf, x))
        self._product = {}
        self._xpm = {}

    # --- служебное

    def add(self, code, file, message, item=None, stable=False):
        sev = RULES[code][1] if stable and RULES[code][1] else RULES[code][0]
        key = (code, file, message, item)
        if key in self._seen:
            return
        self._seen.add(key)
        self.items.append(Finding(self.f.label, file, code, sev, message, item))

    def run(self) -> list[Finding]:
        for mf in self.maps:
            self.check_map(mf)
        self.cross_maps()
        if self.ia_file:
            self.check_ia()
        order = {mf.name: k for k, mf in enumerate(self.maps)}
        order[IA_FILE] = len(order)
        return sorted(self.items, key=lambda f: (SEV_ORDER[f.severity], order.get(f.file, 99)))

    def xpm_map(self, map_slug: str):
        """Узлы, этапы и дорожки карты КПО: {вид: {id: имя}}; карты нет — None."""
        if map_slug not in self._xpm:
            base = XPM_EXAMPLES if self.f.example else self.f.repo / DOCS_XPM
            p = base / map_slug / "map.yaml"
            data, err = load_yaml(p) if p.is_file() else (None, "нет файла")
            if err or not isinstance(data, dict):
                self._xpm[map_slug] = None
            else:
                self._xpm[map_slug] = {
                    k: {sid(x.get("id")): txt(x.get("name")) for x in as_list(data.get(src)) if isinstance(x, dict)}
                    for k, src in (("point", "nodes"), ("stage", "stages"), ("lane", "lanes"))}
        return self._xpm[map_slug]

    # --- карта

    def check_map(self, mf: MapFile):
        if mf.error:
            self.add("SIM-SCHEMA", mf.name, f"{mf.name} {mf.error} — поправьте синтаксис")
            return
        if not isinstance(mf.data, dict):
            self.add("SIM-SCHEMA", mf.name, f"{mf.name} пуст или не словарь — нужна карта по схеме "
                                            "story-map.schema.json (заготовка — sim.py new)")
            return
        for path, msg in schema_errors("story-map", mf.data):
            self.add("SIM-SCHEMA", mf.name, f"{fmt_path(path)}: {msg}")
        for rule in (self.k_s01, self.k_s02, self.k_s03, self.k_s04, self.k_cards, self.k_c02_c03_d01, self.k_c04,
                     self.k_real, self.k_ui, self.k_m01, self.k_m02, self.k_m03, self.k_m04, self.k_o01, self.k_links):
            rule(mf)

    def k_s01(self, mf: MapFile):
        m, seen = mf.m, {}
        for k in COLLS:
            for x in m.c[k]:
                i = sid(x.get("id"))
                if i is None:
                    continue
                if i in seen:
                    self.add("SIM-S01", mf.name, f"id «{i}» повторяется ({COLL_WORD[seen[i]]} и {COLL_WORD[k]}) — "
                                                 "ссылка на него неоднозначна: дайте одной из записей другой id", item=i)
                else:
                    seen[i] = k

    def k_s02(self, mf: MapFile):
        m, f = mf.m, mf.name

        def miss(item, what, ref, where, how):
            self.add("SIM-S02", f, f"{item}: {what} «{ref}» — нет среди {where} карты — {how}")

        st = screen_states()
        for s in m.stories:
            w, i = f"история {m.word(s)}", sid(s.get("id"))
            if sid(s.get("stage")) is not None and sid(s.get("stage")) not in m.by["stages"]:
                miss(w, "этап", s.get("stage"), "этапов", "заведите этап или поправьте ссылку")
            c = card(s, "carrier")
            if c and sid(c.get("ref")) is not None and sid(c.get("ref")) not in m.by["carriers"]:
                miss(w, "носитель", c.get("ref"), "носителей", "заведите носителя или поправьте ссылку")
            if sid(s.get("pair")) is not None and sid(s.get("pair")) not in m.by["stories"]:
                miss(w, "парная история", s.get("pair"), "историй", "поправьте ссылку или снимите пару")
            o = as_dict(card(s, "objects"))
            for side in ("in", "out"):
                for x in as_list(o.get(side)):
                    it = sid(as_dict(x).get("item"))
                    if it is not None and it not in m.by["data-items"]:
                        miss(w, "объект", it, "объектов оперирования (data-items)", "заведите объект или поправьте "
                                                                                    "ссылку")
            if sid(o.get("scheme")) is not None and sid(o.get("scheme")) not in m.by["schemes"]:
                miss(w, "схема", o.get("scheme"), "схем", "заведите схему или уберите ссылку")
            if st:
                for r in as_list(s.get("refusals")):
                    if isinstance(r, str) and r not in st[1]:
                        self.add("SIM-S02", f, f"{w}: отказ «{r}» — не ключ групп «отказ» и «доступ и правила» словаря "
                                               f"состояний экрана: возьмите один из {', '.join(sorted(st[1]))}",
                                 item=i)
        for r in m.c["realizations"]:
            rid = sid(r.get("id"))
            st_id = real_story(rid)
            if st_id and st_id not in m.by["stories"]:
                self.add("SIM-S02", f, f"форма реализации «{rid}»: истории «{st_id}» нет — id формы — РИ-<N>.Р<k> "
                                       "своей истории: поправьте id или заведите историю", item=rid)
        for b in m.c["ui-blocks"]:
            bid = sid(b.get("id"))
            if sid(b.get("story")) is not None and sid(b.get("story")) not in m.by["stories"]:
                miss(f"блок «{txt(b.get('name')) or bid}»", "история", b.get("story"), "историй",
                     "поправьте ссылку")
            for x in as_list(b.get("from")):
                x = sid(x)
                if x is not None and x not in m.by["data-items"] and x not in m.by["realizations"]:
                    miss(f"блок «{txt(b.get('name')) or bid}»", "источник", x, "объектов и форм реализации",
                         "источник блока — объект оперирования или форма реализации")
        for g in m.c["ui-groups"]:
            for x in as_list(g.get("blocks")):
                if sid(x) is not None and sid(x) not in m.by["ui-blocks"]:
                    miss(f"группа «{txt(g.get('name')) or sid(g.get('id'))}»", "блок", x, "блоков",
                         "поправьте ссылку")
        for sc in m.c["schemes"]:
            w = f"схема «{txt(sc.get('name')) or sid(sc.get('id'))}»"
            items = {sid(x) for x in as_list(sc.get("items"))}
            for x in items:
                if x is not None and x not in m.by["data-items"]:
                    miss(w, "объект", x, "объектов оперирования", "заведите объект или поправьте ссылку")
            for ln in as_list(sc.get("links")):
                for end in ("from", "to"):
                    x = sid(as_dict(ln).get(end))
                    if x is not None and x not in items:
                        self.add("SIM-S02", f, f"{w}: связь ведёт в «{x}», которого нет среди объектов схемы (items) — "
                                               "добавьте его в items или поправьте связь")
        for gp in m.c["gaps"]:
            for x in as_list(gp.get("about")):
                if sid(x) is not None and m.any_kind(sid(x)) is None:
                    miss(f"пробел «{sid(gp.get('id'))}»", "предмет", x, "записей", "поправьте ссылку about")

    def k_s03(self, mf: MapFile):
        p = mf.m.passport
        need = (("tool", "проектируемый инструмент (tool)"), ("context", "контекст изменений (context)"),
                ("frame", "рамка шага развития (frame)"), ("scale", "масштаб (scale)"),
                ("depth", "глубина проработки (depth)"), ("authors", "авторы (authors)"))
        for key, word in need:
            v = p.get(key)
            if (texts(v) if key == "authors" else txt(v)) in ([], ""):
                self.add("SIM-S03", mf.name, f"паспорт: не заполнено — {word}: без него карту читают без рамки — "
                                             "допишите в map")

    def k_s04(self, mf: MapFile):
        md = self.f.md_for(mf.path)
        arg = self.f.label
        if not md.is_file():
            self.add("SIM-S04", mf.name, f"рядом нет {md.name} — читаемый вид карты не собран: sim.py build {arg}")
            return
        try:
            first = md.read_text(encoding="utf-8").split("\n", 1)[0]
        except (OSError, UnicodeDecodeError):
            first = ""
        mt = MD_HASH.search(first)
        if not mt:
            self.add("SIM-S04", mf.name, f"в {md.name} нет отметки сборки — файл правили руками: пересоберите — "
                                         f"sim.py build {arg}")
        elif mt.group(1) != self.md_hash(mf):
            self.add("SIM-S04", mf.name, f"{md.name} собран из другой версии файлов — пересоберите: sim.py build "
                                         f"{arg}")

    def md_hash(self, mf: MapFile) -> str:
        if mf.main:
            return source_hash({"story-map": mf.data, "ia": self.ia_data if self.ia_file else None})
        return source_hash({"story-map": mf.data})

    def k_cards(self, mf: MapFile):
        """C01, C05–C10: карточки над чертой."""
        m, f = mf.m, mf.name
        has_left = {"goal": False, "carrier": False}
        for n, s in enumerate(m.stories):
            w, i = f"история {m.word(s)}", sid(s.get("id"))
            for k in has_left:
                if card_state(card(s, k)) != "опущена":
                    has_left[k] = True
                elif not has_left[k]:
                    self.add("SIM-C01", f, f"{w}: карточка {CARD_GEN[k]} опущена, а слева нет истории, у которой её "
                                           "можно унаследовать — запишите карточку", item=i)
            g = card(s, "goal")
            gtext = " ".join(x for x in (txt(as_dict(g).get("text")), txt(as_dict(g).get("this-way"))) if x)
            if GOAL_TRANSIT.search(gtext):
                self.add("SIM-C05", f, f"{w}: цель «{short(gtext)}» — переход к следующему шагу или доступ к системе, а "
                                       "не смысл шага: спросите «чтобы что?» — например, доступ к своим данным, "
                                       "закрытый от чужих", item=i)
            meth = card(s, "method")
            mtext = txt(as_dict(meth).get("text"))
            if card_state(g) == "заполнена" and card_state(meth) == "заполнена" and not txt(as_dict(g).get("this-way")) \
                    and not re.search(r"(?<!\w)чтобы(?!\w)", mtext, re.I):
                self.add("SIM-C06", f, f"{w}: не названо «зачем именно так» — ни в цели (this-way), ни в способе "
                                       "действия («…, чтобы …»): без него способ не с чем сверить", item=i)
            over = [(CARD_WORD["goal"], gtext), (CARD_WORD["when"], txt(as_dict(card(s, "when")).get("text"))),
                    (CARD_WORD["method"], mtext)]
            for word, t in over:
                hits = sorted({h.group(0).lower() for h in IT_WORDS.finditer(t)})
                if hits:
                    self.add("SIM-C07", f, f"{w}: в карточке «{word}» над чертой — {', '.join(hits)}: интерфейс, ИТ и "
                                           "каналы — решение, его место под чертой, в формах реализации; над чертой — "
                                           "нейтральный глагол", item=i)
            o = card(s, "objects")
            if card_state(o) == "заполнена":
                ins, outs = as_list(o.get("in")), as_list(o.get("out"))
                key = lambda xs: sorted((sid(as_dict(x).get("item")), norm(as_dict(x).get("state"))) for x in xs)  # noqa: E731
                if not ins:
                    self.add("SIM-C09", f, f"{w}: в карточке объектов нет объектов на входе — история без объектов "
                                           "слишком общая: назовите, с чем работает шаг (in)", item=i)
                elif o.get("verb") == "преобразуя" and not outs:
                    self.add("SIM-C09", f, f"{w}: «преобразуя», а выхода нет — назовите, во что шаг превращает "
                                           "объекты (out)", item=i)
                elif o.get("verb") == "преобразуя" and key(ins) == key(outs):
                    self.add("SIM-C09", f, f"{w}: выход совпадает со входом — объекты не меняются: назовите новое "
                                           "состояние или форму объекта на выходе", item=i)
            if len(txt(s.get("alias")).split()) > 3:
                self.add("SIM-C10", f, f"{w}: алиас длиннее трёх слов — это тема истории в 1–3 слова, суть — в "
                                       "карточках", item=i)
        for c in m.c["carriers"]:
            name = norm(c.get("name"))
            if name in CARRIER_BAD or name.startswith("потенциальн"):
                self.add("SIM-C08", f, f"носитель «{txt(c.get('name'))}» — не роль и не часть системы: назовите, чьи "
                                       "знания нужны шагу (роль, позиция), или часть системы, которой отдана операция",
                         item=sid(c.get("id")))
            if c.get("inversion") is True and not txt(c.get("reason")):
                self.add("SIM-C08", f, f"носитель «{txt(c.get('name'))}» — инверсия без причины: назовите интерес "
                                       "бизнеса, который несёт машина и который некому из людей защитить (reason)",
                         item=sid(c.get("id")))

    def k_c02_c03_d01(self, mf: MapFile):
        m, f = mf.m, mf.name
        for n, s in enumerate(m.stories):
            if s.get("status") != "stable":
                continue
            w, i = f"история {m.word(s)}", sid(s.get("id"))
            for k in CARDS:
                st = card_state(card(s, k))
                if st in ("нет", "не выяснено"):
                    self.add("SIM-C02", f, f"{w} закрыта, а карточка {CARD_GEN[k]} не выяснена — выясните её или "
                                           "верните историю в работу (status: draft)", item=i)
            if s.get("frequency") is None:
                self.add("SIM-C03", f, f"{w} закрыта, а частота не названа — от неё зависит, держать ли действие на "
                                       "виду: допишите frequency", item=i)
            if m.blocks.get(i) and "refusals" not in s:
                self.add("SIM-C03", f, f"{w} закрыта, у неё есть блоки, а отказы не названы — экран не узнает своих "
                                       "состояний отказа: допишите refusals (пустой список — «отказов нет»)", item=i)
            d = m.depth_of(s)
            if d in ("реализация", "интерфейс") and not m.reals.get(i):
                self.add("SIM-D01", f, f"{w} закрыта на глубине «{d}», а форм реализации нет — заведите хотя бы одну "
                                       "или верните историю в работу", item=i)
            car = as_dict(m.carrier_of(n))
            if d == "интерфейс" and car.get("kind") != "машина" and not m.blocks.get(i):
                self.add("SIM-D01", f, f"{w} закрыта на глубине «интерфейс», а блоков нет — выведите блоки из объектов "
                                       "и форм реализации или задайте этапу свою глубину", item=i)

    def k_c04(self, mf: MapFile):
        m, f = mf.m, mf.name

        def unconfirmed(x) -> bool:
            return any(c.get("state") == "допущение" for c in claims_of(x))

        for s in m.stories:
            i = sid(s.get("id"))
            if s.get("status") == "stable":
                where = [CARD_WORD[k] for k in CARDS if unconfirmed(card(s, k))]
                where += [f"форма {sid(r.get('id'))}" for r in m.reals.get(i, []) if unconfirmed(r)
                          or any(unconfirmed(x) for x in as_list(r.get("refs")))]
                where += ["связь" for x in as_list(s.get("refs")) if unconfirmed(x)][:1]
                if where:
                    self.add("SIM-C04", f, f"история {m.word(s)} закрыта, а в ней есть допущения — "
                                           f"{', '.join(where)}: подтвердите у владельца формулировки или верните "
                                           "историю в работу", item=i)
        holders = [(f"история {m.word(s)}, карточка {CARD_GEN[k]}", card(s, k)) for s in m.stories for k in CARDS]
        holders += [(f"форма {sid(r.get('id'))}", r) for r in m.c["realizations"]]
        for _, word, _, x in entity_links(m):
            holders += [(f"{word}, связь {txt(as_dict(ln).get('ref'))}", ln) for ln in as_list(x.get("refs"))]
        for word, x in holders:
            for c in claims_of(x):
                if c.get("state") == "подтверждено" and not txt(c.get("by")):
                    self.add("SIM-C04", f, f"{word}: «подтверждено», а кем — не названо: допишите by — без него "
                                           "подтверждение не проверить")

    def k_real(self, mf: MapFile):
        m, f = mf.m, mf.name
        for s in m.stories:
            i = sid(s.get("id"))
            variants = {r.get("variant") for r in m.reals.get(i, []) if isinstance(r.get("variant"), int)}
            if len(variants) == 1:
                self.add("SIM-R01", f, f"история {m.word(s)}: вариант {variants.pop()} один — вариант бывает только "
                                       "рядом с другим: дайте второй вариант или снимите номер (делать вместе)",
                         item=i)
        for r in m.c["realizations"]:
            rid = sid(r.get("id"))
            if r.get("work") and r.get("decision") in ("отложено", "отклонено"):
                self.add("SIM-R02", f, f"форма {rid}: решение «{r.get('decision')}», а работа «{r.get('work')}» — по "
                                       "отложенной и отклонённой форме работу не ведут: снимите work или смените "
                                       "решение", item=rid)
            hits = sorted({h.group(0).lower() for h in LOOK.finditer(txt(r.get("text")))})
            if hits:
                self.add("SIM-R03", f, f"форма {rid}: облик в форме реализации — {', '.join(hits)}: облик выбирают в "
                                       "слое дизайна, здесь — что и зачем", item=rid)

    def k_ui(self, mf: MapFile):
        m, f = mf.m, mf.name
        placed = {}
        for p in self.ia.places:
            for g in as_list(p.get("groups")):
                placed.setdefault(sid(g), []).append(sid(p.get("id")))
        for b in m.c["ui-blocks"]:
            bid, name = sid(b.get("id")), txt(b.get("name")) or sid(b.get("id"))
            st = as_dict(m.by["stories"].get(sid(b.get("story"))))
            src = [sid(x) for x in as_list(b.get("from")) if sid(x) is not None]
            if not src:
                self.add("SIM-U01", f, f"блок «{name}»: нет источника — блок выводится из объектов карточки О и форм "
                                       "реализации своей истории: допишите from", item=bid,
                         stable=st.get("status") == "stable")
            own = m.object_items(st)
            for x in src:
                if x in m.by["data-items"] and x not in own:
                    self.add("SIM-U02", f, f"блок «{name}»: объект «{m.item_name(x)}» не из карточки О своей истории — "
                                           "интерфейсу нужны данные вне объектов шага: верните объект в О или "
                                           "поправьте источник", item=bid)
                if x in m.by["realizations"] and real_story(x) != sid(b.get("story")):
                    self.add("SIM-U02", f, f"блок «{name}»: форма {x} — другой истории: источник блока — формы его "
                                           "истории", item=bid)
            gs = m.groups_of.get(bid, [])
            if len(gs) != 1:
                self.add("SIM-U03", f, f"блок «{name}»: " + ("не стоит ни в одной группе — по шагу «группы с именами» "
                                                             "каждый блок получает смысловую группу" if not gs else
                                                             f"стоит в {len(gs)} группах — у блока одна смысловая "
                                                             "группа"), item=bid)
        for g in m.c["ui-groups"]:
            gid, name = sid(g.get("id")), txt(g.get("name")) or sid(g.get("id"))
            where = placed.get(gid, [])
            if g.get("deferred") is True and where:
                pname = txt(as_dict(self.ia.place.get(where[0])).get("name")) or where[0]
                self.add("SIM-U04", f, f"группа «{name}»: место отложено, а узел навигации «{pname}» её уже держит — "
                                       "снимите deferred или уберите группу из узла", item=gid)
            elif g.get("deferred") is not True and not where:
                self.add("SIM-U04", f, f"группа «{name}»: нет узла навигации — назовите группу в узле ia.yaml "
                                       "(places.groups) или отметьте deferred: true, если место отложено", item=gid)

    def k_m01(self, mf: MapFile):
        m, f = mf.m, mf.name
        if not m.c["stages"]:
            return
        rank = {sid(x.get("id")): k for k, x in enumerate(m.c["stages"])}
        seq, done = [], set()
        for s in m.stories:
            st = sid(s.get("stage"))
            if st is None:
                self.add("SIM-M01", f, f"история {m.word(s)} без этапа, а этапы на карте названы — отнесите её к "
                                       "этапу", item=sid(s.get("id")))
                continue
            if st not in rank:
                continue
            if seq and seq[-1] != st:
                if st in done:
                    self.add("SIM-M01", f, f"этап «{txt(m.by['stages'][st].get('name'))}» прерывается: этап — "
                                           "непрерывный отрезок историй, соберите его истории подряд", item=st)
                done.add(seq[-1])
            if not seq or seq[-1] != st:
                seq.append(st)
        first = list(dict.fromkeys(seq))
        if [rank[x] for x in first] != sorted(rank[x] for x in first):
            self.add("SIM-M01", f, "истории идут не в порядке этапов — порядок этапов в stages и порядок их историй "
                                   "на карте расходятся: переставьте этапы или истории")

    def k_m02(self, mf: MapFile):
        m, f = mf.m, mf.name
        used_stage = {sid(s.get("stage")) for s in m.stories}
        used_carrier = {sid(as_dict(card(s, "carrier")).get("ref")) for s in m.stories}
        used_item = set()
        for s in m.stories:
            used_item |= m.object_items(s)
        for b in m.c["ui-blocks"]:
            used_item |= {sid(x) for x in as_list(b.get("from"))}
        for sc in m.c["schemes"]:
            used_item |= {sid(x) for x in as_list(sc.get("items"))}
        for k, used, word in (("stages", used_stage, "у этапа нет историй"),
                              ("carriers", used_carrier, "у носителя нет историй"),
                              ("data-items", used_item, "объект не участвует ни в историях, ни в блоках, ни в схемах")):
            for i, x in m.by[k].items():
                if i not in used:
                    self.add("SIM-M02", f, f"{COLL_WORD[k]} «{txt(x.get('name')) or i}»: {word} — допишите или "
                                           "уберите запись", item=i)

    def k_m03(self, mf: MapFile):
        m, f = mf.m, mf.name
        for s in m.stories:
            i, p = sid(s.get("id")), sid(s.get("pair"))
            if p is None:
                continue
            if p == i:
                self.add("SIM-M03", f, f"история {m.word(s)} в паре сама с собой — пара — две истории одной цепи: "
                                       "передал — принял", item=i)
                continue
            back = sid(as_dict(m.by["stories"].get(p)).get("pair"))
            if back not in (None, i):
                self.add("SIM-M03", f, f"история {m.word(s)} в паре с «{p}», а та — в паре с «{back}»: пара одна на "
                                       "двоих, согласуйте", item=i)

    def k_m04(self, mf: MapFile):
        m, f = mf.m, mf.name
        stable = m.passport.get("status") == "stable"
        for g in m.c["gaps"]:
            self.add("SIM-M04", f, f"открыт пробел ({txt(g.get('kind')) or '?'}): {short(g.get('text'), 90)}"
                                   + (f" — отвечает {txt(g.get('owner'))}" if txt(g.get("owner")) else
                                      " — кто ответит, не названо"), item=sid(g.get("id")), stable=stable)

    def k_o01(self, mf: MapFile):
        m, f = mf.m, mf.name
        for x in m.c["data-items"]:
            if x.get("nature") == "данные" and not txt(x.get("source")):
                self.add("SIM-O01", f, f"объект «{txt(x.get('name'))}» — данные без первоисточника: назовите вещь мира, "
                                       "копией которой они служат (у виртуального объекта — «виртуальный»)",
                         item=sid(x.get("id")))

    def k_links(self, mf: MapFile):
        m, f = mf.m, mf.name
        for ent, word, i, x in entity_links(m):
            for ln in as_list(x.get("refs")):
                ln = as_dict(ln)
                ref, rel = txt(ln.get("ref")), ln.get("rel")
                mt = REF.match(ref)
                if not mt:
                    continue                                    # форму адреса держит схема
                if rel == "проверяет":
                    self.add("SIM-L02", f, f"{word}: связь «{ref}» с родом «проверяет» — у сущностей карты такого рода "
                                           "нет: гипотезу проверяет задача Карты гипотез, а история или форма её "
                                           "воплощает — возьмите «воплощает» или уберите связь", item=i)
                    continue
                kind, rest = f"{mt.group(1)}:{mt.group(2)}", mt.group(3)
                if kind not in LINK_KINDS:
                    self.add("SIM-L01", f, f"{word}: адрес «{ref}» — неизвестного вида «{kind}»: возьмите один из "
                                           f"{', '.join(LINK_KINDS)}", item=i)
                    continue
                what, shape, form = LINK_KINDS[kind]
                if not re.match(shape, rest):
                    self.add("SIM-L01", f, f"{word}: адрес «{ref}» не по форме — у вида «{kind}» id пишется "
                                           f"{form}", item=i)
                    continue
                fit = LINK_FIT.get(ent, {})
                if kind not in fit:
                    self.add("SIM-L01", f, f"{word}: связи с видом «{what}» у такой сущности нет — у неё бывают: "
                                           f"{', '.join(LINK_KINDS[k][0] for k in fit)}", item=i)
                    continue
                if rel not in fit[kind]:
                    self.add("SIM-L01", f, f"{word}: связь с видом «{what}» — род «{rel}», а здесь нужен "
                                           f"«{' или '.join(fit[kind])}»", item=i)
                if kind == "project:capability" and self.f.project and \
                        rest.rsplit("/", 1)[0] != f"{self.f.project}/{self.f.surface}":
                    self.add("SIM-L03", f, f"{word}: возможность «{rest}» — другого проекта или поверхности: interface "
                                           "поверхности связан только со своими возможностями — общее сводит "
                                           "/cross-audit", item=i)
                    continue
                if kind.startswith("xpm:"):
                    self.check_xpm(f, word, i, kind, rest)
                if (kind.startswith("project:") or kind == "ajtbd:job") and not self.f.example:
                    self.check_strategy(f, word, i, kind, rest)

    def check_xpm(self, f, word, i, kind, rest):
        map_slug, _, node = rest.partition("/")
        k = self.xpm_map(map_slug)
        where = "примерах скилла xpm-deep-dive" if self.f.example else "docs/xpm/"
        if k is None:
            self.add("SIM-L04", f, f"{word}: карты КПО «{map_slug}» нет в {where} — поправьте адрес или заведите карту",
                     item=i)
            return
        sub = kind.split(":", 1)[1]
        if sub != "map" and node not in k[sub]:
            what = {"point": "узла", "stage": "этапа", "lane": "дорожки"}[sub]
            self.add("SIM-L04", f, f"{word}: у карты КПО «{map_slug}» нет {what} «{node}» — поправьте адрес", item=i)

    def product(self, project: str, surface: str) -> dict:
        key = (project, surface)
        if key not in self._product:
            self._product[key] = product_index(self.f.repo, project, surface)
        return self._product[key]

    def check_strategy(self, f, word, i, kind, rest):
        """Связь в продукт или AJTBD: запись есть в файле слоя, когда файл есть."""
        sub = kind.split(":", 1)[1]
        if kind == "ajtbd:job":
            path = self.f.repo / "docs" / "ajtbd" / "job.md"
            known, key = (table_slugs(path, ("slug",)) if path.is_file() else None), rest
        elif sub == "capability":
            project, surface, key = rest.split("/")
            pi = self.product(project, surface)
            known, path = pi["capability"], pi["files"]["capability"]
        elif sub == "user":
            project, key = rest.split("/")
            pi = self.product(project, self.f.surface)
            known, path = pi["user"], pi["files"]["user"]
        elif sub == "object":
            project, ref = rest.split("/")
            obj, _, attr = ref.partition(".")
            pi = self.product(project, self.f.surface)
            if pi["object"] is None:
                return
            if obj not in pi["object"]:
                self.add("SIM-L05", f, f"{word}: объекта «{obj}» нет в глоссарии {show(pi['files']['object'], self.f.repo)}"
                                       " — заведите его через /project-deep-dive или поправьте адрес", item=i)
            elif attr and (obj, attr) not in pi["attribute"]:
                self.add("SIM-L05", f, f"{word}: у объекта «{obj}» нет атрибута «{attr}» в глоссарии — заведите атрибут "
                                       "или поправьте адрес", item=i)
            return
        else:
            return
        if known is not None and key not in known:
            self.add("SIM-L05", f, f"{word}: «{key}» нет в {show(path, self.f.repo)} — заведите запись или поправьте "
                                   "адрес", item=i)

    def cross_maps(self):
        seen = {}
        for mf in self.maps:
            for i in mf.m.by["stories"]:
                if i in seen and seen[i] != mf.name:
                    self.add("SIM-S01", mf.name, f"id истории «{i}» есть и в {seen[i]} — id историй уникальны на всю "
                                                 "поверхность: дайте одной из них другой id", item=i)
                seen.setdefault(i, mf.name)

    # --- информационная архитектура

    def check_ia(self):
        f = IA_FILE
        if self.ia_error:
            self.add("IA-SCHEMA", f, f"{f} {self.ia_error} — поправьте синтаксис")
            return
        if not isinstance(self.ia_data, dict):
            self.add("IA-SCHEMA", f, f"{f} пуст или не словарь — нужен файл по схеме ia.schema.json (заготовка — "
                                     "sim.py new)")
            return
        for path, msg in schema_errors("ia", self.ia_data):
            self.add("IA-SCHEMA", f, f"{fmt_path(path)}: {msg}")
        for rule in (self.i_s01, self.i_s02, self.i_s03, self.i_zones, self.i_places, self.i_scenarios):
            rule()

    def i_s01(self):
        seen = {}
        for k, word in (("zones", "зона"), ("places", "узел навигации"), ("scenarios", "сценарий")):
            for x in as_list(self.ia.data.get(k)):
                i = sid(as_dict(x).get("id"))
                if i is None:
                    continue
                if i in seen:
                    self.add("IA-S01", IA_FILE, f"id «{i}» повторяется ({seen[i]} и {word}) — ссылка на него "
                                                "неоднозначна: дайте одной из записей другой id", item=i)
                else:
                    seen[i] = word

    def i_s02(self):
        ia, f = self.ia, IA_FILE

        def miss(item, what, ref, where):
            self.add("IA-S02", f, f"{item}: {what} «{ref}» — нет среди {where} — поправьте ссылку")

        for z in ia.zones:
            p = sid(z.get("parent"))
            if p is not None and p not in ia.zone:
                miss(f"зона «{txt(z.get('name'))}»", "родитель", p, "зон")
        for p in ia.places:
            w = f"узел «{txt(p.get('name')) or sid(p.get('id'))}»"
            if sid(p.get("zone")) is not None and sid(p.get("zone")) not in ia.zone:
                miss(w, "зона", p.get("zone"), "зон")
            for x in as_list(p.get("to")):
                if sid(x) not in ia.place:
                    miss(w, "переход в узел", x, "узлов навигации")
            for x in as_list(p.get("from-zones")):
                if sid(x) not in ia.zone:
                    miss(w, "входящая зона", x, "зон")
            for x in as_list(p.get("carriers")):
                if sid(x) not in self.u_carriers:
                    miss(w, "носитель", x, "носителей карт поверхности")
            for x in as_list(p.get("groups")):
                if sid(x) not in self.u_groups:
                    miss(w, "группа", x, "групп карт поверхности")
        st = screen_states()
        for sc in ia.scenarios:
            w = f"сценарий «{txt(sc.get('name')) or sid(sc.get('id'))}»"
            steps = as_list(sc.get("steps"))
            n = len(steps)
            for x in as_list(sc.get("carriers")):
                if sid(x) not in self.u_carriers:
                    miss(w, "участник", x, "носителей карт поверхности")
            for k, step in enumerate(steps, 1):
                s = sid(as_dict(step).get("story"))
                if s is not None and s not in self.u_stories:
                    self.add("IA-S02", f, f"{w}, шаг {k}: истории «{s}» нет среди историй карт поверхности — шаг "
                                          "сценария — рабочая история: заведите её хотя бы заготовкой или поправьте шаг")
            for b in as_list(sc.get("branches")):
                b = as_dict(b)
                to, step = sid(b.get("to")), b.get("to-step")
                if (to is None) == (step is None):
                    self.add("IA-S02", f, f"{w}: ветвление «{short(b.get('condition'))}» — нужна ровно одна цель: "
                                          "история (to) или шаг этого сценария (to-step)")
                elif to is not None and to not in self.u_stories:
                    miss(f"{w}, ветвление «{short(b.get('condition'))}»", "история", to, "историй карт поверхности")
                elif isinstance(step, int) and not 1 <= step <= n:
                    self.add("IA-S02", f, f"{w}: ветвление ведёт в шаг {step}, а шагов {n}")
                if isinstance(b.get("at"), int) and not 1 <= b["at"] <= n:
                    self.add("IA-S02", f, f"{w}: ветвление на шаге {b['at']}, а шагов {n}")
            for e in as_list(sc.get("errors")):
                e = as_dict(e)
                if isinstance(e.get("at"), int) and not 1 <= e["at"] <= n:
                    self.add("IA-S02", f, f"{w}: ошибка на шаге {e['at']}, а шагов {n}")
                if st and isinstance(e.get("state"), str) and e["state"] not in st[0]:
                    self.add("IA-S02", f, f"{w}: ключ ошибки «{e['state']}» — не из словаря состояний экрана "
                                          "(docs/projects/_template/screens/README.md, «Состояния экрана»)")
            for t in as_list(sc.get("turns")):
                t = as_dict(t)
                if isinstance(t.get("at"), int) and not 1 <= t["at"] <= n:
                    self.add("IA-S02", f, f"{w}: ход на шаге {t['at']}, а шагов {n}")
                if sid(t.get("holder")) is not None and sid(t.get("holder")) not in self.u_carriers:
                    miss(f"{w}, чей ход", "носитель", t.get("holder"), "носителей карт поверхности")

    def i_s03(self):
        if not self.f.project:
            return
        own = self.product(self.f.project, self.f.surface)
        caps, objs = own["capability"], own["object"]
        for sc in self.ia.scenarios:
            c = sid(sc.get("capability"))
            if c is not None and caps is not None and c not in caps:
                self.add("IA-S03", IA_FILE, f"сценарий «{txt(sc.get('name'))}»: возможности «{c}» нет в "
                                            f"capability/{self.f.surface}.md — заведите её через /project-deep-dive "
                                            "или поправьте ссылку", item=sid(sc.get("id")))
        for z in self.ia.zones:
            o = sid(z.get("object"))
            if o is not None and objs is not None and o not in objs:
                self.add("IA-S03", IA_FILE, f"зона «{txt(z.get('name'))}»: объекта «{o}» нет в глоссарии object.md — "
                                            "заведите его или поправьте ссылку", item=sid(z.get("id")))

    def i_zones(self):
        ia, f = self.ia, IA_FILE
        warn, err = IA_NORMS["zone_depth_warn"][0], IA_NORMS["zone_depth_error"][0]
        cyc = set()
        for z in ia.zones:
            zid, name = sid(z.get("id")), txt(z.get("name"))
            d = ia.depth(zid)
            if d is None:
                loop, x = [], zid
                while x not in loop:
                    loop.append(x)
                    x = sid(as_dict(ia.zone.get(x)).get("parent"))
                key = frozenset(loop[loop.index(x):])
                if key not in cyc:
                    cyc.add(key)
                    self.add("IA-Z01", f, f"зоны {' → '.join(loop[loop.index(x):] + [x])}: цикл по родителю — у одной "
                                          "из зон родитель лишний или другой", item=zid)
                continue
            if d > err:
                self.add("IA-Z03", f, f"зона «{name}» на уровне {d} — глубже предела каркаса ({err}, "
                                      f"{IA_NORMS['zone_depth_error'][1]}): поднимите уровни — вкладки объекта живут "
                                      "внутри экрана, длинный список группируют, а не углубляют", item=zid)
            elif d > warn:
                self.add("IA-Z02", f, f"зона «{name}» на уровне {d} — глубже рабочего потолка ({warn}, "
                                      f"{IA_NORMS['zone_depth_warn'][1]}): разделы прячутся — поднимите уровень",
                         item=zid)
            if norm(name) in ZONE_DUMPS:
                self.add("IA-Z05", f, f"зона «{name}» — имя-свалка: архитектура не доделана, разложите содержимое по "
                                      "разделам с именами, которые человек узнает", item=zid)
        roots = [z for z in ia.zones if sid(z.get("parent")) is None and isinstance(z.get("order"), int)]
        lim = IA_NORMS["root_zones_max"][0]
        if len(roots) > lim:
            self.add("IA-Z04", f, f"корневых разделов в навигации {len(roots)} — больше нормы {lim} "
                                  f"({IA_NORMS['root_zones_max'][1]}): ищите разделы, которые на деле — фильтры или "
                                  "представления одного")
        groups = {}
        for z in ia.zones:
            if isinstance(z.get("order"), int):
                groups.setdefault(sid(z.get("parent")), Counter())[z["order"]] += 1
        for parent, cnt in groups.items():
            for o, c in cnt.items():
                if c > 1:
                    where = f"у зоны «{txt(as_dict(ia.zone.get(parent)).get('name'))}»" if parent else "у корня"
                    self.add("IA-Z06", f, f"{where} {c} дочерних зоны с order {o} — порядок в навигации неоднозначен: "
                                          "разведите номера по частоте")

    def i_places(self):
        ia, f = self.ia, IA_FILE
        if not ia.places:
            return
        stable = self.ia_data.get("status") == "stable"
        where = {}
        for p in ia.places:
            pid, name = sid(p.get("id")), txt(p.get("name")) or sid(p.get("id"))
            if not as_list(p.get("groups")):
                self.add("IA-P01", f, f"узел «{name}»: групп нет — узел навигации держит смысловые группы блоков "
                                      "карты: назовите их (groups)", item=pid)
            if not as_list(p.get("carriers")):
                self.add("IA-P01", f, f"узел «{name}»: носители не названы — кто сюда попадает (carriers)", item=pid)
            for t in as_list(p.get("to")):
                tp = as_dict(ia.place.get(sid(t)))
                if tp and sid(tp.get("zone")) == sid(p.get("zone")):
                    self.add("IA-P02", f, f"узел «{name}»: явный переход в «{txt(tp.get('name'))}» той же зоны — внутри "
                                          "зоны узлы достижимы и так: уберите переход", item=pid)
            for g in as_list(p.get("groups")):
                where.setdefault(sid(g), []).append(name)
        for g, names in where.items():
            if len(names) > 1:
                gname = txt(as_dict(self.u_groups.get(g, (None, {}))[1]).get("name")) or g
                self.add("IA-P05", f, f"группа «{gname}» живёт в узлах {', '.join(f'«{x}»' for x in names)} — у смысловой "
                                      "группы одно место: оставьте её в одном узле", item=g)
        start = [p for p in ia.places if p.get("entry") is True]
        if not start:
            self.add("IA-P03", f, "стартового узла нет — на поверхность не войти: отметьте entry: true у узла, с "
                                  "которого начинают")
            return
        nav = ia.nav_zones()
        reached, queue = set(), [sid(p.get("id")) for p in start]
        by_zone = {}
        for p in ia.places:
            by_zone.setdefault(sid(p.get("zone")), []).append(sid(p.get("id")))
        while queue:
            pid = queue.pop()
            if pid in reached or pid not in ia.place:
                continue
            reached.add(pid)
            p = ia.place[pid]
            nxt = list(by_zone.get(sid(p.get("zone")), [])) + [sid(x) for x in as_list(p.get("to"))]
            nxt += [sid(q.get("id")) for q in ia.places if sid(p.get("zone")) in {sid(z) for z in
                                                                                    as_list(q.get("from-zones"))}]
            nxt += [x for z in nav for x in by_zone.get(z, [])]
            queue += [x for x in nxt if x not in reached]
        for p in ia.places:
            if sid(p.get("id")) not in reached:
                self.add("IA-P04", f, f"узел «{txt(p.get('name'))}» недостижим от стартового — в него не попасть: дайте "
                                      "переход, входящую зону или поставьте его зону в навигацию",
                         item=sid(p.get("id")), stable=stable)

    def i_scenarios(self):
        f = IA_FILE
        for sc in self.ia.scenarios:
            sid_, name = sid(sc.get("id")), txt(sc.get("name")) or sid(sc.get("id"))
            w = f"сценарий «{name}»"
            steps = [as_dict(x) for x in as_list(sc.get("steps"))]
            carriers = {sid(x) for x in as_list(sc.get("carriers"))}
            if sc.get("status") == "stable":
                need = [("capability", "возможность"), ("carriers", "участники"), ("goal", "цель"),
                        ("frequency", "частота"), ("expertise", "опыт"), ("trigger", "точки входа"),
                        ("reversibility", "обратимость"), ("steps", "основной путь"), ("branches", "ветвления"),
                        ("errors", "ошибки"), ("changes", "что меняется"), ("acceptance", "приёмка")]
                empty = [word for key, word in need if sc.get(key) in (None, "", [], {})]
                if empty:
                    self.add("IA-N01", f, f"{w} закрыт, а не заполнено: {', '.join(empty)} — сценарий, остановленный "
                                          "на основном пути, не описан: допишите или верните в работу", item=sid_)
                have = {as_dict(e).get("at") for e in as_list(sc.get("errors"))}
                bare = [str(k) for k in range(1, len(steps) + 1) if k not in have]
                if bare and sc.get("errors"):
                    self.add("IA-N02", f, f"{w}: у шагов {', '.join(bare)} нет строки ошибок — ошибки описывают на "
                                          "каждом шаге", item=sid_)
                outs = {as_dict(o).get("outcome"): as_dict(o) for o in as_list(sc.get("outcomes"))}
                lost = [OUTCOME_WORD[o] + f" ({o})" for o in OUTCOMES if o not in outs]
                if lost:
                    self.add("IA-N03", f, f"{w}: нет исходов — {', '.join(lost)}: у каждого исхода — что дальше или "
                                          "«не применимо» с причиной (na)", item=sid_)
                for o, x in outs.items():
                    if o in OUTCOMES and not texts(x.get("next")) and not txt(x.get("na")):
                        self.add("IA-N03", f, f"{w}: у исхода «{OUTCOME_WORD[o]}» нет ни действий дальше (next), ни "
                                              "причины, почему он невозможен (na)", item=sid_)
            if len(carriers) >= 2 and not as_list(sc.get("turns")):
                self.add("IA-N04", f, f"{w}: участников {len(carriers)}, а «чей ход» не описан — для шагов назовите, у "
                                      "кого объект, что видят остальные и что при бездействии (turns)", item=sid_)
            for k, step in enumerate(steps, 1):
                hit = self.u_stories.get(sid(step.get("story")))
                if not hit:
                    continue
                mf, s = hit
                n = mf.m.stories.index(s)
                car = mf.m.carrier_of(n)
                cid = sid(as_dict(car).get("id")) if car else None
                if carriers and cid is not None and cid not in carriers:
                    self.add("IA-N05", f, f"{w}, шаг {k}: носитель истории «{txt(car.get('name'))}» не среди участников "
                                          "сценария — добавьте его в carriers или поправьте шаг", item=sid_)


def entity_links(m: StoryMap):
    """Сущности карты, которые держат связи вверх: (вид, имя словами, id, запись)."""
    yield "map", "карта", None, m.passport
    for k, ent in (("stages", "stage"), ("carriers", "carrier"), ("stories", "story"),
                   ("realizations", "realization"), ("data-items", "data-item"), ("gaps", "gap")):
        for x in m.c[k]:
            if k == "stories":
                word = f"история {m.word(x)}"
            elif k in ("realizations", "gaps"):
                word = f"{ENTITY_WORD[ent]} {sid(x.get('id'))}"
            else:
                word = f"{ENTITY_WORD[ent]} «{txt(x.get('name')) or sid(x.get('id'))}»"
            yield ent, word, sid(x.get("id")), x


def check_folder(folder: Folder) -> list[Finding]:
    return Checker(folder).run()


def print_findings(folder: Folder, items: list[Finding]):
    name = ""
    p = folder.path / MAP_FILE
    if p.is_file():
        name = txt(as_dict(as_dict(load_yaml(p)[0]).get("map")).get("name"))
    head = f"Карта «{name}» ({folder.label})" if name else f"Папка {folder.label}"
    print(f"{head} — {show(folder.path, folder.repo)}")
    if not items:
        print("  находок нет")
    for x in items:
        print(f"  {SEV_WORD[x.severity]:<14}  {x.file} · {x.message} ({x.code})")
    c = Counter(x.severity for x in items)
    print(f"  итог: ошибок {c['error']} · предупреждений {c['warning']} · подсказок {c['hint']}")


def cmd_check(folders: list[Folder], as_json: bool) -> int:
    if screen_states() is None:
        print(f"sim.py: словаря состояний экрана нет ({show(STATES)}) — ключи отказов и ошибок не сверяются",
              file=sys.stderr)
    if not folders:
        msg = "папок interface нет: в docs/projects/*/interface/ нет папок со story-map.yaml или ia.yaml"
        print("[]" if as_json else msg)
        if as_json:
            print(msg, file=sys.stderr)
        return EXIT_OK
    found = []
    for fo in folders:
        items = check_folder(fo)
        found += items
        if not as_json:
            print_findings(fo, items)
    if as_json:
        print(json.dumps([asdict(x) for x in found], ensure_ascii=False, indent=1))
    elif len(folders) > 1:
        c = Counter(x.severity for x in found)
        print(f"всего папок {len(folders)}: ошибок {c['error']} · предупреждений {c['warning']} · подсказок "
              f"{c['hint']}")
    return EXIT_FINDINGS if any(x.severity == "error" for x in found) else EXIT_OK


# ------------------------------------------------------------------ build

def md_cell(s) -> str:
    return txt(s).replace("|", "\\|") or "—"


# Закрытый список origin канона слоёв методов (.claude/rules/method-layers.md §3) — словами для читаемого вида.
ORIGIN_WORDS = {
    "слова": "слова участника",
    "материал": "материалы заказчика",
    "эксперт": "суждение эксперта",
    "агент": "предложение агента",
}


def claim_words(x) -> str:
    out = []
    for c in claims_of(x):
        if c.get("state") == "допущение":
            origin = txt(c.get("origin"))
            origin = ORIGIN_WORDS.get(origin, origin)
            out.append("допущение" + (f"; основание: {origin}" if origin else ""))
        elif c.get("state") == "подтверждено":
            who = ", ".join(t for t in (txt(c.get("by")), txt(c.get("at"))) if t)
            out.append("подтверждено" + (f": {who}" if who else ""))
    return "; ".join(out)


def mark(x) -> str:
    w = claim_words(x)
    return f" _({w})_" if w else ""


def obj_words(m: StoryMap, xs) -> str:
    out = []
    for x in as_list(xs):
        x = as_dict(x)
        name = m.item_name(sid(x.get("item")))
        out.append(name + (f" ({txt(x.get('state'))})" if txt(x.get("state")) else ""))
    return "; ".join(out)


def card_text(m: StoryMap, n: int, s: dict, k: str, compact: bool = False) -> str:
    """Карточка словами: заполнена — текст, опущена — «↖ как слева» или «всегда», не выяснено — заполнитель."""
    c = card(s, k)
    st = card_state(c)
    if st in ("нет", "не выяснено"):
        note = txt(as_dict(c).get("text"))
        return PLACEHOLDER[k] + (f" — {note}" if note and not compact else "")
    if st == "опущена":
        if k == "when":
            return "всегда"
        eff = m.eff.get((n, k), (None, False))[0]
        inner = carrier_name(m, eff) if k == "carrier" else txt(as_dict(eff).get("text"))
        return f"↖ как слева: {inner or PLACEHOLDER[k]}"
    if k == "carrier":
        return carrier_name(m, c, with_kind=not compact)
    if k == "objects":
        verb, ins, outs = txt(c.get("verb")), obj_words(m, c.get("in")), obj_words(m, c.get("out"))
        body = f"{ins} → {outs}" if outs else ins
        body = f"{verb} {body}".strip() if body else (txt(c.get("text")) or PLACEHOLDER[k])
        if not compact and txt(c.get("scheme")):
            sc = as_dict(m.by["schemes"].get(sid(c.get("scheme"))))
            body += f"; схема «{txt(sc.get('name')) or c.get('scheme')}»"
        if not compact and txt(c.get("text")) and (ins or outs):
            body += f"; {txt(c.get('text'))}"
        return body
    t = txt(c.get("text"))
    if compact:
        return t
    if k == "goal" and txt(c.get("this-way")):
        t += f" · зачем именно так: {txt(c.get('this-way'))}"
    if k == "method" and txt(c.get("instead")):
        t += f" · вместо: {txt(c.get('instead'))}"
    return t


def carrier_name(m: StoryMap, c, with_kind: bool = False) -> str:
    if not c:
        return ""
    x = as_dict(m.by["carriers"].get(sid(c.get("ref"))))
    name = txt(x.get("name")) or str(c.get("ref") or "")
    if with_kind and x.get("kind"):
        name += f" — {x['kind']}" + (", инверсия" if x.get("inversion") is True else "")
    return name


def estimate_sum(reals) -> Counter:
    total = Counter()
    for r in reals:
        if r.get("decision") != "в плане":
            continue
        e = r.get("estimate")
        if isinstance(e, (int, float)) and not isinstance(e, bool):
            total[""] += e
        elif isinstance(e, dict):
            for k, v in e.items():
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    total[str(k)] += v
    return total


def num(v) -> str:
    return str(int(v)) if float(v).is_integer() else f"{v:g}".replace(".", ",")


def estimate_words(e, units: str = "") -> str:
    if isinstance(e, Counter):
        parts = [f"{k} {num(v)}" if k else f"без деления {num(v)}" for k, v in sorted(e.items(), key=lambda kv: kv[0] == "")]
    elif isinstance(e, (int, float)) and not isinstance(e, bool):
        parts = [num(e)]
    elif isinstance(e, dict):
        parts = [f"{k} {num(v)}" for k, v in e.items() if isinstance(v, (int, float))]
    else:
        parts = []
    if not parts:
        return "—"
    return " · ".join(parts) + (f" ({units})" if units else "")


def link_lines(x) -> list[str]:
    out = []
    for ln in as_list(as_dict(x).get("refs")):
        ln = as_dict(ln)
        out.append(f"- {txt(ln.get('rel'))} → `{txt(ln.get('ref'))}` — {txt(ln.get('why'))}{mark(ln)}")
    return out


def stage_groups(m: StoryMap):
    """[(этап или None, [(номер столбца, история)])] — этапы по порядку файла, истории без этапа — в конце."""
    out = [(st, []) for st in m.c["stages"]]
    pos = {sid(st.get("id")): k for k, st in enumerate(m.c["stages"])}
    loose = []
    for n, s in enumerate(m.stories):
        k = pos.get(sid(s.get("stage")))
        (out[k][1] if k is not None else loose).append((n, s))
    out = [x for x in out if x[1]]
    if loose:
        out.append((None, loose))
    return out


def render_md(folder: Folder, mf: MapFile, ia: IAModel | None, h: str, built_from: str) -> str:
    m, p = mf.m, mf.m.passport
    units = txt(p.get("estimate-units"))
    L = [f"<!-- Производный файл: собирает sim.py build из {built_from} — правятся они, не этот файл. "
         f"Хэш: sha256:{h} -->", ""]
    L += [f"# {txt(p.get('name')) or folder.surface}", ""]
    head = ["Карта реализации историй"]
    if p.get("modality"):
        head.append(txt(p.get("modality")))
    if p.get("status") in STATUS:
        head.append(f"{STATUS[p['status']]} (`{p['status']}`)")
    L.append(" · ".join(head))
    nb, ng = len(m.c["ui-blocks"]), len(m.c["ui-groups"])
    L += ["", f"Историй {len(m.stories)} · этапов {len(m.c['stages'])} · форм реализации {len(m.c['realizations'])} "
              f"· блоков {nb} · групп {ng} · пробелов {len(m.c['gaps'])}", ""]

    total = estimate_sum(m.c["realizations"])
    rows = [("Проектируемый инструмент", txt(p.get("tool"))), ("Модальность", txt(p.get("modality"))),
            ("Контекст изменений", txt(p.get("context"))), ("Рамка шага развития", txt(p.get("frame"))),
            ("Масштаб", txt(p.get("scale"))), ("Глубина проработки", txt(p.get("depth"))),
            ("Статус", f"{STATUS[p['status']]} (`{p['status']}`)" if p.get("status") in STATUS else ""),
            ("Авторы", ", ".join(texts(p.get("authors")))), ("Единицы оценки", units),
            ("Оценка форм «в плане»", estimate_words(total, units) if total else "")]
    L += ["## Паспорт", "", "| поле | значение |", "|---|---|"]
    L += [f"| {k} | {md_cell(v) if v else '— не заполнено'} |" for k, v in rows]
    L.append("")
    if p.get("refs"):
        L += ["Связи карты:", ""] + link_lines(p) + [""]

    L += ["## Как читать", "",
          "- Столбец — рабочая история: **Н** носитель в **С** ситуации выполняет **Д** способ действия, меняя **О** "
          "объекты, ради **Ц** цели; карточки читаются в этом порядке (НСДОЦ).",
          "- Над чертой — задача, под чертой (—) — решение: формы реализации (Р) и структура интерфейса: 👀 показ "
          "(`инфо`, `список`), 🕹 управление (`команда`, `ввод`, `выбор`), 📍 смысловая группа.",
          "- «↖ как слева» — карточка опущена и повторяет левую; «всегда» — опущенная ситуация; знаки в угловых скобках "
          "(⟨Некто⟩, ⟨Всегда⟩, ⟨Делает что-то⟩, ⟨? → ?⟩, ⟨Чтобы что?⟩) — карточка не выяснена.",
          "- _(допущение)_ — формулировку предложили, владелец её не подтвердил.", ""]

    L += ["## Носители", ""]
    if m.c["carriers"]:
        L += ["| носитель | вид | заметка |", "|---|---|---|"]
        for c in m.c["carriers"]:
            kind = txt(c.get("kind")) + (f", инверсия: {txt(c.get('reason')) or 'причина не названа'}"
                                         if c.get("inversion") is True else "")
            L.append(f"| {md_cell(c.get('name'))} (`{sid(c.get('id'))}`) | {md_cell(kind)} | {md_cell(c.get('note'))} |")
    else:
        L.append("Носителей пока нет.")
    L.append("")

    L += ["## Карта", ""]
    groups = stage_groups(m)
    if not groups:
        L += ["Историй пока нет.", ""]
    for k, (st, items) in enumerate(groups, 1):
        title = f"### Этап {k}. {txt(st.get('name'))}" if st else "### Без этапа"
        if st and st.get("depth"):
            title += f" · глубина: {st['depth']}"
        L += [title, ""]
        L.append("| | " + " | ".join(f"{sid(s.get('id'))} · {md_cell(s.get('alias'))}" for _, s in items) + " |")
        L.append("|---|" + "---|" * len(items))
        for key in ("goal", "carrier", "when", "method", "objects"):
            L.append(f"| {LETTER[key]} | " + " | ".join(md_cell(short(card_text(m, n, s, key, compact=True)))
                                                      for n, s in items) + " |")
        L.append("| — |" + " |" * len(items))
        cells = []
        for _, s in items:
            rs = m.reals.get(sid(s.get("id")), [])
            dec = Counter(r.get("decision") or "предложена" for r in rs)
            cells.append(", ".join(f"{k} {v}" for k, v in dec.items()) if rs else "—")
        L.append("| Р | " + " | ".join(cells) + " |")
        cells = []
        for _, s in items:
            bs = m.blocks.get(sid(s.get("id")), [])
            gs = list(dict.fromkeys(g for b in bs for g in m.groups_of.get(sid(b.get("id")), [])))
            names = [txt(as_dict(m.by["ui-groups"].get(g)).get("name")) for g in gs]
            cells.append((f"{', '.join(names)} (блоков {len(bs)})" if names else f"блоков {len(bs)} вне групп") if bs else "—")
        L.append("| 📍 | " + " | ".join(md_cell(x) for x in cells) + " |")
        L.append("")

    L += ["## Истории", ""]
    if not m.stories:
        L += ["Историй пока нет.", ""]
    for n, s in enumerate(m.stories):
        i = sid(s.get("id"))
        L += [f"### {i}. {txt(s.get('alias'))}", ""]
        meta = []
        st = as_dict(m.by["stages"].get(sid(s.get("stage"))))
        if st:
            meta.append(f"этап «{txt(st.get('name'))}»")
        if s.get("frequency") in FREQ:
            meta.append(f"частота: {FREQ[s['frequency']]} (`{s['frequency']}`)")
        if "refusals" in s:
            refs = [f"`{r}`" for r in as_list(s.get("refusals"))]
            meta.append("отказы: " + (", ".join(refs) if refs else "нет"))
        status = s.get("status") if s.get("status") in STATUS else "draft"
        meta.append(f"{STATUS[status]} (`{status}`)")
        L += [" · ".join(meta), ""]
        for key in CARDS:
            L.append(f"- **{LETTER[key]}:** {card_text(m, n, s, key)}{mark(card(s, key))}")
        if sid(s.get("pair")):
            other = as_dict(m.by["stories"].get(sid(s.get("pair"))))
            L.append(f"- Пара: {m.word(other) if other else s.get('pair')}")
        if txt(s.get("note")):
            L.append(f"- Заметка: {txt(s.get('note'))}")
        L += ["", "— черта —", ""]
        rs = m.reals.get(i, [])
        if rs:
            L += ["**Формы реализации**", "", "| форма | вид | набор | решение | работа | оценка | источник | предложил |",
                  "|---|---|---|---|---|---|---|---|"]
            for r in rs:
                setw = f"вариант {r['variant']}" if isinstance(r.get("variant"), int) else "вместе"
                dec = txt(r.get("decision")) or "предложена"
                if txt(r.get("reason")):
                    dec += f": {txt(r.get('reason'))}"
                L.append(f"| `{sid(r.get('id'))}` {md_cell(r.get('text'))}{mark(r)} | {md_cell(r.get('kind'))} | {setw} "
                         f"| {md_cell(dec)} | {md_cell(r.get('work'))} | {estimate_words(r.get('estimate'))} | "
                         f"{md_cell(r.get('source'))} | {md_cell(r.get('proposed-by'))} |")
            tot = estimate_sum(rs)
            if tot:
                L += ["", f"Оценка форм «в плане»: {estimate_words(tot, units)}"]
            ref_lines = [x for r in rs for x in link_lines(r)]
            if ref_lines:
                L += ["", "Связи форм:", ""] + ref_lines
            L.append("")
        else:
            L += ["Форм реализации нет.", ""]
        bs = m.blocks.get(i, [])
        if bs:
            L += ["**Структура интерфейса**", ""]
            by_group = {}
            for b in bs:
                for g in m.groups_of.get(sid(b.get("id")), [None])[:1]:
                    by_group.setdefault(g, []).append(b)
            for g, blist in by_group.items():
                if g is None:
                    L.append("- вне групп:")
                else:
                    gr = as_dict(m.by["ui-groups"].get(g))
                    place = group_place(ia, g)
                    where = f"узел «{place}»" if place else ("место отложено" if gr.get("deferred") is True
                                                            else "узел не назван")
                    L.append(f"- 📍 {txt(gr.get('name')) or g} — {where}")
                for b in blist:
                    sign = "👀" if b.get("type") in SHOW_TYPES else "🕹"
                    src = [m.item_name(sid(x)) if sid(x) in m.by["data-items"] else f"`{sid(x)}`"
                           for x in as_list(b.get("from"))]
                    L.append(f"  - {sign} {txt(b.get('type'))} · {txt(b.get('name'))}"
                             + (f" ← {', '.join(src)}" if src else " ← источник не назван"))
            L.append("")
        lines = link_lines(s)
        if lines:
            L += ["**Связи**", ""] + lines + [""]

    L += ["## Объекты оперирования", ""]
    if m.c["data-items"]:
        L += ["| объект | природа | первоисточник | где | связи |", "|---|---|---|---|---|"]
        for x in m.c["data-items"]:
            i = sid(x.get("id"))
            used = [m.word(s) for s in m.stories if i in m.object_items(s)]
            refs = "; ".join(f"{txt(as_dict(ln).get('rel'))} `{txt(as_dict(ln).get('ref'))}`"
                             for ln in as_list(x.get("refs")))
            L.append(f"| {md_cell(x.get('name'))} (`{i}`) | {md_cell(x.get('nature'))} | {md_cell(x.get('source'))} | "
                     f"{md_cell(', '.join(used))} | {md_cell(refs)} |")
    else:
        L.append("Объектов пока нет.")
    L.append("")
    if m.c["schemes"]:
        L += ["## Схемы объектов", ""]
        for sc in m.c["schemes"]:
            L += [f"### {txt(sc.get('name'))} (`{sid(sc.get('id'))}`) — {txt(sc.get('kind'))}", ""]
            L.append("Объекты: " + ", ".join(m.item_name(sid(x)) for x in as_list(sc.get("items"))) + ".")
            for ln in as_list(sc.get("links")):
                ln = as_dict(ln)
                L.append(f"- {m.item_name(sid(ln.get('from')))} — {txt(ln.get('label'))} → "
                         f"{m.item_name(sid(ln.get('to')))}")
            if txt(sc.get("note")):
                L.append(f"\n{txt(sc.get('note'))}")
            L.append("")

    L += ["## Пробелы", ""]
    if m.c["gaps"]:
        L += ["| пробел | вид | что неясно | к чему | кто ответит |", "|---|---|---|---|---|"]
        for g in m.c["gaps"]:
            on = ", ".join(m.word(m.by["stories"][x]) if x in m.by["stories"] else f"`{x}`"
                           for x in (sid(y) for y in as_list(g.get("about"))))
            L.append(f"| `{sid(g.get('id'))}` | {md_cell(g.get('kind'))} | {md_cell(g.get('text'))} | "
                     f"{md_cell(on or 'карта')} | {md_cell(g.get('owner'))} |")
    else:
        L.append("Пробелов нет.")
    L.append("")

    if ia is not None:
        L += render_ia(m, ia)

    L += ["## Связи со слоями и методами", ""]
    rows = []
    for ent, word, _, x in entity_links(m):
        for ln in as_list(x.get("refs")):
            ln = as_dict(ln)
            rows.append(f"| {md_cell(word)} | {md_cell(ln.get('rel'))} | `{txt(ln.get('ref'))}` | {md_cell(ln.get('why'))} "
                        f"| {md_cell(claim_words(ln))} |")
    if rows:
        L += ["| сущность | род | адрес | пояснение | статус формулировки |", "|---|---|---|---|---|"] + rows
    else:
        L.append("Связей со слоями и методами нет.")
    return "\n".join(L).rstrip() + "\n"


def group_place(ia: IAModel | None, gid) -> str:
    if ia is None:
        return ""
    for p in ia.places:
        if gid in {sid(x) for x in as_list(p.get("groups"))}:
            return txt(p.get("name")) or sid(p.get("id"))
    return ""


def render_ia(m: StoryMap, ia: IAModel) -> list[str]:
    status = ia.data.get("status")
    L = ["## Информационная архитектура", ""]
    if status in STATUS:
        L += [f"Статус: {STATUS[status]} (`{status}`)", ""]
    L += ["### Зоны", ""]
    if not ia.zones:
        L += ["Зон пока нет.", ""]
    places_of = {}
    for p in ia.places:
        places_of.setdefault(sid(p.get("zone")), []).append(txt(p.get("name")) or sid(p.get("id")))

    def tree(parent, level, seen):
        kids = [z for z in ia.zones if sid(z.get("parent")) == parent]
        kids.sort(key=lambda z: (z.get("order") if isinstance(z.get("order"), int) else 10 ** 6))
        for z in kids:
            zid = sid(z.get("id"))
            if zid in seen:
                continue
            seen.add(zid)
            order = f"{z['order']}. " if isinstance(z.get("order"), int) else ""
            extra = ["в навигации" if isinstance(z.get("order"), int) else "вне навигации"]
            if sid(z.get("object")):
                extra.append(f"объект `{z['object']}`")
            if places_of.get(zid):
                extra.append("узлы: " + ", ".join(places_of[zid]))
            L.append(f"{'  ' * level}- {order}**{txt(z.get('name'))}** (`{zid}`) — {'; '.join(extra)}")
            tree(zid, level + 1, seen)

    seen = set()
    tree(None, 0, seen)
    rest = [z for z in ia.zones if sid(z.get("id")) not in seen]
    for z in rest:
        L.append(f"- **{txt(z.get('name'))}** (`{sid(z.get('id'))}`) — родитель «{z.get('parent')}» не найден или цикл")
    if ia.zones:
        L.append("")
    L += ["### Узлы навигации", ""]
    if ia.places:
        L += ["| узел | зона | носители | группы | вход | переходы |", "|---|---|---|---|---|---|"]
        for p in ia.places:
            zone = txt(as_dict(ia.zone.get(sid(p.get("zone")))).get("name")) or str(p.get("zone") or "")
            carriers = ", ".join(txt(as_dict(m.by["carriers"].get(sid(x))).get("name")) or str(x)
                                 for x in as_list(p.get("carriers")))
            groups = ", ".join(txt(as_dict(m.by["ui-groups"].get(sid(x))).get("name")) or str(x)
                               for x in as_list(p.get("groups")))
            moves = [f"→ {txt(as_dict(ia.place.get(sid(x))).get('name')) or x}" for x in as_list(p.get("to"))]
            moves += [f"из зоны «{txt(as_dict(ia.zone.get(sid(x))).get('name')) or x}»"
                      for x in as_list(p.get("from-zones"))]
            L.append(f"| {md_cell(p.get('name'))} (`{sid(p.get('id'))}`) | {md_cell(zone)} | {md_cell(carriers)} | "
                     f"{md_cell(groups)} | {'стартовый' if p.get('entry') is True else '—'} | "
                     f"{md_cell('; '.join(moves))} |")
    else:
        L.append("Узлов навигации пока нет.")
    L.append("")
    L += ["## Сценарии", ""]
    if not ia.scenarios:
        L += ["Сценариев пока нет.", ""]
    for sc in ia.scenarios:
        status = sc.get("status") if sc.get("status") in STATUS else "draft"
        L += [f"### {txt(sc.get('name'))} (`{sid(sc.get('id'))}`) — {SCENARIO_STATUS[status]} (`{status}`)", ""]
        carriers = ", ".join(txt(as_dict(m.by["carriers"].get(sid(x))).get("name")) or str(x)
                             for x in as_list(sc.get("carriers")))
        meta = [("Возможность", f"`{sc['capability']}`" if sid(sc.get("capability")) else ""),
                ("Участники", carriers), ("Цель", txt(sc.get("goal"))),
                ("Частота", f"{FREQ[sc['frequency']]} (`{sc['frequency']}`)" if sc.get("frequency") in FREQ else ""),
                ("Опыт", f"{EXPERTISE[sc['expertise']]} (`{sc['expertise']}`)" if sc.get("expertise") in EXPERTISE
                 else ""),
                ("Предусловия", "; ".join(texts(sc.get("preconditions"))) or ("нет" if "preconditions" in sc else "")),
                ("Точки входа", "; ".join(texts(sc.get("trigger")))),
                ("Нужен контекст соседних данных", {True: "да", False: "нет"}.get(sc.get("context-needed"), "")),
                ("Обратимость", f"{REVERSIBILITY[sc['reversibility']]} (`{sc['reversibility']}`)"
                 if sc.get("reversibility") in REVERSIBILITY else "")]
        L += ["| поле | значение |", "|---|---|"] + [f"| {k} | {md_cell(v) if v else '—'} |" for k, v in meta] + [""]
        steps = [as_dict(x) for x in as_list(sc.get("steps"))]
        L += ["#### Основной путь", ""]
        if steps:
            L += ["| # | история | что делает пользователь | что показывает система |", "|---|---|---|---|"]
            for k, st in enumerate(steps, 1):
                s = as_dict(m.by["stories"].get(sid(st.get("story"))))
                L.append(f"| {k} | {md_cell(m.word(s) if s else st.get('story'))} | {md_cell(st.get('user'))} | "
                         f"{md_cell(st.get('system'))} |")
        else:
            L.append("Шагов пока нет.")
        L.append("")
        sections = (("Ветвления", "branches", ("условие", "на шаге", "куда", "что меняется"),
                     lambda b: (b.get("condition"), b.get("at"), branch_to(m, b), b.get("change"))),
                    ("Ошибки", "errors", ("шаг", "что не сработало", "что видит", "как выйти"),
                     lambda e: (e.get("at"), e.get("what"), f"`{e.get('state')}` — {txt(e.get('see'))}".rstrip(" —"),
                                e.get("exit"))),
                    ("Конечные состояния", "outcomes", ("исход", "когда", "что показываем", "что дальше"),
                     lambda o: (f"{OUTCOME_WORD.get(o.get('outcome'), o.get('outcome'))} (`{o.get('outcome')}`)",
                                o.get("when"), o.get("show"),
                                "; ".join(texts(o.get("next"))) or (f"не применимо: {txt(o.get('na'))}"
                                                                     if txt(o.get("na")) else ""))),
                    ("Чей ход", "turns", ("шаг", "у кого объект", "что видят остальные", "при бездействии"),
                     lambda t: (t.get("at"), txt(as_dict(m.by["carriers"].get(sid(t.get("holder")))).get("name"))
                                or t.get("holder"), t.get("others"), t.get("idle"))))
        for title, key, cols, row in sections:
            items = [as_dict(x) for x in as_list(sc.get(key))]
            if not items:
                continue
            L += [f"#### {title}", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
            for x in items:
                L.append("| " + " | ".join(md_cell(str(v)) if v not in (None, "") else "—" for v in row(x)) + " |")
            L.append("")
        ch = as_dict(sc.get("changes"))
        if ch:
            L += ["#### Что меняется", ""]
            for o in as_list(ch.get("objects")):
                o = as_dict(o)
                L.append(f"- Объект `{o.get('object')}`: {txt(o.get('from')) or 'появляется'} → {txt(o.get('to'))}")
            for t in texts(ch.get("notifications")):
                L.append(f"- Уведомление: {t}")
            if txt(ch.get("log")):
                L.append(f"- Журнал: {txt(ch.get('log'))}")
            L.append("")
        if texts(sc.get("acceptance")):
            L += ["#### Приёмка", ""] + [f"- {t}" for t in texts(sc.get("acceptance"))] + [""]
    return L


def branch_to(m: StoryMap, b: dict) -> str:
    if sid(b.get("to")):
        s = as_dict(m.by["stories"].get(sid(b.get("to"))))
        return m.word(s) if s else str(b.get("to"))
    return f"шаг {b.get('to-step')}" if b.get("to-step") is not None else ""


def build_folder(folder: Folder) -> int:
    rc = EXIT_OK
    paths = folder.map_paths()
    if not paths:
        print(f"не собран: в {show(folder.path, folder.repo)} нет story-map.yaml")
        return EXIT_FINDINGS
    ia_file = folder.ia_path() if folder.ia_path().is_file() else None
    ia_data, ia_err = load_yaml(ia_file) if ia_file else (None, None)
    if ia_file and (ia_err or not isinstance(ia_data, dict) or schema_errors("ia", ia_data)):
        print(f"не собран: {show(ia_file, folder.repo)} не проходит схему — сначала sim.py check")
        return EXIT_FINDINGS
    for p in paths:
        data, err = load_yaml(p)
        if err or not isinstance(data, dict):
            print(f"не собран: {show(p, folder.repo)} {err or 'пуст или не словарь'} — поправьте файл")
            rc = EXIT_FINDINGS
            continue
        errs = schema_errors("story-map", data)
        if errs:
            print(f"не собран: {show(p, folder.repo)} не проходит схему — сначала sim.py check:")
            for pth, msg in errs[:20]:
                print(f"  {fmt_path(pth)}: {msg}")
            if len(errs) > 20:
                print(f"  … и ещё {len(errs) - 20}")
            rc = EXIT_FINDINGS
            continue
        main = p.name == MAP_FILE
        h = source_hash({"story-map": data, "ia": ia_data if ia_file else None}) if main else \
            source_hash({"story-map": data})
        built_from = f"{p.name}" + (f" и {IA_FILE}" if main and ia_file else "")
        mf = MapFile(p)
        md = render_md(folder, mf, IAModel(ia_data) if main and ia_file else None, h, built_from)
        target = folder.md_for(p)
        old = target.read_text(encoding="utf-8") if target.is_file() else None
        if old == md:
            print(f"без изменений: {show(target, folder.repo)}")
        else:
            target.write_text(md, encoding="utf-8")
            print(f"собран: {show(target, folder.repo)}")
    return rc


def cmd_build(folders: list[Folder]) -> int:
    if not folders:
        print("папок interface нет: в docs/projects/*/interface/ нет папок со story-map.yaml")
        return EXIT_OK
    rc = EXIT_OK
    for fo in folders:
        rc = max(rc, build_folder(fo))
    return rc


# ------------------------------------------------------------------ new

def surface_rows(path: Path) -> dict:
    """Строки реестра surface.md: {slug: {колонка: значение}}."""
    out = {}
    for header, rows in md_tables(path):
        if header and header[0] == "slug" and "type" in header:
            for r in rows:
                row = dict(zip(header, r))
                if SLUG.match(row.get("slug", "")):
                    out[row["slug"]] = row
    return out


def cmd_new(project: str, surface: str, repo: Path) -> int:
    for x in (project, surface):
        if not SLUG.match(x):
            raise UsageError(f"«{x}» — не slug: латиница, цифры и дефисы")
    pdir = repo / DOCS_PROJECTS / project
    if not pdir.is_dir():
        raise UsageError(f"проекта «{project}» нет: {show(pdir, repo)}/ — сначала заведите его через /project-deep-dive")
    reg = surface_rows(pdir / "surface.md")
    row = reg.get(surface)
    if row is None:
        raise UsageError(f"поверхности «{surface}» нет в реестре {show(pdir / 'surface.md', repo)} — сначала "
                         f"заведите её через /project-deep-dive {project}")
    if row.get("type") == "web" and row.get("web-kind") in ("landing", "site"):
        raise UsageError(f"у поверхности «{surface}» род {row['web-kind']}: у сайта и лендинга interface нет — на его "
                         f"месте слой страницы, /design-deep-dive {project} {surface}")
    folder = pdir / "interface" / surface
    if (folder / MAP_FILE).exists() or (folder / IA_FILE).exists():
        raise UsageError(f"папка {show(folder, repo)}/ уже заведена — правьте её файлы")
    src = repo / TEMPLATE if (repo / TEMPLATE).is_dir() else REPO / TEMPLATE
    if not (src / MAP_FILE).is_file() or not (src / IA_FILE).is_file():
        raise UsageError(f"заготовок нет: {show(src, repo)}/{MAP_FILE} и {IA_FILE}")
    name = row.get("name") or surface
    print(f"завожу папку `{project}/{surface}`")
    folder.mkdir(parents=True, exist_ok=True)
    text = (src / MAP_FILE).read_text(encoding="utf-8").replace('"<название карты>"', yq(name), 1)
    (folder / MAP_FILE).write_text(text, encoding="utf-8")
    shutil.copyfile(src / IA_FILE, folder / IA_FILE)
    print(f"создан: {show(folder / MAP_FILE, repo)}")
    print(f"создан: {show(folder / IA_FILE, repo)}")
    build_folder(folder_for(folder, repo))
    print(f"дальше: паспорт карты и первые истории — с вопроса «с чего всё начинается?»; что не заполнено, покажет "
          f"sim.py check {project}/{surface}")
    return EXIT_OK


# ------------------------------------------------------------------ rules

def cmd_rules(as_json: bool) -> int:
    if as_json:
        print(json.dumps([{"code": k, "severity": v[0], "stable_severity": v[1], "rule": v[2]} for k, v in RULES.items()],
                         ensure_ascii=False, indent=1))
        return EXIT_OK
    print("| код | тяжесть | что проверяет |")
    print("|---|---|---|")
    for k, (sev, st, text) in RULES.items():
        print(f"| {k} | {sev}{' → ' + st + ' у закрытой записи' if st else ''} | {text} |")
    return EXIT_OK


# ------------------------------------------------------------------ selftest

def quiet(fn, *a):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fn(*a)
    return rc, buf.getvalue()


def selftest() -> int:
    problems, seen = [], set()
    expected = yaml.safe_load((FIXTURES / "expected.yaml").read_text(encoding="utf-8"))

    def compare(label, items, want):
        got = Counter(x.code for x in items)
        want = Counter({k: int(v) for k, v in as_dict(want).items()})
        for code in sorted(set(got) | set(want)):
            if got[code] != want[code]:
                problems.append(f"{label}: {code} — ждём {want[code]}, нашлось {got[code]}")
        for x in items:
            if x.code not in RULES:
                problems.append(f"{label}: код {x.code} вне реестра RULES")
                continue
            base, st = RULES[x.code][:2]
            if x.severity not in (base, st):
                problems.append(f"{label}: {x.code} с тяжестью {x.severity}, а по реестру — {base}")
        seen.update(got)

    with tempfile.TemporaryDirectory(prefix="interface-selftest-") as td:
        root = Path(td)
        proj = root / DOCS_PROJECTS / "fx"
        shutil.copytree(FIXTURES / "_project", proj)
        shutil.copytree(FIXTURES / "_xpm", root / DOCS_XPM)
        for name in as_dict(expected.get("check")):
            shutil.copytree(FIXTURES / name, proj / "interface" / name)

        def fo(name):
            return folder_for(proj / "interface" / name, root)

        for name in as_list(expected.get("build")):
            rc, out = quiet(build_folder, fo(name))
            if rc != EXIT_OK:
                problems.append(f"build {name}: код {rc} — {out.strip()}")
            md = (proj / "interface" / name / MD_FILE).read_text(encoding="utf-8")
            rc, out = quiet(build_folder, fo(name))
            if "без изменений" not in out or (proj / "interface" / name / MD_FILE).read_text(encoding="utf-8") != md:
                problems.append(f"build {name}: повторная сборка меняет story-map.md — {out.strip()}")
        for name, want in as_dict(expected.get("check")).items():
            compare(f"фикстура {name}", check_folder(fo(name)), want)

        # вид story-map.md чистой фикстуры
        md = (proj / "interface" / "clean" / MD_FILE).read_text(encoding="utf-8")
        first = md.split("\n", 1)[0]
        if not (first.startswith("<!-- Производный файл") and MD_HASH.search(first)):
            problems.append("story-map.md: первая строка — не пометка сборки с хэшем")
        for needle in ("## Паспорт", "## Как читать", "## Носители", "## Карта", "### Этап 1.", "## Истории",
                       "— черта —", "**Формы реализации**", "**Структура интерфейса**", "👀", "🕹", "📍",
                       "↖ как слева", "всегда", "## Объекты оперирования", "## Схемы объектов", "## Пробелы",
                       "## Информационная архитектура", "### Зоны", "### Узлы навигации", "## Сценарии",
                       "#### Основной путь", "#### Ветвления", "#### Ошибки", "#### Конечные состояния",
                       "#### Чей ход", "#### Что меняется", "#### Приёмка", "## Связи со слоями и методами",
                       "Оценка форм «в плане»", "подтверждено"):
            if needle not in md:
                problems.append(f"story-map.md чистой фикстуры: нет «{needle}»")

        # правка ia.yaml после сборки — story-map.md устарел
        p = proj / "interface" / "clean" / IA_FILE
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        d["zones"][0]["name"] += " (правка)"
        p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        compare("clean после правки ia.yaml", check_folder(fo("clean")), {"SIM-S04": 1})

        # закрытые карта и архитектура: пробелы и недостижимый узел — тяжелее
        stable = proj / "interface" / "seeded-stable"
        shutil.copytree(proj / "interface" / "seeded", stable)
        for fname, key in ((MAP_FILE, ("map", "status")), (IA_FILE, ("status",))):
            q = stable / fname
            d = yaml.safe_load(q.read_text(encoding="utf-8"))
            (d[key[0]] if len(key) == 2 else d)[key[-1]] = "stable"
            q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        items = check_folder(fo("seeded-stable"))
        for code in ("SIM-M04", "IA-P04"):
            sev = {x.severity for x in items if x.code == code}
            if sev != {RULES[code][1]}:
                problems.append(f"seeded со status: stable — {code} должна быть {RULES[code][1]}, а не {sev or 'нет'}")

        # вторая карта поверхности: свой story-map.<имя>.md и общий счёт id историй
        extra = proj / "interface" / "clean" / "story-map.detail.yaml"
        d = yaml.safe_load((proj / "interface" / "clean" / MAP_FILE).read_text(encoding="utf-8"))
        d["map"]["name"] += ": подробнее"
        extra.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        rc, out = quiet(build_folder, fo("clean"))
        if not (proj / "interface" / "clean" / "story-map.detail.md").is_file():
            problems.append(f"вторая карта: story-map.detail.md не собран — {out.strip()}")
        got = Counter(x.code for x in check_folder(fo("clean")) if x.file == extra.name)
        if got["SIM-S01"] != len(d["stories"]):
            problems.append(f"вторая карта: SIM-S01 — ждём {len(d['stories'])} (id историй те же), нашлось "
                            f"{got['SIM-S01']}")

        # new: папка из заготовок, повтор и сайт — отказ
        repo2 = root / "repo"
        pdir = repo2 / DOCS_PROJECTS / "demo"
        pdir.mkdir(parents=True)
        (pdir / "surface.md").write_text(
            "# surface\n\n| slug | name | description | type | lives-at | user | web-kind | status |\n"
            "|---|---|---|---|---|---|---|---|\n"
            "| `cabinet` | Кабинет | Рабочее место | `web` | demo.example | — | `app` | `draft` |\n"
            "| `promo` | Промо | Лендинг | `web` | promo.example | — | `landing` | `draft` |\n", encoding="utf-8")
        rc, out = quiet(cmd_new, "demo", "cabinet", repo2)
        newdir = pdir / "interface" / "cabinet"
        if "завожу папку `demo/cabinet`" not in out or not (newdir / MAP_FILE).is_file() \
                or not (newdir / IA_FILE).is_file() or not (newdir / MD_FILE).is_file():
            problems.append(f"new: ждём папку с story-map.yaml, ia.yaml и story-map.md — вывод: {out.strip()}")
        else:
            compare("новая папка", check_folder(folder_for(newdir, repo2)), expected.get("new"))
            name = as_dict(as_dict(yaml.safe_load((newdir / MAP_FILE).read_text(encoding="utf-8"))).get("map"))
            if name.get("name") != "Кабинет":
                problems.append(f"new: имя карты — {name.get('name')!r}, ждём «Кабинет» из реестра")
        for args, what in ((("demo", "cabinet"), "повтор"), (("demo", "promo"), "лендинг"),
                           (("demo", "nope"), "поверхность вне реестра"), (("nope", "cabinet"), "проекта нет")):
            try:
                quiet(cmd_new, *args, repo2)
                problems.append(f"new: {what} — ждём отказ")
            except UsageError:
                pass

    # примеры
    for name, want in as_dict(expected.get("example")).items():
        path = EXAMPLES / name
        if not is_surface_dir(path):
            problems.append(f"пример {name}: нет {show(path)}")
            continue
        compare(f"пример {name}", check_folder(folder_for(path, REPO)), want)

    lost = sorted(set(RULES) - seen)
    if lost:
        problems.append(f"правила без посева в фикстурах: {', '.join(lost)}")
    rc, out = quiet(cmd_rules, False)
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
    ap = argparse.ArgumentParser(prog="sim.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo", metavar="PATH", help="корень репозитория стратегии (по умолчанию — тот, где лежит скилл)")
    sub = ap.add_subparsers(dest="cmd", metavar="команда")
    p = sub.add_parser("check", parents=[common], help="схема и машинные правила папки поверхности")
    p.add_argument("paths", nargs="*", metavar="ПУТЬ")
    p.add_argument("--json", action="store_true",
                   help="находки списком JSON: surface, file, code, severity, message, item")
    p = sub.add_parser("build", parents=[common], help="собрать story-map.md из story-map.yaml и ia.yaml")
    p.add_argument("paths", nargs="*", metavar="ПУТЬ")
    p = sub.add_parser("new", parents=[common], help="завести папку поверхности из заготовок")
    p.add_argument("project", metavar="ПРОЕКТ")
    p.add_argument("surface", metavar="ПОВЕРХНОСТЬ")
    p = sub.add_parser("rules", help="реестр машинных правил")
    p.add_argument("--json", action="store_true", help="реестр списком JSON: code, severity, stable_severity, rule")
    sub.add_parser("selftest", help="самопроверка на фикстурах и примерах")
    return ap


def main(argv=None) -> int:
    ap = parser()
    a = ap.parse_args(argv)
    if not a.cmd:
        ap.print_help()
        return EXIT_USAGE
    try:
        repo = Path(a.repo).resolve() if getattr(a, "repo", None) else REPO
        if not repo.is_dir():
            raise UsageError(f"--repo {a.repo}: папки нет")
        if a.cmd == "check":
            return cmd_check(resolve_folders(a.paths, repo), a.json)
        if a.cmd == "build":
            return cmd_build(resolve_folders(a.paths, repo))
        if a.cmd == "new":
            return cmd_new(a.project, a.surface, repo)
        if a.cmd == "rules":
            return cmd_rules(a.json)
        if a.cmd == "selftest":
            return selftest()
    except UsageError as e:
        print(f"sim.py: {e}", file=sys.stderr)
        return EXIT_USAGE
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
