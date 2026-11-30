#!/usr/bin/env python3
"""layer — чтение файлов проекта для утилит `scripts/project/`: слой экранов поверхности, interface той же поверхности,
продуктовый слой, карта решений и токены ДС, словарь компонентов. Одна копия разбора для всех утилит раздела.

Формы — по канону `docs/projects/_template/`: у записей экранов (`screens/<surface>/{screens,blocks,shells,flows}/
<slug>/index.md`) — frontmatter YAML и блоки ```yaml``` в теле; `map.md` и `texts.md` — свод и реестр таблицами;
продукт — таблицы md (ячейки: `` `slug` ``, `` [`a`, `b`] ``, `—`); паспорта возможностей — разделы `### <slug>` с
блоком YAML; interface — YAML по схемам скилла interface-deep-dive: Карта реализации историй `story-map.yaml` и
информационная архитектура со сценариями `ia.yaml`; `design/system.yaml` — расширения словаря (`extensions`);
`design/system.tokens.json` — токены DTCG (шкала `space.*`).

    lay = layer.Layer("otves-office", "office", repo=None)   # корень данных — docpaths: --repo → DDD_REPO → скилл
    lay.screens["requests-list"].fm["route"]                 # записи экранов: kind, slug, path, fm, data, status
    lay.texts.rows["requests.list.create.action"].status     # реестр текстов
    lay.interface.stories["РИ-3"]["refusals"]                # записи interface по id: истории, носители, узлы …
    lay.interface.object_of("request")                       # объект глоссария объекта оперирования — по связи refs
    lay.product.attributes("request")                        # атрибуты объекта глоссария
    lay.components.type_of("Navbar")                         # словарь компонентов: тип по имени из aka
    lay.product.passport("schedule-visit")                   # паспорт: data или problems — почему не читается

Файлы читаются лениво, при первом обращении. Ошибка разбора файла — не исключение: запись несёт `error`, её
показывает утилита находкой своего правила. Так же у паспорта возможности (`Passport.problems`, `passport_errors`), у
карты решений и токенов ДС (`design.errors`) и у interface (`interface.errors`): читатель называет причину, а не
берёт пустое значение.
"""
from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "lib"))
import kbpaths  # noqa: E402
import docpaths  # noqa: E402

KIND_DIRS = {"screen": "screens", "block": "blocks", "shell": "shells", "flow": "flows"}
DASH = ("—", "–", "-", "")
FENCE_OPEN = re.compile(r"^```ya?ml\s*$")
FENCE_ANY = re.compile(r"^```")
PLACEHOLDER = re.compile(r"^<[^>]*>$")
STUB = re.compile(r"<[^<>\n]*>")                          # заглушка формы `<…>` внутри значения
CLAIM_MARK = re.compile(r"\s*[_*]*\(\s*допущение\s*\)[_*]*", re.I)
QUOTED = re.compile(r"[«\"]([^«»\"]*)[»\"]")


def _yaml():
    try:
        import yaml
    except ImportError as e:                                  # окружение без PyYAML — код 2 у утилиты
        raise RuntimeError("нужен PyYAML: $DDD_HOME/venv/bin/python или pip install pyyaml") from e
    return yaml


# ------------------------------------------------------------------ ячейки таблиц md

def is_empty(value):
    """Пусто: None, «—», «-», пустая строка, заготовка `<…>`."""
    if value is None:
        return True
    s = str(value).strip().strip("`").strip()
    return s in DASH or bool(PLACEHOLDER.match(s))


def cell(value):
    """`web` → web; «—», пусто и заготовка `<…>` → None."""
    v = (value or "").strip()
    if v.startswith("``") and v.endswith("``") and len(v) > 4:
        v = v[2:-2].strip()
    m = re.fullmatch(r"`([^`]*)`", v)
    if m:
        v = m.group(1).strip()
    return None if is_empty(v) else v


def decision(text, name):
    """Строка решения «<name>: <значение>» файла (у `ARTIFACTS.md` — «Проверки макета», «Ссылки») → значение одной
    строкой; нет строки, значение пусто или в нём заглушка формы `<…>` — None: образец формы решением не бывает."""
    m = re.search(rf"^{re.escape(name)}:[ \t]*(.*)$", text or "", re.M)
    v = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    return None if not v or STUB.search(v) else v


def refs(value):
    """`` [`a`, `b`] ``, `[a, b]`, `a` → ['a', 'b']; «—» → []."""
    v = (value or "").strip()
    if v.startswith("``") and v.endswith("``") and len(v) > 4:
        v = v[2:-2].strip()
    if is_empty(v):
        return []
    found = re.findall(r"`([^`]+)`", v)
    if found:
        return [x.strip() for x in found if x.strip() and not is_empty(x)]
    v = v.strip("[] ")
    return [x.strip().strip("`") for x in v.split(",") if x.strip() and not is_empty(x.strip())]


def unmark(value):
    """Ячейка без пометки статуса «(допущение)»: пометка говорит о формулировке, а не входит в неё. Другие скобки
    остаются."""
    return CLAIM_MARK.sub("", value or "").strip()


def plain(value):
    """Слова ячейки с именем или формой глагола — без пометки статуса и кавычек вокруг: «Сверить» (допущение) →
    Сверить; пусто → ''."""
    v = cell(unmark(value)) or ""
    m = QUOTED.fullmatch(v)
    return m.group(1).strip() if m else v


def terms(value):
    """Запрещённые слова ячейки — синонимы объекта (`aliases`) и действия (`banned`): через запятую, «;» или «/», без
    кавычек и пометки статуса. Разбор один у линтера текстов и входа холста."""
    words = (x.strip().strip("«»\"").strip() for x in re.split(r"[,;/]", cell(unmark(value)) or ""))
    return [x for x in words if x]


def split_row(line):
    s = line.strip()
    if not (s.startswith("|") and s.endswith("|") and len(s) > 1):
        return None
    parts, cur, tick = [], [], False
    body = s[1:-1]
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "`":
            tick = not tick
        if ch == "|" and not tick:
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    parts.append("".join(cur).strip())
    return parts


