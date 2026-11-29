#!/usr/bin/env python3
"""fsd — сверка FSD-карты кабинета с каноном слоя и её источниками и разбор карты.

Карта — восемь файлов `docs/projects/<slug>/fsd/<surface>/` по формам `docs/projects/_template/fsd/_template/`. Колонки
таблиц, обязательные колонки («обяз.» в описании колонки), разделы данных и необязательные части формы («Колонка `…`
необязательна», «Раздел «…» необязателен») утилита читает из форм, а не держит у себя; разделы формы вне данных в файле
проекта — копия канон-прозы. Источники — слои той же поверхности и проекта (канон слоя, «Что нужно карте»): Карта
реализации историй interface (`story-map.yaml`: рабочие истории, объекты оперирования, носители), экраны (экраны,
блоки, каркасы, `texts.md`), продукт (`surface.md`, `object.md`),
сервисы (паспорт `services/<svc>/README.md`, раздел `## Exposes`; агрегат `services/<svc>/domains/<ctx>/<Name>.md`,
раздел `## Properties`); словари — компонентов с расширениями проекта и состояний экрана.

    fsd check <slug> [<surface>] [--repo DIR] [--json]    находки; без <surface> — ещё сверка папок fsd/ с реестром
    fsd show  <slug> [<surface>] [--repo DIR] [--json]    разбор карты: записи, их источники, поля сущностей
    fsd --selftest                                          формы канона, фикстуры cabinet-fsd и cabinet-fsd-defects

Из Python: `Map(slug, surface, repo)` — разобранная карта поверхности, `check_map(Map)` и `check(slug, repo, surface)` —
находки, `describe(Map)` — разбор для `show`, `forms()` — формы канона.

Правила (`.claude/skills/fsd-audit/references/rules.md`):
  R-SURF-001    папка карты вне реестра surface.md                                        error
  R-SURF-002    папка карты у поверхности без FSD-карты                                   error
  R-SURF-003    фронтовая поверхность без папки карты                                     hint
  R-XSURF-001   ссылка только в папке другой поверхности: объект оперирования, носитель охраны, экран, блок,
                каркас, запись карты (история вне своей карты — R-SRC-001: у номеров свой ряд)   error
  R-STRUCT-001  нет файла, заголовок не kind, нет раздела данных или колонок формы        error
  R-STRUCT-002  колонка вне формы; у сущностей колонка `поля` — перечень полей            warning
  R-STRUCT-003  копия канон-прозы формы: разделы вне данных, описания колонок             hint
  R-STRUCT-004  дубль slug или локали                                                     error
  R-STRUCT-005  status вне draft · stable; роль локали вне default · supported; default не одна   error
  R-STRUCT-006  роль охраны голым словом, а не массивом                                   warning, error у stable
  R-SRC-001     источник в пустоту: история, экран, блок, каркас, агрегат или объект оперирования   error
  R-SRC-002     путь страницы не маршрут экрана; экран без адреса                         error
  R-SRC-003     охрана страницы не доступ экрана                                          error
  R-SRC-004     ui-type вне словаря и расширений (имя из aka — с типом словаря)           error
  R-SRC-005     объект оперирования-источник не связан с объектом глоссария целиком      warning, error у stable
  R-SRC-006     функции нет в Exposes паспорта сервиса                                    error
  R-SRC-007     поверхности нет в audience функции                                        warning, error у stable
  R-SRC-008     каркас экрана страницы без строки «Каркасов»                              warning
  R-SRC-009     сценарий данных вне закрытого списка                                      error
  R-SRC-010     локали не колонки языков реестра текстов                                  warning, error у stable
  R-REF-001     ссылка на запись карты в пустоту                                          error
  R-REF-002     фича ссылается на фичу                                                    error
  R-REF-003     виджет меньше чем двух страниц, которого не называет каркас              warning
  R-REF-004     зона каркаса в pages.widgets                                              warning
  R-MIRROR-001  widgets.pages не равно страницам, чьи pages.widgets называют виджет       error
  R-SEM-001     путь src/, имя файла кода, импорт, метод или адрес API в ячейке           warning
  R-SEM-002     значение облика в ячейке: цвет, размер в px · rem · em · pt               warning
  R-SEM-004     таблица строк по ключу в файле карты                                     warning
  R-SEM-005     init-шаг черновика без «при падении»                                      warning
  R-COV-001     экран с адресом без страницы                                             hint
  R-COV-002     нет сценария empty, populated или состояния, описанного дельтой            warning
  R-COV-003     сценарий состояния, которого экраны дельтой не описывают                 hint
  R-MAT-001     пустая обязательная колонка у stable                                      error
  R-MAT-002     stable-запись ссылается на черновик карты                                 hint
Чтением, без утилиты: R-SEM-003, R-COV-004, R-MAT-003, названия библиотек (R-SEM-001), вид и размер компонента словами
(R-SEM-002).
Код выхода: 0 — нет error, 1 — есть error, 2 — ошибка вызова или окружения.
"""
from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "lib"))
import kbpaths  # noqa: E402
import docpaths  # noqa: E402
import findings as F  # noqa: E402
import layer as L  # noqa: E402
import states as S  # noqa: E402

KINDS = ("entities", "features", "pages", "widgets", "app", "shared-ui", "shared-api", "shared-lib")
# разделы данных, по которым идут правила, — заголовки форм (самопроверка сверяет их с формами)
INIT, SHELLS = ("app", "Init-последовательность"), ("app", "Каркасы")
SCENARIOS, I18N = ("shared-api", "Сценарии данных"), ("shared-lib", "i18n")
STATUSES = ("draft", "stable")
ROLES = ("default", "supported")
ACCESS_WORDS = ("public", "authenticated")
# сценарии формы shared-api, критерий 3: эти — всегда, эти — когда состояние описано дельтой у экрана или блока
ALWAYS = ("empty", "populated")
BY_DELTA = ("partial-few", "overflow-many", "loading-initial", "error-load", "no-permission")
# ссылки между записями карты: (kind, раздел, колонка, kind цели)
LAYER_REFS = (("features", None, "entities", "entities"), ("entities", None, "связи", "entities"),
              ("pages", None, "widgets", "widgets"), ("pages", None, "features", "features"),
              ("pages", None, "entities", "entities"), ("widgets", None, "entities", "entities"),
              ("widgets", None, "features", "features"), ("app", "Каркасы", "widgets", "widgets"))
WORD = {"entities": "сущности", "features": "фичи", "widgets": "виджета", "pages": "страницы"}
OPTIONAL_COLUMN = re.compile(r"Колонка `([^`]+)` необязательна")
OPTIONAL_SECTION = re.compile(r"Раздел «([^»]+)» необязател")
COLUMN_LINE = re.compile(r"^- `([^`]+)` — .*·\s*(обяз|опц)\.?\s*$", re.M)
COLUMN_COPY = re.compile(r"^- `([^`]+)` — ", re.M)
H1 = re.compile(r"^# (.+?)\s*$", re.M)
EXECUTOR = re.compile(r"(?<![\w.-])src/"                                  # путь src/
                      r"|\b[\w$.-]+\.(?:tsx?|jsx?|mjs|cjs|vue|svelte|s?css)\b"  # имя файла кода
                      r"|\bimport\s+[\w{*]|\bfrom\s+['\"]"                 # импорт
                      r"|\b(?:GET|POST|PUT|PATCH|DELETE)\s+/"              # метод и адрес операции API
                      r"|(?<![\w.-])/api/")                                 # адрес API
