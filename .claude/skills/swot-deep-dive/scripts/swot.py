#!/usr/bin/env python3
"""swot.py — утилита скилла swot-deep-dive: машинная проверка анализа LinkedSWOT, его подготовки к сессии и файлов
общего контекста рядом с ним, сборка его читаемого вида swot.md, создание нового анализа, адреса элементов анализа,
PDF подготовки и самопроверка.

Анализ — docs/swot/<analysis>/swot.yaml по схеме schemas/swot.schema.json скилла; рядом — swot.md, его собирает build,
и файлы общего контекста приложения: swot.comments.yaml, swot.changes.yaml, swot.marks.yaml и
swot.findings.yaml (.claude/rules/method-layers.md §4). Подготовка к сессии —
.claude/skills/entrypoint/state/swot/<analysis>/prep.yaml по схеме schemas/prep.schema.json, у примера и у анализа
вне docs/swot/ — рядом с анализом; если она есть, check проверяет её вместе с анализом (SWOT-P01).

Запуск — Python окружения скилла (ставит scripts/install.sh) и всегда с -I: файлы анализов — данные, а не код.
  ~/.cache/swot-deep-dive/venv/bin/python -I .claude/skills/swot-deep-dive/scripts/swot.py <команда> …

  check [ANALYSIS…] [--json] [--today YYYY-MM-DD] [--repo PATH]
                                             схема, машинные правила, подготовка к сессии и общая проверка файлов
                                             общего контекста; без ANALYSIS — все docs/swot/*/swot.yaml; --today —
                                             «сегодня» для срока пересмотра, по умолчанию текущая дата
  build [ANALYSIS…] [--repo PATH]            собрать swot.md рядом со swot.yaml; без ANALYSIS — все анализы
  new NAME [--object …] [--decision …] [--horizon …] [--owner …] [--repo PATH]
                                             создать docs/swot/<slug>/swot.yaml с рамкой и пустыми областями и
                                             собрать swot.md
  index [ANALYSIS…] [--json] [--repo PATH]   адреса элементов анализа по канону слоёв методов: анализ целиком и его
                                             статус, факторы, ставки, подготовка; записи, на которые анализ
                                             ссылается, и ставки соседних анализов на его факторы; --json — по
                                             анализам, ключ — путь папки анализа от корня репозитория
                                             (docs/swot/<analysis>), как у sim.py; swot.yaml не читается или не
                                             проходит схему — у анализа адресов нет, причина — в stderr, код 1
  rules [--json]                             реестр машинных правил: код, тяжесть, тяжесть у закрытого анализа,
                                             признак «решением не закрывают», что проверяет и источник — правила
                                             слоя и коды CTX-… общей проверки; другого списка кодов нет
  prep-pdf ANALYSIS [--for facilitator|participants] [--out PATH] [--html] [--repo PATH]
                                             PDF из prep.yaml (headless Chromium): ведущему — всё и заготовка доски;
                                             участникам — рассылка заранее: когда, зачем, кто, план, памятка; без
                                             участников или вопросов PDF нет при любом статусе подготовки
  selftest, --selftest                       check, build, new, index и rules на фикстурах scripts/fixtures/,
                                             подготовка к сессии и пример examples/clinic/; каждый код реестра
                                             должен найтись в фикстурах или в случаях на их копии

ANALYSIS — slug папки docs/swot/<slug>/, путь к папке анализа или к swot.yaml; у prep-pdf — slug папки
state/swot/<slug>/ оркестратора, путь к prep.yaml или к его папке. Корень репозитория — --repo, иначе репозиторий,
в котором лежит скилл. Соседние анализы — папки рядом с папкой анализа. Записи слоёв стратегии (docs/business/,
docs/ajtbd/) и связи Карты гипотез (её карты в docs/hypothesis-map/) сверяются у анализов слоя docs/swot/.

Анализ, подготовку, соседние анализы и карты Карты гипотез утилита читает строго — общей функцией модуля
../../method-context/: повтор ключа, цикл и бомба псевдонимов — файл не прочитан, якоря и << разрешены. Такой анализ —
одна ошибка SWOT-S01, и рядом с файлами общего контекста; build отказывает, у index адресов нет, а доска в PDF — без
карточек. Такая подготовка — ошибка SWOT-P01, и prep-pdf её не печатает; ошибка подготовки анализу не мешает, ошибка
анализа — подготовке. Сосед или карта Карты гипотез, которые не читаются, находок анализу не дают: их ошибку
называет их проверка, а build говорит, чьих связей в swot.md нет.

Файлы общего контекста проверяет общая проверка методов ../../method-context/scripts/context.py по адресам
анализа из index — коды CTX-…, их реестр — context.py rules. У закрытого анализа утилита сверяет и файлы меток
соседних анализов: открытая метка на его элементе там и файл меток, который не читается или не проходит схему, —
CTX-K04. Предупреждения и подсказки утилиты, которые человек решил в файле находок («принята» или «ложная»; audit:
swot.py, lens: check), check не показывает и не считает, а называет их число строкой; на ошибке и на правиле, которое
решением не закрывают (rules), решение не действует — рядом CTX-A02.

Коды выхода: 0 — без ошибок (предупреждения и подсказки не мешают); 1 — есть находки error, swot.yaml или prep.yaml
не читается или не проходит схему, у prep-pdf — в подготовке нет участников или вопросов, у index — у анализа нет
адресов, самопроверка нашла расхождения; 2 — ошибка вызова или окружения (нет анализа или prep.yaml, --today не
дата, нет PyYAML и jsonschema, нет Chromium).
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
SKILLS = SKILL.parent
REPO = SKILL.parents[2]
SCHEMAS = SKILL / "schemas"
PREP_ASSETS = HERE / "prep"
FIXTURES = HERE / "fixtures"
EXAMPLES = SKILL / "examples"
DOCS_SWOT = Path("docs") / "swot"
DOCS_HM = Path("docs") / "hypothesis-map"
STATE_SWOT = Path(".claude") / "skills" / "entrypoint" / "state" / "swot"
SKILL_OUT = Path(".claude") / "skills" / "swot-deep-dive" / "out"
SWOT_HOME = Path(os.environ.get("SWOT_HOME") or (Path.home() / ".cache" / "swot-deep-dive"))
VENV_PY = SWOT_HOME / "venv" / "bin" / "python"
VENVS = (
    VENV_PY,
    *(Path(os.environ[v]).expanduser() / "venv" / "bin" / "python"
      for v in ("METHOD_HOME", "SWOT_HOME", "XPM_HOME", "HM_HOME", "INTERFACE_HOME", "DDD_HOME")
      if os.environ.get(v)),
    *(Path.home() / ".cache" / name / "venv" / "bin" / "python"
      for name in ("method-context", "swot-deep-dive", "xpm-deep-dive", "hypothesis-map-deep-dive",
                   "interface-deep-dive", "design-deep-dive")),
)
EXIT_OK, EXIT_FINDINGS, EXIT_USAGE = 0, 1, 2


def _venv_ready(py: Path) -> bool:
    return py.is_file() and os.access(py, os.X_OK) and subprocess.run(
        [str(py), "-I", "-c", "import yaml, jsonschema"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    ).returncode == 0


def _reexec():
    """Без PyYAML и jsonschema — перезапуск в общем Python окружения утилит (с -I), если оно есть."""
    try:
        import jsonschema  # noqa: F401
        import yaml  # noqa: F401
        return
    except ImportError:
        pass
    if os.environ.get("SWOT_NOVENV") != "1":
        seen = set()
        for py in VENVS:
            key = str(py)
            if key in seen:
                continue
            seen.add(key)
            if _venv_ready(py):
                os.environ["SWOT_NOVENV"] = "1"
                os.execv(str(py), [str(py), "-I", str(Path(__file__).resolve()), *sys.argv[1:]])
    sys.stderr.write("swot.py: нет PyYAML и jsonschema — поставьте окружение: "
                     ".claude/skills/swot-deep-dive/scripts/install.sh\n")
    sys.exit(EXIT_USAGE)


_reexec()
import yaml  # noqa: E402
from jsonschema import Draft202012Validator  # noqa: E402

sys.path.insert(0, str(SKILLS / "method-context" / "scripts"))
import context as ctx  # noqa: E402 — файлы общего контекста: одна проверка на четыре утилиты методов


class UsageError(Exception):
    """Ошибка вызова или окружения — код выхода 2."""


# ------------------------------------------------------------------ правила и слова

CANON = "method-layers.md"      # .claude/rules/method-layers.md — канон слоёв методов в источниках правил


class Rule(NamedTuple):
    severity: str          # тяжесть
    checks: str            # что проверяет
    source: str            # источник
    act: bool = False      # решением не закрывают: находку закрывает действие (канон слоёв методов §4)


ACT = True
# код: (тяжесть, что проверяет, источник[, ACT]) — единственный реестр машинных правил слоя, печатает его rules;
# источники названы как в references/audit-rules.md: «книга, с. N», «БЗ: файл» — база знаний метода, правило слоя — его
# каноном; ACT — находку решением не закрывают (audit-rules.md, «Что решением не закрывают»)
RULES = {code: Rule(*row) for code, row in {
    "SWOT-S01": ("error", "swot.yaml читается как YAML, и строго — ключ не повторяется, у псевдонимов нет цикла и "
                          "бомбы, — и проходит схему swot.schema.json; ошибки схемы на номерах карточек, адресах и "
                          "ролях связей идут кодами C01, C04, C05 и C13",
                 "правило слоя: docs/swot/README.md"),
    "SWOT-S02": ("warning", "рамка: объект, решение, горизонт, кто решает, связь с проблемой бизнеса — за каждое "
                            "пустое поле; у закрытого анализа — ещё подтверждение владельца (analysis.claim)",
                 "БЗ: process.md, шаг 1; БЗ: standard.md", ACT),
    "SWOT-S03": ("warning", "у прогноза есть ожидание (expect) и условие проверки (check)", "БЗ: factors.md", ACT),
    "SWOT-S04": ("info", "у фактора есть основание (basis) с источником (basis.source)", "БЗ: factors.md"),
    "SWOT-S05": ("info", "формулировка со статусом «допущение» ждёт подтверждения владельца — находка на поле "
                         "элемента: рамка, пересмотр, заметки о порядке, карточка, её связи, фильтр и решение",
                 f"{CANON} §3; CLAUDE.md §3", ACT),
    "SWOT-S06": ("info", "назван следующий пересмотр: дата (review.at) или события, по которым анализ пересматривают "
                         "раньше срока (review.signals)",
                 "БЗ: standard.md, вопрос 10 готовности; references/review.md", ACT),
    "SWOT-S07": ("warning", "срок пересмотра (review.at) не прошёл; «сегодня» — --today, по умолчанию текущая дата",
                 "БЗ: review-cycle.md; references/review.md", ACT),
    "SWOT-C01": ("error", "номер карточки — по области: СИ- у сильных, СЛ- у слабых, Т- у трендов, У- у угроз, "
                          "СТ- у ставок", "БЗ: standard.md"),
    "SWOT-C02": ("error", "номер не повторяется: у каждой карточки свой, у выделенной — не номер исходной (from); пара "
                          "«фактор — ставка» в связях ставки одна", f"БЗ: standard.md; {CANON} §1"),
    "SWOT-C03": ("warning", "номер не переиспользуется: по истории git файла (до 200 версий) снятый номер не выдан "
                            "карточке с другим текстом — эвристика по словам текста", f"БЗ: standard.md; {CANON} §1"),
    "SWOT-C04": ("error", "связь ставки ведёт на фактор, который есть: номер этого анализа или адрес "
                          "swot:factor:<анализ>/<номер> соседнего", "БЗ: standard.md"),
    "SWOT-C05": ("error", "роль связи — из словаря метода: позволяет, ограничивает, делает своевременным, требует "
                          "защитить", "БЗ: standard.md"),
    "SWOT-C06": ("warning", "у связи есть пояснение why: у связи ставки, проверки фильтром, связи рамки с проблемой "
                            "бизнеса и источника фактора", f"БЗ: standard.md; {CANON} §2", ACT),
    "SWOT-C07": ("error", "у готовой ставки — хотя бы одна внутренняя и одна внешняя опора; переносят только "
                          "готовую", "БЗ: standard.md, bets.md"),
    "SWOT-C08": ("error", "у ставки есть факторы", "БЗ: README.md, standard.md"),
    "SWOT-C09": ("warning", "у кандидата с одной стороной назван пробел (missing)", "БЗ: standard.md, bets.md", ACT),
    "SWOT-C10": ("error", "решение полно: отложить — с причиной и условием возврата (return-when), отказаться — с "
                          "причиной", "БЗ: bets.md, process.md"),
    "SWOT-C11": ("info", "у ставки есть решение (decision.kind)", "книга, с. 239; БЗ: process.md", ACT),
    "SWOT-C12": ("warning", "у фактора без ставок есть объяснение в note; ставки соседних анализов по адресу "
                            "считаются", "БЗ: standard.md, process.md", ACT),
    "SWOT-C13": ("error", "адрес записи слоя стратегии — по форме и ведёт на запись, которая есть: business:* и "
                          "ajtbd:*, у профиля — строка раздела «Миссия, ценности и принципы»; строка-образец шаблона "
                          "с заглушкой <…> — не запись, черновик с <уточнить> — запись; у источника фактора — только "
                          "business:<вид>:<slug> и ajtbd:<вид>:<slug>; у анализа вне docs/swot/ — одна подсказка "
                          "(info) «не сверялись»", f"{CANON} §1–2; правило слоя: docs/swot/README.md"),
    "SWOT-C14": ("warning", "переносимая ставка не «спорит» с проверкой фильтра через ценности, или в причине решения "
                            "(decision.reason) сказано, почему её переносят вопреки проверке, и причину подтвердил "
                            "бизнес — decision.claim: подтверждено, не агентом",
                 f"книга, с. 237, 241; {CANON} §3; правило слоя: docs/swot/README.md", ACT),
    "SWOT-C15": ("error", "заметка о порядке называет карточки своей области, которые есть", "БЗ: standard.md"),
    "SWOT-C16": ("info", "перенесённую ставку раскрывает цель или гипотеза Карты гипотез родом «источник»",
                 "БЗ: standard.md; книга, с. 238", ACT),
    "SWOT-C17": ("warning", "связи Карты гипотез ведут на номера анализа, которые есть", f"{CANON} §1", ACT),
    "SWOT-C18": ("warning", "у переносимой ставки фильтр через ценности применён — хотя бы одна проверка; миссии и "
                            "ценностей в профиле нет — проверка с ref «—» и вопросом владельцу",
                 "книга, с. 237, 241", ACT),
    "SWOT-F01": ("warning", "swot.md собран из текущего swot.yaml и текущих связей снаружи",
                 "правило слоя: docs/swot/README.md", ACT),
    "SWOT-P01": ("error", "подготовка к сессии (prep.yaml), если она есть, читается как YAML, и строго, и проходит "
                          "схему prep.schema.json; analysis — этот анализ; у статуса «готова» и «проведена» есть "
                          "время, участники и вопросы, дата — настоящая", f"{CANON} §4; правило слоя: "
                                                                          "docs/swot/README.md"),
}.items()}
# тяжесть у анализа stable — для правил, которые строже к закрытому анализу
STABLE_SEVERITY = {"SWOT-S02": "error", "SWOT-S04": "warning", "SWOT-S05": "warning", "SWOT-S06": "error",
                   "SWOT-C06": "error", "SWOT-C11": "error", "SWOT-C16": "error"}
# тяжесть у анализа вне docs/swot/ (пример скилла, копия): адреса слоёв стратегии там не сверить — одна находка «не
# сверялись» вместо ошибок на каждой ссылке
OUTSIDE_SEVERITY = {"SWOT-C13": "info"}
ACTS = frozenset(code for code, r in RULES.items() if r.act)    # решением не закрывают — в решения общей проверки
# CTX-… — у общей проверки, у всех act: её находки утилита добавляет после решений
CTX_RULES = {k: Rule(r.severity, r.checks, f"{CANON} {r.canon}", r.act) for k, r in ctx.RULES.items()}
ALL_RULES = {**RULES, **CTX_RULES}
SEV_ORDER = {"error": 0, "warning": 1, "info": 2}
SEV_WORD = {"error": "ошибка", "warning": "предупреждение", "info": "к сведению"}
TOOL = "swot.py"            # audit решения человека по машинной находке в файле находок (method-layers.md §4)
INDEX_WORD = {"map": "анализ целиком", "factor": "фактор", "bet": "ставка", "prep": "подготовка к сессии"}

AREAS = ("strengths", "weaknesses", "trends", "threats")
CARDS = AREAS + ("bets",)
PREFIX = {"strengths": "СИ", "weaknesses": "СЛ", "trends": "Т", "threats": "У", "bets": "СТ"}
AREA_OF_PREFIX = {v: k for k, v in PREFIX.items()}
AREA_WORD = {"strengths": "Сильные стороны", "weaknesses": "Слабые стороны", "trends": "Тренды", "threats": "Угрозы",
             "bets": "Ставки"}
AREA_IN = {"strengths": "сильных сторонах", "weaknesses": "слабых сторонах", "trends": "трендах",
           "threats": "угрозах", "bets": "ставках"}
AREA_GEN = {"strengths": "сильной стороны", "weaknesses": "слабой стороны", "trends": "тренда", "threats": "угрозы",
            "bets": "ставки"}
CARD_WORD = {"strengths": "сильная сторона", "weaknesses": "слабая сторона", "trends": "тренд", "threats": "угроза",
             "bets": "ставка"}
INTERNAL, EXTERNAL = ("strengths", "weaknesses"), ("trends", "threats")
ROLES = ("позволяет", "ограничивает", "делает своевременным", "требует защитить")
DECISIONS = ("перенести", "исследовать", "отложить", "отказаться")
VERDICTS = ("совпадает", "спорит", "не ясно")
STATUS = {"draft": "в работе", "stable": "закрыт"}
FOCUS = {"analysis": "рамка", "strengths": "сильные стороны", "weaknesses": "слабые стороны", "trends": "тренды",
         "threats": "угрозы", "order-notes": "порядок", "bets": "ставки", "filter": "фильтр через ценности",
         "decision": "решения"}
PREP_AREA = {"strengths": "Сильные стороны", "weaknesses": "Слабые стороны", "trends": "Тренды", "threats": "Угрозы",
             "bets": "Ставки", "filter": "Фильтр через ценности"}
FILTER_KIND = {"миссия": "миссия", "ценность": "ценность", "принцип": "принцип — красная линия",
               "видение": "видение лидера"}
SESSION_ROLE = {"владелец": "владелец стратегии", "эксперт": "эксперт", "участник": "участник"}
# Условие в корне prep.schema.json (then): у «готова» и «проведена» есть участники и вопросы. Без них не собрать и PDF —
# при любом статусе. Ключи — из then, слова — здесь: чего нет, как исправить, что без этого не видно.
READY_PART = {"participants": ("участников", "добавьте участников", {"готова": "кого звать", "проведена": "кто был"}),
              "areas": ("вопросов", "добавьте область с вопросами",
                        {"готова": "о чём спрашивать", "проведена": "о чём спрашивали"})}
READY_WHY = {"готова": "с подготовкой идут на встречу", "проведена": "встреча прошла"}
AT_HINT = "дата и время по RFC 3339 в кавычках: \"2026-11-29T14:05:00+03:00\""
PROTOCOL = (("assumption", "ключевое предположение"), ("objection", "сильнейшее возражение"),
            ("alternative", "альтернатива"), ("learn", "что узнать до решения"))
HISTORY_LIMIT = 200          # сколько версий файла в git смотрит проверка переиспользования номеров

TRANSLIT = {"а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ж": "zh", "з": "z", "и": "i",
            "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
            "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch", "ъ": "", "ы": "y", "ь": "",
            "э": "e", "ю": "yu", "я": "ya"}
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CARD_ID = re.compile(r"^(СИ|СЛ|Т|У|СТ)-([1-9][0-9]*)$")
FACTOR_ID = re.compile(r"^(СИ|СЛ|Т|У)-[1-9][0-9]*$")
ADDR_FACTOR = re.compile(r"^swot:factor:([a-z0-9]+(?:-[a-z0-9]+)*)/((?:СИ|СЛ|Т|У)-[1-9][0-9]*)$")
ADDR_SWOT = re.compile(r"^swot:(factor|bet):([a-z0-9]+(?:-[a-z0-9]+)*)/(\S+)$")
ADDR_LAYER = re.compile(r"^(business|ajtbd):([a-z][a-z0-9-]*):([a-z0-9]+(?:-[a-z0-9]+)*)$")
# строка-образец шаблона слоя — хоть одна ячейка заглушка <что записать>, как у нетронутой строки mission профиля
# бизнеса; ссылка в угловых скобках (<https://…>) — не заглушка, а <уточнить> — заглушка черновика настоящей записи
# (docs/business/README.md § Форма ячеек): так же строки слоя читает hm.py
SAMPLE_CELL = re.compile(r"^<[^<>]+>$")
AUTOLINK = re.compile(r"^<(?:[A-Za-z][A-Za-z0-9+.-]{1,31}:[^\s<>]*|[^\s<>@]+@[^\s<>@]+)>$")   # ссылка <https://…>
DRAFT_MARK = "<уточнить>"
CELL_BORDER = re.compile(r"(?<!\\)\|")                  # граница ячеек таблицы слоя: «|», но не «\|» внутри ячейки
ISO_DAY = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
MD_HASH = re.compile(r"Хэш swot\.yaml: sha256:([0-9a-f]{64})")
MD_EXT = re.compile(r"связи снаружи: sha256:([0-9a-f]{64})")
GIT_ENV_DROP = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
                "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE")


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


def empty(x) -> bool:
    if isinstance(x, list):
        return not texts(x)
    return not txt(x)


def plural(n, one, few, many):
    k = abs(n) % 100
    if 10 < k < 20:
        return many
    k %= 10
    return one if k == 1 else few if 2 <= k <= 4 else many


def times(n) -> str:
    return f"{n} {plural(n, 'раз', 'раза', 'раз')}"


def short(s, n=70):
    s = txt(s).strip("«»\"' ")
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def norm(s) -> str:
    return re.sub(r"\s+", " ", txt(s).lower().replace("ё", "е")).strip(" .,;:!?«»\"'")


def words(s) -> set[str]:
    return set(re.findall(r"[0-9a-zа-я]+", norm(s)))


def as_day(x) -> datetime.date | None:
    """День календаря из строки YYYY-MM-DD или из даты, которую YAML прочёл без кавычек; иначе None."""
    if isinstance(x, datetime.datetime):
        return x.date()
    if isinstance(x, datetime.date):
        return x
    if isinstance(x, str) and ISO_DAY.match(x.strip()):
        try:
            return datetime.date.fromisoformat(x.strip())
        except ValueError:
            return None
    return None


def given(x) -> bool:
    """Поле записано: значение есть и не пустой список или словарь (форму значения сверяет схема)."""
    return x is not None and x != [] and x != {}


def review_named(frame: dict) -> bool:
    """Следующий пересмотр назван: у analysis.review есть дата или хотя бы одно событие с текстом — как в swot.md."""
    rv = as_dict(frame.get("review"))
    return given(rv.get("at")) or bool(texts(rv.get("signals")))


def load_yaml(path: Path):
    """→ (данные, None) или (None, что не так и как исправить). Читает строго, общей функцией модуля (README
    method-context, «Строгое чтение своих файлов»): повтор ключа, цикл и бомба псевдонимов — файл не прочитан, иначе
    последний ключ молча затёр бы остальные, а цикл оборвал бы проверку."""
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return None, "не в UTF-8 — пересохраните файл в UTF-8"
    except OSError as e:
        return None, f"не читается: {e.strerror or e}"
    try:
        data, errors = ctx.parse_yaml(text, merge=True)
    except yaml.YAMLError as e:
        mark, cause = getattr(e, "problem_mark", None), e.__cause__       # причина есть, когда не строится значение
        where = f" (строка {mark.line + 1}, столбец {mark.column + 1})" if mark is not None else ""
        problem = getattr(e, "problem", None) or str(e).splitlines()[0]
        fix = 'возьмите значение в кавычки: "2026-11-30"' if isinstance(cause, ValueError) else \
            "исправьте значение" if cause is not None else "исправьте синтаксис"
        return None, f"не читается как YAML{where}: {problem} — {fix}"
    if errors:
        more = f"; и ещё таких мест: {len(errors) - 5}" if len(errors) > 5 else ""
        return None, f"не читается строго — {'; '.join(errors[:5])}{more}"
    return data, None


def _canon(x):
    if isinstance(x, dict):
        return {str(k): _canon(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_canon(v) for v in x]
    return x


def digest(data) -> str:
    """Хэш разобранного содержимого: без комментариев и форматирования YAML."""
    blob = json.dumps(_canon(data), ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def show(p: Path, repo: Path | None = None) -> str:
    """Путь для сообщений: от корня репозитория, иначе от текущей папки, иначе как есть."""
    p = Path(p).resolve()
    for base in ([repo] if repo else []) + [Path.cwd()]:
        try:
            return str(p.relative_to(Path(base).resolve()))
        except ValueError:
            continue
    return str(p)


def index_key(folder: Path, repo: Path) -> str:
    """Ключ анализа в выводе index --json — по правилу общего модуля (folder_key), как у sim.py index --json: путь
    его папки от корня репозитория (--repo, иначе репозиторий скилла), POSIX (docs/swot/<analysis>); у папки вне
    корня — её абсолютный путь. Текущая папка, ближайший .git и хвост пути ключа не дают: иначе ключ разойдётся с
    модулем, слияние не узнает папку, а одноимённые анализы разных папок смешаются."""
    p, root = Path(folder).resolve(), Path(repo).resolve()
    return p.relative_to(root).as_posix() if p.is_relative_to(root) else p.as_posix()


def card_area(cid) -> str | None:
    """Область по префиксу номера: СИ-1 → strengths, СТ-1 → bets."""
    m = CARD_ID.match(cid or "")
    return AREA_OF_PREFIX[m.group(1)] if m else None


def side_of(cid) -> str | None:
    a = card_area(cid)
    return "internal" if a in INTERNAL else "external" if a in EXTERNAL else None


def id_key(cid) -> tuple:
    """Порядок номеров для списков: по области, затем по числу."""
    m = CARD_ID.match(cid or "")
    if not m:
        return (9, 0, cid or "")
    return (CARDS.index(AREA_OF_PREFIX[m.group(1)]), int(m.group(2)), "")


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


_FIELDS: dict[str, list[str]] = {}
FIELD_DEF = {"map": "analysis", "factor": "factor", "bet": "bet"}


def index_fields(kind: str) -> list[str]:
    """Поля первого уровня элемента по схеме слоя — поле field записей общего контекста: у анализа целиком — поля
    рамки (analysis) и заметки о порядке (order-notes), у фактора и ставки — ключи их схемы, у подготовки — ключи
    корня prep.yaml."""
    if kind not in _FIELDS:
        if kind == "prep":
            props = list(validator("prep").schema.get("properties", {}))
        else:
            defs = validator("swot").schema.get("$defs", {})
            props = list(as_dict(as_dict(defs.get(FIELD_DEF[kind])).get("properties")))
            if kind == "map":
                props.append("order-notes")
        _FIELDS[kind] = props
    return _FIELDS[kind]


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
    if isinstance(x, (datetime.date, datetime.datetime)):
        return "дата"
    return "пусто" if x is None else type(x).__name__


TYPE_WANT = {"string": "строка", "integer": "целое число", "number": "число", "boolean": "да/нет (true/false)",
             "array": "список", "object": "словарь"}
ROLE_LIST = ", ".join(ROLES)


def pattern_message(rx: str, inst, path) -> str:
    """Что не так со строкой, которая не прошла шаблон схемы, — по смыслу шаблона."""
    last = path[-1] if path else None
    if "T([01][0-9]" in rx:
        return f"«{inst}» — не дата и время с часовым поясом: нужны {AT_HINT}"
    if "swot:factor" in rx:
        if isinstance(inst, str) and re.match(r"^СТ-\d+$", inst):
            return (f"«{inst}» — это номер ставки, а ставка опирается на факторы: номер фактора этого анализа "
                    "(СИ-1, СЛ-1, Т-1, У-1) или адрес swot:factor:<анализ>/<номер>")
        return (f"«{inst}» — связь ставки ведёт на фактор: номер фактора этого анализа (СИ-1, СЛ-1, Т-1, У-1) или "
                "адрес swot:factor:<анализ>/<номер>; буквы — кириллица")
    if rx.startswith("^(СИ|СЛ|Т|У|СТ)") or rx.startswith("^(СИ|СЛ|Т|У)") or rx.startswith("^СТ-"):
        return (f"«{inst}» — не номер карточки: СИ-1 у сильных сторон, СЛ-1 у слабых, Т-1 у трендов, У-1 у угроз, "
                "СТ-1 у ставок; буквы — кириллица, число — от 1")
    if "business-problem" in rx:
        return f"«{inst}» — у рамки связь только со строкой реестра проблем бизнеса: business:business-problem:<slug>"
    if "business:profile" in rx:
        return (f"«{inst}» — фильтр сверяют с записью профиля (business:profile:mission, business:profile:value-<slug>"
                ", business:profile:principle-<slug>), со стейкхолдером (business:stakeholder:<slug>) или «—», когда "
                "миссии и ценностей в профиле нет")
    if rx.startswith("^business:stakeholder"):
        return f"«{inst}» — не адрес стейкхолдера: business:stakeholder:<slug>"
    if "ajtbd" in rx:
        if isinstance(inst, str) and re.match(r"^[a-z]+:[a-z][a-z0-9-]*:", inst) and \
                not re.match(r"^(business|ajtbd):", inst):
            return (f"«{inst}» — адрес сущности метода или продукта, а основание фактора — запись слоя стратегии: "
                    "business:<вид>:<slug> или ajtbd:<вид>:<slug>; точку Карты процесса-опыта, цель или гипотезу "
                    "Карты гипотез назовите словами в basis.source")
        return f"«{inst}» — не адрес записи слоя: business:<вид>:<slug> или ajtbd:<вид>:<slug>"
    if rx.startswith("^[0-9]{4}") and "?)?$" in rx:
        return f"«{inst}» — не дата: YYYY-MM-DD, YYYY-MM или YYYY"
    if rx.startswith("^[0-9]{4}"):
        return f"«{inst}» — не дата: YYYY-MM-DD"
    if "a-z0-9" in rx and "А-Я" not in rx:
        return f"«{inst}» — не slug: латиница, цифры и дефисы (kebab-case)"
    if last == "id":
        return f"«{inst}» — не id: буквы, цифры, точка, дефис и подчёркивание, начало — буква или цифра"
    return f"«{inst}» не по форме"


def required_name(e) -> str:
    m = re.search(r"'(.+?)' is a required property", e.message)
    return m.group(1) if m else "?"


def ready_message(key: str, state: str) -> str:
    """Нарушено условие в корне prep.schema.json: статус «готова» или «проведена», а участников или вопросов нет."""
    none, add, unseen = READY_PART[key]
    return (f"статус «{state}» значит, что {READY_WHY[state]}, а {none} в подготовке нет: {unseen[state]}, не видно — "
            f"{add} или верните статус «собирается» без at")


def schema_message(e) -> str:
    v, inst, path = e.validator, e.instance, list(e.absolute_path)
    if path == ["status"] and isinstance(inst, dict):
        if v == "required" and required_name(e) == "at":
            return f"у статуса «{inst.get('state')}» нет времени (at) — добавьте at, когда статус поставили: {AT_HINT}"
        if v == "not":
            return "у статуса «собирается» времени (at) не бывает — уберите at или поставьте «готова» или «проведена»"
    if path == ["status", "at"] and isinstance(inst, datetime.date) and getattr(inst, "tzinfo", None) is None:
        return f"«{inst.isoformat()}» — без кавычек и без времени с часовым поясом: нужны {AT_HINT}"
    if v == "required":
        return f"нет обязательного поля «{required_name(e)}» — допишите его"
    if v == "additionalProperties":
        tail = e.message.split("(", 1)[1] if "(" in e.message else ""
        extra = ", ".join(f"«{x}»" for x in re.findall(r"'([^']+)'", tail))
        return f"лишнее поле {extra} — в схеме такого нет: уберите его или назовите по схеме"
    if v == "enum":
        allowed = ", ".join(str(x) for x in e.validator_value)
        if path and path[-1] == "rel":
            return f"роль связи «{inst}» не из словаря метода — возьмите одну из: {allowed}"
        return f"значение {json.dumps(inst, ensure_ascii=False, default=str)} не из списка — возьмите одно из: {allowed}"
    if v == "const":
        want = json.dumps(e.validator_value, ensure_ascii=False)
        got = json.dumps(inst, ensure_ascii=False, default=str)
        if path and path[-1] == "rel" and path[0] == "analysis":
            return f"род связи рамки — «служит», а стоит {got}: анализ работает на проблему бизнеса"
        if path and path[-1] == "rel":
            return f"род связи фактора с записью слоя — «источник», а стоит {got}: запись даёт основание"
        return f"здесь должно быть {want}, а стоит {got}"
    if v == "type":
        want = e.validator_value
        if want == "string" and isinstance(inst, (datetime.date, datetime.datetime)):
            return ("дата без кавычек — YAML читает её как дату, а нужна строка: возьмите в кавычки — "
                    f"\"{inst.isoformat()}\"")
        if want == "string" and isinstance(inst, (int, float)) and not isinstance(inst, bool):
            return f"значение {inst} — число, а нужна строка: возьмите в кавычки — \"{inst}\""
        return f"здесь нужен тип «{TYPE_WANT.get(want, want)}», а стоит «{_type_word(inst)}»"
    if v == "minLength":
        return "пустая строка — напишите текст или уберите поле"
    if v == "minItems":
        return f"в списке меньше {e.validator_value} {plural(e.validator_value, 'элемента', 'элементов', 'элементов')}"
    if v == "pattern":
        return pattern_message(str(e.validator_value), inst, path)
    if v == "uniqueItems":
        return "в списке повторы — оставьте по одному"
    if v == "minimum":
        return f"значение {inst} меньше {e.validator_value}"
    return e.message


def schema_errors(kind: str, data):
    """→ [(путь, сообщение, валидатор, значение)] по схеме kind (swot · prep); у подготовки ещё даты at по календарю:
    образец схемы держит только форму."""
    errs = sorted(validator(kind).iter_errors(data), key=lambda e: [str(p) for p in e.absolute_path])
    out = []
    for e in errs:
        path, message = list(e.absolute_path), None
        if kind == "prep" and list(e.schema_path)[:1] == ["then"]:         # условие статуса в корне схемы
            path = [required_name(e) if e.validator == "required" else path[0]]
            message = ready_message(path[0], data["status"]["state"])
        out.append((path, message or schema_message(e), e.validator, e.instance))
    return out + [(p, message, "календарь", None) for p, message in (ctx.bad_times(data) if kind == "prep" else ())]


def prep_gaps(prep: dict) -> list[str]:
    """Без чего PDF не собрать при любом статусе: участники и вопросы — те же ключи, что в условии схемы (then)."""
    return [f"{key}: нет {READY_PART[key][0]} — {READY_PART[key][1]}"
            for key in validator("prep").schema["then"]["required"] if not as_list(prep.get(key))]


def schema_code(path: list, v: str) -> str:
    """Код находки схемы: номер карточки — C01, адрес связи ставки — C04, роль связи — C05, адрес записи слоя
    стратегии — у рамки, участника, источника фактора и проверки фильтром — C13; остальное — S01."""
    if len(path) == 3 and path[0] in CARDS and path[2] == "id" and v == "pattern":
        return "SWOT-C01"
    if len(path) == 5 and path[0] == "bets" and path[2] == "refs":
        if path[4] == "ref" and v == "pattern":
            return "SWOT-C04"
        if path[4] == "rel" and v == "enum":
            return "SWOT-C05"
    if v == "pattern" and len(path) == 5 and path[4] == "ref" and \
            ((path[0] in AREAS and path[2] == "refs") or (path[0] == "bets" and path[2] == "filter")):
        return "SWOT-C13"
    if v == "pattern" and len(path) == 4 and path[0] == "analysis" and \
            (path[1], path[3]) in (("refs", "ref"), ("participants", "stakeholder")):
        return "SWOT-C13"
    return "SWOT-S01"


# ------------------------------------------------------------------ модель анализа

class Analysis:
    """Анализ, приведённый к безопасной форме: правила и сборка не падают на битых данных."""

    def __init__(self, data, slug: str):
        d = as_dict(data)
        self.data, self.slug = d, slug
        self.frame = as_dict(d.get("analysis"))
        self.areas = {a: [x for x in as_list(d.get(a)) if isinstance(x, dict)] for a in AREAS}
        self.bets = [x for x in as_list(d.get("bets")) if isinstance(x, dict)]
        self.notes = [x for x in as_list(d.get("order-notes")) if isinstance(x, dict)]
        self.card, self.area, self.pos = {}, {}, {}
        k = 0
        for a in CARDS:
            for c in (self.bets if a == "bets" else self.areas[a]):
                i = sid(c.get("id"))
                if i is not None and i not in self.card:
                    self.card[i], self.area[i], self.pos[i] = c, a, k
                k += 1
        self.uses = {}                              # номер фактора → [(номер ставки, роль)]
        for b in self.bets:
            bid = sid(b.get("id"))
            for r in self.refs(b):
                kind, slug, fid = self.resolve(r.get("ref"))
                if kind == "local":
                    self.uses.setdefault(fid, []).append((bid, txt(r.get("rel"))))

    @staticmethod
    def refs(b: dict) -> list[dict]:
        return [r for r in as_list(b.get("refs")) if isinstance(r, dict)]

    def factors(self):
        for a in AREAS:
            for c in self.areas[a]:
                yield a, c

    def resolve(self, ref):
        """Связь ставки → (вид, анализ, номер): local — фактор этого анализа; other — соседнего; bad — не адрес."""
        r = sid(ref)
        if r is None:
            return "bad", None, None
        if FACTOR_ID.match(r):
            return "local", self.slug, r
        m = ADDR_FACTOR.match(r)
        if m:
            return ("local" if m.group(1) == self.slug else "other"), m.group(1), m.group(2)
        return "bad", None, r

    def is_factor(self, cid) -> bool:
        return self.area.get(cid) in AREAS

    def who(self, c, case: str = "nom") -> str:
        """Карточка словами: «сильная сторона СИ-1 «…»», «ставка СТ-2 «…»»."""
        if not isinstance(c, dict):
            c = self.card.get(c, {"id": c})
        cid = sid(c.get("id")) or "?"
        a = self.area.get(cid) or card_area(cid)
        word = CARD_WORD.get(a, "карточка") if case == "nom" else AREA_GEN.get(a, "карточки")
        text = txt(c.get("action")) if a == "bets" else txt(c.get("text"))
        return f"{word} {cid} «{short(text, 50)}»" if text else f"{word} {cid}"

    def label(self, cid) -> str:
        """Номер и короткий текст: «СИ-1 «…»»."""
        c = as_dict(self.card.get(cid))
        text = txt(c.get("action")) if self.area.get(cid) == "bets" else txt(c.get("text"))
        return f"{cid} «{short(text, 48)}»" if text else str(cid)

    def bet_line(self, b: dict) -> str:
        action, value = txt(b.get("action")), txt(b.get("value"))
        value = re.sub(r"^чтобы\s+", "", value, flags=re.I)
        if action and value:
            return f"{action.rstrip(' ,.')}, чтобы {value}"
        return action or (f"чтобы {value}" if value else "")

    def sides(self, b: dict) -> tuple[list[str], list[str]]:
        """Опоры ставки по сторонам: внутренние и внешние номера (у соседнего анализа — адрес)."""
        inner, outer = [], []
        for r in self.refs(b):
            kind, slug, fid = self.resolve(r.get("ref"))
            if kind == "bad":
                continue
            shown = fid if kind == "local" else f"{slug}/{fid}"
            (inner if side_of(fid) == "internal" else outer).append(shown)
        return inner, outer

    def claims(self):
        """Все статусы формулировок: (где словами, claim, номер карточки — у рамки и заметок None, поле первого уровня,
        что в элементе словами)."""
        fr = self.frame
        if isinstance(fr.get("claim"), dict):
            yield "рамка", fr["claim"], None, "claim", "рамка"
        for r in as_list(fr.get("refs")):
            if isinstance(as_dict(r).get("claim"), dict):
                yield f"рамка → {sid(r.get('ref'))}", r["claim"], None, "refs", f"связь рамки с {sid(r.get('ref'))}"
        if isinstance(as_dict(fr.get("review")).get("claim"), dict):
            yield "пересмотр", fr["review"]["claim"], None, "review", "пересмотр"
        for a, c in self.factors():
            cid = sid(c.get("id")) or "?"
            if isinstance(c.get("claim"), dict):
                yield cid, c["claim"], cid, "claim", "формулировка"
            for r in as_list(c.get("refs")):
                if isinstance(as_dict(r).get("claim"), dict):
                    yield f"{cid} → {sid(r.get('ref'))}", r["claim"], cid, "refs", f"источник {sid(r.get('ref'))}"
        for b in self.bets:
            bid = sid(b.get("id")) or "?"
            if isinstance(b.get("claim"), dict):
                yield bid, b["claim"], bid, "claim", "формулировка"
            for r in self.refs(b):
                if isinstance(r.get("claim"), dict):
                    yield f"{bid} → {sid(r.get('ref'))}", r["claim"], bid, "refs", f"связь с {sid(r.get('ref'))}"
            for f in as_list(b.get("filter")):
                if isinstance(as_dict(f).get("claim"), dict):
                    yield f"{bid}, фильтр {sid(f.get('ref'))}", f["claim"], bid, "filter", \
                        f"проверка фильтром ({sid(f.get('ref'))})"
            if isinstance(as_dict(b.get("decision")).get("claim"), dict):
                yield f"{bid}, решение", b["decision"]["claim"], bid, "decision", "решение"
        for n in self.notes:
            if isinstance(n.get("claim"), dict):
                area = AREA_WORD.get(n.get("area"), "?").lower()
                yield f"порядок: {area}", n["claim"], None, "order-notes", f"заметка о порядке ({area})"


# ------------------------------------------------------------------ окружение анализа: соседи, слои, Карта гипотез

def is_sample_cell(cell: str) -> bool:
    """Ячейка строки-образца шаблона: заглушка <что записать>; ссылка <https://…> и заглушка черновика <уточнить> —
    не образец."""
    return bool(SAMPLE_CELL.match(cell)) and not AUTOLINK.match(cell) and cell != DRAFT_MARK


def table_slugs(path: Path) -> tuple[set[str], set[str]]:
    """Slug строк таблиц md, у которых первая колонка — slug: (записи, строки-образцы). Образец — строка шаблона, у
    которой хоть одна ячейка — заглушка в <…>, как у нетронутой строки mission профиля (is_sample_cell); строка с
    заглушкой черновика <уточнить> — запись; «\\|» внутри ячейки — не граница."""
    rows, samples, inside = set(), set(), False
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return rows, samples
    for line in lines:
        s = line.strip()
        if not s.startswith("|"):
            inside = False
            continue
        cells = [c.strip().strip("`").strip() for c in CELL_BORDER.split(s.removeprefix("|").removesuffix("|"))]
        first = cells[0]
        if first == "slug":
            inside = True
            continue
        if not inside or set(first) <= set("-: ") or not SLUG.match(first):
            continue
        sample = any(is_sample_cell(c) for c in cells)
        (samples if sample else rows).add(first)
    return rows, samples


_HM_CACHE: dict[str, list[dict]] = {}


def hm_links(repo: Path) -> tuple[list[dict], list[str]]:
    """Связи карт Карты гипотез docs/hypothesis-map/<map>/map.yaml с сущностями SWOT — элемент, его карта и связь — и
    карты, которые не читаются."""
    key = str(repo.resolve())
    if key in _HM_CACHE:
        return _HM_CACHE[key]
    out, lost = [], []
    base = repo / DOCS_HM
    for p in sorted(base.glob("*/map.yaml")) if base.is_dir() else []:
        data, err = load_yaml(p)
        if err or not isinstance(data, dict):
            lost.append(p.parent.name)
            continue

        def walk(x, owner):
            if isinstance(x, dict):
                if sid(x.get("id")) is not None and "ref" not in x:
                    owner = x
                ref, rel = x.get("ref"), x.get("rel")
                if isinstance(ref, str) and isinstance(rel, str) and ADDR_SWOT.match(ref.strip()):
                    out.append({"map": p.parent.name, "id": sid(as_dict(owner).get("id")) or "?",
                                "name": txt(as_dict(owner).get("name")), "ref": ref.strip(), "rel": rel.strip()})
                for v in x.values():
                    walk(v, owner)
            elif isinstance(x, list):
                for v in x:
                    walk(v, owner)

        walk(data, None)
    _HM_CACHE[key] = out, lost
    return _HM_CACHE[key]


class Context:
    """Что вокруг анализа: соседние анализы, записи слоёв стратегии, связи Карты гипотез."""

    def __init__(self, path: Path, repo: Path, slug: str):
        self.path, self.repo, self.slug = path, repo, slug
        self.root = path.parent.parent                      # папка, где лежат соседние анализы
        self.in_layer = (repo / DOCS_SWOT / slug / "swot.yaml").resolve() == path.resolve()
        self._sib: dict[str, Analysis | None] = {}
        self._tables: dict[tuple, tuple[set, set] | None] = {}

    def sibling(self, slug: str) -> Analysis | None:
        if slug not in self._sib:
            p = self.root / slug / "swot.yaml"
            data, err = load_yaml(p) if p.is_file() else (None, "нет")
            self._sib[slug] = Analysis(data, slug) if not err and isinstance(data, dict) else None
        return self._sib[slug]

    # Сосед, который не читается, — в том числе строго: его ошибку называет его проверка, а правила и записи рядом,
    # которым нужны его связи, о нём молчат — одна ошибка, а не ещё по одной на каждую связь.

    def lost_siblings(self) -> list[str]:
        """Соседние анализы, которые не читаются."""
        return [p.parent.name for p in sorted(self.root.glob("*/swot.yaml"))
                if p.parent.name != self.slug and self.sibling(p.parent.name) is None]

    def lost_maps(self) -> list[str]:
        """Карты Карты гипотез, которые не читаются, — у анализа слоя docs/swot/."""
        return hm_links(self.repo)[1] if self.in_layer else []

    def sibling_uses(self) -> dict[str, list[tuple]]:
        """Ставки соседних анализов, которые опираются на факторы этого: номер → [(анализ, ставка, роль)]."""
        out = {}
        for p in sorted(self.root.glob("*/swot.yaml")):
            slug = p.parent.name
            if slug == self.slug:
                continue
            m = self.sibling(slug)
            if m is None:
                continue
            for b in m.bets:
                for r in m.refs(b):
                    kind, s, fid = m.resolve(r.get("ref"))
                    if kind == "other" and s == self.slug:
                        out.setdefault(fid, []).append((slug, sid(b.get("id")) or "?", txt(r.get("rel"))))
        return out

    def rows(self, layer: str, kind: str) -> tuple[set, set] | None:
        """Slug строк файла слоя docs/<layer>/<kind>.md: (записи, строки-образцы шаблона); None — файла нет."""
        key = (layer, kind)
        if key not in self._tables:
            p = self.repo / "docs" / layer / f"{kind}.md"
            self._tables[key] = table_slugs(p) if p.is_file() else None
        return self._tables[key]

    def hm(self) -> list[dict]:
        """Связи Карты гипотез с этим анализом — только у анализа слоя docs/swot/."""
        if not self.in_layer:
            return []
        out = []
        for x in hm_links(self.repo)[0]:
            m = ADDR_SWOT.match(x["ref"])
            if m and m.group(2) == self.slug:
                out.append({**x, "kind": m.group(1), "target": m.group(3)})
        return out

    def external(self) -> list:
        """Связи снаружи, из которых сборка считает маркеры: ставки соседей на факторы и связи Карты гипотез."""
        out = [["bet", s, b, fid, role] for fid, uses in self.sibling_uses().items() for s, b, role in uses]
        out += [["hm", x["map"], x["id"], x["name"], x["ref"], x["rel"]] for x in self.hm()]
        return sorted(out)


# ------------------------------------------------------------------ check

@dataclass
class Finding:
    analysis: str
    code: str
    severity: str
    message: str
    item: str | None = None
    link: str | None = None
    ref: str | None = None      # адрес элемента по канону слоёв методов (§1, §4) — ключ решения в файле находок
    field: str | None = None    # поле первого уровня, когда находка о нём одном
    file: str = "swot.yaml"     # swot.yaml, prep.yaml или файл общего контекста, о котором находка общей проверки


class Checker:
    def __init__(self, path: Path, repo: Path, today: datetime.date | None = None):
        self.path, self.repo = path, repo
        self.today = today or datetime.date.today()
        self.slug = path.parent.name
        self.items: list[Finding] = []
        self._seen = set()
        self.data, self.yaml_error = load_yaml(path)
        self.m = Analysis(self.data, self.slug)
        self.env = Context(path, repo, self.slug)
        self.arg = self.slug if self.env.in_layer else show(path, repo)
        self.stable = self.m.frame.get("status") == "stable"
        self.map_ref = f"swot:map:{self.slug}"
        self.hidden = 0             # предупреждения и подсказки, решённые человеком в файле находок
        self._index = None

    def add(self, code, message, item=None, link=None, severity=None, field=None, ref=None, file=None):
        """Находка правила: ref — адрес её элемента, по умолчанию — карточка item или анализ целиком; file — файл, о
        котором она, по умолчанию swot.yaml."""
        key = (code, message, item, link)
        if key in self._seen:
            return
        self._seen.add(key)
        sev = severity or (STABLE_SEVERITY.get(code) if self.stable else None) or RULES[code][0]
        self.items.append(Finding(self.slug, code, sev, message, item, link, ref or self.ref_of(item), field,
                                  file or self.path.name))

    def addr(self, area: str, cid) -> str:
        """Адрес карточки по её области: фактор — swot:factor:<analysis>/<id>, ставка — swot:bet:<analysis>/<id>."""
        return f"swot:{'bet' if area == 'bets' else 'factor'}:{self.slug}/{cid}"

    def ref_of(self, item) -> str:
        """Адрес элемента находки: карточка этого анализа — фактор или ставка, иначе анализ целиком."""
        area = self.m.area.get(item) if item is not None else None
        return self.addr(area, item) if area else self.map_ref

    def readable(self) -> bool:
        return not self.yaml_error and isinstance(self.data, dict)

    def index_problem(self) -> str | None:
        """Почему у анализа нет адресов для index: swot.yaml не читается, пуст или не проходит схему swot.schema.json —
        по неполному индексу слияние сочло бы записи общего контекста ничьими и сняло бы решения; как у sim.py index."""
        if self.yaml_error:
            return f"swot.yaml {self.yaml_error}"
        if not isinstance(self.data, dict):
            return "swot.yaml пуст или не словарь"
        errs = schema_errors("swot", self.data)
        if errs:
            where = "/".join(str(x) for x in errs[0][0]) or "корень"
            more = f" и ещё {len(errs) - 1}" if len(errs) > 1 else ""
            return f"swot.yaml не проходит схему swot.schema.json ({where} — {errs[0][1]}{more})"
        return None

    def sorted_items(self, items=None):
        """Сначала тяжесть; внутри — находки анализа по месту карточки, за ними находки подготовки и общей проверки,
        как пришли."""
        def key(f):
            own = f.file == self.path.name
            return SEV_ORDER[f.severity], 0 if own else 1, self.m.pos.get(f.item, -1) if own else 0, \
                f.code if own else ""
        return sorted(self.items if items is None else items, key=key)

    def check_prep(self):
        """Подготовка к сессии: читается строго, проходит схему, analysis — этот анализ. Файл свой, поэтому она
        проверяется и у анализа, который не прочитался."""
        p = self.prep_path()
        if not p.is_file():
            return

        def add(message, field=None):
            self.add("SWOT-P01", message, ref=f"swot:prep:{self.slug}", field=field, file=p.name)

        data, err = load_yaml(p)
        if err or not isinstance(data, dict):
            add(err or "пуст или не словарь — нужна подготовка по схеме prep.schema.json")
            return
        errs = schema_errors("prep", data)
        for path, message, *_ in errs:
            add(f"{fmt_path(path)}: {message}", path[0] if path and isinstance(path[0], str) else None)
        own = data.get("analysis")
        if isinstance(own, str) and own != self.slug and not any(path[:1] == ["analysis"] for path, *_ in errs):
            add(f"analysis: подготовка анализа «{own}» лежит у анализа «{self.slug}» — измените analysis или "
                "перенесите файл", "analysis")

    def run(self) -> list[Finding]:
        self.check_prep()
        if self.yaml_error:
            self.add("SWOT-S01", f"swot.yaml {self.yaml_error}")
        elif not isinstance(self.data, dict):
            self.add("SWOT-S01", "swot.yaml пуст или не словарь — нужен анализ по схеме swot.schema.json "
                                 "(заготовка — swot.py new)")
        else:
            self.schema()
            for rule in (self.s02, self.s03_s04, self.s05, self.s06_s07, self.c01, self.c02, self.c03, self.c04,
                         self.c06, self.c07_c09, self.c10_c11, self.c12, self.c13, self.c14_c18, self.c15,
                         self.c16_c17, self.f01):
                rule()
        return self.with_context()

    # --- общий контекст приложения (.claude/rules/method-layers.md §4)

    def prep_path(self) -> Path:
        """Подготовка к сессии анализа: у анализа слоя — ветка state, у примера и анализа вне docs/swot/ — рядом."""
        return self.repo / STATE_SWOT / self.slug / "prep.yaml" if self.env.in_layer else self.path.parent / "prep.yaml"

    def links(self) -> list[str]:
        """Записи, на которые анализ ссылается, — значения ref файла и стейкхолдеры участников, — и ставки соседних
        анализов, которые подтягивают его факторы адресом: правка фактора метит такую ставку, и метка лежит в файлах
        этого анализа (docs/swot/README.md § Просмотр и правка)."""
        out = set(ctx.refs_of(self.data))
        for p in as_list(self.m.frame.get("participants")):
            s = sid(as_dict(p).get("stakeholder"))
            if s and ctx.ADDRESS.match(s):
                out.add(s)
        for uses in self.env.sibling_uses().values():
            out.update(f"swot:bet:{s}/{b}" for s, b, _ in uses if b != "?")
        lost = self.env.lost_siblings()
        for p in ctx.context_paths(self.path).values() if lost else ():      # ставки соседа не прочитать — записям о
            for ref in ctx.refs_of(ctx.load_yaml(p)[0]) if p.is_file() else ():        # них рядом верим на слово
                m = ADDR_SWOT.match(ref)
                if m and m.group(1) == "bet" and m.group(2) in lost:
                    out.add(ref)
        return sorted(out)

    def index(self) -> dict:
        """Индекс адресов анализа для общей проверки файлов общего контекста — как у sim.py index: по файлу анализа —
        адрес анализа, его статус закрытия и элементы {адрес: {kind, file, fields, status}}: анализ целиком (статус —
        analysis.status), факторы и ставки (статуса закрытия у карточек нет: метку держит закрытие анализа) и
        подготовка, когда она есть, — её ветки и правки идут в файлы анализа; links — записи, на которые анализ
        ссылается, и ставки соседей, которые подтягивают его факторы. Файл не читается, в том числе строго, — индекс
        пуст."""
        if self._index is not None:
            return self._index
        if not self.readable():
            self._index = {}
            return self._index
        status = self.m.frame.get("status") if self.m.frame.get("status") in STATUS else "draft"
        els = {self.map_ref: {"kind": "map", "file": self.path.name, "fields": index_fields("map"),
                              "status": status}}
        for a in CARDS:
            kind = "bet" if a == "bets" else "factor"
            for c in (self.m.bets if a == "bets" else self.m.areas[a]):
                i = sid(c.get("id"))
                if i is not None:
                    els.setdefault(self.addr(a, i), {"kind": kind, "file": self.path.name,
                                                     "fields": index_fields(kind)})
        if self.prep_path().is_file():
            els[f"swot:prep:{self.slug}"] = {"kind": "prep", "file": "prep.yaml", "fields": index_fields("prep")}
        self._index = {self.path.name: {"map": self.map_ref, "status": status, "elements": els,
                                        "links": self.links()}}
        return self._index

    def with_context(self) -> list[Finding]:
        """Решения человека по машинным находкам и общая проверка файлов общего контекста рядом с анализом:
        предупреждения и подсказки, решённые «принята» или «ложная» в файле находок, не показываются и не считаются
        (hidden — сколько); решение на ошибке и на правиле с признаком act (ACTS) не действует — рядом с находкой
        CTX-A02; файлы общего контекста — схема и правила CTX-… по индексу анализа; метки анализа в файлах соседних
        анализов — neighbor_marks."""
        kept, extra = ctx.apply_decisions(self.items, self.path, TOOL, acts=ACTS)
        self.hidden = len(self.items) - len(kept)
        # файл не читается — известен только адрес анализа: его и сверяем, а элементы и поля не с чем; эту ошибку уже
        # назвала SWOT-S01 — CTX-F04 о ней нет
        index = self.index() or {self.path.name: {"map": self.map_ref}}
        unread = {self.path.name} if self.yaml_error else ()
        found = ctx.check_folder(self.path.parent, index, repo=self.repo, reported=unread) + extra + \
            self.neighbor_marks()
        kept += [Finding(self.slug, f.code, f.severity, f.message, f.item, file=f.file) for f in found]
        return self.sorted_items(kept)

    def neighbor_marks(self) -> list:
        """Открытые метки элементов закрытого анализа в файлах меток соседних анализов — CTX-K04. Правка фактора
        соседа метит ставку этого анализа, которая подтягивает фактор адресом, а метка лежит в файлах соседа: закрывая
        анализ, его метки ищут по адресу и там (docs/swot/README.md § Просмотр и правка). Общая проверка видит файлы
        одной карты, поэтому эту часть той же нормы сверяет утилита слоя. Файл меток соседа не читается или не проходит
        схему — у закрытого анализа это тоже CTX-K04: метки анализа в нём не сверены, а закрытие держит каждая. Анализу
        в работе метки закрытия не держат: их не ищут, а испорченный файл называет проверка соседа (CTX-SCHEMA)."""
        if not self.stable or not self.index():
            return []
        own, out = set(self.index()[self.path.name]["elements"]), []
        for p in sorted(self.env.root.glob("*/swot.marks.yaml")):
            if p.parent.resolve() == self.path.parent.resolve():
                continue
            data, err = ctx.load_yaml(p)
            bad = "не читается" if err or not isinstance(data, dict) else \
                "не проходит схему" if ctx.schema_errors(data) else None
            if bad:
                out.append(ctx.Finding(
                    "CTX-K04", ctx.RULES["CTX-K04"].severity, f"../{p.parent.name}/{p.name}",
                    f"анализ закрыт (stable), а файл меток анализа «{p.parent.name}» {bad} — метки этого анализа в нём "
                    "не сверены, а открытая метка не даёт закрыть анализ, в чьих бы файлах она ни лежала: исправьте "
                    f"файл по находкам проверки анализа «{p.parent.name}» (CTX-SCHEMA) или верните анализ в работу "
                    "(draft)"))
                continue
            for mk in as_list(data.get("marks")):
                ref, field = ctx.sstr(as_dict(mk).get("ref")), ctx.sstr(as_dict(mk).get("field"))
                if ref not in own:
                    continue
                out.append(ctx.Finding(
                    "CTX-K04", ctx.RULES["CTX-K04"].severity, f"../{p.parent.name}/{p.name}",
                    f"анализ закрыт (stable), а в файле меток анализа «{p.parent.name}» на {ctx.el(ref, field)} "
                    f"открытая метка «{ctx.sstr(mk.get('kind')) or '?'}» — открытая метка не даёт закрыть анализ, в "
                    "чьих бы файлах она ни лежала: проверьте элемент и снимите метку или верните анализ в работу "
                    "(draft)", f"метка {ref}" + (f" · {field}" if field else "")))
        return out

    def schema(self):
        for path, msg, v, inst in schema_errors("swot", self.data):
            code = schema_code(path, v)
            if code == "SWOT-C01" and isinstance(inst, str) and CARD_ID.match(inst):
                continue                                # номер другой области — его словами называет правило C01
            item = link = ref = field = None
            if len(path) >= 2 and path[0] in CARDS and isinstance(path[1], int):
                coll = as_list(self.data.get(path[0]))
                if path[1] < len(coll):
                    item = sid(as_dict(coll[path[1]]).get("id"))
                    ref = self.addr(path[0], item) if item is not None else None
                    field = path[2] if len(path) >= 3 and isinstance(path[2], str) else None
                    if path[0] == "bets" and len(path) >= 4 and path[2] == "refs" and isinstance(path[3], int):
                        refs = as_list(as_dict(coll[path[1]]).get("refs"))
                        if path[3] < len(refs):
                            link = f"{item}→{sid(as_dict(refs[path[3]]).get('ref'))}"
            elif len(path) >= 2 and path[0] == "analysis" and isinstance(path[1], str):
                field = path[1]
            elif path and path[0] == "order-notes":
                field = "order-notes"
            where = f"{self.m.who(item)}, " if item and code != "SWOT-S01" else ""
            self.add(code, f"{where}{fmt_path(path)}: {msg}", item=item, link=link, field=field, ref=ref)

    # --- рамка и основания

    def s02(self):
        fr = self.m.frame
        fields = (
            ("object", "объект анализа", "без объекта не провести границу внутреннего и внешнего: назовите "
                                          "организацию, продукт, команду или человека"),
            ("decision", "решение, которое готовит анализ", "без решения анализ расползается в «SWOT компании»: "
                                                            "запишите, какое решение он готовит"),
            ("horizon", "горизонт", "вне срока свойство не сила и не угроза: запишите, до какого срока смотрим"),
            ("owner", "кто принимает решение", "ставки некому выбирать: назовите владельца решения — автора "
                                               "стратегии"),
        )
        for key, label, fix in fields:
            if empty(fr.get(key)):
                self.add("SWOT-S02", f"рамка: не записано поле «{label}» ({key}) — {fix}", field=key)
        if not [r for r in as_list(fr.get("refs")) if isinstance(r, dict)]:
            self.add("SWOT-S02", "рамка: анализ не связан с проблемой бизнеса (analysis.refs) — не видно, какой "
                                 "проблеме он служит: добавьте строку реестра проблем — business:business-problem:"
                                 "<slug>, род «служит»", field="refs")
        if self.stable and as_dict(fr.get("claim")).get("state") != "подтверждено":
            self.add("SWOT-S02", "анализ закрыт (stable), а владелец его не подтвердил — нет analysis.claim со state: "
                                 "подтверждено: подтвердите анализ с владельцем или верните его в работу (draft)",
                     field="claim")

    def s03_s04(self):
        for a, c in self.m.factors():
            cid, w = sid(c.get("id")), self.m.who(c)
            basis = c.get("basis")
            if not isinstance(basis, dict):
                self.add("SWOT-S04", f"{w}: нет основания (basis) — утверждение без опоры читают фактом: запишите "
                                     "вид основания и источник, неизвестное — отдельным пунктом", item=cid,
                         field="basis")
                continue
            if empty(basis.get("source")):
                self.add("SWOT-S04", f"{w}: у основания нет источника (basis.source) — его не проверить: назовите "
                                     "материал, данные, чьи слова или чьё суждение", item=cid, field="basis")
            if basis.get("kind") == "прогноз":
                miss = [label for key, label in (("expect", "ожидания (expect)"), ("check", "условия проверки (check)"))
                        if empty(basis.get(key))]
                if miss:
                    self.add("SWOT-S03", f"{w}: прогноз без {' и '.join(miss)} — его не проверить и не сравнить с "
                                         "итогом: допишите, что ожидаем и к какому сроку и по каким данным станет "
                                         "ясно, сбылся ли он", item=cid, field="basis")

    def s05(self):
        """Допущения — по полю элемента, как у XPM-L03 и HM-C12: ключ решения человека — code, ref и field, и решение
        по одной сводной находке прятало бы вместе с ней и новые допущения анализа."""
        pending = {}
        for _, cl, item, field, what in self.m.claims():
            if as_dict(cl).get("state") == "допущение":
                pending.setdefault((item, field), []).append(what)
        for (item, field), what in pending.items():
            who = f"{self.m.who(item)}: " if item is not None else ""
            self.add("SWOT-S05", f"{who}{', '.join(dict.fromkeys(what))} — статус «допущение»: пока владелец не "
                                 "подтвердил формулировку, это черновик для разговора, а не факт анализа — подтвердите "
                                 "с ним или уберите", item=item, field=field)

    def s06_s07(self):
        """Следующий пересмотр: назван ли он (S06) и не прошёл ли его срок (S07); форму полей сверяет схема."""
        raw = self.m.frame.get("review")
        if raw is not None and not isinstance(raw, dict):
            return
        rv = as_dict(raw)
        if not review_named(self.m.frame):
            what = "в пересмотре (analysis.review) нет ни даты, ни события" if rv else \
                "следующий пересмотр не назван (analysis.review)"
            self.add("SWOT-S06", f"рамка: {what} — среда меняется, а к факторам и ставкам никто не возвращается, и "
                                 "анализ стареет незаметно: запишите дату пересмотра в пределах горизонта (review.at) "
                                 "или события, по которым анализ пересматривают раньше срока (review.signals)",
                     field="review")
            return
        day = as_day(rv.get("at"))
        if day is not None and day < self.today:
            self.add("SWOT-S07", f"рамка: срок пересмотра {day.isoformat()} прошёл, сегодня "
                                 f"{self.today.isoformat()} — основания и решения по ставкам могли устареть, а их "
                                 f"читают текущими: пересмотрите анализ (/swot-deep-dive review {self.slug}) и "
                                 "назначьте следующую дату", field="review")

    # --- номера

    def c01(self):
        for a in CARDS:
            for c in (self.m.bets if a == "bets" else self.m.areas[a]):
                cid = sid(c.get("id"))
                own = card_area(cid)
                if own is None or own == a:
                    continue
                if a == "bets":
                    self.add("SWOT-C01", f"ставка с номером {AREA_GEN[own]} «{cid}» — у ставки номер СТ-: дайте ей "
                                         "следующий свободный номер СТ-", item=cid, field="id")
                elif own == "bets":
                    self.add("SWOT-C01", f"в {AREA_IN[a]} — карточка с номером ставки «{cid}»: своё действие — "
                                         f"ставка, её место в bets; если это {CARD_WORD[a]}, дайте ей следующий "
                                         f"свободный номер {PREFIX[a]}-", item=cid, field="id")
                else:
                    self.add("SWOT-C01", f"карточка {cid} стоит в {AREA_IN[a]}, а номер — {AREA_GEN[own]}: номер "
                                         f"говорит об области — если карточка на месте, дайте ей следующий свободный "
                                         f"номер {PREFIX[a]}-; если ошиблись областью, перенесите её в {own}",
                             item=cid, field="id")

    def c02(self):
        ids = [sid(c.get("id")) for a in CARDS for c in (self.m.bets if a == "bets" else self.m.areas[a])]
        for i, n in Counter(x for x in ids if x is not None).items():
            if n > 1:
                self.add("SWOT-C02", f"номер «{i}» повторяется {times(n)} — по номеру на карточку ссылаются ставки, "
                                     "Карта гипотез и приложение: дайте второй карточке следующий свободный номер "
                                     "области", item=i, field="id")
        for a, c in self.m.factors():
            cid = sid(c.get("id"))
            if cid is not None and sid(c.get("from")) == cid:
                self.add("SWOT-C02", f"{self.m.who(c)}: выделена из самой себя (from: {cid}) — у выделенной карточки "
                                     "свой новый номер, а from — номер исходной: исправьте", item=cid,
                         field="from")
        for b in self.m.bets:
            bid = sid(b.get("id"))
            seen = Counter()
            for r in self.m.refs(b):
                kind, slug, fid = self.m.resolve(r.get("ref"))
                if kind != "bad":
                    seen[fid if kind == "local" else f"swot:factor:{slug}/{fid}"] += 1
            for f, n in seen.items():
                if n > 1:
                    self.add("SWOT-C02", f"{self.m.who(b)}: связь с {f} записана {times(n)} — пара «фактор — ставка» "
                                         "одна: оставьте одну связь, роль и пояснение соберите в ней", item=bid,
                             link=f"{bid}→{f}", field="refs")

    def c03(self):
        current = {}
        for cid, c in self.m.card.items():
            current[cid] = txt(c.get("action")) if self.m.area.get(cid) == "bets" else txt(c.get("text"))
        for cid, old, commit in reused_ids(git_history(self.path), current):
            self.add("SWOT-C03", f"номер {cid} уже был у другой карточки — «{short(old, 60)}» — и снят в коммите "
                                 f"{commit[:9]}: снаружи на номер ссылаются ставки и Карта гипотез, повторный номер "
                                 "подменит смысл ссылок — дайте карточке следующий свободный номер области; вернулась "
                                 "та же карточка — решите находку «находка ложная» в кабинете или в /swot-audit",
                     item=cid, field="id")

    # --- связи ставок

    def c04(self):
        for b in self.m.bets:
            bid = sid(b.get("id"))
            for r in self.m.refs(b):
                kind, slug, fid = self.m.resolve(r.get("ref"))
                link = f"{bid}→{sid(r.get('ref'))}"
                if kind == "local" and not self.m.is_factor(fid):
                    self.add("SWOT-C04", f"{self.m.who(b)}: связь ведёт на {fid}, а такой карточки в анализе нет — "
                                         "измените номер или уберите связь", item=bid, link=link, field="refs")
                elif kind == "other":
                    other = self.env.sibling(slug)
                    p = self.env.root / slug / "swot.yaml"
                    if other is None and p.is_file():
                        continue                        # соседний анализ не читается — связь не с чем сверить
                    if other is None:
                        self.add("SWOT-C04", f"{self.m.who(b)}: связь ведёт на фактор анализа «{slug}», а его рядом "
                                             f"нет — нет файла {show(p, self.repo)}: измените адрес", item=bid,
                                 link=link, field="refs")
                    elif not other.is_factor(fid):
                        self.add("SWOT-C04", f"{self.m.who(b)}: в анализе «{slug}» нет карточки {fid} — измените "
                                             "адрес", item=bid, link=link, field="refs")

    def c06(self):
        """Пояснение связи можно дописать после сессии: без него — предупреждение, у stable — ошибка."""
        fr = self.m.frame
        for r in as_list(fr.get("refs")):
            r = as_dict(r)
            if r and empty(r.get("why")):
                self.add("SWOT-C06", f"рамка: у связи с {sid(r.get('ref'))} нет пояснения (why) — запишите, какую "
                                     "часть проблемы готовит решение анализа", field="refs")
        for a, c in self.m.factors():
            cid = sid(c.get("id"))
            for r in as_list(c.get("refs")):
                r = as_dict(r)
                if r and empty(r.get("why")):
                    self.add("SWOT-C06", f"{self.m.who(c)}: у источника {sid(r.get('ref'))} нет пояснения (why) — "
                                         "запишите, что запись даёт основанию", item=cid, field="refs")
        for b in self.m.bets:
            bid = sid(b.get("id"))
            for r in self.m.refs(b):
                if empty(r.get("why")):
                    self.add("SWOT-C06", f"{self.m.who(b)}: у связи с {sid(r.get('ref'))} нет пояснения (why) — "
                                         "роль, которую не объяснить, — связь «по близкой теме»: запишите, почему "
                                         "фактор держит ставку, или уберите связь", item=bid,
                             link=f"{bid}→{sid(r.get('ref'))}", field="refs")
            for f in as_list(b.get("filter")):
                f = as_dict(f)
                if f and empty(f.get("why")):
                    self.add("SWOT-C06", f"{self.m.who(b)}: у проверки фильтром ({sid(f.get('ref'))}) нет пояснения "
                                         "(why) — вердикт без причины не оспорить: запишите, почему так", item=bid,
                             field="filter")

    def c07_c09(self):
        for b in self.m.bets:
            bid, w = sid(b.get("id")), self.m.who(b)
            if not self.m.refs(b):
                self.add("SWOT-C08", f"{w}: нет ни одного фактора (refs) — ставка без опоры выдумана: свяжите её с "
                                     "факторами анализа и назовите роль каждого или уберите ставку", item=bid,
                         field="refs")
                continue
            inner, outer = self.m.sides(b)
            stage = b.get("stage")
            if stage == "готова" and not (inner and outer):
                miss = "внешних факторов (трендов и угроз)" if inner else "внутренних факторов (сильных и слабых " \
                                                                          "сторон)"
                self.add("SWOT-C07", f"{w} готова, а {miss} у неё нет — готовой ставку делает хотя бы одна внутренняя "
                                     "и одна внешняя опора с объяснённой ролью: допишите связь или верните стадию "
                                     "«кандидат» и назовите пробел в missing", item=bid)
            if stage == "кандидат" and as_dict(b.get("decision")).get("kind") == "перенести":
                self.add("SWOT-C07", f"{w} — кандидат, а решение — перенести: в Карту гипотез переносят готовую "
                                     "ставку — допишите недостающее и смените стадию или решите исследовать", item=bid)
            if stage == "кандидат" and bool(inner) != bool(outer) and empty(b.get("missing")):
                have, want = ("внутренней", "внешней опоры (тренда или угрозы)") if inner else \
                    ("внешней", "внутренней опоры (сильной или слабой стороны)")
                self.add("SWOT-C09", f"{w} — кандидат только с {have} опорой, а пробел не назван: запишите в missing, "
                                     f"чего не хватает: {want}, данных или эксперта", item=bid, field="missing")

    def c10_c11(self):
        for b in self.m.bets:
            bid, w = sid(b.get("id")), self.m.who(b)
            d = b.get("decision")
            if not isinstance(d, dict) or not d.get("kind"):
                self.add("SWOT-C11", f"{w}: решения нет — по каждой ставке решают: перенести в Карту гипотез, "
                                     "исследовать, отложить с условием возврата или отказаться", item=bid,
                         field="decision")
                continue
            kind = d.get("kind")
            if kind == "отложить" and empty(d.get("return-when")):
                self.add("SWOT-C10", f"{w}: отложена без условия возврата (return-when) — к ставке никто не вернётся: "
                                     "запишите событие, данные или срок", item=bid, field="decision")
            if kind in ("отложить", "отказаться") and empty(d.get("reason")):
                word = "отложена" if kind == "отложить" else "от неё отказались"
                self.add("SWOT-C10", f"{w}: {word} без причины (decision.reason) — решение не перепроверить при "
                                     "пересмотре: запишите причину", item=bid, field="decision")

    def c12(self):
        if self.env.lost_siblings():                    # на фактор может опираться ставка анализа, который не читается
            return
        outside = self.env.sibling_uses()
        for a, c in self.m.factors():
            cid = sid(c.get("id"))
            if cid is None or self.m.uses.get(cid) or outside.get(cid) or txt(c.get("note")):
                continue
            self.add("SWOT-C12", f"{self.m.who(c)}: ни одна ставка на фактор не опирается, и объяснения нет — фактор "
                                 "без ставок — повод проверить полноту: найдите ставку синтетическим вопросом или "
                                 "запишите в note, почему так: значим и ждёт ставки, отложен, дубль или вне рамки",
                     item=cid)

    def c13(self):
        if not self.env.in_layer:
            self.add("SWOT-C13", "анализ лежит вне docs/swot/ — ссылки на записи слоёв стратегии и связи Карты "
                                 "гипотез не сверялись", severity=OUTSIDE_SEVERITY["SWOT-C13"])
            return
        fr = self.m.frame

        def check(where, ref, item=None, field="refs"):
            ref = sid(ref)
            if not ref:
                return
            m = ADDR_LAYER.match(ref)
            if not m:
                return                                   # адрес не по форме называет схема; «—» у фильтра — не адрес
            layer, kind, slug = m.groups()
            path = self.repo / "docs" / layer / f"{kind}.md"
            table = self.env.rows(layer, kind)
            if table is None:
                self.add("SWOT-C13", f"{where}: адрес {ref} ведёт в файл {show(path, self.repo)}, которого нет — "
                                     f"измените вид в адресе или добавьте запись в слое {layer}", item=item,
                         field=field)
                return
            rows, samples = table
            if slug in rows:
                return
            if slug in samples:
                self.add("SWOT-C13", f"{where}: в {show(path, self.repo)} строка «{slug}» — образец шаблона с "
                                     "заглушками <…>, а не запись: ссылка опирается на пустое место — заполните "
                                     "строку в её слое или измените адрес", item=item, field=field)
            else:
                self.add("SWOT-C13", f"{where}: в {show(path, self.repo)} нет строки «{slug}» — измените адрес или "
                                     "добавьте строку в её слое", item=item, field=field)

        for r in as_list(fr.get("refs")):
            check("рамка", as_dict(r).get("ref"))
        for p in as_list(fr.get("participants")):
            check(f"участник «{txt(as_dict(p).get('name'))}»", as_dict(p).get("stakeholder"), field="participants")
        for a, c in self.m.factors():
            for r in as_list(c.get("refs")):
                check(self.m.who(c), as_dict(r).get("ref"), sid(c.get("id")))
        for b in self.m.bets:
            for f in as_list(b.get("filter")):
                check(f"{self.m.who(b)}, фильтр", as_dict(f).get("ref"), sid(b.get("id")), "filter")

    def c14_c18(self):
        """Фильтр через ценности у переносимой ставки; обе находки закрывает действие в самой ставке (act). Проверок нет
        — C18: закрывает проверка, без миссии в профиле — с ref «—» и вопросом владельцу. Проверка «спорит» — C14:
        решение бизнеса о содержании, и пишут его в ставке — не переносят, переформулируют так, что проверка не спорит,
        или в причине решения говорят, почему переносят вопреки проверке, а бизнес причину подтверждает; пока она
        допущение или её подтвердил агент, находка остаётся."""
        for b in self.m.bets:
            d = as_dict(b.get("decision"))
            if d.get("kind") != "перенести":
                continue
            bid, w = sid(b.get("id")), self.m.who(b)
            checks = [as_dict(f) for f in as_list(b.get("filter")) if isinstance(f, dict)]
            if not checks:
                self.add("SWOT-C18", f"{w}: ставку переносят в Карту гипотез без фильтра через ценности — сверьте её "
                                     "с миссией, ценностями и принципами профиля бизнеса и с видением властных "
                                     "стейкхолдеров; миссии нет — проверка с ref «—» и вопросом владельцу", item=bid,
                         field="filter")
            cl = as_dict(d.get("claim"))
            if txt(d.get("reason")) and cl.get("state") == "подтверждено" and norm(cl.get("by")) not in ("", "агент"):
                continue                        # почему переносят вопреки проверке, сказал и подтвердил бизнес
            why = "причину переноса бизнес не подтвердил (decision.claim)" if txt(d.get("reason")) else \
                "в решении нет причины переноса (decision.reason)"
            for f in checks:
                if f.get("verdict") == "спорит":
                    self.add("SWOT-C14", f"{w} спорит с {sid(f.get('ref'))}, а её переносят, и {why} — ставка против "
                                         "установок владельца дойдёт до гипотез без его решения: не переносите её, "
                                         "переформулируйте так, чтобы проверка не спорила, или запишите в причине "
                                         "решения, почему переносят вопреки проверке, и подтвердите причину с "
                                         "владельцем — claim: подтверждено, кто и когда", item=bid, field="filter")

    def c15(self):
        for n in self.m.notes:
            area = n.get("area")
            if area not in CARDS:
                continue
            for i in [sid(x) for x in as_list(n.get("ids"))]:
                if i is None:
                    continue
                if self.m.area.get(i) != area:
                    where = f"она в {AREA_IN[self.m.area[i]]}" if i in self.m.area else "такой карточки в анализе нет"
                    self.add("SWOT-C15", f"заметка о порядке ({AREA_WORD[area].lower()}) называет {i}, а {where} — "
                                         "исправьте номера в заметке", item=i if i in self.m.area else None,
                             ref=self.map_ref, field="order-notes")

    def c16_c17(self):
        if not self.env.in_layer:
            return
        links = self.env.hm()
        for x in links:
            target, kind = x["target"], x["kind"]
            ok = (kind == "bet" and self.m.area.get(target) == "bets") or \
                 (kind == "factor" and self.m.is_factor(target))
            if not ok:
                what = "ставку" if kind == "bet" else "фактор"
                self.add("SWOT-C17", f"Карта гипотез «{x['map']}», {x['id']}: ссылка на {what} {target}, а такой "
                                     "карточки в анализе нет — номер сняли или переиспользовали: измените ссылку в "
                                     "Карте гипотез", item=target if target in self.m.area else None)
        sources = {x["target"] for x in links if x["kind"] == "bet" and x["rel"] == "источник"}
        for b in [] if self.env.lost_maps() else self.m.bets:     # ставку может раскрывать карта, которая не читается
            bid = sid(b.get("id"))
            if as_dict(b.get("decision")).get("kind") == "перенести" and bid not in sources:
                self.add("SWOT-C16", f"{self.m.who(b)}: решено перенести, а цели или гипотезы Карты гипотез со "
                                     f"ссылкой на ставку (swot:bet:{self.slug}/{bid}, род «источник») нет — маркер "
                                     "«в Карте гипотез» не загорится: раскройте ставку в /hypothesis-map-deep-dive",
                         item=bid)

    def f01(self):
        md = self.path.parent / "swot.md"
        if not md.is_file():
            self.add("SWOT-F01", f"рядом нет swot.md — читаемый вид анализа не собран: swot.py build {self.arg}")
            return
        try:
            first = md.read_text(encoding="utf-8").split("\n", 1)[0]
        except (OSError, UnicodeDecodeError):
            first = ""
        mh, mx = MD_HASH.search(first), MD_EXT.search(first)
        if not mh or not mx:
            self.add("SWOT-F01", f"в swot.md нет отметки сборки — файл правили руками или собирали не swot.py: "
                                 f"пересоберите — swot.py build {self.arg}")
        elif mh.group(1) != digest(self.data):
            self.add("SWOT-F01", f"swot.md собран из другой версии swot.yaml — пересоберите: swot.py build {self.arg}")
        elif mx.group(1) != digest(self.env.external()) and not self.env.lost_siblings() + self.env.lost_maps():
            self.add("SWOT-F01", "после сборки изменились связи снаружи — ставки соседних анализов или Карта гипотез: "
                                 f"маркеры в swot.md устарели — пересоберите: swot.py build {self.arg}")


# ------------------------------------------------------------------ история номеров в git

def _git(args: list[str], cwd: Path) -> subprocess.CompletedProcess | None:
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_DROP}
    env["GIT_OPTIONAL_LOCKS"] = "0"
    try:
        return subprocess.run(["git", "-C", str(cwd), "-c", "core.quotepath=off", *args], capture_output=True,
                              env=env, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None


def card_texts(data) -> dict[str, str]:
    d = as_dict(data)
    out = {}
    for a in CARDS:
        for c in as_list(d.get(a)):
            c = as_dict(c)
            i = sid(c.get("id"))
            if i is not None and i not in out:
                out[i] = txt(c.get("action")) if a == "bets" else txt(c.get("text"))
    return out


def git_history(path: Path) -> list[tuple[str, dict]]:
    """Версии файла в истории git от старой к новой: [(коммит, номер → текст)]; нет git или истории — пусто. Версия,
    которую не прочитать, в том числе строго, — не в счёт: её номеров не узнать, а пустая сняла бы их все."""
    if shutil.which("git") is None:
        return []
    r = _git(["rev-parse", "--show-toplevel"], path.parent)
    if r is None or r.returncode:
        return []
    root = Path(r.stdout.decode("utf-8", "replace").strip())
    try:
        rel = path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return []
    r = _git(["log", "--format=%H", f"-n{HISTORY_LIMIT}", "--", rel], root)
    if r is None or r.returncode:
        return []
    out = []
    for h in r.stdout.decode("ascii", "replace").split()[::-1]:
        s = _git(["show", f"{h}:{rel}"], root)
        ids = {}
        if s is not None and not s.returncode:
            try:
                data, errors = ctx.parse_yaml(s.stdout.decode("utf-8", "replace"), merge=True)
            except yaml.YAMLError:
                continue
            if errors:
                continue
            ids = card_texts(data)
        out.append((h, ids))
    return out


def same_card(a: str, b: str) -> bool:
    """Та же карточка — текст тот же или почти тот же: переформулировка, а не новый смысл."""
    wa, wb = words(a), words(b)
    if not wa or not wb:
        return norm(a) == norm(b)
    return len(wa & wb) / len(wa | wb) >= 0.5


def reused_ids(history: list[tuple[str, dict]], current: dict[str, str]) -> list[tuple[str, str, str]]:
    """Номера, снятые в истории и снова выданные другой карточке: [(номер, текст снятой карточки, коммит снятия)]."""
    retired, last, prev = {}, {}, set()
    for commit, ids in history:
        for i in prev - set(ids):
            retired[i] = (last.get(i, ""), commit)
        for i, t in ids.items():
            last[i] = t
        prev = set(ids)
    return [(i, retired[i][0], retired[i][1]) for i, t in current.items()
            if i in retired and not same_card(retired[i][0], t)]


def check_analysis(path: Path, repo: Path, today: datetime.date | None = None) -> list[Finding]:
    return check_analysis_full(path, repo, today)[0]


def check_analysis_full(path: Path, repo: Path, today: datetime.date | None = None) -> tuple[list[Finding], int]:
    """Находки анализа и число предупреждений и подсказок, которые человек решил в файле находок."""
    c = Checker(path, repo, today)
    return c.run(), c.hidden


def print_findings(path: Path, repo: Path, items: list[Finding], name: str = "", hidden: int = 0):
    print(f"{name or path.parent.name} — {show(path, repo)}")
    if not items:
        print("  находок нет")
    for f in items:
        where = "" if f.file == path.name else f"{f.file} · "
        print(f"  {SEV_WORD[f.severity]:<14}  {where}{f.message} ({f.code})")
    c = Counter(f.severity for f in items)
    print(f"  итог: ошибок {c['error']} · предупреждений {c['warning']} · к сведению {c['info']}")
    if hidden:
        print(f"  решены человеком в файле находок и не показаны: {hidden}")


def cmd_check(paths: list[Path], repo: Path, as_json: bool, today: datetime.date | None = None) -> int:
    if not paths:
        msg = f"анализов нет: в {show(repo / DOCS_SWOT, repo)}/ нет */swot.yaml"
        if as_json:
            print("[]")
            print(msg, file=sys.stderr)
        else:
            print(msg)
        return EXIT_OK
    found = []
    for p in paths:
        items, hidden = check_analysis_full(p, repo, today)
        found += items
        if not as_json:
            title = txt(as_dict(as_dict(load_yaml(p)[0]).get("analysis")).get("title"))
            print_findings(p, repo, items, f"Анализ «{title}» ({p.parent.name})" if title else "", hidden)
    if as_json:
        print(json.dumps([asdict(f) for f in found], ensure_ascii=False, indent=1))
    elif len(paths) > 1:
        c = Counter(f.severity for f in found)
        print(f"всего анализов {len(paths)}: ошибок {c['error']} · предупреждений {c['warning']} · "
              f"к сведению {c['info']}")
    return EXIT_FINDINGS if any(f.severity == "error" for f in found) else EXIT_OK


def cmd_index(paths: list[Path], repo: Path, as_json: bool) -> int:
    """Адреса элементов анализов — те, на которые указывают записи общего контекста приложения. Анализу, у которого
    swot.yaml не читается или не проходит схему, — пустой индекс, причина — в stderr, код 1, как у sim.py index: по
    неполному индексу записи общего контекста и находки прогона сверять не с чем; индексы остальных анализов вызова
    выводятся."""
    checkers = [Checker(p, repo) for p in paths]
    rc = EXIT_OK
    why = {c.arg: c.index_problem() for c in checkers}
    for c in checkers:
        if why[c.arg]:
            rc = EXIT_FINDINGS
            print(f"Анализ {c.arg}: адресов нет — {why[c.arg]}, а по неполному индексу записи общего контекста и "
                  f"находки прогона сверять не с чем: исправьте файл (swot.py check {c.arg})", file=sys.stderr)
    if as_json:                # ключ — путь папки анализа от корня репозитория (index_key)
        print(json.dumps({index_key(c.path.parent, repo): {} if why[c.arg] else c.index() for c in checkers},
                         ensure_ascii=False, indent=1))
        return rc
    if not paths:
        print(f"анализов нет: в {show(repo / DOCS_SWOT, repo)}/ нет */swot.yaml")
    for c in checkers:
        idx = {} if why[c.arg] else c.index()
        if not idx:
            continue                                  # причина — в stderr
        title = txt(c.m.frame.get("title"))
        print(f"Адреса анализа «{title}» ({c.arg})" if title else f"Адреса анализа {c.arg}")
        for file, part in idx.items():
            stem = file.removesuffix(".yaml")
            print(f"  {file} — {part['map']} ({STATUS[part['status']]}): записи общего контекста этих элементов — в "
                  f"{stem}.{{comments,changes,marks,findings}}.yaml")
            for ref, e in part["elements"].items():
                tail = f" · {STATUS[e['status']]}" if "status" in e else ""
                print(f"    {ref} — {INDEX_WORD.get(e['kind'], e['kind'])}{tail}")
            if part["links"]:
                print(f"  записи, на которые анализ ссылается, и ставки соседей на его факторы: "
                      f"{', '.join(part['links'])}")
    return rc


NO_DECISION = "решением не закрывают"         # признак act словами — в таблице rules


def cmd_rules(as_json: bool) -> int:
    """Реестр машинных правил: правила слоя (тяжесть у закрытого анализа — STABLE_SEVERITY, вне docs/swot/ —
    OUTSIDE_SEVERITY; act — находку решением не
    закрывают) и коды CTX-… общей проверки, которые check отдаёт через method-context."""
    rows = [(k, r.severity, STABLE_SEVERITY.get(k), OUTSIDE_SEVERITY.get(k), r.act, r.checks, r.source)
            for k, r in ALL_RULES.items()]
    if as_json:
        print(json.dumps([{"code": k, "severity": sev, "stable_severity": st, "outside_severity": out, "act": act,
                           "rule": text, "source": src} for k, sev, st, out, act, text, src in rows],
                         ensure_ascii=False, indent=1))
        return EXIT_OK
    print("| код | тяжесть | что проверяет | источник |")
    print("|---|---|---|---|")
    for k, sev, st, out, act, text, src in rows:
        print(f"| {k} | {sev}{' → ' + st + ' у закрытого анализа' if st else ''}"
              f"{' · ' + out + ' вне docs/swot/' if out else ''}{' · ' + NO_DECISION if act else ''} | {text} | {src} |")
    return EXIT_OK


# ------------------------------------------------------------------ build

def md_cell(s) -> str:
    return txt(s).replace("|", "\\|") or "—"


def claim_words(cl) -> str:
    """Статус формулировки словами: «допущение · агент — Аналитик, ГГГГ-ММ-ДД»."""
    cl = as_dict(cl)
    if not cl:
        return ""
    head = txt(cl.get("state")) or "статус не записан"
    if txt(cl.get("origin")):
        head += f" · {txt(cl.get('origin'))}"
    tail = ", ".join(x for x in (txt(cl.get("by")), txt(str(cl.get("at") or ""))) if x)
    return f"{head} — {tail}" if tail else head


def review_words(fr: dict) -> str:
    """Следующий пересмотр строкой шапки swot.md: дата, события раньше срока и статус формулировки."""
    rv = as_dict(fr.get("review"))
    day, signals = txt(rv.get("at")), texts(rv.get("signals"))
    if day and signals:
        line = f"{day} · раньше срока, если: {'; '.join(signals)}"
    elif day:
        line = day
    elif signals:
        line = f"по событию — {'; '.join(signals)}"
    else:
        line = "не назван"
    cw = claim_words(rv.get("claim"))
    return f"Следующий пересмотр: {line}" + (f" ({cw})" if cw else "")


def render_md(m: Analysis, env: Context, h: str, hx: str) -> str:
    fr = m.frame
    L = [f"<!-- Производный файл: собирает swot.py build из swot.yaml — правится swot.yaml, не этот файл. "
         f"Хэш swot.yaml: sha256:{h}; связи снаружи: sha256:{hx} -->", ""]
    L += [f"# {txt(fr.get('title')) or m.slug}", ""]
    head = ["LinkedSWOT"]
    if fr.get("status") in STATUS:
        head.append(f"{STATUS[fr['status']]} (`{fr['status']}`)")
    L.append(" · ".join(head))
    n = {a: len(m.areas[a]) for a in AREAS}
    ready = sum(1 for b in m.bets if b.get("stage") == "готова")
    decided = sum(1 for b in m.bets if as_dict(b.get("decision")).get("kind") in DECISIONS)
    L += ["", f"Сильных сторон {n['strengths']} · слабых {n['weaknesses']} · трендов {n['trends']} · угроз "
              f"{n['threats']} · ставок {len(m.bets)}: готовых {ready}, кандидатов {len(m.bets) - ready} · с решением "
              f"{decided} из {len(m.bets)}", "", review_words(fr), ""]
    outside = env.sibling_uses()
    hm = env.hm()

    # рамка
    people = []
    for p in as_list(fr.get("participants")):
        p = as_dict(p)
        who = " — ".join(x for x in (txt(p.get("name")), txt(p.get("role"))) if x)
        if who:
            people.append(who)
    problems = [f"`{sid(as_dict(r).get('ref'))}` — {txt(as_dict(r).get('why')) or 'пояснения нет'}"
                for r in as_list(fr.get("refs")) if isinstance(r, dict)]
    rows = [("Объект анализа", txt(fr.get("object"))), ("Какое решение готовит", txt(fr.get("decision"))),
            ("Горизонт", txt(fr.get("horizon"))), ("Цель", txt(fr.get("goal")) or None),
            ("Кто принимает решение", txt(fr.get("owner"))), ("Участники", "; ".join(people) or None),
            ("Ресурс и границы", txt(fr.get("resources")) or None),
            ("Источники", "; ".join(texts(fr.get("sources"))) or None),
            ("Проблема бизнеса (служит)", "; ".join(problems)),
            ("Статус", f"{STATUS[fr['status']]} (`{fr['status']}`)" if fr.get("status") in STATUS else ""),
            ("Формулировка рамки", claim_words(fr.get("claim")) or None)]
    L += ["## Рамка", "", "| поле | значение |", "|---|---|"]
    # пустое поле, которого ждёт проверка рамки (SWOT-S02), — «не заполнено»; необязательное — прочерк
    L += [f"| {k} | {md_cell(v) if v else ('—' if v is None else '— не заполнено')} |" for k, v in rows]
    L.append("")

    def used(cid) -> list[str]:
        out = [f"{b} ({r or 'роль не записана'})" for b, r in m.uses.get(cid, [])]
        out += [f"{b} анализа `{s}` ({r or 'роль не записана'})" for s, b, r in outside.get(cid, [])]
        return out

    def hm_of(cid, rel=None) -> list[str]:
        return [f"{x['id']}" + (f" «{x['name']}»" if x["name"] else "") + f" карты `{x['map']}`"
                + ("" if rel else f" ({x['rel']})")
                for x in hm if x["target"] == cid and (rel is None or x["rel"] == rel)]

    def verdict(b) -> str:
        got = [as_dict(f).get("verdict") for f in as_list(b.get("filter")) if isinstance(f, dict)]
        if not got:
            return "не применён"
        for v in ("спорит", "не ясно"):
            if v in got:
                return v
        return "совпадает"

    # доска словами
    L += ["## Доска", "", "Порядок в области — приоритет: выше — важнее; номер карточки постоянный и приоритетом не "
                         "служит. У фактора — ставки, которые на него опираются; у ставки — опоры: внутренние и "
                         "внешние.", ""]

    def board_area(a):
        L.extend([f"**{AREA_WORD[a]}**", ""])
        if not m.areas[a]:
            L.extend(["Карточек нет.", ""])
            return
        for k, c in enumerate(m.areas[a], 1):
            cid = sid(c.get("id")) or "?"
            bets = sorted({b for b, _ in m.uses.get(cid, [])}, key=id_key)
            bets += [f"{s}/{b}" for s, b, _ in outside.get(cid, [])]
            tail = f"ставки: {', '.join(bets)}" if bets else "ставок нет"
            L.append(f"{k}. **{cid}** {md_cell(c.get('text'))} · {tail}")
        L.append("")

    for a in INTERNAL:
        board_area(a)
    L.extend(["**Ставки**", ""])
    if not m.bets:
        L.extend(["Ставок нет.", ""])
    for k, b in enumerate(m.bets, 1):
        bid = sid(b.get("id")) or "?"
        inner, outer = m.sides(b)
        parts = [f"внутренние: {', '.join(inner) or '—'}", f"внешние: {', '.join(outer) or '—'}",
                 txt(b.get("stage")) or "стадия не записана",
                 as_dict(b.get("decision")).get("kind") or "решения нет"]
        if env.in_layer and hm_of(bid, "источник"):
            parts.append("в Карте гипотез")
        L.append(f"{k}. **{bid}** {md_cell(m.bet_line(b))} · {' · '.join(parts)}")
    L.append("")
    for a in EXTERNAL:
        board_area(a)

    # факторы
    L += ["## Факторы", ""]
    for a in AREAS:
        L += [f"### {AREA_WORD[a]}", ""]
        if not m.areas[a]:
            L += ["Карточек нет.", ""]
            continue
        for c in m.areas[a]:
            cid = sid(c.get("id")) or "?"
            L += [f"#### {cid}. {txt(c.get('text')) or '(без текста)'}", ""]
            items = []
            basis = as_dict(c.get("basis"))
            if basis:
                b0 = txt(basis.get("kind")) or "вид не записан"
                b0 += f" — {txt(basis.get('source'))}" if txt(basis.get("source")) else " — источник не записан"
                if sid(basis.get("date")):
                    b0 += f" · дата {sid(basis.get('date'))}"
                if sid(basis.get("checked")):
                    b0 += f" · проверено {sid(basis.get('checked'))}"
                items.append(f"- **Основание:** {b0}")
            else:
                items.append("- **Основание:** не записано")
            for key, label in (("limits", "Границы вывода"), ("recheck", "Проверить снова"),
                               ("expect", "Ожидание"), ("check", "Условие проверки"), ("observed", "Наблюдение")):
                if txt(basis.get(key)):
                    items.append(f"- **{label}:** {txt(basis.get(key))}")
            unk = texts(basis.get("unknown"))
            if unk:
                items.append(f"- **Неизвестно:** {'; '.join(unk)}")
            if sid(c.get("from")):
                items.append(f"- **Выделена из:** {m.label(sid(c.get('from')))}"
                             if sid(c.get("from")) in m.card else f"- **Выделена из:** {sid(c.get('from'))}")
            src = [f"`{sid(as_dict(r).get('ref'))}` — {txt(as_dict(r).get('why')) or 'пояснения нет'}"
                   for r in as_list(c.get("refs")) if isinstance(r, dict)]
            if src:
                items.append(f"- **Источники:** {'; '.join(src)}")
            u = used(cid)
            items.append(f"- **В ставках:** {', '.join(u)}" if u else "- **В ставках:** ставок нет")
            back = hm_of(cid)
            if back:
                items.append(f"- **Из Карты гипотез:** {'; '.join(back)}")
            if txt(c.get("note")):
                items.append(f"- **Заметка:** {txt(c.get('note'))}")
            if claim_words(c.get("claim")):
                items.append(f"- **Формулировка:** {claim_words(c.get('claim'))}")
            L += items + [""]

    # ставки
    L += ["## Ставки", ""]
    if not m.bets:
        L += ["Ставок нет.", ""]
    for b in m.bets:
        bid = sid(b.get("id")) or "?"
        L += [f"### {bid}. {m.bet_line(b) or '(без текста)'}", ""]
        d = as_dict(b.get("decision"))
        state = [txt(b.get("stage")) or "стадия не записана", f"решение: {d.get('kind') or 'нет'}",
                 f"фильтр: {verdict(b)}"]
        if env.in_layer:
            src = hm_of(bid, "источник")
            if src or d.get("kind") == "перенести":
                state.append(f"в Карте гипотез: {'; '.join(src) if src else 'связи пока нет'}")
        L += [" · ".join(state), ""]
        L += [f"- **Действие:** {md_cell(b.get('action'))}", f"- **Ценность:** {md_cell(b.get('value'))}", ""]
        refs = m.refs(b)
        if refs:
            L += ["| сторона | фактор | роль | почему |", "|---|---|---|---|"]
            for r in refs:
                kind, slug, fid = m.resolve(r.get("ref"))
                if kind == "local":
                    what = m.label(fid) if fid in m.card else f"{fid} (нет в анализе)"
                elif kind == "other":
                    other = env.sibling(slug)
                    what = f"{fid} анализа `{slug}`" + (f" «{short(txt(other.card[fid].get('text')), 48)}»"
                                                         if other and fid in other.card else "")
                else:
                    what = sid(r.get("ref")) or "?"
                sd = {"internal": "внутренняя", "external": "внешняя"}.get(side_of(fid), "—")
                L.append(f"| {sd} | {md_cell(what)} | {md_cell(r.get('rel'))} | "
                         f"{md_cell(r.get('why')) if txt(r.get('why')) else 'пояснения нет'} |")
            L.append("")
        else:
            L += ["Опор нет: ставка ни на один фактор не опирается.", ""]
        items = []
        miss = texts(b.get("missing"))
        if miss:
            items.append(f"- **Чего не хватает:** {'; '.join(miss)}")
        checks = [as_dict(f) for f in as_list(b.get("filter")) if isinstance(f, dict)]
        if checks:
            items.append("- **Фильтр через ценности:**")
            items += [f"  - `{sid(f.get('ref'))}` — {txt(f.get('verdict')) or 'вердикта нет'}: "
                      f"{txt(f.get('why')) or 'пояснения нет'}" for f in checks]
        else:
            items.append("- **Фильтр через ценности:** не применён")
        if d.get("kind"):
            line = f"- **Решение:** {d['kind']}"
            if txt(d.get("reason")):
                line += f" — {txt(d.get('reason'))}"
            if claim_words(d.get("claim")):
                line += f" ({claim_words(d.get('claim'))})"
            items.append(line)
            if txt(d.get("return-when")):
                items.append(f"- **Вернуться, когда:** {txt(d.get('return-when'))}")
        else:
            items.append("- **Решение:** не принято")
        prot = as_dict(b.get("protocol"))
        pr = [f"  - {label}: {txt(prot.get(key))}" for key, label in PROTOCOL if txt(prot.get(key))]
        if pr:
            items += ["- **Протокол:**"] + pr
        if txt(b.get("note")):
            items.append(f"- **Заметка:** {txt(b.get('note'))}")
        if claim_words(b.get("claim")):
            items.append(f"- **Формулировка:** {claim_words(b.get('claim'))}")
        L += items + [""]

    # порядок
    L += ["## Порядок", ""]
    if m.notes:
        L += ["| область | карточки | почему так |", "|---|---|---|"]
        for nt in m.notes:
            ids = [sid(x) for x in as_list(nt.get("ids")) if sid(x)]
            cards = f"сверху вниз: {', '.join(ids)}" if ids else "вся область"
            if nt.get("preliminary") is True:
                cards += " · порядок предварительный"
            L.append(f"| {AREA_WORD.get(nt.get('area'), '?')} | {md_cell(cards)} | {md_cell(nt.get('text'))} |")
    else:
        L.append("Заметок о порядке нет.")
    L.append("")

    # пробелы
    gaps = [] if review_named(fr) else ["- **Следующий пересмотр:** не назван — ни даты, ни событий (`review`)"]
    lone = []
    for a, c in m.factors():
        cid = sid(c.get("id")) or "?"
        if not m.uses.get(cid) and not outside.get(cid):
            lone.append(f"{cid} — {txt(c.get('note'))}" if txt(c.get("note")) else f"{cid} — объяснения нет")
    if lone:
        gaps.append(f"- **Факторы без ставок:** {'; '.join(lone)}")
    cands = [f"{sid(b.get('id'))} — " + ("; ".join(texts(b.get("missing"))) or "чего не хватает, не названо")
             for b in m.bets if b.get("stage") == "кандидат"]
    if cands:
        gaps.append(f"- **Кандидаты:** {'; '.join(cands)}")
    nodec = [sid(b.get("id")) or "?" for b in m.bets if not as_dict(b.get("decision")).get("kind")]
    if nodec:
        gaps.append(f"- **Ставки без решения:** {', '.join(nodec)}")
    nowhy = [f"{sid(b.get('id'))} → {sid(r.get('ref'))}" for b in m.bets for r in m.refs(b) if empty(r.get("why"))]
    if nowhy:
        gaps.append(f"- **Связи без пояснения:** {', '.join(nowhy)}")
    unknown = [f"{sid(c.get('id'))}: {'; '.join(texts(as_dict(c.get('basis')).get('unknown')))}"
               for a, c in m.factors() if texts(as_dict(c.get("basis")).get("unknown"))]
    if unknown:
        gaps.append(f"- **Неизвестное в основаниях:** {' · '.join(unknown)}")
    nobasis = [sid(c.get("id")) or "?" for a, c in m.factors() if not isinstance(c.get("basis"), dict)]
    if nobasis:
        gaps.append(f"- **Факторы без основания:** {', '.join(nobasis)}")
    novalues = [sid(b.get("id")) or "?" for b in m.bets
                if any(sid(as_dict(f).get("ref")) == "—" for f in as_list(b.get("filter")))]
    if novalues:
        gaps.append(f"- **Фильтр без опоры на миссию и ценности:** {', '.join(novalues)} — вопрос владельцу")
    if env.in_layer:
        sources = {x["target"] for x in hm if x["kind"] == "bet" and x["rel"] == "источник"}
        lost = [sid(b.get("id")) or "?" for b in m.bets
                if as_dict(b.get("decision")).get("kind") == "перенести" and sid(b.get("id")) not in sources]
        if lost:
            gaps.append(f"- **Решено перенести, а Карта гипотез на ставку не ссылается:** {', '.join(lost)}")
    pending = [where for where, cl, *_ in m.claims() if as_dict(cl).get("state") == "допущение"]
    if pending:
        gaps.append(f"- **Ждут подтверждения владельца:** {', '.join(pending)}")
    L += ["## Пробелы", ""] + (gaps or ["Пробелов нет."]) + [""]

    # связи со слоями
    links = [("рамка", "служит", sid(as_dict(r).get("ref")), txt(as_dict(r).get("why")))
             for r in as_list(fr.get("refs")) if isinstance(r, dict)]
    links += [(f"участник {txt(as_dict(p).get('name'))}", "стейкхолдер", sid(as_dict(p).get("stakeholder")), "")
              for p in as_list(fr.get("participants")) if sid(as_dict(p).get("stakeholder"))]
    for a, c in m.factors():
        links += [(sid(c.get("id")) or "?", txt(as_dict(r).get("rel")) or "источник", sid(as_dict(r).get("ref")),
                   txt(as_dict(r).get("why"))) for r in as_list(c.get("refs")) if isinstance(r, dict)]
    for b in m.bets:
        links += [(f"{sid(b.get('id'))}, фильтр", txt(as_dict(f).get("verdict")), sid(as_dict(f).get("ref")),
                   txt(as_dict(f).get("why"))) for f in as_list(b.get("filter"))
                  if isinstance(f, dict) and sid(f.get("ref")) != "—"]
    L += ["## Связи со слоями", ""]
    if links:
        L += ["| откуда | связь | куда | почему |", "|---|---|---|---|"]
        L += [f"| {md_cell(a)} | {md_cell(r)} | `{md_cell(t)}` | {md_cell(w)} |" for a, r, t, w in links]
    else:
        L.append("Связей со слоями нет.")
    if hm:
        L += ["", "Из Карты гипотез:", "", "| элемент | карта | связь | куда |", "|---|---|---|---|"]
        L += [f"| {md_cell(x['id'] + (' «' + x['name'] + '»' if x['name'] else ''))} | `{x['map']}` | "
              f"{md_cell(x['rel'])} | {md_cell(x['target'])} |" for x in hm]
    return "\n".join(L).rstrip() + "\n"


def build_one(path: Path, repo: Path) -> int:
    data, err = load_yaml(path)
    if err or not isinstance(data, dict):
        print(f"не собран: {show(path, repo)} {err or 'пуст или не словарь — исправьте swot.yaml'}")
        return EXIT_FINDINGS
    errs = schema_errors("swot", data)
    if errs:
        print(f"не собран: {show(path, repo)} не проходит схему — сначала swot.py check:")
        for pth, msg, *_ in errs[:20]:
            print(f"  {fmt_path(pth)}: {msg}")
        if len(errs) > 20:
            print(f"  … и ещё {len(errs) - 20}")
        return EXIT_FINDINGS
    slug = path.parent.name
    env = Context(path, repo, slug)
    lost = [f"анализ «{x}»" for x in env.lost_siblings()] + [f"карта «{x}» Карты гипотез" for x in env.lost_maps()]
    if lost:
        print(f"внимание: не читается {', '.join(lost)} — этих связей в {show(path.parent / 'swot.md', repo)} нет: "
              "исправьте и соберите снова", file=sys.stderr)
    md = render_md(Analysis(data, slug), env, digest(data), digest(env.external()))
    target = path.parent / "swot.md"
    old = target.read_text(encoding="utf-8") if target.is_file() else None
    if old == md:
        print(f"без изменений: {show(target, repo)}")
    else:
        target.write_text(md, encoding="utf-8")
        print(f"собран: {show(target, repo)}")
    return EXIT_OK


def cmd_build(paths: list[Path], repo: Path) -> int:
    if not paths:
        print(f"анализов нет: в {show(repo / DOCS_SWOT, repo)}/ нет */swot.yaml")
        return EXIT_OK
    rc = EXIT_OK
    for p in paths:
        rc = max(rc, build_one(p, repo))
    return rc


# ------------------------------------------------------------------ new

def slugify(name: str, limit: int = 48) -> str:
    s = "".join(TRANSLIT.get(ch, ch) for ch in name.lower())
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if len(s) > limit:
        s = s[:limit].rsplit("-", 1)[0] if "-" in s[:limit] else s[:limit]
    return s.strip("-")


def yq(s: str) -> str:
    """Строка YAML в двойных кавычках (JSON-строка — валидный YAML)."""
    return json.dumps(s, ensure_ascii=False)


def new_text(name: str, frame: dict) -> str:
    hints = (("object", "объект анализа — организация, продукт, команда или человек: он задаёт границу внутреннего "
                        "и внешнего"),
             ("decision", "какое решение готовит анализ"),
             ("horizon", "горизонт — до какого срока смотрим"),
             ("goal", "цель, с учётом которой ищут ставки, если она уже есть"),
             ("owner", "кто принимает решение"),
             ("participants", "[{name: …, role: …, stakeholder: business:stakeholder:<slug>}]"),
             ("resources", "доступный ресурс, обязательства и границы изменений"),
             ("sources", "[материалы и имеющиеся карты]"),
             ("refs", "[{ref: business:business-problem:<slug>, rel: служит, why: …}]"),
             ("review", "{at: YYYY-MM-DD, signals: [события, по которым анализ пересматривают раньше срока]}"))
    lines = ["# Анализ LinkedSWOT по схеме .claude/skills/swot-deep-dive/schemas/swot.schema.json.",
             "# Читаемый вид — swot.md рядом, его собирает swot.py build.",
             "swot: 1", "analysis:", f"  title: {yq(name)}"]
    for key, hint in hints:
        val = txt(frame.get(key))
        lines.append(f"  {key}: {yq(val)}" if val else f"  # {key}: {hint}")
    lines += ["  status: draft", "strengths: []", "weaknesses: []", "trends: []", "threats: []", "bets: []", ""]
    return "\n".join(lines)


def cmd_new(name: str, frame: dict, repo: Path) -> int:
    base = slugify(name)
    if not base:
        raise UsageError(f"из имени «{name}» не выходит slug: нужны буквы или цифры")
    root = repo / DOCS_SWOT
    slug, k = base, 1
    while (root / slug).exists():
        k += 1
        slug = f"{base}-{k}"
    print(f"завожу как `{slug}`")
    folder = root / slug
    folder.mkdir(parents=True)
    path = folder / "swot.yaml"
    path.write_text(new_text(name, frame), encoding="utf-8")
    print(f"создан: {show(path, repo)}")
    build_one(path, repo)
    print("дальше: рамка — объект, решение, горизонт, кто решает, проблема бизнеса; что не заполнено, покажет "
          f"swot.py check {slug}")
    return EXIT_OK


# ------------------------------------------------------------------ prep-pdf

def esc(s) -> str:
    return html.escape(txt(s) if not isinstance(s, str) else s.strip(), quote=True)


def css_string(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def minutes(m: int) -> str:
    return f"{m // 60}:{m % 60:02d}"


def find_chrome() -> str | None:
    env = os.environ.get("CHROME")
    if env:
        return shutil.which(env) or (env if Path(env).is_file() else None)
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        p = shutil.which(name)
        if p:
            return p
    return None


VOWELS = set("аеёиоуыэюяaeiouy")
LONG_WORD = re.compile(r"[А-Яа-яЁё]{13,}")       # длиннее, чем помещается в узкую ячейку


def hyphen_points(w: str) -> list[int]:
    """Места переноса слова: после гласной перед слогом «согласная + гласная» или между согласными; в обеих частях —
    гласная и не меньше двух букв; ь, ъ и й не отрываются от предыдущей буквы."""
    low, pts = w.lower(), []
    for k in range(2, len(w) - 1):
        left, right = low[:k], low[k:]
        a, b = left[-1], right[0]
        if not (a.isalpha() and b.isalpha()) or b in "ьъй" or b in VOWELS:
            continue
        if not (VOWELS & set(left) and VOWELS & set(right)):
            continue
        if (a in VOWELS and right[1] in VOWELS) or a not in VOWELS:
            pts.append(k)
    return pts


def soft(s: str) -> str:
    """Мягкие переносы в длинных русских словах: узкая ячейка переносит слово по слогу, а не рвёт его."""
    def put(mt):
        w = mt.group(0)
        out, last = [], 0
        for k in hyphen_points(w):
            out.append(w[last:k])
            last = k
        out.append(w[last:])
        return "\u00ad".join(out)
    return LONG_WORD.sub(put, s)


# Ширина знака в долях кегля — с запасом против системных sans (Noto Sans, Segoe UI, Helvetica): строку карточки доски
# считают по ней, и она не выходит за край, какой бы шрифт ни подставила система.
GLYPH_WIDE = set("жмшщыюфЖМШЩЫЮФmwMW%—…№@")
GLYPH_NARROW = set(".,:;!|'ilIjtfr()[]")
GLYPH_MID = set("-–«»\"/?")


def text_em(s: str) -> float:
    """Ширина строки в долях кегля — оценка сверху."""
    em = 0.0
    for ch in s:
        if ch == " ":
            em += 0.3
        elif ch in GLYPH_WIDE:
            em += 1.1 if ch.isupper() else 1.0
        elif ch in GLYPH_NARROW:
            em += 0.42
        elif ch in GLYPH_MID:
            em += 0.58
        elif ch.isdigit():
            em += 0.62
        elif ch.isupper():
            em += 0.8
        elif ch.isalpha():
            em += 0.64
        else:
            em += 0.75
    return em


def wrap_label(text: str, widths: list[float], size: float) -> list[str]:
    """Строки карточки доски: i-я строка не шире widths[i] мм при кегле size мм, строк — не больше len(widths).
    Перенос — по словам; длинное слово — по своему дефису, по слогу, иначе по пределу; не вместилось — многоточие."""
    def room(i):
        return widths[min(i, len(widths) - 1)] / size

    out, cur = [], ""
    for w in txt(text).split():
        while text_em(w) > room(len(out)):          # слово длиннее строки
            if cur:
                out.append(cur)
                cur = ""
            r = room(len(out))
            cut = [k + 1 for k in range(2, len(w) - 1) if w[k] == "-" and text_em(w[:k + 1]) <= r]
            if cut:
                out.append(w[:cut[-1]])
                w = w[cut[-1]:]
                continue
            pts = [k for k in hyphen_points(w) if text_em(w[:k] + "-") <= r]
            k = pts[-1] if pts else max([1] + [j for j in range(1, len(w)) if text_em(w[:j] + "-") <= r])
            out.append(w[:k] + "-")
            w = w[k:]
        if not cur:
            cur = w
        elif text_em(f"{cur} {w}") <= room(len(out)):
            cur += " " + w
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    if len(out) > len(widths):
        out = out[:len(widths)]
        last, r = out[-1], room(len(widths) - 1)
        while last and text_em(last + "…") > r:
            last = last[:-1]
        out[-1] = last.rstrip(" ,;:—-") + "…"
    return out


# Заготовка доски: три колонки нотации автора — внутренние факторы слева (сильные сверху, слабые снизу), ставки в
# середине, внешние справа (тренды сверху, угрозы снизу); единица рисунка — мм, цвета — классы .bd-* в prep.css.
BOARD_W, BOARD_H = 277.0, 156.0
SIDE_W, GAP = 84.0, 3.0
CARD_H, CARD_GAP = 14.0, 2.2        # карточка фактора: номер, три строки текста, третья — левее ярлыков ставок
BET_H = 17.4                        # карточка ставки: номер и стадия, три строки текста, ярлыки опор под ними
TAG_GAP = 0.8


def tag_width(lab: str) -> float:
    return 1.5 + 1.45 * len(lab)


def board_svg(m: Analysis | None) -> str:
    """Альбомный лист «Заготовка доски»: карточки анализа, если он есть, и пустые места для новых."""
    mid_w = BOARD_W - 2 * SIDE_W - 2 * GAP
    xl, xm, xr = 0.0, SIDE_W + GAP, SIDE_W + GAP + mid_w + GAP
    head_h = 7.0
    out = [f'<svg class="board-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BOARD_W:.1f} {BOARD_H:.1f}" '
           f'width="{BOARD_W}mm" height="{BOARD_H}mm" preserveAspectRatio="xMinYMin meet">']
    for x, w, cls, title in ((xl, SIDE_W, "bd-in", "ВНУТРЕННИЕ ФАКТОРЫ"), (xm, mid_w, "bd-bets", "СТРАТЕГИЧЕСКИЕ СТАВКИ"),
                             (xr, SIDE_W, "bd-out", "ВНЕШНИЕ ФАКТОРЫ")):
        out.append(f'<rect class="{cls}" x="{x:.2f}" y="0" width="{w:.2f}" height="{BOARD_H:.2f}" rx="1.2"/>')
        out.append(f'<text class="bd-block" x="{x + 2.4:.2f}" y="4.8" font-size="2.6">{esc(title)}</text>')
    uses = {} if m is None else m.uses

    def tags(x, y, labels, anchor_right=True, cls="bd-tag"):
        """Ярлыки номеров у края карточки: справа налево (anchor_right) или слева направо."""
        cx = x
        for lab in labels:
            w = tag_width(lab)
            rx = cx - w if anchor_right else cx
            out.append(f'<rect class="{cls}" x="{rx:.2f}" y="{y:.2f}" width="{w:.2f}" height="3.2" rx="0.6"/>')
            out.append(f'<text class="bd-tagtext" x="{rx + w / 2:.2f}" y="{y + 2.35:.2f}" font-size="2" '
                       f'text-anchor="middle">{esc(lab)}</text>')
            cx = rx - TAG_GAP if anchor_right else rx + w + TAG_GAP

    def area(a, x, y0, h):
        out.append(f'<text class="bd-area" x="{x + 2.4:.2f}" y="{y0 + 4.2:.2f}" font-size="2.5">'
                   f'{esc(AREA_WORD[a].upper())}</text>')
        cards = m.areas[a] if m is not None else []
        cw = (SIDE_W - 2 * 2.4 - CARD_GAP) / 2
        top = y0 + 6.2
        rows = max(1, int((h - 6.2 + CARD_GAP) // (CARD_H + CARD_GAP)))
        cap = rows * 2
        shown = cards[:cap - 1] if len(cards) > cap else cards
        for k in range(cap):
            cx = x + 2.4 + (k % 2) * (cw + CARD_GAP)
            cy = top + (k // 2) * (CARD_H + CARD_GAP)
            if k < len(shown):
                c = shown[k]
                cid = sid(c.get("id")) or "?"
                out.append(f'<rect class="bd-card bd-{a}" x="{cx:.2f}" y="{cy:.2f}" width="{cw:.2f}" '
                           f'height="{CARD_H:.2f}" rx="0.8"/>')
                out.append(f'<text class="bd-id" x="{cx + 1.4:.2f}" y="{cy + 3.2:.2f}" font-size="2.2">'
                           f'{esc(cid)}</text>')
                bets = sorted({b for b, _ in uses.get(cid, [])}, key=id_key)[:4]
                # третья строка — левее ярлыков ставок, если для неё остаётся место
                third = cw - 3.4 - sum(tag_width(b) + TAG_GAP for b in bets)
                widths = [cw - 2.8] * 2 + ([third] if third >= 12 else [])
                ly = cy + 6.0
                for line in wrap_label(txt(c.get("text")), widths, 2.05):
                    out.append(f'<text class="bd-text" x="{cx + 1.4:.2f}" y="{ly:.2f}" font-size="2.05">'
                               f'{esc(line)}</text>')
                    ly += 2.6
                if bets:
                    tags(cx + cw - 1.0, cy + CARD_H - 4.0, bets[::-1])
            elif k == len(shown) and len(cards) > len(shown):
                out.append(f'<text class="bd-more" x="{cx + cw / 2:.2f}" y="{cy + CARD_H / 2 + 1:.2f}" '
                           f'font-size="2.4" text-anchor="middle">ещё {len(cards) - len(shown)} — в swot.md</text>')
            else:
                out.append(f'<rect class="bd-slot bd-slot-{a}" x="{cx:.2f}" y="{cy:.2f}" width="{cw:.2f}" '
                           f'height="{CARD_H:.2f}" rx="0.8"/>')

    half = (BOARD_H - head_h) / 2
    area("strengths", xl, head_h, half)
    area("weaknesses", xl, head_h + half, half)
    area("trends", xr, head_h, half)
    area("threats", xr, head_h + half, half)
    out.append(f'<line class="bd-split" x1="{xl + 2:.2f}" y1="{head_h + half:.2f}" x2="{xl + SIDE_W - 2:.2f}" '
               f'y2="{head_h + half:.2f}"/>')
    out.append(f'<line class="bd-split" x1="{xr + 2:.2f}" y1="{head_h + half:.2f}" x2="{xr + SIDE_W - 2:.2f}" '
               f'y2="{head_h + half:.2f}"/>')
    # ставки: ярлыки внутренних опор — у левого края, внешних — у правого
    bets = m.bets if m is not None else []
    bh = BET_H
    rows = int((BOARD_H - head_h - 2 + CARD_GAP) // (bh + CARD_GAP))
    bw = mid_w - 2 * 2.4
    for k in range(rows):
        cx, cy = xm + 2.4, head_h + 1.5 + k * (bh + CARD_GAP)
        if k < len(bets) and not (k == rows - 1 and len(bets) > rows):
            b = bets[k]
            bid = sid(b.get("id")) or "?"
            out.append(f'<rect class="bd-card bd-bet" x="{cx:.2f}" y="{cy:.2f}" width="{bw:.2f}" height="{bh:.2f}" '
                       f'rx="0.8"/>')
            out.append(f'<text class="bd-id" x="{cx + 1.4:.2f}" y="{cy + 3.3:.2f}" font-size="2.2">{esc(bid)}'
                       f'{" · " + esc(b.get("stage")) if txt(b.get("stage")) else ""}</text>')
            ly = cy + 6.3
            for line in wrap_label(m.bet_line(b), [bw - 2.8] * 3, 2.15):
                out.append(f'<text class="bd-text" x="{cx + 1.4:.2f}" y="{ly:.2f}" font-size="2.15">{esc(line)}</text>')
                ly += 2.7
            inner, outer = m.sides(b)
            if inner:
                tags(cx + 1.2, cy + bh - 4.0, inner[:5], anchor_right=False, cls="bd-tag-in")
            if outer:
                tags(cx + bw - 1.2, cy + bh - 4.0, outer[::-1][:5], cls="bd-tag-out")
        elif k == rows - 1 and len(bets) > rows:
            out.append(f'<text class="bd-more" x="{cx + bw / 2:.2f}" y="{cy + bh / 2 + 1:.2f}" font-size="2.4" '
                       f'text-anchor="middle">ещё {len(bets) - rows + 1} — в swot.md</text>')
        else:
            out.append(f'<rect class="bd-slot bd-slot-bets" x="{cx:.2f}" y="{cy:.2f}" width="{bw:.2f}" '
                       f'height="{bh:.2f}" rx="0.8"/>')
            out.append(f'<text class="bd-hint" x="{cx + 1.6:.2f}" y="{cy + bh / 2 + 0.9:.2f}" font-size="2.2">'
                       '…………………………, чтобы ……………………………</text>')
    out.append("</svg>")
    return "\n".join(out)


def prep_html(prep: dict, m: Analysis | None, rel: str) -> str:
    frame, session = as_dict(prep.get("frame")), as_dict(prep.get("session"))
    af = m.frame if m is not None else {}

    def fr(key):
        return txt(frame.get(key)) or txt(af.get(key))

    participants = [as_dict(x) for x in as_list(prep.get("participants"))]
    pid = {sid(p.get("id")): p for p in participants}
    areas = [as_dict(x) for x in as_list(prep.get("areas"))]
    nq = sum(len(as_list(a.get("questions"))) for a in areas)
    title = txt(prep.get("title")) or "Подготовка к сессии"
    name = txt(af.get("title"))

    def person(p):
        return " — ".join(x for x in (txt(p.get("role")), txt(p.get("name"))) if x)

    def ul(items, cls="list"):
        items = [x for x in items if x]
        return f'<ul class="{cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>" if items else ""

    def checklist(items):
        return ('<ul class="check">' + "".join(f'<li><span class="box"></span><span>{esc(x)}</span></li>'
                                                for x in items) + "</ul>") if items else ""

    B, toc = [], []
    facts = [("Объект анализа", fr("object")), ("Какое решение готовим", fr("decision")), ("Горизонт", fr("horizon")),
             ("Цель", fr("goal")), ("Кто принимает решение", fr("owner")), ("Ресурс и границы", fr("resources")),
             ("Когда", txt(session.get("when"))),
             ("Длительность", f"{session['duration']} минут" if isinstance(session.get("duration"), int) else ""),
             ("Формат", txt(session.get("format"))), ("Ведущий", txt(session.get("facilitator"))),
             ("Ведёт доску", txt(session.get("scribe")))]
    grid = "".join(f'<div class="kv"><div class="k">{esc(k)}</div><div class="v">'
                   f'{esc(v) if v else "<span class=muted>—</span>"}</div></div>' for k, v in facts)
    counts = (f"Участников {len(participants)} · вопросов {nq} · кандидатов {len(as_list(prep.get('candidates')))} · "
              f"опор фильтра {len(as_list(prep.get('filter')))}")

    def cover():
        items = "".join(f'<li><span class="toc-n">{n_}</span><span>{esc(t_)}</span></li>' for n_, t_ in toc)
        items += ('<li><span class="toc-n">—</span><span>Заготовка доски — альбомный лист, на нём собирают анализ во '
                  'время сессии</span></li>')
        sub = f"Анализ «{esc(name)}»" if name else f"Анализ {esc(sid(prep.get('analysis')) or '')}"
        return f"""<section class="cover">