@dataclass
class Row:
    line: int                                           # номер строки в файле (с 1)
    cells: dict                                         # колонка → текст ячейки как есть
    raw: str = ""

    def get(self, col, default=None):
        return self.cells.get(col, default)

    def value(self, col):
        return cell(self.cells.get(col))

    def refs(self, col):
        return refs(self.cells.get(col))


@dataclass
class Table:
    columns: list
    rows: list
    line: int                                           # строка заголовка таблицы
    section: str | None = None                          # заголовок ## или ###, под которым таблица


def tables(text, first_line=1):
    """Все таблицы md текста по порядку (с разделом, под которым стоят)."""
    out, cur, section = [], None, None
    lines = str(text).splitlines()
    in_fence = False
    for i, line in enumerate(lines):
        no = first_line + i
        if FENCE_ANY.match(line.strip()):
            in_fence = not in_fence
            cur = None
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{2,4})\s+(.*?)\s*$", line)
        if m:
            section = m.group(2)
            cur = None
            continue
        cells = split_row(line)
        if cells is None:
            cur = None
            continue
        if cur is None:
            nxt = split_row(lines[i + 1]) if i + 1 < len(lines) else None
            if nxt and all(re.fullmatch(r":?-{2,}:?", c) for c in nxt if c):
                cur = Table(columns=[c.strip().strip("`").strip() for c in cells], rows=[], line=no, section=section)
                out.append(cur)
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        row = {c: (cells[j] if j < len(cells) else "") for j, c in enumerate(cur.columns)}
        cur.rows.append(Row(line=no, cells=row, raw=line))
    return out


def find_table(text, need, section=None, first_line=1):
    """Первая таблица, в заголовке которой есть все колонки need (и раздел section, если задан)."""
    for t in tables(text, first_line):
        if set(need) <= set(t.columns) and (section is None or (t.section or "").strip() == section):
            return t
    return None


def sections(text, level=2):
    """Разделы `## …` текста → [(заголовок, номер строки заголовка, текст раздела)]."""
    out = []
    lines = str(text).splitlines()
    marks = []
    in_fence = False
    for i, line in enumerate(lines):
        if FENCE_ANY.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{%d})\s+(.*?)\s*$" % level, line)
        if m:
            marks.append((i, m.group(2)))
    for k, (i, title) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else len(lines)
        out.append((title, i + 1, "\n".join(lines[i + 1:end])))
    return out


def section(text, title, level=2):
    for t, line, body in sections(text, level):
        if t.strip() == title:
            return line, body
    return None, None


# ------------------------------------------------------------------ markdown с frontmatter и блоками YAML

@dataclass
class YamlBlock:
    text: str
    line: int                                           # номер первой строки содержимого блока в файле
    data: object = None
    error: str | None = None