LOOK = re.compile(r"(?<![\w&])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b"   # цвет
                  r"|\b(?:rgba?|hsla?|oklch|oklab|lab|lch)\("                          # функция цвета
                  r"|\b\d+(?:[.,]\d+)?\s?(?:px|rem|em|pt)\b"                           # размер
                  r"|\bvar\(--")                                                         # переменная темы


# ------------------------------------------------------------------ формы канона

@dataclass(frozen=True)
class FormTable:
    kind: str
    section: str | None                                 # раздел данных в файле проекта; None — таблица файла
    columns: tuple                                      # колонки формы по порядку
    required: tuple                                     # обязательные колонки («обяз.»)
    optional_columns: frozenset                         # колонки, которых может не быть
    optional: bool                                      # раздела может не быть
    key: str                                            # колонка-идентификатор: slug или locale


@dataclass(frozen=True)
class Form:
    kind: str
    tables: tuple
    prose: tuple                                        # разделы формы вне данных
    columns: frozenset                                  # колонки всех таблиц формы


def load_form(kind, path=None):
    """Форма kind из `docs/projects/_template/fsd/_template/<kind>.md` (F.ToolError — формы нет или в ней нет
    таблицы)."""
    path = Path(path) if path else docpaths.template("fsd", "_template", f"{kind}.md")
    if not path.is_file():
        raise F.ToolError(f"нет формы {path}")
    md = L.Md(path)
    opt_cols = frozenset(OPTIONAL_COLUMN.findall(md.text))
    opt_secs = frozenset(OPTIONAL_SECTION.findall(md.text))
    tables, prose = [], []
    for title, _, body in md.sections(2):
        data = [t for t in L.tables(body) if "slug" in t.columns or "locale" in t.columns]
        single = title.strip() == "Колонки"                 # таблица файла без раздела: в файле проекта нет «Колонок»
        if single or not data:
            prose.append(title.strip())
        if not data:
            continue
        t = data[0]
        marks = dict(COLUMN_LINE.findall(body))
        tables.append(FormTable(kind=kind, section=None if single else title.strip(), columns=tuple(t.columns),
                                required=tuple(c for c in t.columns if marks.get(c) == "обяз"),
                                optional_columns=opt_cols & frozenset(t.columns), optional=title.strip() in opt_secs,
                                key="slug" if "slug" in t.columns else "locale"))
    if not tables:
        raise F.ToolError(f"{path}: нет таблицы формы с колонкой slug или locale")
    return Form(kind=kind, tables=tuple(tables), prose=tuple(prose),
                columns=frozenset(c for t in tables for c in t.columns))


_FORMS = None


def forms():
    global _FORMS
    if _FORMS is None:
        _FORMS = {k: load_form(k) for k in KINDS}
    return _FORMS


# ------------------------------------------------------------------ ячейки

def guard_of(raw):
    """Охрана страницы → (форма, значения): word (`public` · `authenticated`), roles (массив), bare (роль голым
    словом), empty."""
    v = (raw or "").strip()
    if v.startswith("``") and v.endswith("``") and len(v) > 4:
        v = v[2:-2].strip()
    if L.is_empty(v):
        return "empty", []
    if v.startswith("["):
        return "roles", L.refs(v)
    vals = L.refs(v)
    if len(vals) == 1 and vals[0] in ACCESS_WORDS:
        return "word", vals
    return "bare", vals


def _list(v):
    if isinstance(v, list):
        return [str(x).strip() for x in v if not L.is_empty(x)]
    if isinstance(v, str) and not L.is_empty(v):
        return [x.strip() for x in v.strip("[]").split(",") if x.strip() and not L.is_empty(x.strip())]
    return []


def _scalar(v):
    return None if L.is_empty(v) else str(v).strip()


# ------------------------------------------------------------------ карта поверхности

@dataclass
class Rec:
    """Строка таблицы карты: запись kind (у app, shared-api, shared-lib — ещё раздел)."""
    kind: str
    section: str | None
    slug: str
    row: L.Row

    def value(self, col):
        return L.cell(self.row.get(col))

    def refs(self, col):
        return L.refs(self.row.get(col))

    @property
    def status(self):
        return self.value("status")

    @property
    def stable(self):
        return self.status == "stable"


@dataclass
class Part:
    form: FormTable
    table: L.Table | None                               # таблица файла проекта; None — раздела или файла нет
    recs: list = field(default_factory=list)


class Map:
    """FSD-карта одной поверхности: файлы, таблицы по разделам форм, записи; источники — через слой экранов."""

    def __init__(self, slug, surface, repo=None):
        self.lay = L.Layer(slug, surface, repo)
        self.slug, self.surface, self.repo = slug, surface, self.lay.repo
        self.folder = docpaths.layer(slug, "fsd", surface, self.repo)
        self.forms = forms()
        self.paths = {k: self.folder / f"{k}.md" for k in KINDS}
        self.md = {k: (L.Md(p) if p.is_file() else None) for k, p in self.paths.items()}
        self.parts = {}
        for kind in KINDS:
            for ft in self.forms[kind].tables:
                t = self._find(kind, ft)
                recs = [Rec(kind, ft.section, L.cell(r.get(ft.key)), r) for r in (t.rows if t else [])
                        if L.cell(r.get(ft.key))]
                self.parts[(kind, ft.section)] = Part(ft, t, recs)

    @property
    def exists(self):
        return self.folder.is_dir()

    def _find(self, kind, ft):
        md = self.md[kind]
        if md is None:
            return None
        ts = md.tables()
        if ft.section is None:
            return next((t for t in ts if ft.key in t.columns), None)
        inside = [t for t in ts if (t.section or "").strip() == ft.section]
        return next((t for t in inside if ft.key in t.columns), inside[0] if inside else None)

    def recs(self, kind, section=None):
        p = self.parts.get((kind, section))
        return p.recs if p else []

    def index(self, kind, section=None):
        out = {}
        for r in self.recs(kind, section):
            out.setdefault(r.slug, r)
        return out

    def has(self, kind, section, col):
        p = self.parts.get((kind, section))
        return bool(p and p.table is not None and col in p.table.columns)

    def rel(self, path):
        return docpaths.rel(path, self.repo)


class Services:
    """Сервисы проекта: функции раздела `## Exposes` паспортов и файлы агрегатов доменов."""

    def __init__(self, slug, repo):
        self.dir = docpaths.project(slug, "services", repo=repo)
        self._exposes = {}

    def exposes(self, svc):
        """{функция: строка Exposes} паспорта services/<svc>/README.md; паспорта нет — None."""
        if svc not in self._exposes:
            p = self.dir / svc / "README.md"
            if not p.is_file():
                self._exposes[svc] = None
            else:
                t = L.Md(p).table(("slug", "audience"), "Exposes")
                self._exposes[svc] = {L.cell(r.get("slug")): r for r in (t.rows if t else []) if L.cell(r.get("slug"))}
        return self._exposes[svc]

    def aggregate(self, svc, ctx, name):
        p = self.dir / svc / "domains" / ctx / f"{name}.md"
        return p if p.is_file() else None

    def owners(self, ctx, name):
        """Сервисы, в доменах которых лежит `<ctx>/<Name>.md`."""
        return sorted(p.parts[-4] for p in self.dir.glob(f"*/domains/{ctx}/{name}.md")) if self.dir.is_dir() else []


def properties(path):
    """Свойства агрегата из раздела `## Properties`: [{name, type, required}]."""
    t = L.Md(path).table(("name", "type", "required"), "Properties")
    return [{"name": L.cell(r.get("name")), "type": (r.get("type") or "").strip(),
             "required": L.cell(r.get("required"))} for r in (t.rows if t else []) if L.cell(r.get("name"))]


# ------------------------------------------------------------------ проверки поверхности