<div class="kicker">Подготовка к сессии · LinkedSWOT</div>
<h1>{esc(title)}</h1>
<div class="cover-sub">{sub}</div>
<div class="cover-grid">{grid}</div>
<div class="cover-toc"><div class="k">в документе</div><ol>{items}</ol></div>
<div class="cover-foot"><div>{counts}</div>
<div class="muted">Анализ — {esc(rel)}.</div></div>
</section>"""

    def sec(title_, body, cls=""):
        toc.append((len(toc) + 1, title_))
        return f'<section class="sec {cls}"><h2><span class="num">{len(toc)}</span>{esc(title_)}</h2>{body}</section>'

    bz = as_dict(prep.get("business"))
    body = f'<p class="lead">{esc(bz.get("summary"))}</p>' if txt(bz.get("summary")) else ""
    fl = [as_dict(x) for x in as_list(bz.get("facts"))]
    if fl:
        body += ('<h3>Что знаем</h3><table class="tbl facts"><colgroup><col style="width:66%"><col style="width:34%">'
                 '</colgroup><thead><tr><th>факт</th><th>откуда</th></tr></thead><tbody>' +
                 "".join(f'<tr><td>{esc(f.get("text"))}</td><td class="muted">{esc(f.get("source"))}</td></tr>'
                         for f in fl) + "</tbody></table>")
    if texts(bz.get("gaps")):
        body += '<h3>Чего не знаем — спросить до сессии или в её начале</h3>' + checklist(texts(bz.get("gaps")))
    sources = texts(frame.get("sources")) or texts(af.get("sources"))
    if sources:
        body += '<h3>На что опирается анализ</h3>' + ul([esc(x) for x in sources])
    if body:
        B.append(sec("Что знаем о бизнесе и чего не знаем", body))

    if participants:
        trs = []
        for p in participants:
            role = f'<div class="strong">{esc(p.get("role"))}</div>'
            if txt(p.get("name")):
                role += f'<div class="muted">{esc(p.get("name"))}</div>'
            trs.append(f'<tr><td>{role}</td><td>{esc(p.get("area"))}</td>'
                       f'<td>{esc(SESSION_ROLE.get(p.get("session_role"), "")) or "—"}</td>'
                       f'<td>{ul([esc(x) for x in texts(p.get("ask"))], "list tight")}</td>'
                       f'<td>{ul([esc(x) for x in texts(p.get("dig"))], "list tight")}</td></tr>')
        B.append(sec("Участники", '<table class="tbl people"><colgroup><col style="width:18%"><col style="width:22%">'
                                  '<col style="width:13%"><col style="width:25%"><col style="width:22%"></colgroup>'
                                  '<thead><tr><th>кто</th><th>за что отвечает</th><th>роль на сессии</th>'
                                  '<th>что спросить</th><th>куда копать</th></tr></thead><tbody>' + "".join(trs) +
                                  "</tbody></table>"))

    waves = [as_dict(x) for x in as_list(prep.get("waves"))]
    if waves:
        t, trs = 0, []
        for k, w in enumerate(waves, 1):
            mins = w.get("minutes") if isinstance(w.get("minutes"), int) else 0
            tags = "".join(f'<span class="tag tag-{f}">{FOCUS[f]}</span>' for f in as_list(w.get("focus"))
                           if f in FOCUS)
            trs.append(f'<tr><td class="num-cell">{minutes(t)}–{minutes(t + mins)}</td><td class="num-cell">{mins}</td>'
                       f'<td><div class="strong">Волна {k}. {esc(w.get("title"))}</div>'
                       f'<div class="muted">{esc(w.get("goal"))}</div></td><td>{tags}</td></tr>')
            t += mins
        dur = session.get("duration") if isinstance(session.get("duration"), int) else None
        note = f"Всего {t} мин" + (f" из {dur}" if dur else "")
        if dur and dur != t:
            note += f" — план {'длиннее' if t > dur else 'короче'} сессии на {abs(t - dur)} мин"
        B.append(sec("План сессии волнами", '<table class="tbl agenda"><colgroup><col style="width:14%">'
                                            '<col style="width:7%"><col style="width:52%"><col style="width:27%">'
                                            '</colgroup><thead><tr><th>время</th><th>мин</th><th>волна и что получится'
                                            '</th><th>что наполняет</th></tr></thead><tbody>' + "".join(trs) +
                                            f'</tbody></table><div class="muted small after">{esc(note)}</div>'))

    if areas:
        body = ""
        for a in areas:
            key = a.get("area")
            qs = []
            for j, q in enumerate([as_dict(x) for x in as_list(a.get("questions"))], 1):
                probes = "".join(f"<li>{esc(x)}</li>" for x in texts(q.get("probes")))
                fors = [person(pid[sid(x)]) if sid(x) in pid else f"{sid(x)} (нет среди участников)"
                        for x in as_list(q.get("for"))]
                meta = []
                if fors:
                    meta.append(f'<span class="muted">кому:</span> {esc(", ".join(fors))}')
                if txt(q.get("why")):
                    meta.append(f'<span class="q-why">зачем: {esc(q.get("why"))}</span>')
                meta_html = f'<div class="q-meta">{"<span class=q-sep></span>".join(meta)}</div>' if meta else ""
                qs.append(f'<li class="q"><div class="q-head"><span class="box"></span><span class="q-n">{j}</span>'
                          f'<span class="q-text">{esc(q.get("text"))}</span></div>'
                          f'{"<ul class=probes>" + probes + "</ul>" if probes else ""}{meta_html}</li>')
            hints = texts(a.get("hints"))
            hint_html = ('<div class="hints"><div class="k">подсказки ведущему</div>' +
                         ul([esc(x) for x in hints]) + "</div>") if hints else ""
            body += (f'<div class="block"><div class="block-head"><span class="swatch sw-{esc(key)}"></span>'
                     f'<span class="block-title">{esc(PREP_AREA.get(key, key))}</span></div>'
                     f'<ol class="qs">{"".join(qs)}</ol>{hint_html}</div>')
        B.append(sec("Вопросы и подсказки по областям", body))

    cands = [as_dict(x) for x in as_list(prep.get("candidates"))]
    if cands:
        trs = "".join(f'<tr><td><span class="swatch sw-{esc(c.get("area"))}"></span>'
                      f'{esc(PREP_AREA.get(c.get("area"), ""))}</td><td>{esc(c.get("text"))}</td>'
                      f'<td class="muted">{esc(c.get("source"))}</td><td class="muted">{esc(c.get("check"))}</td>'
                      '<td class="verdict"><span class="box"></span>да <span class="box"></span>нет</td></tr>'
                      for c in cands)
        B.append(sec("Кандидаты из материалов — проверить на сессии",
                     '<p class="muted after-0">В анализ кандидат входит, только когда его подтвердили участники — '
                     'своими словами и с основанием.</p><table class="tbl cands"><colgroup><col style="width:14%">'
                     '<col style="width:36%"><col style="width:18%"><col style="width:20%"><col style="width:12%">'
                     '</colgroup><thead><tr><th>область</th><th>кандидат</th><th>откуда</th><th>как проверить</th>'
                     f'<th>подтвердили</th></tr></thead><tbody>{trs}</tbody></table>'))

    filt = [as_dict(x) for x in as_list(prep.get("filter"))]
    if filt:
        trs = "".join(f'<tr{" class=redline" if f.get("kind") == "принцип" else ""}><td class="strong">'
                      f'{esc(FILTER_KIND.get(f.get("kind"), ""))}</td><td>{esc(f.get("text"))}</td>'
                      f'<td class="muted">{esc(f.get("source"))}</td>'
                      f'<td class="muted mono">{esc(f.get("ref")).replace(":", ":<wbr>")}</td></tr>' for f in filt)
        B.append(sec("Фильтр через ценности: миссия, ценности, красные линии",
                     '<p class="muted after-0">Каждую ставку сверяют с каждой записью: совпадает, спорит или не ясно — '
                     'и почему. Принцип — красная линия: ставку, которая его нарушает, не переносят без решения '
                     'владельца.</p><table class="tbl filter"><colgroup><col style="width:15%"><col style="width:42%">'
                     '<col style="width:19%"><col style="width:24%"></colgroup><thead><tr><th>что</th><th>формулировка'
                     f'</th><th>откуда</th><th>адрес</th></tr></thead><tbody>{trs}</tbody></table>'))

    mats = texts(prep.get("materials"))
    if mats:
        B.append(sec("Что попросить заранее", checklist(mats)))
    memo = texts(as_dict(prep.get("memo")).get("facilitator"))
    if memo:
        B.append(sec("Памятка ведущему", '<ol class="memo">' + "".join(f"<li>{esc(x)}</li>" for x in memo) + "</ol>"))

    sheet_sub = [f"по анализу «{esc(name)}»: его карточки и пустые места" if name else
                 "анализа ещё нет: пустые места для карточек"]
    legend = ('<div class="sheet-legend">'
              '<span><i class="lg bd-strengths"></i>сильная сторона · СИ</span>'
              '<span><i class="lg bd-weaknesses"></i>слабая сторона · СЛ</span>'
              '<span><i class="lg bd-bet"></i>ставка · СТ: «действие, чтобы ценность»</span>'
              '<span><i class="lg bd-trends"></i>тренд · Т</span>'
              '<span><i class="lg bd-threats"></i>угроза · У</span>'
              '<span>у фактора — номера ставок; у ставки — опоры: слева внутренние, справа внешние</span>'
              '</div>')
    B.append(f"""<section class="sheet">