class Md:
    """Файл md: frontmatter, тело, блоки ```yaml```, разделы и таблицы."""

    def __init__(self, path):
        self.path = Path(path)
        self.text = self.path.read_text(encoding="utf-8")
        self.fm = None
        self.fm_error = None
        self.fm_text = None
        self.body = self.text
        self.body_line = 1
        m = re.match(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(\r?\n|$)", self.text, re.S)
        if m:
            self.fm_text = m.group(1)
            self.body = self.text[m.end():]
            self.body_line = self.text[:m.end()].count("\n") + 1
            try:
                data = _yaml().safe_load(self.fm_text)
                if data is None:
                    data = {}
                if isinstance(data, dict):
                    self.fm = data
                else:
                    self.fm_error = "frontmatter — не словарь YAML"
            except Exception as e:                      # noqa: BLE001 — yaml.YAMLError и ошибки конструктора
                self.fm_error = "frontmatter не разбирается как YAML: " + _yaml_err(e)

    @cached_property
    def yaml_blocks(self):
        out = []
        lines = self.body.splitlines()
        i = 0
        while i < len(lines):
            if FENCE_OPEN.match(lines[i].strip()) and not lines[i].startswith((" ", "\t")):
                j = i + 1
                while j < len(lines) and lines[j].strip() != "```":
                    j += 1
                text = "\n".join(lines[i + 1:j]) + "\n"
                blk = YamlBlock(text=text, line=self.body_line + i + 1)
                try:
                    blk.data = _yaml().safe_load(text)
                except Exception as e:                  # noqa: BLE001
                    blk.error = _yaml_err(e, blk.line)
                out.append(blk)
                i = j + 1
                continue
            i += 1
        return out

    def sections(self, level=2):
        return sections(self.body, level)

    def section(self, title, level=2):
        return section(self.body, title, level)

    def tables(self):
        return tables(self.body, self.body_line)

    def table(self, need, section_title=None):
        return find_table(self.body, need, section_title, self.body_line)


def _yaml_err(e, first_line=None):
    mark = getattr(e, "problem_mark", None) or getattr(e, "context_mark", None)
    head = str(getattr(e, "problem", None) or e).splitlines()[0]
    if mark is not None and first_line is not None:
        return f"{head} (стр. {first_line + mark.line})"
    if mark is not None:
        return f"{head} (стр. {mark.line + 1} блока)"
    return head


# ------------------------------------------------------------------ записи слоя экранов

@dataclass
class Record:
    """Запись слоя экранов: screen · block · shell · flow."""
    kind: str
    slug: str                                           # имя папки
    path: Path
    md: Md | None = None
    error: str | None = None                            # файл не читается

    @property
    def fm(self):
        return (self.md.fm if self.md else None) or {}

    @property
    def status(self):
        s = self.fm.get("status")
        return str(s).strip() if s is not None else None

    @property
    def stable(self):
        return self.status == "stable"

    @cached_property
    def data(self):
        """Верхние ключи всех блоков YAML тела (tree, slot-fills, states …) — поздний блок перекрывает ранний."""
        out = {}
        for blk in self.md.yaml_blocks if self.md else []:
            if isinstance(blk.data, dict):
                out.update(blk.data)
        return out

    def block_of(self, key):
        """Блок YAML, в котором лежит верхний ключ key (для номеров строк)."""
        for blk in reversed(self.md.yaml_blocks if self.md else []):
            if isinstance(blk.data, dict) and key in blk.data:
                return blk
        return None


def load_records(folder, kind):
    out = {}
    d = Path(folder)
    if not d.is_dir():
        return out
    for sub in sorted(p for p in d.iterdir() if p.is_dir()):
        f = sub / "index.md"
        if not f.is_file():
            continue
        try:
            out[sub.name] = Record(kind=kind, slug=sub.name, path=f, md=Md(f))
        except (OSError, UnicodeDecodeError) as e:
            out[sub.name] = Record(kind=kind, slug=sub.name, path=f, error=str(e))
    return out


# ------------------------------------------------------------------ реестр текстов

TEXT_COLUMNS = ("key", "role", "text", "maxlen", "action", "object", "group", "context", "status")


@dataclass
class TextRow:
    key: str
    role: str | None
    text: str
    maxlen: str | None
    action: str | None
    object: str | None
    group: str | None
    context: str | None
    status: str | None
    line: int
    locales: dict = field(default_factory=dict)


class Texts:
    """Реестр `texts.md` поверхности: строки по ключу; порядок колонок — для проверки формы."""

    def __init__(self, path):
        self.path = Path(path)
        self.exists = self.path.is_file()
        self.md = Md(self.path) if self.exists else None
        self.table = self.md.table(("key",)) if self.md else None
        self.rows = {}
        self.duplicates = []
        for r in self.table.rows if self.table else []:
            key = cell(r.get("key"))
            if not key:
                continue
            row = TextRow(key=key, role=cell(r.get("role")), text=(r.get("text") or "").strip(),
                          maxlen=cell(r.get("maxlen")), action=cell(r.get("action")), object=cell(r.get("object")),
                          group=cell(r.get("group")), context=cell(r.get("context")), status=cell(r.get("status")),
                          line=r.line, locales={c: r.get(c) for c in r.cells if c.startswith("text-")})
            if key in self.rows:
                self.duplicates.append(row)
            else:
                self.rows[key] = row


# ------------------------------------------------------------------ interface поверхности

MAP_KEYS = ("stages", "carriers", "stories", "realizations", "data-items", "schemes", "ui-blocks", "ui-groups", "gaps")
IA_KEYS = ("zones", "places", "scenarios")
# имена comments, changes, marks, findings заняты файлами общего контекста основной карты (method-layers.md §4)
SECOND_MAP = re.compile(r"^story-map\.(?!(?:comments|changes|marks|findings)\.yaml$)[a-z0-9]+(?:-[a-z0-9]+)*\.yaml$")
LINK = re.compile(r"^(?P<kind>[a-z][a-z-]*:[a-z][a-z-]*):(?P<rest>\S+)$")
LINK_PARTS = {"project:user": 2, "project:object": 2, "project:capability": 3}   # проект[/поверхность]/запись


class Interface:
    """interface поверхности — Карта реализации историй `story-map.yaml` (вторая карта другого масштаба —
    `story-map.<имя>.yaml`, её записи идут после записей основной) и информационная архитектура со сценариями
    `ia.yaml`; канон — `docs/projects/_template/interface/README.md`, схемы — скилл interface-deep-dive. Записи —
    словари YAML по id в порядке файлов (`records`, `stories`, `places` …); связь вверх — поле `refs` записи с адресом и
    родом канона слоёв методов (`links`). Файл, который не читается, даёт пустые записи и причину в `errors`: форму и
    ссылки слоя проверяет `sim.py check`."""

    def __init__(self, folder, project=None, surface=None):
        self.folder = Path(folder)
        self.project, self.surface = project, surface

    def path(self, name="story-map"):
        """Файл слоя: `story-map` — Карта реализации историй, `ia` — архитектура и сценарии."""
        return self.folder / docpaths.INTERFACE_FILES[name]

    def exists(self, name="story-map"):
        return self.path(name).is_file()

    @cached_property
    def map_paths(self):
        """Карты поверхности: основная, затем карты другого масштаба по имени."""
        rest = sorted(p for p in self.folder.iterdir() if SECOND_MAP.match(p.name) and p.is_file()) \
            if self.folder.is_dir() else []
        return ([self.path()] if self.exists() else []) + rest

    @cached_property
    def _docs(self):
        """([(путь, данные, ключи записей)], {путь: причина}) — по файлам, которые читаются и не читаются."""
        docs, errors = [], {}
        files = [(p, MAP_KEYS) for p in self.map_paths] + ([(self.path("ia"), IA_KEYS)] if self.exists("ia") else [])
        for p, keys in files:
            try:
                data = _yaml().safe_load(p.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError) as e:
                errors[p] = f"не читается: {e}"
                continue
            except Exception as e:                      # noqa: BLE001 — yaml.YAMLError и ошибки конструктора
                errors[p] = "не разбирается как YAML: " + _yaml_err(e)
                continue
            if not isinstance(data, dict):
                errors[p] = "не словарь YAML"
                continue
            docs.append((p, data, keys))
        return docs, errors

    @property
    def errors(self):
        return self._docs[1]

    @cached_property
    def _records(self):
        out = {k: {} for k in MAP_KEYS + IA_KEYS}
        for _, data, keys in self._docs[0]:
            for k in keys:
                for x in data.get(k) if isinstance(data.get(k), list) else []:
                    if isinstance(x, dict) and isinstance(x.get("id"), str):
                        out[k].setdefault(x["id"], x)
        return out

    def records(self, kind):
        """{id: запись} вида kind — ключа файла слоя: stages, carriers, stories, realizations, data-items, schemes,
        ui-blocks, ui-groups, gaps (`story-map.yaml`); zones, places, scenarios (`ia.yaml`)."""
        return self._records[kind]

    @property
    def stories(self):
        return self._records["stories"]

    @property
    def carriers(self):
        return self._records["carriers"]

    @property
    def data_items(self):
        return self._records["data-items"]

    @property
    def ui_blocks(self):
        return self._records["ui-blocks"]

    @property
    def ui_groups(self):
        return self._records["ui-groups"]

    @property
    def zones(self):
        return self._records["zones"]

    @property
    def places(self):
        return self._records["places"]

    @property
    def scenarios(self):
        return self._records["scenarios"]

    def counts(self):
        """Число записей каждого вида, у которого они есть."""
        return {k: len(v) for k, v in self._records.items() if v}

    def links(self, rec, kind, rel):
        """Связи `refs` записи с адресом вида kind (`project:user`, `project:object`, `project:capability`) и родом
        rel — хвосты адресов своего проекта, у возможности — и своей поверхности: `manager`, `request.status`,
        `schedule-visit`. Связь с чужим проектом или поверхностью не читается: её отмечает `sim.py check`."""
        out = []
        refs = rec.get("refs") if isinstance(rec, dict) else None
        for ln in refs if isinstance(refs, list) else []:
            m = LINK.match(str(ln.get("ref") or "")) if isinstance(ln, dict) and ln.get("rel") == rel else None
            if not m or m.group("kind") != kind:
                continue
            parts = m.group("rest").split("/")
            if len(parts) != LINK_PARTS.get(kind, 0):
                continue
            own = [self.project, self.surface][:len(parts) - 1]
            if all(x is None or x == p for x, p in zip(own, parts)):
                out.append(parts[-1])
        return out

    def users_of(self, carrier):
        """Пользователи продукта, к которым сводится носитель, — связь «соответствует» с `project:user`."""
        return self.links(self.carriers.get(carrier), "project:user", "соответствует")

    def object_of(self, item):
        """Объект глоссария объекта оперирования — `<объект>` или `<объект>.<атрибут>` по связи «соответствует» с
        `project:object`; связи нет — None."""
        got = self.links(self.data_items.get(item), "project:object", "соответствует")
        return got[0] if got else None

    def capabilities_of(self, story):
        """Возможности поверхности, которые воплощает история, — связь «воплощает» с `project:capability`."""
        return self.links(self.stories.get(story), "project:capability", "воплощает")

    def refusals(self, story):
        """Отказы истории — ключи словаря состояний экрана."""
        got = (self.stories.get(story) or {}).get("refusals")
        return [x for x in got if isinstance(x, str)] if isinstance(got, list) else []

    def places_of(self, group):
        """Узлы навигации, где живёт группа блоков."""
        return [pid for pid, p in self.places.items() if isinstance(p.get("groups"), list) and group in p["groups"]]

    def zone_of(self, group):
        """Зона группы блоков — зона первого узла навигации, где она живёт; узла нет — None."""
        for pid in self.places_of(group):
            z = self.places[pid].get("zone")
            if isinstance(z, str):
                return z
        return None


# ------------------------------------------------------------------ продуктовый слой

PASSPORT_FIX = {                                        # вид причины, по которой паспорт не читается, → как исправить
    "no-block": "поля паспорта — в блоке ```yaml",
    "unclosed": "закрыть блок строкой ```",
    "empty": "заполнить поля паспорта",
    "not-mapping": "поля паспорта — строками «поле: значение»",
    "yaml": "значение с «: », « #» или служебным знаком в начале — в двойных кавычках (capability.md, «Кавычки»)",
    "duplicate-key": "оставить одно значение поля",
    "two": "оставить один паспорт",
}
PASSPORT_BLOCK = re.compile(r"^```ya?ml[ \t]*\n(.*?)^(```[^\n]*)$", re.S | re.M)
PASSPORT_OPEN = re.compile(r"^```ya?ml[ \t]*$", re.M)
HIDDEN_FENCE = re.compile(r"^[​⁠﻿ ]+```", re.M)   # ограждение после невидимого знака — не ограждение


@dataclass
class Passport:
    """Паспорт возможности — подраздел `### <slug>` раздела «Паспорта»: поля (`data`) или причины, по которым он не
    читается (`problems` — [(строка файла, вид, причина словами)], виды — PASSPORT_FIX). С причиной паспорт не читается
    целиком: полей у него нет."""
    slug: str
    path: Path
    line: int                                           # строка заголовка `### <slug>` в файле
    data: dict | None = None
    problems: list = field(default_factory=list)

    def why(self):
        return "; ".join(f"строка {n}: {w}" for n, _k, w in self.problems)

    def fix(self):
        return "; ".join(dict.fromkeys(PASSPORT_FIX[k] for _n, k, _w in self.problems))


def read_passports(md):
    """Паспорта файла возможностей (Md) → {slug: Passport} по порядку файла; разделов «Паспорта» может быть несколько,
    заготовка `### <…>` — не паспорт. Паспорт не читается, когда в подразделе нет блока ```yaml (ограждение после
    невидимого знака — не блок), блок не закрыт, пустой, в нём не поля, YAML не разбирается, поле записано дважды
    (обычное чтение молча берёт последнее значение) или у возможности два паспорта — подраздела или блока. Незакрытый
    блок прячет следующие паспорта раздела: они читаются, когда блок закроют."""
    out = {}
    for title, sline, body in md.sections(2):
        if title.strip() != "Паспорта":
            continue
        for head, hline, text in sections(body, level=3):
            slug = head.strip().strip("`").strip()
            if not slug or PLACEHOLDER.match(slug):
                continue
            at = md.body_line + sline + hline - 1       # строка заголовка в файле

            def line_of(pos):
                return at + 1 + text[:pos].count("\n")

            p = out.get(slug)
            if p is not None:
                p.problems.append((at, "two", f"второй подраздел «### {slug}» (первый — строка {p.line}): какой "
                                              "паспорт верный, решает владелец"))
                continue
            p = out[slug] = Passport(slug, md.path, at)
            blocks = list(PASSPORT_BLOCK.finditer(text))
            opened = PASSPORT_OPEN.search(text)
            if not blocks or blocks[0].group(2).strip() != "```":
                if opened:
                    p.problems.append((line_of(opened.start()), "unclosed", "блок YAML не закрыт строкой ``` — "
                                       "следующие паспорта раздела не видны, пока его не закроют"))
                elif HIDDEN_FENCE.search(text):
                    p.problems.append((line_of(HIDDEN_FENCE.search(text).start()), "no-block",
                                       "перед ``` блока стоит невидимый знак — блок YAML не виден"))
                else:
                    p.problems.append((at, "no-block", "в подразделе нет блока ```yaml"))
                continue
            if len(blocks) > 1:
                p.problems.append((line_of(blocks[1].start()), "two", f"в подразделе {len(blocks)} блока YAML — "
                                                                       "паспорт один"))
            p.data, problem = _passport_data(blocks[0].group(1), line_of(blocks[0].start()) + 1)
            if problem:
                p.problems.append(problem)
    for p in out.values():
        if p.problems:
            p.data = None
    return out


def _passport_data(src, first):
    """Текст блока паспорта (first — строка файла его первой строки) → (поля, None) или (None, (строка, вид,
    причина))."""
    yaml = _yaml()
    try:
        data = yaml.load(src, Loader=_strict_loader())  # noqa: S506 — SafeLoader с отказом на повтор поля
    except yaml.YAMLError as e:
        key = getattr(e, "duplicate_key", None)
        if key is not None:
            a, b = first + e.context_mark.line, first + e.problem_mark.line
            return None, (b, "duplicate-key", f"поле «{key}» записано дважды, строки {a} и {b}: обычное чтение молча "
                                              "берёт последнее значение")
        at, why = _yaml_why(e, src)
        return None, (first + at, "yaml", why)
    if data is None or data == {}:
        return None, (first - 1, "empty", "блок пустой: полей «поле: значение» нет")
    if not isinstance(data, dict):
        what = "список" if isinstance(data, list) else "текст" if isinstance(data, str) else "одно значение"
        return None, (first - 1, "not-mapping", f"в блоке {what}, а не поля «поле: значение»")
    return data, None


def _yaml_why(e, src):
    """Ошибка PyYAML в блоке → (строка блока с нуля, причина словами и сообщение PyYAML)."""
    problem, context = str(getattr(e, "problem", "") or ""), str(getattr(e, "context", "") or "")
    pm, cm = getattr(e, "problem_mark", None), getattr(e, "context_mark", None)
    mark = cm if cm is not None and ("simple key" in context or "quoted scalar" in context) else pm or cm
    at = mark.line if mark is not None else src[:getattr(e, "position", 0) or 0].count("\n")
    lines = src.splitlines()
    key = re.match(r"\s*-?\s*([^\s:#'\"][^:]*?):(?:\s|$)", lines[at] if at < len(lines) else "")
    if "mapping values are not allowed" in problem:
        why = (f"в значении поля «{key.group(1).strip()}» двоеточие с пробелом, а значение без кавычек"
               if key and pm is not None and pm.column > key.end(1) else
               "двоеточие с пробелом в продолжении значения или у поля с лишним отступом")
    elif "simple key" in context:
        why = "строка без «поле:» — продолжение значения без отступа или пропущено двоеточие"
    elif "quoted scalar" in context:
        why = "кавычка не закрыта"
    elif "'\\t'" in problem:
        why = "табуляция в отступе — отступ пробелами"
    elif "cannot start any token" in problem or context.startswith(("while scanning an a", "while parsing a tag")):
        why = "значение начинается со служебного знака YAML — значение в кавычках"
    else:
        why = "блок не читается как YAML"
    return at, f"{why} (PyYAML: {(problem or str(e).splitlines()[0]).strip()})"


_STRICT = None


def _strict_loader():
    """SafeLoader с отказом на поле, записанное дважды: обычное чтение молча берёт последнее значение."""
    global _STRICT
    if _STRICT is None:
        yaml = _yaml()

        class Strict(yaml.SafeLoader):
            def construct_mapping(self, node, deep=False):
                seen = {}
                for k, _v in node.value if isinstance(node, yaml.MappingNode) else []:
                    key = None if k.tag == "tag:yaml.org,2002:merge" else self.construct_object(k, deep=True)
                    try:
                        first = seen.setdefault(key, k.start_mark) if key is not None else None
                    except TypeError:                   # ключ — список или словарь: отказ даст обычный разбор
                        continue
                    if first is not None and first is not k.start_mark:
                        err = yaml.constructor.ConstructorError(None, first, f"found duplicate key {key!r}",
                                                                k.start_mark)
                        err.duplicate_key = key
                        raise err
                return super().construct_mapping(node, deep=deep)

        _STRICT = Strict
    return _STRICT


class Product:
    """Продуктовый слой проекта: объекты и атрибуты, действия, возможности поверхности с паспортами, постура, vision."""

    def __init__(self, slug, surface, repo):
        self.slug, self.surface, self.repo = slug, surface, repo

    def _md(self, *parts):
        p = docpaths.project(self.slug, *parts, repo=self.repo)
        return Md(p) if p.is_file() else None

    @cached_property
    def objects(self):
        md = self._md("object.md")
        t = md.table(("slug", "purpose")) if md else None
        return {cell(r.get("slug")): r for r in (t.rows if t else []) if cell(r.get("slug"))
                and docpaths.SLUG.match(cell(r.get("slug")))}

    @cached_property
    def _attributes(self):
        md = self._md("object.md")
        t = md.table(("object", "slug", "type")) if md else None
        out = {}
        for r in t.rows if t else []:
            o, a = cell(r.get("object")), cell(r.get("slug"))
            if o and a and not PLACEHOLDER.match(o):
                out.setdefault(o, {})[a] = r
        return out

    def attributes(self, obj):
        return self._attributes.get(obj, {})

    @cached_property
    def has_objects(self):
        return docpaths.project(self.slug, "object.md", repo=self.repo).is_file()

    @cached_property
    def actions(self):
        md = self._md("action.md")
        t = md.table(("slug", "verb")) if md else None
        return {cell(r.get("slug")): r for r in (t.rows if t else []) if cell(r.get("slug"))
                and docpaths.SLUG.match(cell(r.get("slug")))}

    @cached_property
    def has_actions(self):
        return docpaths.project(self.slug, "action.md", repo=self.repo).is_file()

    @cached_property
    def _capability_md(self):
        p = docpaths.layer(self.slug, "capability", self.surface, self.repo)
        return Md(p) if p.is_file() else None

    @cached_property
    def capabilities(self):
        md = self._capability_md
        t = md.table(("slug", "priority")) if md else None
        return {cell(r.get("slug")): r for r in (t.rows if t else []) if cell(r.get("slug"))
                and docpaths.SLUG.match(cell(r.get("slug")))}

    @cached_property
    def _passports(self):
        md = self._capability_md
        return read_passports(md) if md else {}

    @cached_property
    def passports(self):
        """{slug возможности: словарь паспорта} — паспорта, которые читаются; остальные — passport_errors."""
        return {s: p.data for s, p in self._passports.items() if not p.problems}

    @cached_property
    def passport_errors(self):
        """{slug возможности: Passport} — паспорта, которые не читаются, с причинами (`problems`)."""
        return {s: p for s, p in self._passports.items() if p.problems}

    def passport(self, slug):
        """Паспорт возможности (Passport) или None — подраздела `### <slug>` нет: паспорта нет."""
        return self._passports.get(slug)

    @cached_property
    def users(self):
        md = self._md("user.md")
        t = md.table(("slug", "jobs")) if md else None
        return {cell(r.get("slug")): r for r in (t.rows if t else []) if cell(r.get("slug"))}

    @cached_property
    def postures(self):
        """[(user, surface|None, Row)] таблицы «Постура»."""
        md = self._md("user.md")
        t = md.table(("user", "posture", "density")) if md else None
        return [(cell(r.get("user")), cell(r.get("surface")), r) for r in (t.rows if t else []) if cell(r.get("user"))]

    @cached_property
    def vision(self):
        return self._md("vision.md")


# ------------------------------------------------------------------ слой дизайна: расширения словаря и токены

class Design:
    def __init__(self, slug, repo):
        self.slug, self.repo = slug, repo
        self.errors = {}                                # файл, который есть, но не читается → причина

    @cached_property
    def system_path(self):
        return docpaths.design(self.slug, "system", repo=self.repo)

    @cached_property
    def extensions(self):
        """{id: запись расширения} из `design/system.yaml#extensions`; нет файла — {}; файл не читается — {} и
        причина в `errors`."""
        p = self.system_path
        if not p.is_file():
            return {}
        try:
            data = _yaml().safe_load(p.read_text(encoding="utf-8")) or {}
        except Exception as e:                          # noqa: BLE001 — причину называет tree (R-STRUCT-021)
            self.errors[p] = "не разбирается как YAML: " + _yaml_err(e)
            return {}
        if not isinstance(data, dict):
            self.errors[p] = "не словарь YAML"
            return {}
        out = {}
        for e in data.get("extensions") or []:
            if isinstance(e, dict) and isinstance(e.get("id"), str) and not PLACEHOLDER.match(e["id"]):
                out[e["id"]] = e
        return out

    @cached_property
    def tokens_path(self):
        return docpaths.design(self.slug, "tokens", repo=self.repo)

    @cached_property
    def space_tokens(self):
        """Имена токенов группы `space` из `design/system.tokens.json` (`md`, `inset.card` …); нет файла — None; файл не
        читается — None и причина в `errors`."""
        p = self.tokens_path
        if not p.is_file():
            return None
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except ValueError as e:
            self.errors[p] = f"не разбирается как JSON: {e}"
            return None
        space = data.get("space") if isinstance(data, dict) else None
        names = set()

        def walk(node, prefix):
            if not isinstance(node, dict):
                return
            if "$value" in node:
                names.add(".".join(prefix))
                return
            for k, v in node.items():
                if not k.startswith("$"):
                    walk(v, prefix + [k])

        walk(space, [])
        return names


# ------------------------------------------------------------------ словарь компонентов

class Components:
    """kb/common/components.yaml: типы, части, имена из aka, роли текста частей, строки матрицы состояний."""

    def __init__(self, path=None):
        self.path = Path(path) if path else kbpaths.kb(None, "common", "components.yaml")
        data = _yaml().safe_load(self.path.read_text(encoding="utf-8"))
        self.types = data.get("types") or {}
        self.text_roles = data.get("text_roles") or {}
        self.aka = {}
        for t, spec in self.types.items():
            for name in (spec or {}).get("aka") or []:
                self.aka.setdefault(str(name), t)

    def parts(self, t):
        return list((self.types.get(t) or {}).get("parts") or [])

    def type_of(self, name):
        """Тип словаря по имени из aka (или None)."""
        return self.aka.get(name)

    def roles(self, t, part=None):
        key = f"{t}.{part}" if part else t
        return list(self.text_roles.get(key) or [])

    def screen_states(self, t):
        """Ключ строки матрицы состояний экрана у типа (`list-table` …) или None."""
        ref = (self.types.get(t) or {}).get("screen_states")
        return str(ref).split("#", 1)[1] if ref and "#" in str(ref) else None


_COMPONENTS = None


def components():
    global _COMPONENTS
    if _COMPONENTS is None:
        _COMPONENTS = Components()
    return _COMPONENTS


_ROLES = None


def text_roles_closed():
    """Закрытый список ролей текста ux 07/06 §7.2 и `body` — читается из базы."""
    global _ROLES
    if _ROLES is None:
        p = kbpaths.kb("ux", "07-ux-writing", "06-banned-words-and-patterns.md")
        roles = set()
        if p.is_file():
            _, body = section(p.read_text(encoding="utf-8"), "7.2. Роли узлов", level=3)
            for line in (body or "").splitlines():
                s = line.strip()
                if s.startswith("`") and "·" in s:
                    roles.update(re.findall(r"`([a-z-]+)`", s))
        roles.add("body")
        for vals in components().text_roles.values():
            roles.update(vals)
        _ROLES = roles
    return _ROLES


# ------------------------------------------------------------------ слой поверхности

class Layer:
    """Слой экранов одной поверхности и всё, что читают его утилиты."""

    def __init__(self, slug, surface, repo=None):
        self.slug = slug
        self.surface = surface
        self.repo = docpaths.root(repo)
        self.surf = docpaths.surface(slug, surface, self.repo)
        self.folder = docpaths.layer(slug, "screens", surface, self.repo)
        self.product = Product(slug, surface, self.repo)
        self.design = Design(slug, self.repo)
        self.interface = Interface(docpaths.layer(slug, "interface", surface, self.repo), slug, surface)

    def rel(self, path):
        return docpaths.rel(path, self.repo)

    @cached_property
    def screens(self):
        return load_records(self.folder / "screens", "screen")

    @cached_property
    def blocks(self):
        return load_records(self.folder / "blocks", "block")

    @cached_property
    def shells(self):
        return load_records(self.folder / "shells", "shell")

    @cached_property
    def flows(self):
        return load_records(self.folder / "flows", "flow")

    def records(self, kinds=("screen", "block", "shell", "flow")):
        for kind in kinds:
            yield from getattr(self, KIND_DIRS[kind]).values()

    @cached_property
    def map_path(self):
        return docpaths.screens(self.slug, self.surface, "map", repo=self.repo)

    @cached_property
    def map(self):
        return Md(self.map_path) if self.map_path.is_file() else None

    @cached_property
    def texts_path(self):
        return docpaths.screens(self.slug, self.surface, "texts", repo=self.repo)

    @cached_property
    def texts(self):
        return Texts(self.texts_path)

    @property
    def components(self):
        return components()


def app_surfaces(slug, repo=None):
    """Поверхности проекта с маршрутом кабинета (экраны есть у web рода app, admin, desktop, embed)."""
    return [s for s in docpaths.surfaces(slug, repo) if s.app]


def describe(lay):
    """Сводка слоя поверхности: записи со статусами, реестр, свод, interface и продукт — что прочитано."""
    return {"project": lay.slug, "surface": lay.surface, "folder": lay.rel(lay.folder),
            "records": {k: {s: r.status for s, r in getattr(lay, d).items()} for k, d in KIND_DIRS.items()},
            "map": lay.rel(lay.map_path) if lay.map is not None else None,
            "texts": len(lay.texts.rows) if lay.texts.exists else None,
            "interface": lay.interface.counts(),
            "product": {"objects": sorted(lay.product.objects), "actions": sorted(lay.product.actions),
                        "capabilities": sorted(lay.product.capabilities), "passports": sorted(lay.product.passports),
                        "passport_errors": [{"capability": s, "path": lay.rel(p.path), "line": n, "kind": k, "why": w}
                                            for s, p in lay.product.passport_errors.items() for n, k, w in p.problems]},
            "design": {"extensions": sorted(lay.design.extensions),
                       "space_tokens": None if lay.design.space_tokens is None else sorted(lay.design.space_tokens),
                       "errors": [{"path": lay.rel(p), "why": w} for p, w in lay.design.errors.items()]}}


def selftest_reading(check):
    """Файлы, которые есть, но не читаются, — паспорта возможностей и файлы дизайна: причина у читателя, а не пустое
    значение (копия фикстуры cabinet). Случай, на котором код падает исключением, — FAIL с его текстом."""
    import shutil
    import tempfile
    kbpaths.use("tests")
    import fixture_project

    def case(msg, fn):
        try:
            got = fn()
        except Exception as e:                          # noqa: BLE001 — исключение — тоже провал случая
            got, msg = False, f"{msg} (исключение {type(e).__name__}: {e})"
        check(msg, got)

    zw = "​"
    rows = ["# capability", "", "## Связи", "", "### ok-plain", "", "```yaml", "refs: []", "```", "", "## Паспорта", "",
            "```markdown", "### <slug>", "", zw + "```yaml", "need: <потребность>", zw + "```", "```", "",
            "```yaml", "ai:", "  mode: automation", "```", ""]
    blocks = {"ok-plain": ["need: офис видит заявку", "duration: short"],
              "ok-quoted": ['error-cost: "high — клиент: ждёт напрасно"'],
              "bad-colon": ["need: менеджер назначает замер", "error-cost: medium — замерщик: теряет выезд"],
              "bad-empty": [], "bad-comments": ["# поля позже"], "bad-list": ["- need: список вместо полей"],
              "bad-text": ["просто текст"], "bad-dup": ["duration: short", "need: замер", "duration: background"],
              "bad-dup-ai": ["ai:", "  mode: automation", "  mode: augmentation"]}
    for slug, body in blocks.items():
        rows += [f"### {slug}", "", "```yaml", *body, "```", ""]
    rows += ["### bad-two", "", "```yaml", "duration: short", "```", "", "### bad-two", "", "```yaml", "duration: long",
             "```", "", "### bad-blocks", "", "```yaml", "duration: short", "```", "", "```yaml", "duration: long",
             "```", "", "### bad-prose", "", "Паспорт словами: длится недолго.", "",
             "### bad-zwsp", "", zw + "```yaml", "duration: short", zw + "```", "",
             "### <slug>", "", "```yaml", "need: <заготовка>", "```", "",
             "### bad-unclosed", "", "```yaml", "duration: short", ""]
    want = {"bad-colon": "yaml", "bad-empty": "empty", "bad-comments": "empty", "bad-list": "not-mapping",
            "bad-text": "not-mapping", "bad-dup": "duplicate-key", "bad-dup-ai": "duplicate-key", "bad-two": "two",
            "bad-blocks": "two", "bad-prose": "no-block", "bad-zwsp": "no-block", "bad-unclosed": "unclosed"}
    with fixture_project.built("cabinet") as fx, tempfile.TemporaryDirectory(prefix="ddd-layer-read-") as td:
        root = Path(td) / "r"
        shutil.copytree(fx.root, root)
        proj = root / "docs" / "projects" / fx.slug
        (proj / "capability" / "office.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
        lay = Layer(fx.slug, "office", root)
        d = describe(lay)["product"]
        errs = {}
        for e in d.get("passport_errors") or []:
            errs.setdefault(e["capability"], []).append(e)
        case("паспорта: читаются только целые — обычный и с кавычками; «Связи», заготовка `<slug>` и примеры формы до "
             "первого подраздела — не паспорта", lambda: d["passports"] == ["ok-plain", "ok-quoted"])
        case("значение с двоеточием в кавычках читается целиком",
             lambda: lay.product.passports["ok-quoted"]["error-cost"] == "high — клиент: ждёт напрасно")
        case("не читается — каждый битый паспорт со своим видом причины: " +
             ", ".join(f"{s} — {k}" for s, k in want.items()),
             lambda: set(errs) == set(want) and all(k in [e["kind"] for e in errs[s]] for s, k in want.items()))
        colon = rows.index("error-cost: medium — замерщик: теряет выезд") + 1
        case(f"двоеточие в значении: строка файла {colon}, поле и причина словами, путь файла",
             lambda: [(e["line"], e["path"]) for e in errs["bad-colon"]] ==
             [(colon, f"docs/projects/{fx.slug}/capability/office.md")]
             and all(x in errs["bad-colon"][0]["why"] for x in ("error-cost", "двоеточие")))
        i = rows.index("### bad-dup")
        a, b = rows.index("duration: short", i) + 1, rows.index("duration: background", i) + 1
        case(f"поле записано дважды — строка второго ({b}), в причине обе строки; внутри ai — тоже",
             lambda: errs["bad-dup"][0]["line"] == b and f"{a} и {b}" in errs["bad-dup"][0]["why"]
             and "mode" in errs["bad-dup-ai"][0]["why"])
        case("два подраздела — строка второго заголовка; невидимый знак перед ``` — причина его называет",
             lambda: errs["bad-two"][0]["line"] == len(rows) - rows[::-1].index("### bad-two")
             and "невидим" in errs["bad-zwsp"][0]["why"])
        (proj / "design").mkdir(exist_ok=True)
        (proj / "design" / "system.yaml").write_text("extensions: [не закрыт\n", encoding="utf-8")
        (proj / "design" / "system.tokens.json").write_text("{\n", encoding="utf-8")
        dd = describe(Layer(fx.slug, "office", root))["design"]
        case("карта решений и токены ДС не читаются — пути и причины в сводке, расширений и токенов нет",
             lambda: dd["extensions"] == [] and dd["space_tokens"] is None and
             sorted(e["path"] for e in dd.get("errors") or []) == [f"docs/projects/{fx.slug}/design/{n}" for n in
                                                                  ("system.tokens.json", "system.yaml")])


def _selftest():
    ok = True

    def check(msg, cond):
        nonlocal ok
        ok = ok and bool(cond)
        print(("OK   " if cond else "FAIL ") + msg)

    check("ячейки: `` [`a`, `b`] ``, [a, b], «—»", refs("`` [`a`, `b`] ``") == ["a", "b"] and refs("[a, b]") ==
          ["a", "b"] and refs("—") == [] and cell("`x`") == "x" and cell("<slug>") is None)
    check("пометка статуса: снята у последнего и любого слова списка, у имени и у «—»; другие скобки остаются",
          terms("пункт, тезис, стикер (допущение)") == ["пункт", "тезис", "стикер"] and
          terms("лид _(допущение)_; «обращение»") == ["лид", "обращение"] and terms("`—` (допущение)") == [] and
          terms("КПО (карта процесса), схема (Допущение)") == ["КПО (карта процесса)", "схема"] and
          unmark("дата (план)") == "дата (план)")
    check("имя и форма глагола: без пометки статуса и кавычек вокруг", plain("«Сверить» (допущение)") == "Сверить" and
          plain("Маркер «в Карте гипотез»") == "Маркер «в Карте гипотез»" and plain("—") == "")
    check("строка таблицы: | внутри кода не делит ячейку", split_row("| `a|b` | c |") == ["`a|b`", "c"])
    t = tables("## Раздел\n\n| k | v |\n|---|---|\n| `a` | 1 |\n")[0]
    check("таблица: колонки, строки, раздел", t.columns == ["k", "v"] and t.rows[0].value("k") == "a" and
          t.section == "Раздел")
    comps = components()
    check("словарь компонентов: 65 типов, aka → тип, роли частей", len(comps.types) >= 60 and
          comps.type_of("Dialog") == "Modal" and comps.roles("Table", "Header") == ["column-header"])
    check("роли текста ux 07/06 §7.2 читаются из базы",
          {"title", "empty", "column-header", "body"} <= text_roles_closed())
    kbpaths.use("tests")
    import fixture_project
    with fixture_project.built("cabinet") as fx:
        lay = Layer(fx.slug, "office", fx.root)
        d = describe(lay)
        check("слой кабинета: 5 экранов, 4 блока, каркас, свод и реестр", len(d["records"]["screen"]) == 5 and
              len(d["records"]["block"]) == 4 and d["map"] and d["texts"] and d["texts"] > 40)
        check("interface и продукт: истории, узлы навигации, сценарии, объекты, действия, паспорта",
              d["interface"].get("stories") == 5 and d["interface"].get("places") == 4 and
              d["interface"].get("scenarios") == 1 and "request" in d["product"]["objects"] and
              "schedule-visit" in d["product"]["passports"])
        ia = lay.interface
        check("interface: связи refs — носитель → пользователь, объект → объект глоссария, история → возможность",
              ia.users_of("manager") == ["manager"] and ia.object_of("plan") == "plan" and
              ia.capabilities_of("РИ-4") == ["mark-measured"] and ia.refusals("РИ-4") == ["error-action", "offline"])
        check("interface: группа блоков → узел навигации → зона", ia.places_of("request-details") == ["request-view"]
              and ia.zone_of("request-details") == "request-card" and ia.zone_of("no-such-group") is None)
        alien = Interface(ia.folder, "other-project", "office")
        check("interface: связь с чужим проектом не читается", alien.users_of("manager") == [] and
              alien.object_of("request") is None)
        check("атрибуты объекта и постура", "visit-date" in lay.product.attributes("request") and
              any(u == "manager" for u, _, _ in lay.product.postures))
        check("frontmatter и блоки YAML тела", lay.screens["request-card"].fm["params"] == {"id": "request"} and
              "states" in lay.screens["request-card"].data)
    selftest_reading(check)
    print("layer selftest:", "OK" if ok else "FAIL")
    return 0 if ok else 1


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="?", help="slug проекта")
    ap.add_argument("surface", nargs="?", help="slug поверхности кабинета")
    ap.add_argument("--repo", metavar="DIR", help="корень данных (по умолчанию DDD_REPO или репозиторий скилла)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true", help="самопроверка на фикстуре cabinet, без сети")
    a = ap.parse_args(argv)
    if a.selftest:
        return _selftest()
    if not (a.slug and a.surface):
        ap.print_help()
        return 2
    try:
        d = describe(Layer(a.slug, a.surface, a.repo))
    except (docpaths.DocPathError, RuntimeError, OSError) as e:
        print(f"layer: {e}", file=sys.stderr)
        return 2
    print(json.dumps(d, ensure_ascii=False, indent=None if a.json else 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