class Checker:
    def __init__(self, m):
        self.m, self.lay = m, m.lay
        self.rep = F.Report()
        self.services = Services(m.slug, m.repo)
        self.others = [s for s in docpaths.surfaces(m.slug, m.repo) if s.slug != m.surface]
        self.keys = set(S.dictionary().key2id)

    def add(self, rule, severity, kind, ref, message, fix=""):
        self.rep.add(rule, severity, surface=self.m.surface, kind=kind, ref=ref, path=self.m.rel(self.m.paths[kind]),
                     message=message, fix=fix)

    def deep(self, tail=""):
        return f"/fsd-deep-dive {self.m.slug} {self.m.surface}" + (f" {tail}" if tail else "")

    def run(self):
        for step in (self.structure, self.features, self.pages, self.widgets, self.shells, self.entities,
                     self.ui_types, self.exposes, self.scenarios, self.locales, self.layer_refs, self.zones,
                     self.semantics, self.coverage, self.maturity):
            step()
        return self.rep.items

    # -- изоляция поверхностей
    def elsewhere(self, what, slug):
        """Поверхность, у которой источник или запись карты есть, когда в своей их нет (R-XSURF-001). Записи interface —
        объекты оперирования и носители — сверяются по slug и только когда у своей поверхности карта есть: без неё
        сверять не с чем. Истории сюда не идут: у номеров `РИ-<N>` у каждой поверхности свой ряд."""
        if what in ("data-items", "carriers") and not self.lay.interface.map_paths:
            return None
        for s in self.others:
            if what in ("data-items", "carriers"):
                iface = L.Interface(docpaths.layer(self.m.slug, "interface", s.slug, self.m.repo), self.m.slug, s.slug)
                if slug in iface.records(what):
                    return s.slug
            elif what in ("screens", "blocks", "shells"):
                if (docpaths.layer(self.m.slug, "screens", s.slug, self.m.repo) / what / slug / "index.md").is_file():
                    return s.slug
            else:
                p = docpaths.layer(self.m.slug, "fsd", s.slug, self.m.repo) / f"{what}.md"
                if p.is_file() and any(L.cell(r.get("slug")) == slug for t in L.Md(p).tables() for r in t.rows):
                    return s.slug
        return None

    def void(self, rule, rec, col, what, slug, message, fix):
        other = self.elsewhere(what, slug)
        if other:
            self.add("R-XSURF-001", "error", rec.kind, f"{rec.slug}#{col}",
                     f"{slug} есть только у поверхности {other}: поверхности изолированы",
                     "завести запись в своей поверхности; общее между поверхностями сводит /cross-audit")
        else:
            self.add(rule, "error", rec.kind, f"{rec.slug}#{col}", message, fix)

    # -- R-STRUCT
    def structure(self):
        for kind in KINDS:
            md, form = self.m.md[kind], self.m.forms[kind]
            if md is None:
                self.add("R-STRUCT-001", "error", kind, kind, f"нет файла {kind}.md: в папке карты восемь файлов форм",
                         f"завести файл по форме — «Привести к канону»: {self.deep()}")
                continue
            h1 = H1.search(md.text)
            if not h1 or h1.group(1).strip() != kind:
                self.add("R-STRUCT-001", "error", kind, kind,
                         f"заголовок файла «{h1.group(1).strip() if h1 else '—'}», а не «{kind}»",
                         f"заголовок — # {kind}: {self.deep()}")
            for ft in form.tables:
                part = self.m.parts[(kind, ft.section)]
                where = kind if ft.section is None else f"{kind}#{ft.section}"
                if part.table is None:
                    if not ft.optional:
                        what = "таблицы формы" if ft.section is None else f"раздела «{ft.section}» с таблицей формы"
                        self.add("R-STRUCT-001", "error", kind, where, f"нет {what}",
                                 f"восстановить по форме — «Привести к канону»: {self.deep()}")
                    continue
                cols = part.table.columns
                missing = [c for c in ft.columns if c not in cols and c not in ft.optional_columns]
                if missing:
                    self.add("R-STRUCT-001", "error", kind, where, f"нет колонок формы: {', '.join(missing)}",
                             f"восстановить колонки — «Привести к канону»: {self.deep()}")
                for c in (c for c in cols if c not in ft.columns):
                    msg = ("колонка «поля» вне формы: поля сущности задаёт источник — агрегат или объект глоссария, а "
                           "копия в карте расходится с ним") if kind == "entities" and c == "поля" else \
                        f"колонка «{c}» вне формы {kind}"
                    self.add("R-STRUCT-002", "warning", kind, f"{where}#{c}", msg,
                             f"значение — в колонку формы, перечень полей — снять: «Привести к канону», {self.deep()}")
                seen = set()
                for r in part.recs:
                    if r.slug in seen:
                        self.add("R-STRUCT-004", "error", kind, r.slug, f"{ft.key} {r.slug} — второй раз в таблице",
                                 f"переименовать дубль — {self.deep()}")
                    seen.add(r.slug)
                if "status" in cols:
                    for r in part.recs:
                        if r.status not in STATUSES:
                            self.add("R-STRUCT-005", "error", kind, f"{r.slug}#status",
                                     f"status «{r.status or '—'}» — draft или stable",
                                     f"выбрать значение — {self.deep(kind + ':' + r.slug)}")
            heads = [t.strip() for t, _, _ in md.sections(2) if t.strip() in form.prose]
            copies = [c for c in COLUMN_COPY.findall(md.text) if c in form.columns]
            if heads or copies:
                what = [f"раздел «{h}»" for h in heads] + (["описания колонок"] if copies else [])
                self.add("R-STRUCT-003", "hint", kind, kind, f"копия канон-прозы формы: {', '.join(what)}",
                         f"снять копию — «Привести к канону»: {self.deep()}")
        part = self.m.parts[I18N]
        if part.table is not None and "роль" in part.table.columns:
            defaults = 0
            for r in part.recs:
                role = r.value("роль")
                defaults += role == "default"
                if role not in ROLES:
                    self.add("R-STRUCT-005", "error", "shared-lib", f"{r.slug}#роль",
                             f"роль локали «{role or '—'}» — default или supported", self.deep("shared-lib"))
            if part.recs and defaults != 1:
                self.add("R-STRUCT-005", "error", "shared-lib", "i18n", f"локалей default — {defaults}, нужна одна",
                         self.deep("shared-lib"))

    # -- R-SRC
    def features(self):
        stories = self.lay.interface.stories
        for r in self.m.recs("features"):
            s = r.value("story")
            if s and s not in stories:
                self.add("R-SRC-001", "error", "features", f"{r.slug}#story",
                         f"истории {s} нет в interface/{self.m.surface}/story-map.yaml — номер истории ищется в карте "
                         "своей поверхности: у каждой поверхности свой ряд номеров",
                         f"завести историю — /interface-deep-dive {self.m.slug} {self.m.surface} story; или "
                         f"поправить ссылку — {self.deep('features:' + r.slug)}")

    def pages(self):
        for r in self.m.recs("pages"):
            form, roles = guard_of(r.row.get("guard"))
            if form == "bare":
                self.add("R-STRUCT-006", F.severity_for(r.status), "pages", f"{r.slug}#guard",
                         f"роль охраны голым словом «{', '.join(roles)}»: массив и для одной роли",
                         f"записать [`{'`, `'.join(roles)}`] — {self.deep('pages:' + r.slug)}")
            if form in ("roles", "bare"):
                for role in roles:
                    other = None if role in self.lay.interface.carriers else self.elsewhere("carriers", role)
                    if other:
                        self.add("R-XSURF-001", "error", "pages", f"{r.slug}#guard",
                                 f"носитель {role} есть только у поверхности {other}: поверхности изолированы",
                                 "завести носителя в своей поверхности (/interface-deep-dive) или поправить охрану — "
                                 + self.deep("pages:" + r.slug))
            scr = r.value("screen")
            if not scr:
                continue
            rec = self.lay.screens.get(scr)
            if rec is None:
                self.void("R-SRC-001", r, "screen", "screens", scr, f"экрана {scr} нет в screens/{self.m.surface}/",
                          f"завести экран — /screen-deep-dive {self.m.slug} {self.m.surface} screen; или поправить "
                          f"ссылку — {self.deep('pages:' + r.slug)}")
                continue
            fm = rec.fm
            route, path = _scalar(fm.get("route")), r.value("path")
            if route and route.startswith("modal:"):
                self.add("R-SRC-002", "error", "pages", f"{r.slug}#path",
                         f"экран {scr} без адреса (маршрут {route}) страницей не бывает",
                         f"снять страницу: окно — композиция экрана — {self.deep('pages:' + r.slug)}")
            elif route and path and path != route:
                self.add("R-SRC-002", "error", "pages", f"{r.slug}#path", f"путь {path} ≠ маршрут экрана {scr} {route}",
                         f"путь — из маршрута экрана: {self.deep('pages:' + r.slug)}; другой маршрут задаёт "
                         f"/screen-deep-dive")
            access, carriers = _scalar(fm.get("access")), _list(fm.get("carriers"))
            if form == "empty" or access not in ACCESS_WORDS + ("roles",):
                continue
            ok = (form == "word" and roles == [access]) if access in ACCESS_WORDS else \
                (form in ("roles", "bare") and set(roles) == set(carriers))
            if not ok:
                want = access if access in ACCESS_WORDS else f"носители [{', '.join(carriers)}]"
                self.add("R-SRC-003", "error", "pages", f"{r.slug}#guard",
                         f"охрана {(r.row.get('guard') or '').strip()} ≠ доступ экрана {scr}: {want}",
                         f"охрана — из доступа экрана: {self.deep('pages:' + r.slug)}; другой доступ задаёт "
                         f"/screen-deep-dive")

    def widgets(self):
        for r in self.m.recs("widgets"):
            b = r.value("block")
            if b and b not in self.lay.blocks:
                self.void("R-SRC-001", r, "block", "blocks", b, f"блока {b} нет в screens/{self.m.surface}/blocks/",
                          f"завести блок — /screen-deep-dive {self.m.slug} {self.m.surface} block; или поправить "
                          f"ссылку — {self.deep('widgets:' + r.slug)}")

    def shells(self):
        rows = self.m.recs(*SHELLS)
        for r in rows:
            sh = r.value("shell")
            if sh and sh not in self.lay.shells:
                self.void("R-SRC-001", r, "shell", "shells", sh, f"каркаса {sh} нет в screens/{self.m.surface}/shells/",
                          f"завести каркас — /screen-deep-dive {self.m.slug} {self.m.surface} shell; или поправить "
                          f"ссылку — {self.deep('app')}")
        named = {r.value("shell") for r in rows}
        used = {}
        for p in self.m.recs("pages"):
            rec = self.lay.screens.get(p.value("screen") or "")
            sh = _scalar(rec.fm.get("shell")) if rec else None
            if sh:
                used.setdefault(sh, []).append(p.slug)
        for sh, pages in sorted(used.items()):
            if sh not in named:
                self.add("R-SRC-008", "warning", "app", sh,
                         f"каркас {sh} экранов страниц {', '.join(pages)} без строки раздела «Каркасы»",
                         f"завести строку каркаса с его зонами — {self.deep('app')}")

    def entities(self):
        iface = self.lay.interface
        for r in self.m.recs("entities"):
            src = r.value("source")
            if not src:
                continue
            fix = f"поправить источник — {self.deep('entities:' + r.slug)}"
            if "/" in src:
                parts = src.split("/")
                if len(parts) != 3 or not all(parts):
                    self.add("R-SRC-001", "error", "entities", f"{r.slug}#source",
                             f"адрес источника {src} — не `<svc>/<ctx>/<Name>`", fix)
                    continue
                svc, ctx, name = parts
                if self.services.aggregate(svc, ctx, name):
                    continue
                owners = [o for o in self.services.owners(ctx, name) if o != svc]
                msg = (f"агрегата {src} нет: контекст {ctx} живёт в сервисе {owners[0]} — адрес "
                       f"{owners[0]}/{ctx}/{name}") if owners else \
                    f"файла агрегата services/{svc}/domains/{ctx}/{name}.md нет"
                self.add("R-SRC-001", "error", "entities", f"{r.slug}#source", msg,
                         fix if owners else f"завести агрегат — /domain-deep-dive {self.m.slug} {ctx}; или {fix}")
                continue
            if src not in iface.data_items:
                self.void("R-SRC-001", r, "source", "data-items", src,
                          f"объекта оперирования {src} нет в interface/{self.m.surface}/story-map.yaml",
                          f"завести объект оперирования — /interface-deep-dive {self.m.slug} {self.m.surface} "
                          f"data-item; или {fix}")
                continue
            obj = iface.object_of(src)
            if not obj:
                why = f"объект оперирования {src} не связан с объектом глоссария (refs рода «соответствует»)"
            elif "." in obj:
                why = f"объект оперирования {src} связан с атрибутом {obj}, а не с объектом"
            elif obj not in self.lay.product.objects:
                why = f"объекта {obj}, с которым связан объект оперирования {src}, нет в object.md"
            else:
                continue
            self.add("R-SRC-005", F.severity_for(r.status), "entities", f"{r.slug}#source",
                     f"{why}: типам полей сущности взяться неоткуда",
                     f"связать объект оперирования с объектом глоссария — /interface-deep-dive {self.m.slug} "
                     f"{self.m.surface} data-item:{src}")

    def ui_types(self):
        comps, ext = L.components(), self.lay.design.extensions
        for r in self.m.recs("shared-ui"):
            t = r.value("ui-type")
            if not t or t in comps.types or t in ext:
                continue
            alias = comps.type_of(t)
            msg = f"{t} — имя из aka словаря компонентов; тип словаря — {alias}" if alias else \
                f"типа {t} нет в словаре компонентов и расширениях проекта"
            self.add("R-SRC-004", "error", "shared-ui", f"{r.slug}#ui-type", msg,
                     f"заменить на тип словаря — {self.deep('shared-ui:' + r.slug)}; новый тип — расширение в карте "
                     f"решений ДС (/design-deep-dive {self.m.slug})")

    def exposes(self):
        want = f"surface:{self.m.surface}"
        for kind in ("features", "entities"):
            if not self.m.has(kind, None, "exposes"):
                continue
            for r in self.m.recs(kind):
                for ref in r.refs("exposes"):
                    svc, dot, fn = ref.partition(".")
                    fns = self.services.exposes(svc) if dot and svc and fn else None
                    if not (dot and svc and fn):
                        msg = f"запись {ref} — не `<svc>.<fn>`"
                    elif fns is None:
                        msg = f"паспорта сервиса {svc} нет (services/{svc}/README.md)"
                    elif fn not in fns:
                        msg = f"функции {fn} нет в разделе Exposes паспорта сервиса {svc}"
                    else:
                        if want not in L.refs(fns[fn].get("audience")):
                            self.add("R-SRC-007", F.severity_for(r.status), kind, f"{r.slug}#exposes",
                                     f"поверхности {self.m.surface} нет в audience функции {ref}",
                                     f"добавить {want} в audience — /service-deep-dive {self.m.slug}; или выбрать "
                                     f"функцию поверхности")
                        continue
                    self.add("R-SRC-006", "error", kind, f"{r.slug}#exposes", msg,
                             f"завести функцию — /service-deep-dive {self.m.slug}; или поправить запись — "
                             f"{self.deep(kind + ':' + r.slug)}")

    def scenarios(self):
        for r in self.m.recs(*SCENARIOS):
            if r.slug in ALWAYS or r.slug in self.keys:
                continue
            close = sorted(k for k in self.keys if k.startswith(r.slug + "-"))
            self.add("R-SRC-009", "error", "shared-api", r.slug,
                     f"сценарий {r.slug} вне закрытого списка: empty, populated и ключи словаря состояний экрана"
                     + (f"; ближайшие ключи — {', '.join(close)}" if close else ""),
                     f"переименовать в ключ состояния — {self.deep('shared-api')}")

    def locales(self):
        part = self.m.parts[I18N]
        if part.table is None:
            return
        texts = self.lay.texts
        cols = set(texts.table.columns) if texts.exists and texts.table else set()
        have = {c[len("text-"):] for c in cols if c.startswith("text-")}
        reg = self.lay.rel(self.lay.texts_path)
        fix = f"колонку языка заводит /screen-deep-dive {self.m.slug} {self.m.surface} texts; лишнюю локаль снимает " \
              f"{self.deep('shared-lib')}"
        supported = set()
        for r in part.recs:
            role = r.value("роль")
            if role == "supported":
                supported.add(r.slug)
            if not cols:
                msg = f"реестра текстов {reg} нет: каталог локали {r.slug} собрать не из чего"
            elif role == "default" and "text" not in cols:
                msg = f"у локали {r.slug} (default) нет колонки text в {reg}"
            elif role == "supported" and r.slug not in have:
                msg = f"у локали {r.slug} нет колонки text-{r.slug} в {reg}"
            else:
                continue
            self.add("R-SRC-010", F.severity_for(r.status), "shared-lib", r.slug, msg, fix)
        for loc in sorted(have - supported):
            self.add("R-SRC-010", "warning", "shared-lib", f"text-{loc}",
                     f"колонка text-{loc} реестра текстов без строки локали {loc} в разделе i18n", fix)

    # -- R-REF
    def layer_refs(self):
        feats = self.m.index("features")
        for kind, section, col, target in LAYER_REFS:
            if not self.m.has(kind, section, col):
                continue
            idx = self.m.index(target)
            for r in self.m.recs(kind, section):
                for ref in r.refs(col):
                    if ref in idx:
                        continue
                    if kind == "features" and ref in feats:
                        self.add("R-REF-002", "error", kind, f"{r.slug}#{col}",
                                 f"фича {r.slug} ссылается на фичу {ref}: cross-feature запрещён",
                                 f"общее — в сущность или общий слой, связь — на странице или в виджете: "
                                 f"{self.deep()}")
                        continue
                    other = self.elsewhere(target, ref)
                    if other:
                        self.add("R-XSURF-001", "error", kind, f"{r.slug}#{col}",
                                 f"{ref} есть только у поверхности {other}: поверхности изолированы",
                                 "завести запись в своей поверхности; общее между поверхностями сводит /cross-audit")
                    else:
                        self.add("R-REF-001", "error", kind, f"{r.slug}#{col}",
                                 f"{WORD[target]} {ref} нет в {target}.md",
                                 f"завести запись-заготовку или поправить ссылку — {self.deep()}")

    def zones(self):
        on_pages = self._on_pages()
        named = {}
        for sh in self.m.recs(*SHELLS):
            for w in sh.refs("widgets"):
                named.setdefault(w, []).append(sh.slug)
        for w in self.m.recs("widgets"):
            pages = on_pages.get(w.slug, [])
            if w.slug in named:
                if pages:
                    self.add("R-REF-004", "warning", "widgets", w.slug,
                             f"зона каркаса {named[w.slug][0]} записана и в pages.widgets страниц {', '.join(pages)}",
                             f"снять зону из страниц — её называет каркас: {self.deep('pages')}")
            elif len(pages) < 2:
                self.add("R-REF-003", "warning", "widgets", w.slug,
                         f"страниц с виджетом — {len(pages)}" + (f" ({', '.join(pages)})" if pages else "")
                         + ", и его не называет каркас: блок одной страницы остаётся в ней (pages-first)",
                         f"вернуть блок в страницу или назвать зоной каркаса — {self.deep('widgets:' + w.slug)}")
        if not self.m.has("widgets", None, "pages"):
            return
        for w in self.m.recs("widgets"):
            mirror, actual = sorted(set(w.refs("pages"))), sorted(set(on_pages.get(w.slug, [])))
            if mirror != actual:
                self.add("R-MIRROR-001", "error", "widgets", f"{w.slug}#pages",
                         f"зеркало pages [{', '.join(mirror)}] ≠ страницам с виджетом в pages.widgets "
                         f"[{', '.join(actual)}]", f"пересчитать зеркало — {self.deep('widgets:' + w.slug)}")

    def _on_pages(self):
        out = {}
        for p in self.m.recs("pages"):
            for w in p.refs("widgets"):
                out.setdefault(w, []).append(p.slug)
        return out

    # -- R-SEM
    def semantics(self):
        for (kind, _), part in self.m.parts.items():
            for r in part.recs:
                for col, raw in r.row.cells.items():
                    m = EXECUTOR.search(raw or "")
                    if m:
                        self.add("R-SEM-001", "warning", kind, f"{r.slug}#{col}",
                                 f"исполнительная сторона в ячейке «{col}»: «{m.group(0)}»",
                                 "убрать: путь и библиотеку решает <org>/frontend, операцию API — бэкенд, связь с "
                                 "бэкендом — колонка exposes")
                    m = LOOK.search(raw or "")
                    if m:
                        self.add("R-SEM-002", "warning", kind, f"{r.slug}#{col}",
                                 f"облик в ячейке «{col}»: «{m.group(0)}»",
                                 f"облик решает слой дизайна токенами ДС — /design-deep-dive {self.m.slug}")
        for kind in KINDS:
            md = self.m.md[kind]
            if md is None:
                continue
            data = {p.table.line for (k, _), p in self.m.parts.items() if k == kind and p.table is not None}
            for t in md.tables():
                if t.line not in data and "key" in t.columns:
                    self.add("R-SEM-004", "warning", kind, f"{kind}#{t.section or t.line}",
                             "строки интерфейса по ключу в файле карты: их держит реестр текстов, shared-lib — список "
                             "локалей", f"перенести строки в реестр — /screen-deep-dive {self.m.slug} {self.m.surface} "
                                        f"texts")
        if self.m.has(*INIT, "при падении"):
            for r in self.m.recs(*INIT):
                if not r.stable and L.is_empty(r.row.get("при падении")):
                    self.add("R-SEM-005", "warning", "app", f"{r.slug}#при падении",
                             f"init-шаг {r.slug} без «при падении»: не названо, фатально ли его падение",
                             f"назвать поведение при падении — фатально или деградация: {self.deep('app')}")

    # -- R-COV
    def coverage(self):
        covered = {p.value("screen") for p in self.m.recs("pages")}
        for slug, rec in self.lay.screens.items():
            route = _scalar(rec.fm.get("route"))
            if route and not route.startswith("modal:") and slug not in covered:
                self.add("R-COV-001", "hint", "pages", slug, f"экран {slug} с маршрутом {route} без страницы",
                         f"завести страницу — {self.deep('pages')}; либо это сознательно отложено")
        part = self.m.parts[SCENARIOS]
        if part.table is None:
            return
        deltas = {}
        recs = list(self.lay.screens.values()) + [b for b in self.lay.blocks.values()
                                                  if _scalar(b.fm.get("source")) == "own"]
        for rec in recs:
            st = rec.data.get("states")
            for k, v in (st.items() if isinstance(st, dict) else []):
                if v is not None and not isinstance(v, str):
                    deltas.setdefault(str(k), []).append(rec.slug)
        have = {r.slug for r in part.recs}
        for k in ALWAYS:
            if k not in have:
                self.add("R-COV-002", "warning", "shared-api", k, f"нет сценария {k}: empty и populated есть всегда",
                         f"завести сценарий — {self.deep('shared-api')}")
        for k in BY_DELTA:
            if k in deltas and k not in have:
                self.add("R-COV-002", "warning", "shared-api", k,
                         f"состояние {k} описано дельтой у {', '.join(sorted(deltas[k]))}, а сценария данных нет",
                         f"завести сценарий {k} — {self.deep('shared-api')}")
        for r in part.recs:
            if r.slug not in ALWAYS and r.slug in self.keys and r.slug not in deltas:
                self.add("R-COV-003", "hint", "shared-api", r.slug,
                         f"сценарий {r.slug}: ни один экран и блок со своим источником это состояние дельтой не "
                         f"описывает",
                         f"снять сценарий или описать состояние на экране — /screen-deep-dive {self.m.slug} "
                         f"{self.m.surface}")

    # -- R-MAT
    def maturity(self):
        for (kind, _), part in self.m.parts.items():
            if part.table is None:
                continue
            req = [c for c in part.form.required if c in part.table.columns]
            for r in part.recs:
                if not r.stable:
                    continue
                empty = []
                for c in req:
                    raw = (r.row.get(c) or "").strip()
                    if kind == "widgets" and c == "pages":          # «—» у зоны каркаса — значение
                        if not raw or L.PLACEHOLDER.match(raw.strip("`")):
                            empty.append(c)
                    elif L.is_empty(raw):
                        empty.append(c)
                if empty:
                    self.add("R-MAT-001", "error", kind, r.slug,
                             f"stable-запись с пустыми обязательными колонками: {', '.join(empty)}",
                             f"заполнить или вернуть запись в draft — {self.deep(kind + ':' + r.slug)}")
        for kind, section, col, target in LAYER_REFS:
            idx = self.m.index(target)
            for r in self.m.recs(kind, section):
                if not r.stable:
                    continue
                for ref in r.refs(col):
                    t = idx.get(ref)
                    if t is not None and t.status == "draft":
                        self.add("R-MAT-002", "hint", kind, f"{r.slug}#{col}",
                                 f"stable-запись ссылается на черновик {target}:{ref}",
                                 f"докопать черновик — {self.deep(target + ':' + ref)}")