<div class="sheet-head"><div class="sheet-title">Заготовка доски</div><div class="sheet-sub">{' · '.join(sheet_sub)}</div></div>
<div class="sheet-box">{board_svg(m)}</div>
{legend}
</section>""")
    B.insert(0, cover())
    return "\n".join(B)


AUDIENCES = ("facilitator", "participants")
METHOD_TALK = (
    "Мы вместе соберём доску анализа: сначала — что в нас самих помогает и что мешает в этом решении, потом — что "
    "происходит вокруг: на что можно опереться и от чего защищаться. Затем ищем ставки — что сделать и ради какой "
    "ценности, — и у каждой называем, на какие факторы она опирается. Говорите о своём участке: что видели сами, "
    "какие есть цифры и документы. «Не знаю» — нормальный ответ: такие места станут вопросами, а не догадками. "
    "Оцениваем бизнес и его среду, а не людей. Встречу записываем, чтобы при разборе ничего не потерять.")


def participants_html(prep: dict, m: Analysis | None) -> str:
    """Документ участникам — рассылают заранее: когда и как встречаемся, зачем, кто участвует, план, что принести,
    как формулировать карточки и как пройдёт разговор. Вопросов, кандидатов, фильтра и памятки ведущему в нём нет."""
    frame, session = as_dict(prep.get("frame")), as_dict(prep.get("session"))
    af = m.frame if m is not None else {}
    title = txt(prep.get("title")) or "Встреча по анализу LinkedSWOT"
    facts = [("Когда", txt(session.get("when"))), ("Формат", txt(session.get("format"))),
             ("Сколько длится", f"{session['duration']} минут" if isinstance(session.get("duration"), int) else "")]
    grid = "".join(f'<div class="kv"><div class="k">{esc(k)}</div><div class="v">{esc(v)}</div></div>'
                   for k, v in facts if v)
    B = [f"""<section class="lead-block">