def check_map(m):
    """Находки одной поверхности по правилам реестра (кроме R-SURF)."""
    return Checker(m).run()


def check_project(slug, repo, surfaces, only=None):
    """R-SURF: папки fsd/ против реестра surface.md (без only) и фронтовые поверхности без карты."""
    rep = F.Report()
    base = docpaths.project(slug, "fsd", repo=repo)
    folders = sorted(p.name for p in base.iterdir() if p.is_dir()) if base.is_dir() else []
    reg = {s.slug: s for s in surfaces}
    rel_surface = docpaths.rel(docpaths.project(slug, "surface.md", repo=repo), repo)
    if only is None:
        for name in folders:
            s = reg.get(name)
            path = docpaths.rel(base / name, repo)
            if s is None:
                rep.add("R-SURF-001", "error", surface=None, kind="surface", ref=name, path=path,
                        message=f"папки fsd/{name}/ нет в реестре поверхностей",
                        fix=f"завести поверхность — /project-deep-dive {slug}; или удалить папку")
            elif not s.app:
                where = {"landing": f"слой страницы site/{name}/", "site": f"слой страницы site/{name}/",
                         "bot": f"диалоги telegram-bot-flow/{name}/", "mobile": f"карта mobile/{name}/"}
                at = where.get(s.web_kind or s.type)
                kind = s.type + (f" рода {s.web_kind}" if s.web_kind else "")
                rep.add("R-SURF-002", "error", surface=None, kind="surface", ref=name, path=path,
                        message=f"у поверхности {name} ({kind}) FSD-карты нет"
                        + (f": на её месте — {at}" if at else ""),
                        fix=f"поправить тип или род — /project-deep-dive {slug}; или удалить папку fsd/{name}/")
    for s in surfaces:
        if s.app and (only is None or s.slug == only) and s.slug not in folders:
            rep.add("R-SURF-003", "hint", surface=s.slug, kind="surface", ref=s.slug, path=rel_surface,
                    message=f"у фронтовой поверхности {s.slug} карты нет: папки fsd/{s.slug}/ нет",
                    fix=f"начать карту — /fsd-deep-dive {slug} {s.slug}, когда готовы её слои-источники")
    return rep.items


def check(slug, repo=None, surface=None):
    """Все находки проекта (surface — одна поверхность): R-SURF и правила каждой карты."""
    surfaces = docpaths.surfaces(slug, repo)
    items = check_project(slug, repo, surfaces, only=surface)
    for s in surfaces:
        if s.app and (surface is None or s.slug == surface):
            m = Map(slug, s.slug, repo)
            if m.exists:
                items += check_map(m)
    return items


# ------------------------------------------------------------------ разбор карты

def describe(m):
    """Разбор карты поверхности: записи, их источники и поля сущностей — для `show` и читателей карты."""
    if not m.exists:
        return {"project": m.slug, "surface": m.surface, "folder": None, "note": "карты нет"}
    svc = Services(m.slug, m.repo)
    iface = m.lay.interface

    def status(r):
        return r.status

    ents = []
    for r in m.recs("entities"):
        src, fields, origin = r.value("source"), [], None
        if src and "/" in src and len(src.split("/")) == 3:
            p = svc.aggregate(*src.split("/"))
            origin = {"kind": "domain", "ref": src, "path": m.rel(p) if p else None}
            fields = properties(p) if p else []
        elif src:
            obj = iface.object_of(src)
            origin = {"kind": "data-item", "ref": src, "object": obj}
            fields = [{"name": a, "type": L.cell(x.get("type")), "required": L.cell(x.get("required"))}
                      for a, x in (m.lay.product.attributes(obj) if obj else {}).items()]
        ents.append({"slug": r.slug, "name": r.value("name"), "status": status(r), "source": origin, "fields": fields,
                     "exposes": r.refs("exposes"), "relations": r.refs("связи")})
    pages = []
    for r in m.recs("pages"):
        rec = m.lay.screens.get(r.value("screen") or "")
        fm = rec.fm if rec else {}
        form, roles = guard_of(r.row.get("guard"))
        pages.append({"slug": r.slug, "name": r.value("name"), "status": status(r), "screen": r.value("screen"),
                      "path": r.value("path"),
                      "guard": {"access": roles[0] if form == "word" else "roles" if roles else None, "roles":
                                roles if form in ("roles", "bare") else []},
                      "shell": _scalar(fm.get("shell")), "url_state": _list(fm.get("url-state")),
                      "params": fm.get("params") if isinstance(fm.get("params"), dict) else None,
                      "widgets": r.refs("widgets"), "features": r.refs("features"), "entities": r.refs("entities")})
    zone_of = {}
    for sh in m.recs(*SHELLS):
        for w in sh.refs("widgets"):
            zone_of.setdefault(w, []).append(sh.slug)
    return {
        "project": m.slug, "surface": m.surface, "folder": m.rel(m.folder),
        "entities": ents,
        "features": [{"slug": r.slug, "name": r.value("name"), "status": status(r), "story": r.value("story"),
                      "entities": r.refs("entities"), "exposes": r.refs("exposes"), "result": r.value("результат")}
                     for r in m.recs("features")],
        "pages": pages,
        "widgets": [{"slug": r.slug, "name": r.value("name"), "status": status(r), "block": r.value("block"),
                     "entities": r.refs("entities"), "features": r.refs("features"), "pages": r.refs("pages"),
                     "zone_of": zone_of.get(r.slug, [])} for r in m.recs("widgets")],
        "app": {"init": [{"slug": r.slug, "on_failure": r.value("при падении"), "status": status(r)}
                         for r in m.recs(*INIT)],
                "providers": [{"slug": r.slug, "gives": r.value("раздаёт"), "status": status(r)}
                              for r in m.recs("app", "Providers")],
                "shells": [{"slug": r.slug, "shell": r.value("shell"), "widgets": r.refs("widgets"),
                            "status": status(r)} for r in m.recs(*SHELLS)]},
        "shared_ui": [{"slug": r.slug, "ui_type": r.value("ui-type"), "status": status(r)}
                      for r in m.recs("shared-ui")],
        "shared_api": [{"slug": r.slug, "state": r.value("состояние"), "status": status(r)}
                       for r in m.recs(*SCENARIOS)],
        "shared_lib": {"locales": [{"locale": r.slug, "role": r.value("роль"), "status": status(r)}
                                   for r in m.recs(*I18N)],
                       "items": [{"slug": r.slug, "status": status(r)} for r in m.recs("shared-lib", "Состав")]},
    }