<div class="kicker">Участникам встречи · LinkedSWOT</div>
<h1 class="doc-title">{esc(title)}</h1>
<div class="facts-row">{grid}</div>
</section>"""]
    num = 0

    def sec(title_, body):
        nonlocal num
        num += 1
        return f'<section class="sec"><h2><span class="num">{num}</span>{esc(title_)}</h2>{body}</section>'

    decision = txt(frame.get("decision")) or txt(af.get("decision"))
    body = f'<p class="lead">{esc(decision)}</p>' if decision else ""
    body += ('<p class="after">В итоге у нас будет доска анализа: сильные и слабые стороны, тренды и угрозы — у каждой '
             'карточки своё основание, — и ставки «действие, чтобы ценность». По каждой ставке решим, что с ней '
             'делать дальше: перенести в Карту гипотез, сначала исследовать, отложить или отказаться.</p>')
    obj, hor = txt(frame.get("object")) or txt(af.get("object")), txt(frame.get("horizon")) or txt(af.get("horizon"))
    if obj or hor:
        body += ('<div class="bounds">'
                 + (f'<div class="kv"><div class="k">о ком анализ</div><div class="v">{esc(obj)}</div></div>' if obj
                    else "")
                 + (f'<div class="kv"><div class="k">на какой срок смотрим</div><div class="v">{esc(hor)}</div></div>'
                    if hor else "")
                 + "</div>")
    B.append(sec("Зачем встречаемся и что получится", body))

    people = [as_dict(x) for x in as_list(prep.get("participants"))]
    if people:
        trs = "".join(f'<tr><td><div class="strong">{esc(p.get("role"))}</div>'
                      f'{"<div class=muted>" + esc(p.get("name")) + "</div>" if txt(p.get("name")) else ""}</td>'
                      f'<td>{esc(p.get("area"))}</td></tr>' for p in people)
        B.append(sec("Кто участвует", '<table class="tbl"><colgroup><col style="width:38%"><col style="width:62%">'
                                      '</colgroup><thead><tr><th>кто</th><th>за что отвечает</th></tr></thead>'
                                      f'<tbody>{trs}</tbody></table>'))

    waves = [as_dict(x) for x in as_list(prep.get("waves"))]
    if waves:
        t, trs = 0, []
        for k, w in enumerate(waves, 1):
            mins = w.get("minutes") if isinstance(w.get("minutes"), int) else 0
            trs.append(f'<tr><td class="num-cell">{minutes(t)}–{minutes(t + mins)}</td><td class="num-cell">{mins}</td>'
                       f'<td class="strong">Волна {k}. {esc(w.get("title"))}</td></tr>')
            t += mins
        B.append(sec("План встречи", '<table class="tbl agenda"><colgroup><col style="width:16%"><col style="width:9%">'
                                     '<col style="width:75%"></colgroup><thead><tr><th>время</th><th>мин</th>'
                                     f'<th>что делаем</th></tr></thead><tbody>{"".join(trs)}</tbody></table>'
                                     f'<div class="muted small after">Всего {t} мин</div>'))

    mats = texts(prep.get("materials"))
    if mats:
        B.append(sec("Что подготовить и принести",
                     '<p class="muted after-0">Если что-то из списка есть под рукой — пришлите заранее или возьмите на '
                     'встречу.</p><ul class="check">' +
                     "".join(f'<li><span class="box"></span><span>{esc(x)}</span></li>' for x in mats) + "</ul>"))
    memo = texts(as_dict(prep.get("memo")).get("participants"))
    if memo:
        B.append(sec("Как формулировать карточки", '<ol class="memo">' + "".join(f"<li>{esc(x)}</li>" for x in memo)
                     + "</ol>"))
    talk = prep.get("talk") if isinstance(prep.get("talk"), str) and prep.get("talk").strip() else METHOD_TALK
    B.append(sec("Как пройдёт разговор", f'<div class="talk">{esc(talk)}</div>'))
    return "\n".join(B)


def hyphenate_html(doc: str) -> str:
    """Мягкие переносы в тексте HTML вне SVG: узкие ячейки переносят длинные слова по слогу."""
    parts = re.split(r"(<svg\b.*?</svg>)", doc, flags=re.S)
    for k in range(0, len(parts), 2):
        parts[k] = re.sub(r">([^<]+)<", lambda mt: ">" + soft(mt.group(1)) + "<", parts[k])
    return "".join(parts)


def cells_atomic(doc: str) -> str:
    """Содержимое ячейки — неразрывный блок: строка таблицы целиком переходит на следующий лист."""
    return re.sub(r"<td([^>]*)>(.*?)</td>", r'<td\1><div class="cell">\2</div></td>', doc, flags=re.S)


def render_prep(prep: dict, m: Analysis | None, rel: str, audience: str = "facilitator") -> str:
    template = (PREP_ASSETS / "prep.html").read_text(encoding="utf-8")
    css = (PREP_ASSETS / "prep.css").read_text(encoding="utf-8")
    title = txt(prep.get("title")) or "Подготовка к сессии"
    running = short(title, 90)
    page_css = (f"@page {{ @bottom-left {{ content: {css_string(running)}; }} "
                f"@bottom-right {{ content: \"стр. \" counter(page) \" из \" counter(pages); }} }}\n"
                f"@page sheet {{ @bottom-left {{ content: {css_string(running)}; }} "
                f"@bottom-right {{ content: \"стр. \" counter(page) \" из \" counter(pages); }} }}\n")
    if audience == "participants":
        body = participants_html(prep, m)
    else:
        body = prep_html(prep, m, rel)
        page_css += "@page :first { @bottom-left { content: none; } @bottom-right { content: none; } }"
    body = hyphenate_html(cells_atomic(body))
    out = template
    for key, val in (("title", esc(title)), ("css", css), ("page_css", page_css), ("body", body)):
        out = out.replace("{{" + key + "}}", val)
    return out.replace('<main class="prep">', f'<main class="prep prep-{audience}">')


class PrepError(Exception):
    def __init__(self, lines, why="не проходит схему prep.schema.json"):
        super().__init__("\n".join(lines))
        self.lines, self.why = lines, why


def resolve_prep(arg: str, repo: Path) -> Path:
    for c in (Path(arg), repo / arg):
        if c.is_file():
            return c.resolve()
        if c.is_dir() and (c / "prep.yaml").is_file():
            return (c / "prep.yaml").resolve()
    if SLUG.match(arg):
        p = repo / STATE_SWOT / arg / "prep.yaml"
        if p.is_file():
            return p.resolve()
    raise UsageError(f"подготовка «{arg}» не найдена: нет файла {arg}, папки с prep.yaml и "
                     f"{show(repo / STATE_SWOT / arg / 'prep.yaml', repo)}")


def load_prep(path: Path, repo: Path):
    """→ (prep, модель анализа или None, путь анализа для титула, предупреждения); prep.yaml не читается, в том числе
    строго, не проходит схему или без участников и вопросов — PrepError."""
    data, err = load_yaml(path)
    if err or not isinstance(data, dict):
        raise PrepError([err or "пуст или не словарь"], "не прочитан")
    errs = schema_errors("prep", data)
    if errs:
        raise PrepError([f"{fmt_path(p)}: {msg}" for p, msg, *_ in errs])
    gaps = prep_gaps(data)
    if gaps:
        raise PrepError(gaps, "заполнен не до конца")
    warn = []
    slug = sid(data.get("analysis")) or ""
    m, rel = None, f"docs/swot/{slug}/swot.yaml (ещё не создан)"
    for cand in (path.parent / "swot.yaml", repo / DOCS_SWOT / slug / "swot.yaml"):
        if cand.is_file():
            adata, aerr = load_yaml(cand)
            if aerr or not isinstance(adata, dict):
                warn.append(f"анализ {show(cand, repo)} {aerr or 'пуст'} — заготовка без карточек")
            else:
                if schema_errors("swot", adata):
                    warn.append(f"анализ {show(cand, repo)} не проходит схему — заготовка по тому, что читается "
                                "(swot.py check)")
                m = Analysis(adata, cand.parent.name)
                rel = show(cand, repo)
            break
    pids = {sid(as_dict(p).get("id")) for p in as_list(data.get("participants"))}
    for a in as_list(data.get("areas")):
        for q in as_list(as_dict(a).get("questions")):
            for x in as_list(as_dict(q).get("for")):
                if sid(x) not in pids:
                    warn.append(f"вопрос «{short(as_dict(q).get('text'), 50)}»: участника «{sid(x)}» нет в "
                                "participants")
    return data, m, rel, warn


def default_pdf_path(repo: Path, slug: str, audience: str = "facilitator") -> Path:
    """../local/swot/ у корня проекта (у родителя репозитория есть local/), иначе out/ скилла."""
    name = f"{slug}-prep.pdf" if audience == "facilitator" else f"{slug}-prep-{audience}.pdf"
    local = repo.resolve().parent / "local"
    if local.is_dir():
        return local / "swot" / name
    return repo / SKILL_OUT / name


def cmd_prep_pdf(arg: str, out: str | None, keep_html: bool, repo: Path, audience: str = "facilitator") -> int:
    path = resolve_prep(arg, repo)
    try:
        prep, m, rel, warn = load_prep(path, repo)
    except PrepError as e:
        print(f"{show(path, repo)} {e.why}:")
        for line in e.lines:
            print(f"  {line}")
        return EXIT_FINDINGS
    for w in warn:
        print(f"внимание: {w}", file=sys.stderr)
    slug = sid(prep.get("analysis")) or path.parent.name
    target = Path(out).resolve() if out else default_pdf_path(repo, slug, audience)
    target.parent.mkdir(parents=True, exist_ok=True)
    doc = render_prep(prep, m, rel, audience)
    chrome = find_chrome()
    if keep_html or not chrome:
        target.with_suffix(".html").write_text(doc, encoding="utf-8")
    if not chrome:
        print("нет Chromium: задайте CHROME или поставьте chromium (chromium-browser, google-chrome) — HTML лежит "
              f"здесь: {target.with_suffix('.html')}", file=sys.stderr)
        return EXIT_USAGE
    with tempfile.TemporaryDirectory(prefix="swot-prep-") as td:
        src = Path(td) / "prep.html"
        src.write_text(doc, encoding="utf-8")
        tmp_pdf = Path(td) / "prep.pdf"
        cmd = [chrome, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
               "--disable-extensions", "--disable-background-networking", "--disable-sync", "--mute-audio",
               f"--user-data-dir={Path(td) / 'profile'}", "--no-pdf-header-footer", "--print-to-pdf-no-header",
               f"--print-to-pdf={tmp_pdf}", src.as_uri()]
        try:
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=180, check=False)
        except subprocess.TimeoutExpired:
            print(f"Chromium не уложился в 180 с: {chrome}", file=sys.stderr)
            return EXIT_USAGE
        if not tmp_pdf.is_file() or tmp_pdf.stat().st_size < 1000:
            tail = (res.stderr or b"").decode("utf-8", "replace").strip().splitlines()[-3:]
            print(f"Chromium не напечатал PDF ({chrome}, код {res.returncode}): {' / '.join(tail)}", file=sys.stderr)
            return EXIT_USAGE
        shutil.copyfile(tmp_pdf, target)
    print(str(target))
    return EXIT_OK


# ------------------------------------------------------------------ selftest

def layer_table(kind: str, slugs: list[str]) -> str:
    """Файл слоя для фикстуры: таблица со slug в первой колонке, у профиля — в разделе «Миссия, ценности и
    принципы»."""
    rows = "\n".join(f"| `{s}` | запись фикстуры |" for s in slugs)
    head = f"# {kind}\n\n"
    if kind == "profile":
        head += "## Миссия, ценности и принципы\n\n"
    return head + "| slug | text |\n|---|---|\n" + rows + "\n"


def context_cases(fx: Path, root: Path, today: datetime.date, want: dict, problems: list, compare, severities, quiet,
                  dump):
    """Самопроверка общего контекста на временной копии фикстур: адреса анализа и записи, на которые он ссылается;
    подготовка в ветке state; открытые метки держат закрытие анализа — и метка его ставки в файле соседа, — а ветки не
    мешают; решения человека по машинным находкам; записи не на своём месте; вывод check и index — ключ индекса,
    одноимённые анализы разных папок, анализ, который не читается; слияние находок прогона аудита по индексу анализа.
    Каждый случай возвращает файлы как были."""
    at = "2026-03-09T12:00:00+03:00"
    clean = fx / "clean" / "swot.yaml"

    # адреса: анализ целиком, карточки и их поля; ссылки — записи слоёв, стейкхолдеры, фактор соседа, ставки соседей
    idx = Checker(clean, root, today).index().get("swot.yaml", {})
    els = as_dict(idx.get("elements"))
    need = {"swot:map:clean", "swot:factor:clean/СИ-1", "swot:factor:clean/У-1", "swot:bet:clean/СТ-4"}
    if not need <= set(els) or idx.get("status") != "draft" or "swot:prep:clean" in els:
        problems.append(f"index clean: ждём {sorted(need)} в работе (draft) и без подготовки — {sorted(els)[:6]} …")
    if "order-notes" not in as_dict(els.get("swot:map:clean")).get("fields", []) or \
            "basis" not in as_dict(els.get("swot:factor:clean/СИ-1")).get("fields", []) or \
            "decision" not in as_dict(els.get("swot:bet:clean/СТ-4")).get("fields", []):
        problems.append("index clean: у анализа целиком нет поля order-notes, у фактора — basis, у ставки — decision")
    if not {"swot:factor:neighbor/Т-2", "business:stakeholder:vladelets", "business:profile:mission"} <= \
            set(as_list(idx.get("links"))):
        problems.append(f"index clean: в links нет фактора соседа, стейкхолдера участника или записи профиля — "
                        f"{as_list(idx.get('links'))}")
    nb = Checker(fx / "neighbor" / "swot.yaml", root, today).index().get("swot.yaml", {})
    if "swot:bet:clean/СТ-1" not in as_list(nb.get("links")):
        problems.append("index neighbor: в links нет ставки СТ-1 анализа clean, которая подтягивает его тренд Т-2")
    ex = Checker(EXAMPLES / "clinic" / "swot.yaml", REPO, today).index().get("swot.yaml", {})
    if "swot:prep:clinic" not in as_dict(ex.get("elements")):
        problems.append("index примера clinic: нет подготовки swot:prep:clinic — prep.yaml рядом с анализом")

    # подготовка в ветке state: ветка у неё — на своём месте; подготовки нет — ветке не к чему относиться
    com = fx / "clean" / "swot.comments.yaml"
    keep = com.read_text(encoding="utf-8")
    d = yaml.safe_load(keep)
    d["comments"].append({"id": 5, "ref": "swot:prep:clean", "field": "waves", "state": "открыт",
                          "posts": [{"by": "аналитик студии", "at": at, "text": "План волн уложится в два часа?"}]})
    dump(com, d)
    prep = root / STATE_SWOT / "clean" / "prep.yaml"
    prep.parent.mkdir(parents=True, exist_ok=True)
    dump(prep, {**yaml.safe_load((EXAMPLES / "clinic" / "prep.yaml").read_text(encoding="utf-8")), "analysis": "clean"})
    compare("ветка у подготовки в ветке state", check_analysis(clean, root, today), {})
    prep.unlink()
    compare("ветка у подготовки, которой нет", check_analysis(clean, root, today), {"CTX-R01": 1})
    com.write_text(keep, encoding="utf-8")

    # закрытый анализ: открытые метки — свои и метка его ставки в файле соседа — не дают закрыть, ветки не мешают
    keep = clean.read_text(encoding="utf-8")
    d = yaml.safe_load(keep)
    d["analysis"]["status"] = "stable"
    dump(clean, d)
    items = check_analysis(clean, root, today)
    compare("clean со status: stable и метками", items, want.get("stable"))
    severities("clean со status: stable и метками", items, True)
    if not any(f.code == "CTX-K04" and f.file == "../neighbor/swot.marks.yaml" for f in items):
        problems.append("clean со status: stable: нет CTX-K04 о метке ставки СТ-1 в файле меток neighbor")

    # в файле меток соседа повтор ключа — файл не читается, и метки закрытого анализа в нём не сверены: CTX-K04 о
    # файле; анализу в работе метки закрытия не держат — находки нет, испорченный файл называет проверка соседа
    nm = fx / "neighbor" / "swot.marks.yaml"
    marks = nm.read_text(encoding="utf-8")
    nm.write_text(marks.replace("    kind: перепроверить\n", "    kind: перепроверить\n    kind: перепроверить\n"),
                  encoding="utf-8")
    items = check_analysis(clean, root, today)
    compare("clean со status: stable, в файле меток neighbor повтор ключа", items, want.get("stable"))
    if not any(f.code == "CTX-K04" and f.file == "../neighbor/swot.marks.yaml" and f.item is None and
               "не читается" in f.message for f in items):
        problems.append("clean со status: stable: нет CTX-K04 о файле меток neighbor с повтором ключа — метки "
                        "закрытого анализа в нём не сверены, а проверка молчит")
    clean.write_text(keep, encoding="utf-8")
    compare("clean в работе, в файле меток neighbor повтор ключа", check_analysis(clean, root, today), {})
    nm.write_text(marks, encoding="utf-8")

    # swot.yaml не читается — одна находка о нём: записи рядом не с чем сверять, ложных находок об адресах нет; index
    # отдаёт анализу пустой индекс, причину — в stderr и код 1, а индекс соседа из того же вызова выводит
    clean.write_text("swot: 1\nanalysis: [\n", encoding="utf-8")
    compare("clean, который не читается, с файлами контекста", check_analysis(clean, root, today), {"SWOT-S01": 1})
    pair = [str(clean.parent), str(fx / "neighbor"), "--repo", str(root)]
    rc, out, said = quiet(main, ["index", *pair, "--json"], err=True)
    try:
        got = as_dict(json.loads(out))
    except ValueError:
        got = {}
    if rc != EXIT_FINDINGS or got.get("docs/swot/clean") != {} or not got.get("docs/swot/neighbor") or \
            "swot.yaml не читается" not in said:
        problems.append(f"index --json с анализом, который не читается: ждём код 1, пустой индекс clean, индекс "
                        f"neighbor и причину в stderr, а вышло код {rc}, ключи {sorted(got)}, stderr «{short(said)}»")
    rc, out, said = quiet(main, ["index", *pair], err=True)
    if rc != EXIT_FINDINGS or "swot.yaml не читается" not in said or "(neighbor)" not in out or "(clean)" in out:
        problems.append(f"index с анализом, который не читается: ждём код 1, причину в stderr и адреса только "
                        f"neighbor, а вышло код {rc}, stderr «{short(said)}»")
    # читается, но не проходит схему (опечатка в ключе области) — тоже пустой индекс, причина и код 1: по неполному
    # индексу слияние сняло бы решения у карточек, которых в нём не оказалось
    assert keep.count("\nstrengths:") == 1
    clean.write_text(keep.replace("\nstrengths:", "\nxstrengths:", 1), encoding="utf-8")
    rc, out, said = quiet(main, ["index", *pair, "--json"], err=True)
    try:
        got = as_dict(json.loads(out))
    except ValueError:
        got = {}
    if rc != EXIT_FINDINGS or got.get("docs/swot/clean") != {} or not got.get("docs/swot/neighbor") or \
            "не проходит схему" not in said:
        problems.append(f"index --json с анализом не по схеме: ждём код 1, пустой индекс clean, индекс neighbor и "
                        f"причину в stderr, а вышло код {rc}, ключи {sorted(got)}, stderr «{short(said)}»")
    clean.write_text(keep, encoding="utf-8")

    # решения человека по машинным находкам — на коде, который закрывают решением (SWOT-S04; SWOT-C03 — у истории git
    # в selftest), на ошибке и решение чужой утилиты — и записи не на своём месте; на копии посева
    cs = fx / "ctx-seeded"
    shutil.copytree(fx / "seeded", cs)
    layer = cs / "swot.yaml"
    before = check_analysis(layer, root, today)

    def pick(code, sev, other=None):
        return next((f for f in before if f.code == code and f.severity == sev and f.ref and f is not other), None)

    warn, err = pick("SWOT-S04", "info"), pick("SWOT-C08", "error")
    info, alien = pick("SWOT-S04", "info", warn), pick("SWOT-C12", "warning")
    if None in (warn, info, err, alien):
        problems.append("общий контекст: в посеве нет двух SWOT-S04, SWOT-C08 и SWOT-C12 с адресом элемента")
    else:
        def decided(f, state, audit=TOOL):
            return {"ref": f.ref, **({"field": f.field} if f.field else {}), "audit": audit, "lens": "check",
                    "code": f.code, "severity": ctx.SEV_WORD["warning" if f.severity == "error" else f.severity],
                    "title": short(f.message), "risk": "—", "suggestion": "—", "evidence": "—", "at": at,
                    "state": state, "decided": {"by": "аналитик студии", "at": at, "why": "Так задумано"}}

        lens = {"ref": "swot:factor:neighbor/Т-9", "audit": "swot-audit", "lens": "basis", "code": "SWOT-M04",
                "severity": "подсказка", "title": "Тренд соседа без основания", "risk": "—", "suggestion": "—",
                "evidence": "—", "at": at, "state": "открыта"}
        head = {"context": 1, "map": "swot:map:ctx-seeded"}
        dump(cs / "swot.findings.yaml", {**head, "findings": [
            decided(warn, "принята"), decided(info, "ложная"), decided(err, "принята"),
            decided(alien, "принята", "hm.py"), lens]})
        dump(cs / "swot.comments.yaml", {**head, "comments": [
            {"id": 1, "ref": "swot:factor:ctx-seeded/СИ-99", "state": "открыт",
             "posts": [{"by": "аналитик студии", "at": at, "text": "Где карточка о складе деталей?"}]}]})
        dump(cs / "swot.marks.yaml", {**head, "marks": [
            {"ref": "swot:bet:ctx-seeded/СТ-1", "field": "goal", "kind": "перепроверить",
             "why": "Поправили фактор — проверить ставку", "by": "аналитик студии", "at": at}]})
        items, hidden = check_analysis_full(layer, root, today)
        exp = Counter(f.code for f in before)
        exp.subtract([warn.code, info.code])
        exp.update({"CTX-A02": 1, "CTX-A03": 1, "CTX-R01": 2, "CTX-R02": 1})
        compare("общий контекст: решения и записи не на своём месте", items, +exp)
        severities("общий контекст: решения и записи не на своём месте", items, False)
        if hidden != 2:
            problems.append(f"общий контекст: решённых и не показанных {hidden}, а ждём 2 — оба SWOT-S04")
        rc, out = quiet(main, ["check", str(layer), "--repo", str(root), "--json", "--today", today.isoformat()])
        try:
            rows = json.loads(out)
        except ValueError:
            rows = []
        if rc != EXIT_FINDINGS or not rows or not all({"ref", "field", "file"} <= set(r) for r in rows) or \
                not any(r.get("code") == "CTX-R01" and r.get("file") == "swot.comments.yaml" for r in rows):
            problems.append(f"check --json: код {rc}; ждём 1, у находок ref, field и file, ветку CTX-R01 в "
                            "swot.comments.yaml")
        rc, out = quiet(main, ["check", str(layer), "--repo", str(root), "--today", today.isoformat()])
        if "решены человеком в файле находок и не показаны: 2" not in out or "swot.marks.yaml · " not in out:
            problems.append("check: нет строки о решённых находках или имени файла у находки общей проверки")
        # посев не проходит схему: index отдаёт ему пустой индекс и код 1, а общая проверка по такому индексу
        # отказывает (CTX-M02) — сверять записи общего контекста не с чем; сверка по индексу полного анализа — у
        # слияния ниже, на clean
        rc, out = quiet(main, ["index", str(cs), "--repo", str(root), "--json"])
        try:
            idx = json.loads(out)
            got = Counter(f.code for f in ctx.check_folder(cs, idx, repo=root))
        except ValueError:
            idx, got = None, None
        if rc != EXIT_FINDINGS or idx != {index_key(cs, root): {}} or not got or got.get("CTX-M02") != 1:
            problems.append(f"index --json посева не по схеме: ждём код 1, пустой индекс и CTX-M02 у общей проверки, "
                            f"а вышло код {rc}, индекс {idx}, находки {dict(got or {})}")
    shutil.rmtree(cs)

    # слияние находок прогона /swot-audit с файлом находок по индексу анализа (context.py merge)
    fl = fx / "clean" / "swot.findings.yaml"
    keep = fl.read_text(encoding="utf-8")

    def run_finding(ref, **extra):
        return {"ref": ref, **extra, "audit": "swot-audit", "lens": "basis", "code": "SWOT-M04",
                "severity": "подсказка", "title": "Основание держит не всё утверждение",
                "risk": "Догадку читают фактом", "suggestion": "Спросить, кто и где это знает",
                "evidence": "swot.yaml: basis", "at": at}

    try:
        res = ctx.merge_file(fl, [run_finding("swot:factor:clean/СИ-1", field="basis"),
                                  run_finding("swot:factor:neighbor/Т-2"), run_finding("ajtbd:job:nikto")],
                             {"audit": "swot-audit", "lenses": ["basis"]}, index=Checker(clean, root, today).index(),
                             write=True, repo=root)
        sizes = tuple(len(getattr(res, k)) for k in ("added", "updated", "removed", "neighbor", "report", "taken"))
        if sizes != (1, 0, 1, 1, 1, 0):
            problems.append(f"слияние прогона: добавлено, обновлено, убрано, соседу, в отчёт, занято — {sizes}, ждём "
                            "(1, 0, 1, 1, 1, 0)")
        compare("clean после слияния прогона", check_analysis(clean, root, today), {})
    except ctx.MergeError as e:
        problems.append(f"слияние прогона: {e}")
    fl.write_text(keep, encoding="utf-8")

    # тот же путь командами, как у /swot-audit: вывод index --json по одному анализу — на вход context.py merge;
    # находка о карточке, которой нет (СИ-99), в файл не идёт — только если индекс прочитан
    ix, rn = root / "index.json", root / "run.json"
    rc, out = quiet(main, ["index", str(clean.parent), "--repo", str(root), "--json"])
    ix.write_text(out, encoding="utf-8")
    rn.write_text(json.dumps({"audit": "swot-audit", "lenses": ["basis"],
                              "findings": [run_finding("swot:factor:clean/СИ-1", field="basis"),
                                           run_finding("swot:factor:clean/СИ-99", field="basis")]},
                             ensure_ascii=False), encoding="utf-8")
    rm, _ = quiet(ctx.main, ["merge", str(fl), "--run", str(rn), "--index", str(ix), "--repo", str(root), "--write"])
    got = sorted(r.get("ref") for r in as_list(as_dict(yaml.safe_load(fl.read_text(encoding="utf-8"))).get("findings"))
                 if r.get("at") == at and r.get("code") == "SWOT-M04" and r.get("field") == "basis")
    if (rc, rm) != (EXIT_OK, EXIT_OK) or got != ["swot:factor:clean/СИ-1"]:
        problems.append(f"index --json → context.py merge --write: коды {rc} и {rm}, записи прогона — {got}, ждём 0, "
                        "0 и одну запись о СИ-1: СИ-99 в анализе нет")
    compare("clean после merge по выводу index --json", check_analysis(clean, root, today), {})
    fl.write_text(keep, encoding="utf-8")
    ix.unlink()
    rn.unlink()

    # ключ index --json — путь папки анализа от корня репозитория, чем бы анализ ни назвали: папкой или swot.yaml;
    # анализ вне корня (--repo) — его абсолютный путь, даже если он лежит в репозитории скилла
    for arg, key in ((clean.parent, "docs/swot/clean"), (clean, "docs/swot/clean"),
                     (EXAMPLES / "clinic", (EXAMPLES / "clinic").resolve().as_posix())):
        rc, out = quiet(main, ["index", str(arg), "--repo", str(root), "--json"])
        try:
            keys = list(as_dict(json.loads(out)))
        except ValueError:
            keys = None
        if rc != EXIT_OK or keys != [key]:
            problems.append(f"index --json {show(arg)}: ждём код 0 и ключ {key} — путь папки анализа, а вышло код "
                            f"{rc}, ключи {keys}")

    # одноимённые анализы разных папок не смешиваются: у каждого свой ключ, и общая проверка по индексу обоих берёт
    # индекс своей папки — ветка у фактора, который есть только во втором анализе, на своём месте
    twin = root / "elsewhere" / "clean"
    shutil.copytree(clean.parent, twin)
    d = yaml.safe_load((twin / "swot.yaml").read_text(encoding="utf-8"))
    d["strengths"].append({"id": "СИ-9", "text": "Мастерская у вокзала принимает велосипеды до полуночи"})
    dump(twin / "swot.yaml", d)
    d = yaml.safe_load((twin / "swot.comments.yaml").read_text(encoding="utf-8"))
    d["comments"].append({"id": 5, "ref": "swot:factor:clean/СИ-9", "state": "открыт",
                          "posts": [{"by": "аналитик студии", "at": at, "text": "До полуночи — и зимой тоже?"}]})
    dump(twin / "swot.comments.yaml", d)
    rc, out = quiet(main, ["index", str(clean.parent), str(twin), "--repo", str(root), "--json"])
    try:
        both = as_dict(json.loads(out))
    except ValueError:
        both = {}
    if rc != EXIT_OK or sorted(both) != ["docs/swot/clean", "elsewhere/clean"]:
        problems.append(f"index --json двух анализов clean: ждём код 0 и ключи docs/swot/clean и elsewhere/clean, а "
                        f"вышло код {rc}, ключи {sorted(both)}")
    else:
        for folder in (clean.parent, twin):
            got = Counter(f.code for f in ctx.check_folder(folder, both, repo=root))
            if got:
                problems.append(f"общая проверка {show(folder, root)} по индексу двух анализов clean: ждём без "
                                f"находок, а вышло {dict(got)} — индекс взят не у своей папки")
    shutil.rmtree(twin.parent)

    # допущения — по полю элемента, и решением их не закрывают: решение «принята» по допущению находку не скрывает —
    # обе на месте, рядом CTX-A02; не скрывает оно и новое допущение с тем же ключом — связь, пришедшую после решения
    cs = fx / "ctx-claims"
    cs.mkdir()
    layer = cs / "swot.yaml"
    d = yaml.safe_load(clean.read_text(encoding="utf-8"))
    guess = {"state": "допущение", "by": "агент", "at": "2026-03-01", "origin": "агент"}
    factor, bet = d["strengths"][0], next(b for b in d["bets"] if len(as_list(b.get("refs"))) > 1)
    factor["claim"] = dict(guess)
    bet["refs"][0]["claim"] = dict(guess)
    dump(layer, d)
    one = (f"swot:factor:ctx-claims/{factor['id']}", "claim")
    two = (f"swot:bet:ctx-claims/{bet['id']}", "refs")
    found = [f for f in check_analysis(layer, root, today) if f.code == "SWOT-S05"]
    if Counter((f.ref, f.field) for f in found) != Counter([one, two]):
        problems.append(f"SWOT-S05: ждём по находке на {one} и {two} — {[(f.ref, f.field) for f in found]}")

    def accepted(key, code="SWOT-S05"):
        return {"ref": key[0], "field": key[1], "audit": TOOL, "lens": "check", "code": code,
                "severity": "подсказка" if code == "SWOT-S05" else "предупреждение", "title": "Так задумано",
                "risk": "—", "suggestion": "—", "evidence": "—", "at": at, "state": "принята",
                "decided": {"by": "аналитик студии", "at": at, "why": "Владелец в отпуске"}}

    dump(cs / "swot.findings.yaml", {"context": 1, "map": "swot:map:ctx-claims", "findings": [accepted(one)]})
    items, hidden = check_analysis_full(layer, root, today)
    left = Counter((f.ref, f.field) for f in items if f.code == "SWOT-S05")
    a02 = sum(f.code == "CTX-A02" for f in items)
    if left != Counter([one, two]) or a02 != 1 or hidden:
        problems.append(f"SWOT-S05 после решения «принята» по {one}: ждём обе находки, одну CTX-A02 и ни одной "
                        f"скрытой — {sorted(left)}, CTX-A02 {a02}, скрыто {hidden}")
    dump(cs / "swot.findings.yaml", {"context": 1, "map": "swot:map:ctx-claims", "findings": [accepted(one),
                                                                                              accepted(two)]})
    late = bet["refs"][1]
    late["claim"] = dict(guess)                     # новое допущение под ключом решения: вторая связь той же ставки
    dump(layer, d)
    items, hidden = check_analysis_full(layer, root, today)
    seen_late = any(f.code == "SWOT-S05" and (f.ref, f.field) == two and f"связь с {late['ref']}" in f.message
                    for f in items)
    a02 = sum(f.code == "CTX-A02" for f in items)
    if not seen_late or a02 != 2 or hidden:
        problems.append(f"SWOT-S05: решение по {two} скрыло новое допущение — связь с {late['ref']}: находка "
                        f"{'есть' if seen_late else 'не видна'}, CTX-A02 {a02}, ждём 2; скрыто {hidden}")
    shutil.rmtree(cs)

    # фильтр через ценности у переносимой ставки — два кода, оба закрывает действие в самой ставке: проверок нет
    # (C18) — закрывает проверка, без миссии — с ref «—»; проверка «спорит» (C14) — не переносить, переформулировать
    # или записать в причине решения, почему переносят вопреки проверке, с подтверждением бизнеса; причина-допущение и
    # подтверждение агента её не закрывают, а решение «принята» по коду не действует — рядом CTX-A02
    cs = fx / "ctx-filter"
    cs.mkdir()
    layer, fl = cs / "swot.yaml", cs / "swot.findings.yaml"
    text = clean.read_text(encoding="utf-8")
    bid = next(b["id"] for b in yaml.safe_load(text)["bets"] if as_dict(b.get("decision")).get("kind") == "перенести")
    dispute = [{"ref": "business:profile:mission", "verdict": "спорит", "why": "Склад заморозит деньги мастерской"}]
    owner = {"state": "подтверждено", "by": "Владелец мастерской", "at": "2026-03-02", "origin": "слова"}
    draft = {**guess, "by": "аналитик студии"}         # допущение записал человек: держит статус, а не подпись

    def moved(claim=None, reason="Переносим осознанно: проверка дешёвая, деньги вернём распродажей деталей"):
        return {"kind": "перенести", **({"reason": reason} if reason else {}), **({"claim": claim} if claim else {})}

    for label, change, settled, want_ in (
            ("проверок нет", {"filter": None}, None, {"SWOT-C18": 1}),
            ("проверок нет, решение «принята»", {"filter": None}, "SWOT-C18", {"SWOT-C18": 1, "CTX-A02": 1}),
            ("миссии нет — проверка с «—»", {"filter": [{"ref": "—", "verdict": "не ясно",
                                                         "why": "Миссии в профиле нет — вопрос владельцу"}]}, None, {}),
            ("спорит, причины нет", {"filter": dispute, "decision": moved(owner, "")}, None, {"SWOT-C14": 1}),
            ("спорит, причина — допущение", {"filter": dispute, "decision": moved(draft)}, None, {"SWOT-C14": 1}),
            ("спорит, причину подтвердил агент", {"filter": dispute, "decision": moved({**owner, "by": "агент"})},
             None, {"SWOT-C14": 1}),
            ("спорит, решение «принята»", {"filter": dispute, "decision": moved(guess)}, "SWOT-C14",
             {"SWOT-C14": 1, "CTX-A02": 1}),
            ("спорит, причину подтвердил бизнес", {"filter": dispute, "decision": moved(owner)}, None, {}),
            ("спорит, ставку не переносят", {"filter": dispute, "decision": {"kind": "отказаться",
                                                                             "reason": "Спорит с миссией"}}, None, {}),
            ("переформулировали — проверка не спорит", {"filter": [{**dispute[0], "verdict": "совпадает"}],
                                                        "decision": moved(guess)}, None, {})):
        d = yaml.safe_load(text)
        b = next(x for x in d["bets"] if x["id"] == bid)
        for k, v in change.items():
            if v is None:
                b.pop(k, None)
            else:
                b[k] = v
        dump(layer, d)
        if settled:
            dump(fl, {"context": 1, "map": "swot:map:ctx-filter",
                      "findings": [accepted((f"swot:bet:ctx-filter/{bid}", "filter"), settled)]})
        elif fl.exists():
            fl.unlink()
        items, hidden = check_analysis_full(layer, root, today)
        got = Counter(f.code for f in items if f.code in ("SWOT-C14", "SWOT-C18", "CTX-A02"))
        if got != Counter(want_) or hidden:
            problems.append(f"фильтр у переносимой ставки, {label}: ждём {want_} и ни одной скрытой — {dict(got)}, "
                            f"скрыто {hidden}")
    shutil.rmtree(cs)


def _git_quiet(args: list[str], cwd: Path) -> bool:
    r = _git(["-c", "user.name=selftest", "-c", "user.email=selftest@example.invalid", "-c", "commit.gpgsign=false",
              "-c", "core.hooksPath=/dev/null", "-c", "init.defaultBranch=main", *args], cwd)
    return r is not None and r.returncode == 0


def strict_cases(fx: Path, root: Path, today: datetime.date, problems: list, compare, quiet, dump):
    """Самопроверка строгого чтения на временной копии фикстур: анализ, который читается не строго или не читается, с
    файлами общего контекста рядом — ровно одна находка, и у соседа из-за него находок нет; index — пустой, build
    отказывает и swot.md не трогает; соседний анализ и карта Карты гипотез, которые не читаются, находок анализу не
    дают; подготовка, которая читается не строго, не печатается. Каждый случай возвращает файлы как были."""
    clean, near = fx / "clean" / "swot.yaml", fx / "neighbor" / "swot.yaml"
    was = {q: q.read_text(encoding="utf-8") for q in (clean, near, clean.parent / "swot.md")}
    seeded, off = fx / "seeded", root / "seeded"             # на тренд соседа опирается и ставка посева: без неё
    seeded.rename(off)                                       # видно, что C12 о нём молчит
    keep, keep_near = ((FIXTURES / n / "swot.yaml").read_text(encoding="utf-8") for n in ("clean", "neighbor"))
    clean.write_text(keep, encoding="utf-8")                 # текст фикстуры как есть: в нём ключи и якоря на виду
    near.write_text(keep_near, encoding="utf-8")
    quiet(build_one, clean, root)
    md = (clean.parent / "swot.md").read_text(encoding="utf-8")
    said_as = "at: \"2026-03-02\"}\n"
    assert keep.count("\n  - id: СИ-2\n") == keep.count("    at: \"2026-07-01\"\n") == 1 < keep.count(said_as)

    # повтор ключа, псевдонимы, значение, которое не строится: одна находка S01 с тем, что исправить; другие правила и
    # общая проверка о том же молчат
    for label, text, word in (
            ("повтор ключа в корне", keep + "\nbets: []\n", "ключ «bets» повторяется"),
            ("повтор ключа в карточке", keep.replace("\n  - id: СИ-2\n", "\n  - id: СИ-2\n    id: СИ-9\n"),
             "ключ «id» повторяется"),
            ("цикл псевдонимов", keep + "\nlost: &lost [*lost]\n", "цикл псевдонимов"),
            ("дата вне календаря", keep.replace("    at: \"2026-07-01\"\n", "    at: 2026-13-45\n"), "в кавычки"),
            ("не YAML", "swot: 1\nanalysis: [\n", "исправьте синтаксис"), ("пустой файл", "", "пуст")):
        clean.write_text(text, encoding="utf-8")
        items = check_analysis(clean, root, today)
        compare(f"clean, {label}, рядом файлы контекста", items, {"SWOT-S01": 1})
        if not any(word in f.message for f in items):
            problems.append(f"clean, {label}: в SWOT-S01 нет слов «{word}» — {[short(f.message, 90) for f in items]}")
        compare(f"neighbor рядом с clean, {label}", check_analysis(near, root, today), {})
        rc, out, said = quiet(main, ["index", str(clean.parent), "--repo", str(root), "--json"], err=True)
        if rc != EXIT_FINDINGS or out.strip() != json.dumps({"docs/swot/clean": {}}, indent=1) or word not in said:
            problems.append(f"index clean, {label}: ждём код 1, пустой индекс и «{word}» в stderr, а вышло код {rc}, "
                            f"stderr «{short(said, 120)}»")
        rc, out = quiet(build_one, clean, root)
        if rc != EXIT_FINDINGS or word not in out or (clean.parent / "swot.md").read_text(encoding="utf-8") != md:
            problems.append(f"build clean, {label}: ждём отказ (код 1) со словами «{word}» и прежний swot.md, а вышло "
                            f"код {rc}, «{short(out, 120)}»")
    # якорь и << — не повтор: значения те же, находок нет
    clean.write_text(keep.replace("claim: {state: подтверждено, by: Владелец мастерской, " + said_as,
                                  "claim: &done {state: подтверждено, by: Владелец мастерской, " + said_as, 1)
                     .replace("claim: {state: подтверждено, by: Владелец мастерской, " + said_as,
                              "claim: {<<: *done}\n", 1), encoding="utf-8")
    compare("clean с якорем и <<", check_analysis(clean, root, today), {})
    clean.write_text(keep, encoding="utf-8")

    # соседний анализ или карта Карты гипотез не читаются: ошибку называет их проверка, а у анализа нет ни ложных
    # C04, C12 и C16, ни устаревшего swot.md, ни записей ни о чём; build говорит, чьих связей в swot.md нет
    for label, text in (("повтор ключа", keep_near + "\ntrends: []\n"), ("не YAML", "swot: 1\nanalysis: [\n"),
                        ("пустой файл", "")):
        near.write_text(text, encoding="utf-8")
        compare(f"neighbor, {label}", check_analysis(near, root, today), {"SWOT-S01": 1})
        compare(f"clean рядом с neighbor, {label}", check_analysis(clean, root, today), {})
        rc, out, said = quiet(build_one, clean, root, err=True)
        if rc != EXIT_OK or "«neighbor»" not in said:
            problems.append(f"build clean рядом с neighbor, {label}: ждём код 0 и «neighbor» в stderr, а вышло код "
                            f"{rc}, stderr «{short(said, 120)}»")
        (clean.parent / "swot.md").write_text(md, encoding="utf-8")
    near.rename(near.with_suffix(".off"))
    compare("clean, соседнего анализа нет", check_analysis(clean, root, today), {"SWOT-C04": 1})
    near.with_suffix(".off").rename(near)
    near.write_text(keep_near, encoding="utf-8")
    plan = root / DOCS_HM / "plan" / "map.yaml"
    keep_plan = plan.read_text(encoding="utf-8")
    for label, text in (("повтор ключа", keep_plan + "\ngoals: []\n"), ("не YAML", "hm: 1\ngoals: [\n")):
        plan.write_text(text, encoding="utf-8")
        _HM_CACHE.clear()
        compare(f"clean, карта Карты гипотез — {label}", check_analysis(clean, root, today), {})
    plan.write_text(keep_plan, encoding="utf-8")
    _HM_CACHE.clear()

    # подготовка: повтор ключа — PDF не собирается; анализ читается не строго — заготовка доски без карточек
    prep = root / STATE_SWOT / "clean" / "prep.yaml"
    prep.parent.mkdir(parents=True, exist_ok=True)
    d = yaml.safe_load((EXAMPLES / "clinic" / "prep.yaml").read_text(encoding="utf-8"))
    dump(prep, {**d, "analysis": "clean"})
    good = prep.read_text(encoding="utf-8")
    prep.write_text(good + "\nareas: []\n", encoding="utf-8")
    pdf = root / "out" / "clean.pdf"
    rc, out = quiet(main, ["prep-pdf", str(prep), "--out", str(pdf), "--repo", str(root)])
    if rc != EXIT_FINDINGS or "ключ «areas» повторяется" not in out or "схему" in out or pdf.parent.exists():
        problems.append(f"prep-pdf, повтор ключа в подготовке: ждём код 1, «ключ «areas» повторяется» и ни слова о "
                        f"схеме, без PDF, а вышло код {rc}, «{short(out, 160)}»")
    prep.write_text(good, encoding="utf-8")
    clean.write_text(keep + "\nbets: []\n", encoding="utf-8")
    try:
        _, m, _, warn = load_prep(prep, root)
    except PrepError as e:
        m, warn = e, []
    if m is not None or not any("ключ «bets» повторяется" in w and "без карточек" in w for w in warn):
        problems.append(f"подготовка, в анализе повтор ключа: ждём заготовку без карточек и предупреждение, а вышло "
                        f"{type(m).__name__}, {[short(w, 90) for w in warn]}")
    clean.write_text(keep, encoding="utf-8")
    prep.unlink()
    off.rename(seeded)
    for q, text in was.items():
        q.write_text(text, encoding="utf-8")
    compare("clean после случаев строгого чтения", check_analysis(clean, root, today), {})


def prep_cases(fx: Path, root: Path, today: datetime.date, problems: list, compare, quiet, dump):
    """Самопроверка подготовки на временной копии фикстур: check проверяет её вместе с анализом — SWOT-P01 у
    swot:prep:<анализ>. Подготовке без статуса или со статусом «собирается» участники и вопросы не нужны, а PDF без
    них не собирается при любом статусе. Ошибка подготовки анализу не мешает, ошибка анализа — подготовке."""
    clean = fx / "clean" / "swot.yaml"
    keep = clean.read_text(encoding="utf-8")
    prep = root / STATE_SWOT / "clean" / "prep.yaml"
    prep.parent.mkdir(parents=True, exist_ok=True)
    full = yaml.safe_load((EXAMPLES / "clinic" / "prep.yaml").read_text(encoding="utf-8"))
    full = {k: v for k, v in full.items() if k != "status"} | {"analysis": "clean"}
    bare = {k: v for k, v in full.items() if k not in ("participants", "areas")}
    when = "2026-11-29T14:05:00+03:00"
    stamp = datetime.datetime.fromisoformat(when)
    ready, done, draft = ({"state": s, "at": when} for s in ("готова", "проведена", "собирается"))
    draft.pop("at")

    for label, doc in (("без статуса", full), ("собирается", {**full, "status": draft}),
                       ("готова", {**full, "status": ready}), ("проведена", {**full, "status": done}),
                       ("черновик без статуса", bare), ("черновик «собирается»", {**bare, "status": draft}),
                       ("пустые списки", {**bare, "participants": [], "areas": []})):
        dump(prep, doc)
        compare(f"подготовка, {label}", check_analysis(clean, root, today), {})
    for label, doc, field, word in (
            ("готова без at", {**full, "status": {"state": "готова"}}, "status", "нет времени (at)"),
            ("собирается с at", {**full, "status": {"state": "собирается", "at": when}}, "status",
             "времени (at) не бывает"),
            ("готова без участников", {**full, "participants": [], "status": ready}, "participants",
             "кого звать, не видно"),
            ("проведена без вопросов", {k: v for k, v in full.items() if k != "areas"} | {"status": done}, "areas",
             "о чём спрашивали, не видно"),
            ("не то слово", {**full, "status": {"state": "готово"}}, "status", "не из списка"),
            ("статус строкой", {**full, "status": "готова"}, "status", "нужен тип «словарь»"),
            ("только дата", {**full, "status": {"state": "готова", "at": "2026-11-29"}}, "status",
             "с часовым поясом"),
            ("время без кавычек", {**full, "status": {"state": "готова", "at": stamp}}, "status",
             f"возьмите в кавычки — \"{when}\""),
            ("дата без кавычек и времени", {**full, "status": {"state": "готова", "at": stamp.date()}}, "status",
             "без времени с часовым поясом"),
            ("время без пояса и кавычек", {**full, "status": {"state": "готова", "at": stamp.replace(tzinfo=None)}},
             "status", "без времени с часовым поясом"),
            ("тридцатое февраля", {**full, "status": {"state": "готова", "at": "-".join(("2026", "02", "30")) +
                                                      "T10:00:00+03:00"}}, "status", "такой даты"),
            ("чужой анализ", {**full, "analysis": "drugoy"}, "analysis", "лежит у анализа «clean»")):
        dump(prep, doc)
        items = check_analysis(clean, root, today)
        got = [(f.code, f.severity, f.ref, f.field, f.file) for f in items]
        if got != [("SWOT-P01", "error", "swot:prep:clean", field, "prep.yaml")] or word not in items[0].message:
            problems.append(f"подготовка, {label}: ждём одну SWOT-P01 поля {field} со словами «{word}», а вышло "
                            f"{[(f.code, f.field, short(f.message, 120)) for f in items]}")
    dump(prep, {**bare, "status": ready})                    # нет ни участников, ни вопросов — по находке на каждое
    compare("подготовка «готова» без участников и вопросов", check_analysis(clean, root, today), {"SWOT-P01": 2})

    # не читается: одна ошибка подготовки рядом с чистым анализом и одна — рядом с анализом, который тоже не читается
    dump(prep, full)
    text = prep.read_text(encoding="utf-8")
    for label, broken, word in (("повтор ключа", text + "\nareas: []\n", "ключ «areas» повторяется"),
                                ("не YAML", "swot-prep: 1\nareas: [\n", "исправьте синтаксис"),
                                ("пустой файл", "", "пуст или не словарь")):
        prep.write_text(broken, encoding="utf-8")
        items = check_analysis(clean, root, today)
        compare(f"подготовка, {label}", items, {"SWOT-P01": 1})
        if not any(word in f.message for f in items):
            problems.append(f"подготовка, {label}: в SWOT-P01 нет слов «{word}» — {[short(f.message) for f in items]}")
    clean.write_text(keep + "\nbets: []\n", encoding="utf-8")
    compare("подготовка и анализ не читаются", check_analysis(clean, root, today), {"SWOT-S01": 1, "SWOT-P01": 1})
    clean.write_text(keep, encoding="utf-8")

    for label, doc, keys in (("без участников и вопросов", bare, ["participants", "areas"]),
                             ("«собирается» без вопросов", {**full, "areas": [], "status": draft}, ["areas"])):
        dump(prep, doc)
        pdf = root / "out" / "clean.pdf"
        rc, out = quiet(main, ["prep-pdf", str(prep), "--out", str(pdf), "--repo", str(root)])
        told = [k for k in READY_PART if f"{k}: нет " in out]
        if rc != EXIT_FINDINGS or told != keys or pdf.parent.exists():
            problems.append(f"PDF подготовки {label}: ждём код 1, «нет» у {keys} и никакого файла, а вышло код {rc}, "
                            f"«{short(out, 160)}»")
    prep.unlink()
    compare("clean после случаев подготовки", check_analysis(clean, root, today), {})

    # слова о нехватке — к тем же ключам и статусам, что в схеме; образец времени — как у файлов общего контекста
    cond = validator("prep").schema
    states = cond["if"]["properties"]["status"]["properties"]["state"]["enum"]
    if list(READY_PART) != cond["then"]["required"] or list(READY_WHY) != states or \
            any(list(unseen) != states for _, _, unseen in READY_PART.values()):
        problems.append("условие статуса: ключи и статусы READY_PART и READY_WHY расходятся с prep.schema.json")
    shared = json.loads((Path(ctx.__file__).resolve().parent.parent / "schemas" / "context.schema.json")
                        .read_text(encoding="utf-8"))
    if cond["$defs"]["at"]["pattern"] != shared["$defs"]["at"]["pattern"]:
        problems.append("prep.schema.json: образец at не такой, как у файлов общего контекста")
    if "status" not in index_fields("prep"):
        problems.append("index: у подготовки нет поля status — ключи корня prep.schema.json")


def selftest() -> int:
    import contextlib
    import io
    problems, seen = [], set()
    expected = yaml.safe_load((FIXTURES / "expected.yaml").read_text(encoding="utf-8"))
    # «сегодня» самопроверки и «сегодня» после срока пересмотра — из expected.yaml: итог не зависит от календаря
    today = as_day(expected.get("today"))
    overdue = as_dict(expected.get("overdue"))
    late = as_day(overdue.get("today"))
    if today is None or late is None or late <= today:
        print("расхождений: 1\n  expected.yaml: нужны today и overdue.today — даты YYYY-MM-DD, вторая позже первой")
        return EXIT_FINDINGS

    def compare(label, items, want):
        got = Counter(f.code for f in items)
        want = Counter({k: int(v) for k, v in as_dict(want).items()})
        for code in sorted(set(got) | set(want)):
            if got[code] != want[code]:
                problems.append(f"{label}: {code} — ждём {want[code]}, нашлось {got[code]}")
        problems.extend(f"{label}: код {code} вне реестра правил и общей проверки" for code in got
                        if code not in ALL_RULES)
        seen.update(got)

    def severities(label, items, stable):
        for f in items:
            if f.code in ctx.RULES:                      # коды CTX-… — у реестра общей проверки
                base = ctx.RULES[f.code].severity
            else:
                base = (STABLE_SEVERITY.get(f.code) if stable else None) or RULES[f.code][0]
            if f.severity != base and f.severity != OUTSIDE_SEVERITY.get(f.code):
                problems.append(f"{label}: {f.code} с тяжестью {f.severity}, а по таблице — {base}")

    def quiet(fn, *a, err=False):
        """Код выхода и stdout вызова; err — ещё и его stderr."""
        buf, said = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(said):
            rc = fn(*a)
        return (rc, buf.getvalue(), said.getvalue()) if err else (rc, buf.getvalue())

    def dump(p: Path, d):
        p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="swot-selftest-") as td:
        root = Path(td) / "repo"
        fx = root / DOCS_SWOT
        fx.mkdir(parents=True)
        for d in sorted(FIXTURES.iterdir()):
            if d.is_dir() and (d / "swot.yaml").is_file():
                shutil.copytree(d, fx / d.name)
        if (FIXTURES / "hypothesis-map").is_dir():
            shutil.copytree(FIXTURES / "hypothesis-map", root / DOCS_HM)
        layers = yaml.safe_load((FIXTURES / "layers.yaml").read_text(encoding="utf-8"))
        for layer, kinds in as_dict(layers).items():
            for kind, slugs in as_dict(kinds).items():
                p = root / "docs" / layer / f"{kind}.md"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(layer_table(kind, [str(s) for s in as_list(slugs)]), encoding="utf-8")

        for name in as_list(expected.get("build")):
            rc, out = quiet(build_one, fx / name / "swot.yaml", root)
            if rc != EXIT_OK:
                problems.append(f"build {name}: код {rc} — {out.strip()}")
        for name, want in as_dict(expected.get("check")).items():
            items = check_analysis(fx / name / "swot.yaml", root, today)
            compare(f"фикстура {name}", items, want)
            severities(f"фикстура {name}", items, False)

        # build не собирает файл, который не проходит схему
        rc, _ = quiet(build_one, fx / "broken" / "swot.yaml", root)
        if rc != EXIT_FINDINGS or (fx / "broken" / "swot.md").exists():
            problems.append("build broken: ждём отказ (код 1) и нет swot.md")

        # вид swot.md чистой фикстуры
        md = (fx / "clean" / "swot.md").read_text(encoding="utf-8")
        first = md.split("\n", 1)[0]
        if not (first.startswith("<!-- Производный файл") and MD_HASH.search(first) and MD_EXT.search(first)
                and "не этот файл" in first):
            problems.append("swot.md: первая строка — не пометка сборки с хэшами")
        for needle in ("## Рамка", "## Доска", "## Факторы", "## Ставки", "## Порядок", "## Пробелы",
                       "## Связи со слоями", "**Сильные стороны**", "**Ставки**", "**Угрозы**", "· ставки: СТ-1",
                       "ставок нет", ", чтобы ", "| внутренняя |", "| внешняя |", "позволяет",
                       "делает своевременным", "**Фильтр через ценности:**", "совпадает", "**Решение:** перенести",
                       "**Решение:** отложить", "**Вернуться, когда:**", "**Решение:** отказаться",
                       "**Решение:** исследовать", "**Чего не хватает:**", "**Протокол:**", "**Основание:** прогноз",
                       "**Условие проверки:**", "**Неизвестно:**", "**Выделена из:**", "**Источники:**",
                       "анализа `neighbor`", "в Карте гипотез: Ц-1", "**Из Карты гипотез:**", "Из Карты гипотез:",
                       "сверху вниз: СИ-1, СИ-2", "порядок предварительный", "**Факторы без ставок:**",
                       "**Кандидаты:**", "**Неизвестное в основаниях:**", "служит", "Следующий пересмотр: ",
                       "раньше срока, если: "):
            if needle not in md:
                problems.append(f"swot.md чистой фикстуры: нет «{needle}»")

        # правка swot.yaml — swot.md устарел (F01); пересборка снимает находку
        p = fx / "clean" / "swot.yaml"
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        d["analysis"]["title"] += " (правка)"
        dump(p, d)
        compare("clean после правки swot.yaml", check_analysis(p, root, today), {"SWOT-F01": 1})
        quiet(build_one, p, root)
        compare("clean после пересборки", check_analysis(p, root, today), {})

        # Карта гипотез сменила связи — маркеры swot.md устарели (F01)
        hm = root / DOCS_HM / "extra" / "map.yaml"
        hm.parent.mkdir(parents=True)
        dump(hm, {"hm": 1, "goals": [{"id": "Ц-7", "name": "Цель правки", "refs": [
            {"ref": "swot:bet:clean/СТ-2", "rel": "источник", "why": "проверка маркера"}]}]})
        _HM_CACHE.clear()
        compare("clean после новой связи Карты гипотез", check_analysis(p, root, today), {"SWOT-F01": 1})
        shutil.rmtree(hm.parent)
        _HM_CACHE.clear()

        # срок пересмотра прошёл: те же анализы, «сегодня» позже даты пересмотра (S07)
        for name, want in as_dict(overdue.get("check")).items():
            items = check_analysis(fx / name / "swot.yaml", root, late)
            compare(f"{name} после срока пересмотра", items, want)
            severities(f"{name} после срока пересмотра", items, False)
        rc, out = quiet(main, ["check", str(p), "--repo", str(root), "--json", "--today", late.isoformat()])
        try:
            codes = sorted(f.get("code") for f in json.loads(out))
        except ValueError:
            codes = None
        if rc != EXIT_OK or codes != ["SWOT-S07"]:
            problems.append(f"check --today после срока: ждём код 0 и одну находку SWOT-S07 — код {rc}, {codes}")
        rc, _ = quiet(main, ["check", str(p), "--repo", str(root), "--today", "завтра"])
        if rc != EXIT_USAGE:
            problems.append(f"check --today не датой: ждём код 2, а код {rc}")

        # пересмотр записан, а ни даты, ни события в нём нет (S06)
        dst = fx / "review-empty" / "swot.yaml"
        dst.parent.mkdir()
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        d["analysis"]["review"] = {"signals": []}
        dump(dst, d)
        items = check_analysis(dst, root, today)
        compare("пересмотр без даты и событий", items, {"SWOT-S06": 1, "SWOT-C16": 1, "SWOT-F01": 1})
        if not any(f.code == "SWOT-S06" and "ни даты, ни события" in f.message for f in items):
            problems.append("пересмотр без даты и событий: в находке SWOT-S06 нет слов «ни даты, ни события»")
        shutil.rmtree(dst.parent)

        # профиль бизнеса — раздел из шаблона: строка с заглушками <…> — образец, а не запись (C13)
        prof = root / "docs" / "business" / "profile.md"
        keep = prof.read_text(encoding="utf-8")
        shutil.copyfile(FIXTURES / "profile-sample.md", prof)
        for name, want in as_dict(expected.get("sample")).items():
            items = check_analysis(fx / name / "swot.yaml", root, today)
            compare(f"{name} с профилем из шаблона", items, want)
            severities(f"{name} с профилем из шаблона", items, False)
            if not any(f.code == "SWOT-C13" and "«mission» — образец шаблона" in f.message for f in items):
                problems.append(f"{name} с профилем из шаблона: нет находки SWOT-C13 о строке-образце «mission»")
            if any(f.code == "SWOT-C13" and "principle-bez-navyazyvaniya" in f.message for f in items):
                problems.append(f"{name} с профилем из шаблона: принцип с текстом <уточнить> принят за образец — это "
                                "черновик настоящей записи, ссылка на него проходит SWOT-C13")
        prof.write_text(keep, encoding="utf-8")

        # закрытый анализ: строже рамка, пояснения связей, решения и Карта гипотез
        for name, want in as_dict(expected.get("stable")).items():
            src = fx / name / "swot.yaml"
            dst = fx / f"{name}-stable" / "swot.yaml"
            dst.parent.mkdir()
            d = yaml.safe_load(src.read_text(encoding="utf-8"))
            d["analysis"]["status"] = "stable"
            dump(dst, d)
            items = check_analysis(dst, root, today)
            compare(f"{name} со status: stable", items, want)
            severities(f"{name} со status: stable", items, True)
            shutil.rmtree(dst.parent)

        # общий контекст (.claude/rules/method-layers.md §4): адреса анализа, ветки, метки и находки рядом с ним
        context_cases(fx, root, today, as_dict(expected.get("context")), problems, compare, severities, quiet, dump)

        # строгое чтение: повтор ключа, соседи и карта Карты гипотез, которые не читаются, подготовка
        strict_cases(fx, root, today, problems, compare, quiet, dump)

        # подготовка к сессии: статус, участники и вопросы, чужой анализ, чтение, PDF
        prep_cases(fx, root, today, problems, compare, quiet, dump)

        # переиспользование номера по истории git (C03) — суждение эвристики: решение «находка ложная» его закрывает
        if shutil.which("git"):
            hist = Path(td) / "hist"
            target = hist / DOCS_SWOT / "hist" / "swot.yaml"
            target.parent.mkdir(parents=True)
            base = yaml.safe_load((FIXTURES / "clean" / "swot.yaml").read_text(encoding="utf-8"))
            dump(target, base)
            ok = _git_quiet(["init", "-q"], hist) and _git_quiet(["add", "-A"], hist) and \
                _git_quiet(["commit", "-q", "-m", "v1"], hist)
            d = yaml.safe_load(target.read_text(encoding="utf-8"))
            gone = d["strengths"].pop(1)
            gid = gone["id"]
            for b in d["bets"]:
                b["refs"] = [r for r in b.get("refs", []) if r.get("ref") != gid]
            dump(target, d)
            ok = ok and _git_quiet(["commit", "-q", "-am", "v2"], hist)
            if not ok:
                problems.append("история git для проверки переиспользования не собралась")
            else:
                d["strengths"].append({"id": gid, "text": "Совсем другое свойство мастерской на старом номере"})
                dump(target, d)
                items = check_analysis(target, Path(td) / "hist", today)
                reuse = [f for f in items if f.code == "SWOT-C03"]
                seen.update(f.code for f in reuse)
                if len(reuse) != 1:
                    problems.append(f"C03: номер, снятый в истории и выданный другой карточке, — ждём 1, нашлось "
                                    f"{len(reuse)}")
                else:
                    at = "2026-03-09T12:00:00+03:00"
                    fl = target.parent / "swot.findings.yaml"
                    dump(fl, {"context": 1, "map": "swot:map:hist", "findings": [
                        {"ref": reuse[0].ref, "field": reuse[0].field, "audit": TOOL, "lens": "check",
                         "code": "SWOT-C03", "severity": "предупреждение", "title": short(reuse[0].message),
                         "risk": "—", "suggestion": "—", "evidence": "—", "at": at, "state": "ложная",
                         "decided": {"by": "аналитик студии", "at": at, "why": "Вернулась та же карточка"}}]})
                    items, hidden = check_analysis_full(target, Path(td) / "hist", today)
                    left = sorted({f.code for f in items} & {"SWOT-C03", "CTX-A02"})
                    if hidden != 1 or left:
                        problems.append(f"C03: решение «находка ложная» по повтору номера — скрыто {hidden}, ждём 1; "
                                        f"осталось {left}, ждём ни SWOT-C03, ни CTX-A02")
                    fl.unlink()
                d["strengths"][-1] = gone
                dump(target, d)
                got = Counter(f.code for f in check_analysis(target, Path(td) / "hist", today))
                if got["SWOT-C03"]:
                    problems.append("C03: вернулась та же карточка — находки быть не должно")
                # версия в истории, которую не прочитать, — не в счёт: ни падения, ни номеров, будто снятых в ней
                text = target.read_text(encoding="utf-8")
                d["strengths"][0]["text"] = "Карточку переписали целиком: теперь она о другом, номер прежний"
                for label, bad in (("повтор ключа", text + "strengths: []\n"),
                                   ("дата вне календаря", "x: 2026-13-45\n" + text)):
                    target.write_text(bad, encoding="utf-8")
                    _git_quiet(["commit", "-q", "-am", label], hist)
                    dump(target, d)
                    try:
                        got = Counter(f.code for f in check_analysis(target, hist, today))
                    except ValueError as e:
                        got = {"SWOT-C03": f"падение: {e}"}
                    if got.get("SWOT-C03"):
                        problems.append(f"C03, версия в истории не читается ({label}): ждём ноль, а вышло "
                                        f"{got['SWOT-C03']}")

        # new: slug, коллизия, форма
        repo2 = Path(td) / "repo2"
        (repo2 / DOCS_SWOT).mkdir(parents=True)
        for k in (1, 2):
            rc, out = quiet(cmd_new, "Запись и явка", {}, repo2)
            slug = "zapis-i-yavka" + ("" if k == 1 else "-2")
            if f"завожу как `{slug}`" not in out or not (repo2 / DOCS_SWOT / slug / "swot.yaml").is_file():
                problems.append(f"new: ждём «завожу как `{slug}`» и файл — вывод: {out.strip()}")
        fresh = repo2 / DOCS_SWOT / "zapis-i-yavka" / "swot.yaml"
        if fresh.is_file():
            compare("новый анализ", check_analysis(fresh, repo2, today), expected.get("new"))
            md = (fresh.parent / "swot.md").read_text(encoding="utf-8") if (fresh.parent / "swot.md").is_file() else ""
            for needle in ("Следующий пересмотр: не назван", "**Следующий пересмотр:** не назван"):
                if needle not in md:
                    problems.append(f"swot.md нового анализа: нет «{needle}»")
        quiet(cmd_new, "Рамка целиком", {"object": "Сеть мастерских", "decision": "Что взять в работу",
                                         "horizon": "Год", "owner": "Владелец сети"}, repo2)
        full = repo2 / DOCS_SWOT / "ramka-tselikom" / "swot.yaml"
        if full.is_file():
            compare("новый анализ с рамкой", check_analysis(full, repo2, today), {"SWOT-S02": 1, "SWOT-S06": 1})
        if slugify("Ёлка: щука и съезд!") != "elka-shchuka-i-sezd":
            problems.append(f"slugify: «Ёлка: щука и съезд!» → {slugify('Ёлка: щука и съезд!')}")

    # ячейка строки-образца — заглушка <…>; ссылка <https://…> и заглушка черновика <уточнить> — не образец, как у hm.py
    for cell, want in (("<источник>", True), ("<уточнить>", False), ("<https://example.invalid/x>", False),
                       ("Клиент платит за ремонт", False)):
        if is_sample_cell(cell) != want:
            problems.append(f"is_sample_cell({cell!r}) — ждём {want}")

    # строки карточки доски: каждая — в своей ширине, длинное слово переносится, лишнее — многоточием
    for text, widths in (("Мастера держат в голове расписание всех мастерских сети и принимают заказ за один звонок",
                          [30.0, 30.0, 18.0]),
                         ("Велосипедоремонтномастерская", [14.0, 14.0])):
        lines = wrap_label(text, widths, 2.05)
        wide = [s for s, w in zip(lines, widths) if text_em(s) * 2.05 > w]
        if len(lines) != len(widths) or wide or not lines[-1].endswith("…"):
            problems.append(f"строки карточки доски для «{short(text, 30)}»: {lines}")

    # части анализа у волн подготовки (waves[].focus): значение — ключ swot.yaml, у каждого — подпись в PDF
    def dig(d, *keys):
        for k in keys:
            d = as_dict(d).get(k)
        return d

    sw, pr = (json.loads((SCHEMAS / f"{k}.schema.json").read_text(encoding="utf-8")) for k in ("swot", "prep"))
    focus = set(as_list(dig(pr, "properties", "waves", "items", "properties", "focus", "items", "enum")))
    keys = set(as_dict(dig(sw, "properties"))) | set(as_dict(dig(sw, "$defs", "bet", "properties")))
    if focus != set(FOCUS) or not focus <= keys:
        problems.append(f"части анализа у волн (focus): в схеме — {', '.join(sorted(focus))}, подписи PDF — "
                        f"{', '.join(sorted(FOCUS))}; значение — ключ swot.yaml")

    # пример
    for name, want in as_dict(expected.get("example")).items():
        path = EXAMPLES / name / "swot.yaml"
        if not path.is_file():
            problems.append(f"пример {name}: нет {show(path)}")
            continue
        items = check_analysis(path, REPO, today)
        compare(f"пример {name}", items, want)
        severities(f"пример {name}", items, False)
        prep_path = EXAMPLES / name / "prep.yaml"
        if not prep_path.is_file():
            continue
        try:
            prep, m, rel, warn = load_prep(prep_path, REPO)
        except PrepError as e:
            problems.append(f"prep.yaml примера {name} не проходит схему: {'; '.join(e.lines)}")
            continue
        docs = {"facilitator": render_prep(prep, m, rel), "participants": render_prep(prep, m, rel, "participants")}
        want_in = {"facilitator": ("Заготовка доски", "Участники", "План сессии волнами", "Вопросы и подсказки",
                                   "Кандидаты из материалов", "Фильтр через ценности", "красная линия",
                                   "Что попросить заранее", "Памятка ведущему", "подсказки ведущему", "<svg",
                                   "bd-strengths", "bd-bet", "СТ-1"),
                   "participants": ("Зачем встречаемся", "перенести в Карту гипотез", "Кто участвует", "План встречи",
                                    "Что подготовить и принести", "Как формулировать карточки",
                                    "Как пройдёт разговор")}
        want_out = {"facilitator": (),
                    "participants": ("Кандидаты", "Памятка ведущему", "подсказки ведущему", "Фильтр через",
                                     "красная линия", "что спросить", "куда копать", "Заготовка доски",
                                     "Что знаем о бизнесе")}
        for aud, doc in docs.items():
            plain = doc.replace("\u00ad", "")
            if "{{" in plain:
                problems.append(f"HTML {aud} примера {name}: в шаблоне осталась метка в двойных фигурных скобках")
            body = plain.split("<body>", 1)[-1]          # текст листов: стили в <head> не в счёт
            for needle in want_in[aud]:
                if needle not in body:
                    problems.append(f"HTML {aud} примера {name}: нет «{needle}»")
            for needle in want_out[aud]:
                if needle in body:
                    problems.append(f"HTML {aud} примера {name}: лишнее «{needle}»")
        for w in warn:
            problems.append(f"подготовка {name}: {w}")

    # реестр: каждое правило слоя посеяно в фикстурах, rules печатает все коды — свои и общей проверки
    lost = sorted(set(RULES) - seen)
    if lost:
        problems.append(f"правила без посева в фикстурах: {', '.join(lost)}")
    rc, table = quiet(cmd_rules, False)
    if rc != EXIT_OK or any(f"| {k} |" not in table for k in ALL_RULES):
        problems.append("rules: в таблице не все коды реестра")
    rc, out = quiet(main, ["rules", "--json"])
    try:
        rows = json.loads(out)
    except ValueError:
        rows = []
    if rc != EXIT_OK or [r.get("code") for r in rows] != list(ALL_RULES) or \
            {r["code"]: r.get("stable_severity") for r in rows if r.get("stable_severity")} != STABLE_SEVERITY or \
            {r["code"]: r.get("outside_severity") for r in rows if r.get("outside_severity")} != OUTSIDE_SEVERITY:
        problems.append("rules --json: не те коды, их порядок, тяжесть у закрытого анализа или вне docs/swot/")
    if nosrc := [r.get("code") for r in rows if not txt(r.get("source"))]:
        problems.append(f"rules --json: правила без источника: {', '.join(nosrc)}")
    # признак act — один в реестре, в таблице rules и в --json; у ошибки он лишний: её решением и так не снимают
    cells = {line.split("|")[1].strip(): line.split("|")[2] for line in table.splitlines() if line.startswith("| ")}
    listed = {r.get("code"): r.get("act") for r in rows}
    if odd := [k for k, r in ALL_RULES.items()
               if listed.get(k) is not r.act or (NO_DECISION in cells.get(k, "")) is not r.act]:
        problems.append(f"rules: признак act в таблице, в --json и в реестре расходится — {', '.join(odd)}")
    if odd := [k for k, r in RULES.items() if r.act and r.severity == "error"]:
        problems.append(f"признак act у ошибок лишний: ошибку решением и так не снимают — {', '.join(odd)}")

    if problems:
        print(f"расхождений: {len(problems)}")
        for line in problems:
            print(f"  {line}")
        return EXIT_FINDINGS
    print("ок")
    return EXIT_OK


# ------------------------------------------------------------------ CLI

def resolve_analyses(args: list[str], repo: Path) -> list[Path]:
    if not args:
        base = repo / DOCS_SWOT
        return sorted(p.resolve() for p in base.glob("*/swot.yaml") if p.is_file()) if base.is_dir() else []
    out = []
    for a in args:
        found = None
        for c in (Path(a), repo / a):
            if c.is_file():
                found = c.resolve()
                break
            if c.is_dir() and (c / "swot.yaml").is_file():
                found = (c / "swot.yaml").resolve()
                break
        if found is None and SLUG.match(a) and (repo / DOCS_SWOT / a / "swot.yaml").is_file():
            found = (repo / DOCS_SWOT / a / "swot.yaml").resolve()
        if found is None:
            raise UsageError(f"анализ «{a}» не найден: нет файла, папки со swot.yaml и "
                             f"{show(repo / DOCS_SWOT / a / 'swot.yaml', repo)}")
        out.append(found)
    return out


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="swot.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true", help="самопроверка на фикстурах и примере (то же — selftest)")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo", metavar="PATH",
                        help="корень репозитория стратегии (по умолчанию — тот, где лежит скилл)")
    sub = ap.add_subparsers(dest="cmd", metavar="команда")
    p = sub.add_parser("check", parents=[common],
                       help="схема и машинные правила анализа, общая проверка файлов общего контекста")
    p.add_argument("analyses", nargs="*", metavar="ANALYSIS")
    p.add_argument("--json", action="store_true",
                   help="находки списком JSON: analysis, code, severity, message, item, link, ref, field, file")
    p.add_argument("--today", metavar="YYYY-MM-DD",
                   help="«сегодня» для срока пересмотра (SWOT-S07); по умолчанию — текущая дата")
    p = sub.add_parser("build", parents=[common], help="собрать swot.md из swot.yaml")
    p.add_argument("analyses", nargs="*", metavar="ANALYSIS")
    p = sub.add_parser("new", parents=[common], help="создать docs/swot/<slug>/swot.yaml")
    p.add_argument("name", metavar="NAME", help="название анализа — решение словами")
    for key, word in (("object", "объект анализа"), ("decision", "какое решение готовит анализ"),
                      ("horizon", "горизонт"), ("owner", "кто принимает решение")):
        p.add_argument(f"--{key}", metavar="ТЕКСТ", help=f"{word} — словами владельца")
    p = sub.add_parser("index", parents=[common], help="адреса элементов анализа для общего контекста приложения",
                       description="Адреса элементов анализа для общего контекста приложения. swot.yaml не читается или не "
                                   "проходит схему — "
                                   "у анализа адресов нет, причина — в stderr, код 1; индексы остальных анализов "
                                   "вызова выводятся.")
    p.add_argument("analyses", nargs="*", metavar="ANALYSIS")
    p.add_argument("--json", action="store_true",
                   help="по анализу — ключ: путь папки анализа от корня репозитория (docs/swot/<analysis>) — и файлу "
                        "анализа: map, status, elements, links, как у sim.py index --json")
    p = sub.add_parser("rules", help="реестр машинных правил: правила слоя и коды CTX-… общей проверки")
    p.add_argument("--json", action="store_true",
                   help="реестр списком JSON: code, severity, stable_severity, outside_severity (тяжесть у анализа "
                        "вне docs/swot/), act (true — решением не закрывают), rule, source")
    p = sub.add_parser("prep-pdf", parents=[common], help="PDF подготовки к сессии из prep.yaml")
    p.add_argument("analysis", metavar="ANALYSIS")
    p.add_argument("--for", dest="audience", choices=AUDIENCES, default="facilitator",
                   help="кому документ: ведущему (по умолчанию, всё и заготовка доски) или участникам (рассылают "
                        "заранее: когда, зачем, кто участвует, план, что принести, как формулировать карточки)")
    p.add_argument("--out", metavar="PATH", help="куда положить PDF")
    p.add_argument("--html", action="store_true", help="сохранить рядом с PDF и HTML, из которого он напечатан")
    sub.add_parser("selftest", help="самопроверка на фикстурах и примере")
    return ap


def main(argv=None) -> int:
    ap = parser()
    a = ap.parse_args(argv)
    try:
        if a.selftest or a.cmd == "selftest":
            return selftest()
        if not a.cmd:
            ap.print_help()
            return EXIT_USAGE
        if a.cmd == "rules":
            return cmd_rules(a.json)
        repo = Path(a.repo).resolve() if getattr(a, "repo", None) else REPO
        if not repo.is_dir():
            raise UsageError(f"--repo {a.repo}: папки нет")
        if a.cmd == "check":
            today = None
            if a.today is not None:
                today = as_day(a.today)
                if today is None:
                    raise UsageError(f"--today «{a.today}»: нужна дата YYYY-MM-DD")
            return cmd_check(resolve_analyses(a.analyses, repo), repo, a.json, today)
        if a.cmd == "build":
            return cmd_build(resolve_analyses(a.analyses, repo), repo)
        if a.cmd == "index":
            return cmd_index(resolve_analyses(a.analyses, repo), repo, a.json)
        if a.cmd == "new":
            frame = {k: getattr(a, k) for k in ("object", "decision", "horizon", "owner") if getattr(a, k)}
            return cmd_new(a.name, frame, repo)
        if a.cmd == "prep-pdf":
            return cmd_prep_pdf(a.analysis, a.out, a.html, repo, a.audience)
    except UsageError as e:
        print(f"swot.py: {e}", file=sys.stderr)
        return EXIT_USAGE
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