def print_show(d, out=None):
    out = out or sys.stdout
    if d.get("folder") is None:
        print(f"{d['surface']}: {d['note']}", file=out)
        return
    print(f"{d['surface']} — {d['folder']}", file=out)
    print("  страницы", file=out)
    for p in d["pages"]:
        g = p["guard"]
        guard = f"[{', '.join(g['roles'])}]" if g["roles"] else (g["access"] or "—")
        print(f"    {p['slug']:<18} {p['path'] or '—':<16} {guard:<22} каркас {p['shell'] or '—'}  {p['status']}",
              file=out)
    print("  сущности", file=out)
    for e in d["entities"]:
        src = e["source"] or {}
        where = f"агрегат {src.get('ref')}" if src.get("kind") == "domain" else \
            f"объект оперирования {src.get('ref')} → объект {src.get('object') or '—'}"
        names = ", ".join(f["name"] for f in e["fields"]) or "—"
        print(f"    {e['slug']:<18} {where}; поля: {names}; exposes: {', '.join(e['exposes']) or '—'}", file=out)
    print("  фичи", file=out)
    for f in d["features"]:
        print(f"    {f['slug']:<18} история {f['story'] or '—'}; exposes: {', '.join(f['exposes']) or '—'}",
              file=out)
    for w in d["widgets"]:
        where = f"зона каркаса {', '.join(w['zone_of'])}" if w["zone_of"] else \
            f"страницы {', '.join(w['pages']) or '—'}"
        print(f"  виджет {w['slug']} — {where}", file=out)
    for sh in d["app"]["shells"]:
        print(f"  каркас {sh['slug']} → {sh['shell']}: {', '.join(sh['widgets']) or '—'}", file=out)
    print("  общий UI: " + ", ".join(f"{u['slug']} ({u['ui_type']})" for u in d["shared_ui"]), file=out)
    print("  сценарии данных: " + ", ".join(s["slug"] for s in d["shared_api"]), file=out)
    print("  локали: " + ", ".join(f"{x['locale']} ({x['role']})" for x in d["shared_lib"]["locales"]), file=out)


# ------------------------------------------------------------------ вызов

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--selftest" in argv:
        return _selftest()
    ap = docpaths.parser("fsd", __doc__, commands=("check", "show"), surface="optional", accept=lambda s: s.app)
    call = docpaths.parse(ap, argv)
    try:
        if call.command == "check":
            items = check(call.slug, call.repo, call.surface)
            F.print_findings(items, as_json=call.json)
            return F.exit_code(items)
        maps = [Map(call.slug, s.slug, call.repo) for s in call.surfaces
                if s.app and (call.surface is None or s.slug == call.surface)]
        out = [describe(m) for m in maps]
        if call.json:
            print(json.dumps(out, ensure_ascii=False, indent=1))
        elif not out:
            print(f"у проекта {call.slug} нет фронтовых поверхностей (web рода app, admin, desktop, embed)")
        for d in out if not call.json else []:
            print_show(d)
        return F.EXIT_OK
    except (F.ToolError, docpaths.DocPathError, RuntimeError, OSError) as e:
        print(f"fsd: {e}", file=sys.stderr)
        return F.EXIT_USAGE


# ------------------------------------------------------------------ самопроверка

# фикстура cabinet-fsd-defects: посев на правило — (правило, тяжесть, ref находки); других находок нет
EXPECT_DEFECTS = [
    ("R-SURF-001", "error", "archive"), ("R-SURF-002", "error", "promo"), ("R-SURF-003", "hint", "admin"),
    ("R-XSURF-001", "error", "approval#source"), ("R-SRC-001", "error", "mark-measured#story"),
    ("R-STRUCT-001", "error", "widgets"), ("R-STRUCT-002", "warning", "entities#поля"),
    ("R-STRUCT-003", "hint", "shared-api"), ("R-STRUCT-004", "error", "button"),
    ("R-STRUCT-005", "error", "routing#status"), ("R-STRUCT-006", "error", "plan-dashboard#guard"),
    ("R-SRC-001", "error", "rqn#screen"), ("R-SRC-001", "error", "schedule-visit#story"),
    ("R-SRC-001", "error", "request#source"), ("R-SRC-002", "error", "requests-list#path"),
    ("R-SRC-002", "error", "request-card#path"), ("R-SRC-003", "error", "requests-list#guard"),
    ("R-SRC-004", "error", "form-field#ui-type"), ("R-SRC-005", "error", "plan#source"),
    ("R-SRC-006", "error", "create-request#exposes"), ("R-SRC-007", "error", "request#exposes"),
    ("R-SRC-008", "warning", "service-shell"), ("R-SRC-009", "error", "error"), ("R-SRC-010", "error", "en"),
    ("R-REF-001", "error", "plan#связи"), ("R-REF-002", "error", "schedule-visit#entities"),
    ("R-REF-003", "warning", "request-details"), ("R-REF-004", "warning", "app-navigation"),
    ("R-MIRROR-001", "error", "app-header#pages"),
    ("R-SEM-001", "warning", "request-card#path"), ("R-SEM-002", "warning", "empty-state#description"),
    ("R-SEM-004", "warning", "shared-lib#Строки"), ("R-SEM-005", "warning", "observability#при падении"),
    ("R-COV-001", "hint", "request-new"), ("R-COV-002", "warning", "error-load"), ("R-COV-003", "hint", "partial-few"),
    ("R-MAT-001", "error", "text-input"), ("R-MAT-002", "hint", "rqn#features"),
]


def _selftest():
    import shutil
    import subprocess
    import tempfile
    ok = True

    def check_(msg, cond):
        nonlocal ok
        ok = ok and bool(cond)
        print(("OK   " if cond else "FAIL ") + msg)

    fs = forms()
    pages = fs["pages"].tables[0]
    check_("формы: восемь kind, колонки страниц — из формы", set(fs) == set(KINDS) and pages.columns ==
           ("slug", "name", "description", "screen", "path", "guard", "widgets", "features", "entities", "status"))
    check_("формы: обязательные колонки по «обяз.», exposes — колонка, которой может не быть",
           {"path", "guard", "screen"} <= set(pages.required) and "widgets" not in pages.required and
           fs["entities"].tables[0].optional_columns == {"exposes"} and fs["features"].tables[0].optional_columns ==
           {"exposes"} and "pages" in fs["widgets"].tables[0].required)
    sections = {k: [t.section for t in fs[k].tables] for k in ("app", "shared-api", "shared-lib")}
    check_("формы: разделы данных app, shared-api, shared-lib; «Каркасы» необязателен",
           sections == {"app": ["Init-последовательность", "Providers", "Каркасы"], "shared-api": ["Сценарии данных"],
                        "shared-lib": ["i18n", "Состав"]} and
           [t.optional for t in fs["app"].tables] == [False, False, True])
    check_("формы: проза вне данных — критерии, «Что … НЕ», «Колонки», «Поля и форма на проводе»",
           {"Критерии page", "Что page НЕ", "Тест-критерий", "Колонки"} <= set(fs["pages"].prose) and
           "Поля и форма на проводе" in fs["entities"].prose and "Контракт данных" in fs["shared-api"].prose)
    used = [(k, s, c) for k, s, c, _ in LAYER_REFS] + [
        ("features", None, "story"), ("pages", None, "screen"), ("pages", None, "path"), ("pages", None, "guard"),
        ("widgets", None, "block"), ("widgets", None, "pages"), ("entities", None, "source"),
        ("entities", None, "exposes"), ("features", None, "exposes"), ("shared-ui", None, "ui-type"),
        ("app", "Каркасы", "shell"), ("app", "Init-последовательность", "при падении"),
        ("shared-lib", "i18n", "роль"), ("shared-api", "Сценарии данных", "состояние")]
    cols = {(k, t.section): t.columns for k in KINDS for t in fs[k].tables}
    check_("формы: колонки и разделы, по которым идут правила, есть в формах",
           all(c in cols.get((k, s), ()) for k, s, c in used))
    tmpl = load_form("shared-api")
    rows = [L.cell(r.get("slug")) for t in L.tables(L.Md(docpaths.template("fsd", "_template", "shared-api.md")).body)
            if "состояние" in t.columns for r in t.rows]
    check_("форма shared-api: строки-образцы — empty, populated и пять состояний по дельте",
           tmpl.tables and [x for x in rows if x] == list(ALWAYS + BY_DELTA))
    check_("охрана: массив, голое слово, слово доступа, пусто",
           guard_of("[`manager`, `surveyor`]") == ("roles", ["manager", "surveyor"]) and
           guard_of("`` [`manager`] ``") == ("roles", ["manager"]) and guard_of("`manager`") == ("bare", ["manager"])
           and guard_of("`public`") == ("word", ["public"]) and guard_of("—") == ("empty", []))
    check_("ячейки: исполнительная сторона и облик",
           EXECUTOR.search("src/pages/requests/$id.tsx") and EXECUTOR.search("GET /requests") and
           not EXECUTOR.search("requests.list-requests") and LOOK.search("отступ 24px") and LOOK.search("#2563eb")
           and not LOOK.search("60 заявок, 40 замеров"))
    kbpaths.use("tests")
    import fixture_project
    with fixture_project.built("cabinet-fsd") as fx:
        items = check(fx.slug, fx.root)
        seen = "; ".join(f"{f.rule} {f.ref} {f.message}" for f in items[:4])
        check_("cabinet-fsd: чистая карта — 0 находок" + (f" (есть: {seen})" if items else ""), not items)
        with tempfile.TemporaryDirectory(prefix="ddd-fsd-cwd-") as cwd:
            r = subprocess.run([sys.executable, str(HERE / "fsd.py"), "check", fx.slug, "office", "--repo",
                                str(fx.root), "--json"], cwd=cwd, capture_output=True, text=True)
        check_("fsd check --json из чужой рабочей папки с --repo — код 0, строк нет",
               r.returncode == 0 and not r.stdout.strip())
        d = describe(Map(fx.slug, "office", fx.root))
        pg = {p["slug"]: p for p in d["pages"]}
        en = {e["slug"]: e for e in d["entities"]}
        check_("show: страница — путь, охрана, каркас и состояние в адресе экрана",
               pg["request-card"]["path"] == "/requests/:id" and pg["request-card"]["guard"]["roles"] ==
               ["manager", "surveyor"] and pg["requests-list"]["url_state"] == ["filters", "sort", "page"] and
               pg["not-found"]["guard"]["access"] == "authenticated" and pg["plan-dashboard"]["shell"] == "app-shell")
        check_("show: поля сущности — у источника: Properties агрегата и атрибуты объекта, с которым связан объект "
               "оперирования",
               en["request"]["source"]["kind"] == "domain" and [f["name"] for f in en["request"]["fields"]][:3] ==
               ["ID", "Number", "Client"] and en["plan"]["source"]["object"] == "plan" and
               [f["name"] for f in en["plan"]["fields"]] == ["month", "target", "done"] and
               en["request"]["exposes"] == ["requests.list-requests", "requests.get-request"])
        with tempfile.TemporaryDirectory(prefix="ddd-fsd-") as td:
            root = Path(td) / "r"
            shutil.copytree(fx.root, root)
            base = root / "docs" / "projects" / fx.slug / "fsd" / "office"

            def edit(name, old, new):
                p = base / name
                text = p.read_text(encoding="utf-8")
                assert old in text, (name, old)
                p.write_text(text.replace(old, new), encoding="utf-8")

            edit("entities.md", "`requests/intake/Request`", "`crm/intake/Request`")
            edit("entities.md", "| source | exposes | связи |", "| source | связи |")
            edit("entities.md", "|---|---|---|---|---|---|---|", "|---|---|---|---|---|---|")
            edit("entities.md", " | [`requests.list-requests`, `requests.get-request`] |", " |")
            edit("entities.md", "| `plan` | — |", "| `plan` |")
            app = (base / "app.md").read_text(encoding="utf-8")
            (base / "app.md").write_text(app[:app.index("## Каркасы")], encoding="utf-8")
            got = check(fx.slug, root, "office")
            src = [f for f in got if f.rule == "R-SRC-001"]
            check_("перенос контекста: адрес агрегата называет сервис, где лежит его файл",
                   len(src) == 1 and "requests/intake/Request" in src[0].message)
            check_("необязательные части формы: без exposes и «Каркасов» — не R-STRUCT-001",
                   not [f for f in got if f.rule == "R-STRUCT-001"])
            check_("без «Каркасов»: каркас экранов — R-SRC-008, зоны — R-REF-003",
                   {(f.rule, f.ref) for f in got if f.rule in ("R-SRC-008", "R-REF-003")} ==
                   {("R-SRC-008", "app-shell"), ("R-REF-003", "app-header"), ("R-REF-003", "app-navigation")})
    with fixture_project.built("cabinet") as fx:
        items = check(fx.slug, fx.root, "office")
        check_("cabinet без карты: подсказка R-SURF-003, код 0",
               [(f.rule, f.severity) for f in items] == [("R-SURF-003", "hint")] and F.exit_code(items) == 0)
    with fixture_project.built("cabinet-fsd-defects") as fx:
        items = check(fx.slug, fx.root)
        got = [(f.rule, f.severity, f.ref) for f in items]
        for want in EXPECT_DEFECTS:
            check_(f"дефекты: {want[0]} {want[1]} — {want[2]}", want in got)
        extra = [g for g in got if g not in EXPECT_DEFECTS]
        check_(f"дефекты: лишних находок нет ({len(got)} из {len(EXPECT_DEFECTS)})"
               + (f": {'; '.join(' '.join(g) for g in extra[:6])}" if extra else ""),
               not extra and len(got) == len(EXPECT_DEFECTS))
    print("fsd selftest:", "OK" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
