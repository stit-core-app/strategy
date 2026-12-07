#!/usr/bin/env python3
"""sim.py — утилита скилла interface-deep-dive: машинная проверка папки interface поверхности — Карты реализации
историй story-map.yaml, информационной архитектуры со сценариями ia.yaml и подготовки к сессии prep.yaml, — сборка
читаемого вида story-map.md, заведение папки поверхности из заготовок, перевод ia.yaml на текущий формат, PDF
подготовки к сессии, реестр машинных правил и самопроверка.

Папка поверхности — docs/projects/<проект>/interface/<поверхность>/, канон — docs/projects/_template/interface/README.md:
story-map.yaml по схеме schemas/story-map.schema.json, ia.yaml по схеме schemas/ia.schema.json, рядом — story-map.md,
его собирает build. Вторая карта поверхности — другого масштаба или отдельного режима инструмента —
story-map.<имя>.yaml со своим story-map.<имя>.md.
Подготовка к сессии — .claude/skills/entrypoint/state/projects/<проект>/interface/<поверхность>/prep.yaml по схеме
schemas/prep.schema.json; у примера и у папки вне docs/projects/ — prep.yaml рядом с картой.

Запуск — Python окружения скилла (ставит scripts/install.sh) и всегда с -I: файлы карт — данные, а не код.
  ~/.cache/interface-deep-dive/venv/bin/python -I .claude/skills/interface-deep-dive/scripts/sim.py <команда> …

  check [ПУТЬ…] [--json] [--repo PATH]   схема и машинные правила карт, архитектуры и подготовки; без ПУТИ — все
                                         папки docs/projects/*/interface/*/
  build [ПУТЬ…] [--repo PATH]            собрать story-map.md рядом со story-map.yaml; без ПУТИ — все папки
  new ПРОЕКТ ПОВЕРХНОСТЬ [--repo PATH]   завести docs/projects/<проект>/interface/<поверхность>/ из заготовок
  migrate [ПУТЬ…] [--repo PATH]          перевести ia.yaml на текущий формат (ia: 2); без ПУТИ — все папки
  prep-pdf ПОДГОТОВКА [--for facilitator|participants] [--out PATH] [--html] [--repo PATH]
                                         PDF из prep.yaml (headless Chromium): ведущему — всё и лист «Карта сейчас»;
                                         участникам — рассылка заранее; без участников или вопросов PDF не
                                         собирается; --html — и HTML рядом
  index [ПУТЬ…] [--json] [--repo PATH]   адреса элементов папки по канону слоёв методов: файл карты, адрес, статус
                                         закрытия и запись, закрытию которой мешает метка элемента; --json — по
                                         папкам, ключ — путь папки от корня репозитория; карта или ia.yaml не
                                         читается или не проходит схему — у папки адресов нет, код 1
  rules [--json]                         реестр машинных правил: код, тяжесть, что проверяет и какие находки
                                         решением не закрывают
  selftest, --selftest                   check, build, new, migrate и HTML подготовки на фикстурах scripts/fixtures/
                                         и на примерах examples/; PDF не печатает

ПУТЬ — папка поверхности или её файл, «<проект>/<поверхность>», «<проект>» (все его поверхности) или имя примера из
examples/. ПОДГОТОВКА — «<проект>/<поверхность>» или «<проект>.<поверхность>» (prep.yaml в ветке state), путь к
prep.yaml или к его папке, имя примера. Корень репозитория — --repo, иначе репозиторий, в котором лежит скилл.

Связи в Карту процесса-опыта утилита сверяет с docs/xpm/<карта>/map.yaml (у примера — с картами одноимённого набора
примеров скилла xpm-deep-dive, examples/<набор>/<карта>/map.yaml); связи в продукт, AJTBD и бизнес — с user.md,
object.md и capability/<поверхность>.md проекта, docs/ajtbd/job.md, docs/business/material.md и competitor.md, когда
эти файлы есть; связь в историю карты крупнее — с другими картами своей папки поверхности; адрес стейкхолдера в
claim.by и у участников подготовки — с docs/business/stakeholder.md, когда он есть; связи в Карту гипотез —
/cross-audit. Форма связи, адреса и статус формулировки — канон слоёв методов .claude/rules/method-layers.md.

Коды выхода: 0 — без ошибок (предупреждения и подсказки не мешают); 1 — есть находки error, файл не читается или не
проходит схему, в подготовке нет участников или вопросов для PDF, самопроверка нашла расхождения; 2 — ошибка вызова
или окружения (нет папки, нет PyYAML и jsonschema, нет Chromium).
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import datetime
import hashlib
import html
import io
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
FIXTURES = HERE / "fixtures"
EXAMPLES = SKILL / "examples"
PREP_ASSETS = HERE / "prep"
XPM_EXAMPLES = SKILLS / "xpm-deep-dive" / "examples"
STATES = SKILLS / "design-deep-dive" / "kb" / "ux" / "06-feedback-states-motion" / "screen-states.yaml"
DOCS_PROJECTS = Path("docs") / "projects"
DOCS_XPM = Path("docs") / "xpm"
STAKEHOLDERS = Path("docs") / "business" / "stakeholder.md"
STAKEHOLDER_REF = "business:stakeholder:"
STATE_PROJECTS = Path(".claude") / "skills" / "entrypoint" / "state" / "projects"
SKILL_OUT = Path(".claude") / "skills" / "interface-deep-dive" / "out"
TEMPLATE = DOCS_PROJECTS / "_template" / "interface" / "_template"
MAP_FILE, IA_FILE, MD_FILE, PREP_FILE = "story-map.yaml", "ia.yaml", "story-map.md", "prep.yaml"
# имена comments, changes, marks, findings заняты файлами общего контекста основной карты (method-layers.md §4)
SECONDARY = re.compile(r"^story-map\.(?!(?:comments|changes|marks|findings)\.yaml$)([a-z0-9]+(?:-[a-z0-9]+)*)\.yaml$")
IF_HOME = Path(os.environ.get("INTERFACE_HOME") or (Path.home() / ".cache" / "interface-deep-dive"))
VENV_PY = IF_HOME / "venv" / "bin" / "python"
VENVS = (
    VENV_PY,
    *(Path(os.environ[v]).expanduser() / "venv" / "bin" / "python"
      for v in ("METHOD_HOME", "INTERFACE_HOME", "XPM_HOME", "HM_HOME", "SWOT_HOME", "DDD_HOME")
      if os.environ.get(v)),
    *(Path.home() / ".cache" / name / "venv" / "bin" / "python"
      for name in ("method-context", "interface-deep-dive", "xpm-deep-dive", "hypothesis-map-deep-dive",
                   "swot-deep-dive", "design-deep-dive")),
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
    if os.environ.get("INTERFACE_NOVENV") != "1":
        seen = set()
        for py in VENVS:
            key = str(py)
            if key in seen:
                continue
            seen.add(key)
            if _venv_ready(py):
                os.environ["INTERFACE_NOVENV"] = "1"
                os.execv(str(py), [str(py), "-I", str(Path(__file__).resolve()), *sys.argv[1:]])
    sys.stderr.write("sim.py: нет PyYAML и jsonschema — поставьте окружение: "
                     ".claude/skills/interface-deep-dive/scripts/install.sh\n")
    sys.exit(EXIT_USAGE)


_reexec()
import yaml  # noqa: E402
from jsonschema import Draft202012Validator  # noqa: E402

sys.path.insert(0, str(SKILLS / "method-context" / "scripts"))
import context as ctx  # noqa: E402 — файлы общего контекста: одна проверка на четыре утилиты методов


class UsageError(Exception):
    """Ошибка вызова или окружения — код выхода 2."""


# ------------------------------------------------------------------ реестр правил

class Rule(NamedTuple):
    severity: str          # тяжесть
    stable: str | None     # тяжесть у закрытой записи или None
    checks: str            # что проверяет
    act: bool = False      # решением не закрывают: находку закрывает действие (канон слоёв методов §4)


ACT = True
RULES = {code: Rule(*row) for code, row in {   # код: (тяжесть, тяжесть у закрытой записи или None, что проверяет, ACT)
    "SIM-SCHEMA": ("error", None, "story-map.yaml читается как YAML, ключи не повторяются, и проходит схему "
                                  "story-map.schema.json"),
    "SIM-S01": ("error", None, "id не повторяются в карте, id историй, групп и блоков — во всех картах поверхности"),
    "SIM-S02": ("error", None, "ссылки внутри карты целы: этап, носитель, пара, объекты и схема карточки О, история "
                               "формы реализации, история и источники блока, блоки группы, объекты схемы и пробела; "
                               "отказы — ключи групп «отказ» и «доступ и правила» словаря состояний экрана"),
    "SIM-S03": ("warning", None, "паспорт заполнен: инструмент, контекст изменений, рамка, масштаб, глубина, "
                                 "авторы", ACT),
    "SIM-S04": ("warning", None, "story-map.md собран из текущих story-map.yaml и ia.yaml, а у поверхности с "
                                 "несколькими картами — и из имён и мест, которые вид берёт из соседних файлов", ACT),
    "SIM-S05": ("warning", None, "один id носителя или объекта в разных картах поверхности — одна и та же запись: имя, "
                                 "вид носителя или природа объекта и связь с продуктом не расходятся", ACT),
    "SIM-C01": ("error", None, "опущенная цель или носитель наследует карточку слева: у первой истории их не опускают"),
    "SIM-C02": ("error", None, "у закрытой истории все пять карточек на месте и выяснены"),
    "SIM-C03": ("warning", None, "у закрытой истории названа частота, у закрытой истории с блоками — отказы (пустой "
                                 "список — «отказов нет»)", ACT),
    "SIM-C04": ("warning", None, "статус формулировки: у закрытой истории нет «допущений» в карточках, формах "
                                 "реализации и связях, у закрытой карты — в паспорте, этапах, носителях, объектах, "
                                 "схемах, блоках, группах и пробелах, у закрытой архитектуры — в зонах и узлах, у "
                                 "закрытого сценария — в нём; у «подтверждено» назван кто", ACT),
    "SIM-C05": ("warning", None, "цель — не переход к следующему шагу и не доступ к системе: «чтобы продолжить», "
                                 "«чтобы войти», «доступ к системе»"),
    "SIM-C06": ("hint", None, "«зачем именно так» названо — в цели (this-way) или в способе действия («…, чтобы …»)"),
    "SIM-C07": ("warning", None, "над чертой нет интерфейса, ИТ и каналов: кнопок, экранов, нажатий, фильтров, "
                                 "авторизации, СМС, серверов, сайта, приложения, личного кабинета, файлов, выгрузки в "
                                 "систему; термин слоя метода с таким словом («фильтр через ценности») — не находка"),
    "SIM-C08": ("warning", None, "носитель — роль, позиция, группа или часть системы, а не «пользователь», «любой» или "
                                 "разработчик"),
    "SIM-C09": ("warning", None, "объекты меняются: у карточки О есть объекты на входе, у «преобразуя» — и на выходе, "
                                 "и выход не равен входу", ACT),
    "SIM-C10": ("hint", None, "алиас — 1–3 слова"),
    "SIM-C11": ("warning", None, "у инверсии названа причина", ACT),
    "SIM-C12": ("hint", None, "у истории с показом данных (блоки «инфо», «список») среди названных отказов есть "
                              "error-load; «отказов нет» — решение аналитика"),
    "SIM-D01": ("error", None, "глубина: у закрытой истории есть формы реализации (глубина «реализация» и "
                               "«интерфейс») и блоки (глубина «интерфейс», носитель — не машина)"),
    "SIM-R01": ("warning", None, "варианты различимы: у истории с вариантами их не меньше двух", ACT),
    "SIM-R02": ("warning", None, "работа идёт только по решённой форме: у отложенной и отклонённой формы нет "
                                 "work", ACT),
    "SIM-R03": ("warning", None, "в формах реализации нет облика — цвета, шрифта, размеров, primary, hex: облик живёт в "
                                 "слое дизайна; требование доступности о цвете («не одним цветом») — не облик"),
    "SIM-U01": ("warning", "error", "у блока есть источник — объект или форма реализации; у блока закрытой истории — "
                                    "error", ACT),
    "SIM-U02": ("warning", None, "источник блока — из своей истории: объект — из её карточки О, форма — её", ACT),
    "SIM-U03": ("hint", None, "блок стоит в одной смысловой группе", ACT),
    "SIM-U04": ("warning", None, "у группы есть место — узел навигации или каркас (shell) в ia.yaml — или пометка "
                                 "«отложено»; отложенная группа не стоит ни в узле, ни в каркасе", ACT),
    "SIM-U05": ("warning", None, "источник блока — объект или форма: не отложенная и не отклонённая, а у закрытой "
                                 "истории — решённая («в эксплуатации», «в плане»)", ACT),
    "SIM-M01": ("warning", None, "этапы: истории этапа идут подряд и в порядке этапов; когда этапы названы, у каждой "
                                 "истории есть этап", ACT),
    "SIM-M02": ("hint", None, "у этапа и носителя есть истории; объект участвует в историях, блоках или схемах"),
    "SIM-M03": ("warning", None, "пара: история не в паре сама с собой, встречные пары согласованы", ACT),
    "SIM-M04": ("hint", "warning", "открытые пробелы; у закрытой карты — warning", ACT),
    "SIM-O01": ("hint", None, "у данных назван первоисточник — вещь мира, копией которой они служат", ACT),
    "SIM-O02": ("hint", None, "один объект — один id на поверхности: у объектов с разными id во всех картах папки нет "
                              "одного имени и одной связи с объектом глоссария", ACT),
    "SIM-L01": ("warning", None, "связь: адрес известного вида и по форме, сущность связывается с ним этим родом", ACT),
    "SIM-L02": ("error", None, "рода «проверяет» у сущностей карты нет: гипотезу проверяет задача Карты гипотез"),
    "SIM-L03": ("error", None, "возможность и история в связи — своего проекта и поверхности"),
    "SIM-L04": ("warning", None, "связь в КПО ведёт в карту и её узел, этап или дорожку, которые есть", ACT),
    "SIM-L05": ("error", None, "связь в продукт, AJTBD и бизнес ведёт в пользователя, возможность, объект или атрибут, "
                               "работу, материал заказчика, конкурента, которые есть (когда их файлы есть); адрес "
                               "стейкхолдера в claim.by — по форме и строкой docs/business/stakeholder.md"),
    "SIM-L06": ("warning", None, "связь в историю ведёт в историю другой карты своей поверхности, которая есть: "
                                 "раскрывают историю карты крупнее", ACT),
    "SIM-L07": ("warning", "error", "у связи есть пояснение (why): на сессии его дописывают после; у закрытой истории "
                                    "или карты — error", ACT),
    "IA-SCHEMA": ("error", None, "ia.yaml читается как YAML, ключи не повторяются, и проходит схему ia.schema.json"),
    "IA-S01": ("error", None, "id зон, узлов навигации и сценариев не повторяются"),
    "IA-S02": ("error", None, "ссылки целы: родитель зоны, зона узла, переходы, входящие зоны, носители и группы узла, "
                              "группы каркаса, участники и шаги сценария, ветвления, ошибки и ходы по номерам "
                              "шагов; ключ ошибки — из словаря состояний экрана"),
    "IA-S03": ("error", None, "возможность сценария и объект зоны есть в продукте (когда его файлы есть)"),
    "IA-Z01": ("error", None, "у зон нет цикла по родителю"),
    "IA-Z02": ("warning", None, "дерево зон не глубже рабочего потолка приложения (ux 02/01 §3.3)"),
    "IA-Z03": ("error", None, "дерево зон не глубже предела каркаса (ux 02/01 §3.3)"),
    "IA-Z04": ("warning", None, "корневых разделов в навигации не больше нормы (ux 02/01 §3.2) или числа, "
                                "отмеченного с причиной в root-zones", ACT),
    "IA-Z05": ("warning", None, "имя зоны — не свалка: «Разное», «Прочее», «Другое», «Ещё», «More», «Hub», «Insights», "
                                "«Workspace»"),
    "IA-Z06": ("warning", None, "у соседних зон одного родителя order не повторяется", ACT),
    "IA-Z07": ("hint", "warning", "соседние зоны — по частоте: зона не стоит раньше более частой; частота зоны — самая "
                                  "частая история, чьи группы живут в узлах зоны и её подзон; у закрытой архитектуры — "
                                  "warning"),
    "IA-P01": ("warning", None, "у узла навигации есть носители, а на карте глубины «интерфейс» — и группы; стартовый "
                                "узел, который только ведёт дальше (entry и to), живёт без групп", ACT),
    "IA-P02": ("warning", None, "явный переход ведёт в узел другой зоны: внутри зоны узлы достижимы и так", ACT),
    "IA-P03": ("error", None, "у поверхности с узлами навигации есть стартовый узел (entry)"),
    "IA-P04": ("warning", "error", "узел достижим от стартового: своя зона, переход, входящая зона или зона навигации; "
                                   "у закрытой архитектуры — error", ACT),
    "IA-P05": ("warning", None, "у группы одно место: один узел навигации или каркас (shell.groups) — для группы, "
                                "видимой на любом экране, где ей есть что показать, а не для общей у двух-трёх "
                                "соседних узлов", ACT),
    "IA-N01": ("error", None, "у закрытого сценария заполнены возможность, участники, цель, частота, опыт, точки входа, "
                              "обратимость, основной путь, ветвления, ошибки, что меняется, приёмка"),
    "IA-N02": ("warning", None, "у закрытого сценария у каждого шага основного пути, который делают в инструменте, "
                                "есть строка ошибок; у шага вне инструмента глубина истории или этапа меньше глубины "
                                "«интерфейс» карты",
               ACT),
    "IA-N03": ("error", None, "у закрытого сценария пять исходов, у каждого — действия дальше или причина, почему "
                              "исход невозможен"),
    "IA-N04": ("warning", None, "сценарий с двумя и больше участниками описывает, чей ход", ACT),
    "IA-N05": ("warning", None, "носитель истории-шага — среди участников сценария", ACT),
    "IA-N06": ("hint", None, "у закрытого сценария истории шагов закрыты: сценарий закрывают после историй", ACT),
    "IA-N07": ("hint", None, "ключ ошибки шага из групп «отказ» и «доступ и правила» словаря состояний экрана — среди "
                             "отказов истории этого шага", ACT),
    "PREP-SCHEMA": ("error", None, "prep.yaml читается как YAML, ключи не повторяются, и проходит схему "
                                   "prep.schema.json; дата в status.at есть в календаре"),
    "PREP-S01": ("error", None, "подготовка — к карте своей поверхности: map — «<проект>.<поверхность>» её папки"),
    "PREP-S02": ("warning", None, "id участников и блоков не повторяются; адресаты блоков (for) и авторы решений "
                                  "(from) — участники файла", ACT),
    "PREP-L01": ("warning", None, "истории и носители, на которые ссылается подготовка, есть в картах "
                                  "поверхности", ACT),
    "PREP-L02": ("warning", None, "стейкхолдер участника — строка docs/business/stakeholder.md (когда файл есть)", ACT),
    "PREP-C01": ("warning", None, "состав по книге: участники названы — среди них есть носитель, человек с места", ACT),
    "PREP-C02": ("warning", None, "состав по книге: участники названы — среди них есть разработчик"),
    "PREP-T01": ("warning", None, "сессия — до полутора часов, план длиннее часа — с перерывом", ACT),
}.items()}
ACTS = frozenset(code for code, r in RULES.items() if r.act)
CTX_RULES = {k: Rule(r.severity, None, r.checks, r.act) for k, r in ctx.RULES.items()}   # CTX-… — у общей проверки
ALL_RULES = {**RULES, **CTX_RULES}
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
OUTCOMES = ("успех", "отклонено", "отложено", "частично", "отменено")
IA_VERSION = 2
IA_UPGRADE = {   # версия ia.yaml → замены значений исходов сценария при переводе на следующую версию (migrate)
    1: {"success": "успех", "rejected": "отклонено", "deferred": "отложено", "partial": "частично",
        "cancelled": "отменено"},
}
IA_UPGRADE_NOTE = {   # версия → точные замены в комментариях: перечень исходов в заготовке
    1: (("success | rejected | deferred | partial | cancelled", "успех | отклонено | отложено | частично | отменено"),),
}


def old_ia(v) -> bool:
    """Версия ia.yaml, которую переводит migrate: целое из IA_UPGRADE; true, 1.0, «1» и списки — нет."""
    return type(v) is int and v in IA_UPGRADE
EXPERTISE = {"novice": "новичок", "intermediate": "уверенный", "expert": "эксперт"}
REVERSIBILITY = {"undo": "отмена действия", "soft-delete": "мягкое удаление", "confirm": "подтверждение",
                 "irreversible": "необратимо"}
COLLS = ("stages", "carriers", "stories", "realizations", "data-items", "schemes", "ui-blocks", "ui-groups", "gaps")
KIND = {"stages": "stage", "carriers": "carrier", "stories": "story", "realizations": "realization",   # вид в адресе
        "data-items": "data-item", "schemes": "scheme", "ui-blocks": "ui-block", "ui-groups": "ui-group", "gaps": "gap"}
IA_KIND = {"zones": "zone", "places": "place", "scenarios": "scenario"}
SCHEMA_DEF = {"map": "passport", "stage": "stage", "carrier": "carrier", "story": "story", "realization": "realization",
              "data-item": "dataItem", "scheme": "scheme", "ui-block": "uiBlock", "ui-group": "uiGroup", "gap": "gap",
              "zone": "zone", "place": "place", "scenario": "scenario"}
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
                      r"баз\w+\s+данных|личн\w*\s+кабинет\w*|файл\w*|"
                      r"выгру\w*(?:\s+\w+){0,3}\s+(?:в|из)\s+"     # выгрузка в систему: товар тоже выгружают
                      r"(?:1[сc]|excel|эксел\w*|crm|срм|систем\w*|таблиц\w*))(?!\w)", re.I)
# термины канонов слоёв методов, где слово ИТ — часть термина, а не интерфейс: по термину на строку, с адресом канона
METHOD_TERMS = re.compile(r"(?<!\w)(?:"
                          r"фильтр\w*\s+(?:ставок\s+)?через\s+(?:мисси|ценност|видени)\w*"     # docs/swot/README.md
                          r")", re.I)
CARRIER_BAD = {"пользователь", "любой", "любой пользователь", "кто угодно", "все", "система", "разработчик",
               "программист", "команда разработки"}
# требование доступности о цвете (WCAG 1.4.1: цвет — не единственный признак) — не облик
A11Y_COLOR = re.compile(r"(?<!\w)не\s+(?:одн\w+|только|лишь)\s+(?:по\s+|на\s+)?цвет\w*|"
                        r"(?<!\w)не\s+(?:полага\w+|опира\w+|держ\w+)\s+(?:только\s+)?на\s+цвет\w*|"
                        r"(?<!\w)(?:без\s+опоры\s+на|независимо\s+от|не\s+завис\w+\s+от)\s+цвет\w*|"
                        r"(?<!\w)цвет\w*\s+(?:—\s+)?не\s+единственн\w+", re.I)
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
    "sim:story": ("история карты крупнее", rf"^{SLUG_RE}\.{SLUG_RE}/РИ-[1-9][0-9]*$", "<проект>.<поверхность>/РИ-<N>"),
    "ajtbd:job": ("работа AJTBD", rf"^{SLUG_RE}$", "<slug>"),
    "project:capability": ("возможность продукта", rf"^{SLUG_RE}/{SLUG_RE}/{SLUG_RE}$", "<проект>/<поверхность>/<slug>"),
    "project:user": ("пользователь продукта", rf"^{SLUG_RE}/{SLUG_RE}$", "<проект>/<slug>"),
    "project:object": ("объект глоссария", rf"^{SLUG_RE}/{SLUG_RE}(?:\.{SLUG_RE})?$", "<проект>/<объект>[.<атрибут>]"),
    "business:material": ("материал заказчика", rf"^{SLUG_RE}$", "<slug>"),
    "business:competitor": ("конкурент", rf"^{SLUG_RE}$", "<slug>"),
}
LINK_FIT = {   # сущность: {вид адреса: допустимые роды}
    "map": {"xpm:map": ("раскрывает",), "hm:goal": ("служит",), "hm:hypothesis": ("источник",)},
    "stage": {"xpm:stage": ("раскрывает",), "xpm:point": ("раскрывает",)},
    "carrier": {"xpm:lane": ("соответствует",), "project:user": ("соответствует",)},
    "story": {"xpm:point": ("раскрывает",), "hm:goal": ("служит",), "hm:task": ("воплощает",), "ajtbd:job": ("служит",),
              "project:capability": ("воплощает",), "sim:story": ("раскрывает",), "business:material": ("источник",)},
    "realization": {"hm:task": ("воплощает",), "xpm:point": ("источник",), "project:capability": ("воплощает",),
                    "business:material": ("источник",), "business:competitor": ("источник",)},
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
    """→ (данные, None) или (None, что не так словами). Читает строго, как общий модуль (README method-context, «Строгое
    чтение своих файлов»): повтор ключа, цикл и бомба псевдонимов — файл не прочитан, иначе последний ключ молча
    затёр бы остальные."""
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return None, "не в UTF-8 — пересохраните файл в UTF-8"
    except OSError as e:
        return None, f"не читается: {e.strerror or e}"
    try:
        data, errors = ctx.parse_yaml(text, merge=True)
    except yaml.YAMLError as e:
        mark, cause = getattr(e, "problem_mark", None), e.__cause__   # причина есть, когда не строится значение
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


def index_key(p: Path, repo: Path) -> str:
    """Ключ папки в index --json — по правилу общего модуля (folder_key): путь от корня репозитория (--repo, иначе
    репозиторий скилла), POSIX; у папки вне корня — её абсолютный путь. Текущая папка, ближайший .git и хвост пути ключа
    не дают: иначе ключ разойдётся с модулем и слияние не узнает папку."""
    p, root = Path(p).resolve(), Path(repo).resolve()
    return p.relative_to(root).as_posix() if p.is_relative_to(root) else p.as_posix()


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


def words_outside(words, text: str, terms) -> list[str]:
    """Слова по образцу words вне устойчивых оборотов terms — строчными, без повторов, по алфавиту."""
    spans = [m.span() for m in terms.finditer(text)]
    return sorted({h.group(0).lower() for h in words.finditer(text)
                   if not any(a <= h.start() and h.end() <= b for a, b in spans)})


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


_FIELDS = {}


def schema_fields(kind: str) -> list[str]:
    """Поля первого уровня элемента по схеме слоя (поле `field` записей общего контекста): у карты целиком — поля
    паспорта, у архитектуры целиком — ключи корня ia.yaml кроме списков, у подготовки — ключи корня prep.yaml."""
    if kind not in _FIELDS:
        if kind == "prep":
            props = validator("prep").schema.get("properties", {})
        elif kind == "ia-map":
            props = [k for k in validator("ia").schema.get("properties", {}) if k not in ("ia", *IA_KIND)]
        else:
            name = "ia" if kind in IA_KIND.values() else "story-map"
            props = validator(name).schema.get("$defs", {}).get(SCHEMA_DEF[kind], {}).get("properties", {})
        _FIELDS[kind] = list(props)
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
    return "пусто" if x is None else type(x).__name__


TYPE_WANT = {"string": "строка", "integer": "целое число", "number": "число", "boolean": "да/нет (true/false)",
             "array": "список", "object": "словарь"}
CARD_KEYS = {"goal", "carrier", "when", "method", "objects"}
# Условие в корне prep.schema.json (then): у «готова» и «проведена» есть участники и вопросы. Без них не собрать и PDF —
# при любом статусе. Ключи — из then, слова — здесь: чего нет, что добавить, чего без этого не видно.
READY_PART = {"participants": ("участников", "добавьте участников", {"готова": "кого звать", "проведена": "кто был"}),
              "blocks": ("вопросов", "добавьте блок вопросов",
                         {"готова": "о чём спрашивать", "проведена": "о чём спрашивали"})}
READY_WHY = {"готова": "с подготовкой идут на встречу", "проведена": "встреча прошла"}
AT_HINT = "дата и время по RFC 3339 в кавычках, например \"2026-11-29T14:05:00+03:00\""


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
    last = path[-1] if path else None
    if path == ["status"] and isinstance(inst, dict):          # статус подготовки: у карты и архитектуры он — строка
        if v == "required" and required_name(e) == "at":
            return (f"у статуса «{inst.get('state')}» нет времени (at) — добавьте, когда его поставили: "
                    f"{AT_HINT}")
        if v == "not":
            return "у статуса «собирается» времени (at) не бывает — уберите at или поставьте «готова» или «проведена»"
    if v == "required":
        field = required_name(e)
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
        if want == "string" and isinstance(inst, datetime.date):           # и дата со временем: datetime — тоже date
            return (f"{inst.isoformat()} без кавычек читается датой, а нужна строка: возьмите в кавычки — "
                    f"\"{inst.isoformat()}\"")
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
        if pat.startswith("^business:stakeholder:"):
            return f"«{inst}» — не адрес стейкхолдера: business:stakeholder:<slug строки docs/business/stakeholder.md>"
        if pat == ctx.AT.pattern:
            return f"«{inst}» — не дата и время с часовым поясом: нужны {AT_HINT}"
        if "[0-9]{4}" in pat:
            return f"«{inst}» — не дата: ГГГГ-ММ-ДД"
        if "\\." in pat and last == "map":
            return f"«{inst}» — не имя карты: <проект>.<поверхность>, например clinic.patient-web"
        if "А-Я" in pat:
            return f"«{inst}» — не id: буквы, цифры, точка, дефис и подчёркивание, первая — буква или цифра"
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
    """→ [(путь, сообщение)] по схеме kind (story-map · ia · prep); у подготовки ещё даты at по календарю: образец схемы
    держит только форму."""
    errs = sorted(validator(kind).iter_errors(data), key=lambda e: [str(p) for p in e.absolute_path])
    out = []
    for e in errs:
        path = list(e.absolute_path)
        if kind == "prep" and list(e.absolute_schema_path)[:1] == ["then"]:          # условие статуса в корне схемы
            key = required_name(e) if e.validator == "required" else path[0]
            out.append(([key], ready_message(key, data["status"]["state"])))
        else:
            out.append((path, schema_message(e)))
    return out + (ctx.bad_times(data) if kind == "prep" else [])


def prep_gaps(prep: dict) -> list[str]:
    """Без чего PDF не собрать при любом статусе: участники и вопросы — те же ключи, что в условии схемы (then)."""
    return [f"{key}: нет {READY_PART[key][0]} — {READY_PART[key][1]}"
            for key in validator("prep").schema["then"]["required"] if not as_list(prep.get(key))]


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
        d = s.get("depth") or st.get("depth") or self.passport.get("depth")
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
        self.shell = [g for g in map(sid, as_list(as_dict(d.get("shell")).get("groups"))) if g is not None]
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

    def prep_path(self) -> Path:
        """prep.yaml поверхности: у папки проекта — в её ветке state, у примера и папки вне docs/projects/ — рядом с
        картой."""
        if self.project:
            return self.repo / STATE_PROJECTS / self.project / "interface" / self.surface / PREP_FILE
        return self.path / PREP_FILE

    @property
    def map_address(self) -> str | None:
        """Имя карты в адресе: <проект>.<поверхность>; у примера и папки вне docs/projects/ его нет."""
        return f"{self.project}.{self.surface}" if self.project else None

    def map_name(self, file: str) -> str | None:
        """Имя карты файла в адресе: основная — <проект>.<поверхность>, вторая — <проект>.<поверхность>/<имя>."""
        if not self.map_address:
            return None
        m = SECONDARY.match(file)
        return f"{self.map_address}/{m.group(1)}" if m else self.map_address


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
    ref: str | None = None      # адрес элемента по канону слоёв методов (§1, §4) — ключ решения в файле находок
    field: str | None = None    # поле первого уровня, когда находка о нём одном


class MapFile:
    def __init__(self, path: Path):
        self.path, self.name = path, path.name
        self.data, self.error = load_yaml(path)
        self.read = not self.error and isinstance(self.data, dict)
        self.m = StoryMap(self.data)
        self.main = path.name == MAP_FILE


class Checker:
    def __init__(self, folder: Folder):
        self.f = folder
        self.items: list[Finding] = []
        self._seen = set()
        self.maps = [MapFile(p) for p in folder.map_paths()]
        self.by_file = {mf.name: mf for mf in self.maps}
        self.ia_file = folder.ia_path() if folder.ia_path().is_file() else None
        self.ia_data, self.ia_error = load_yaml(self.ia_file) if self.ia_file else (None, None)
        self.ia = IAModel(self.ia_data)
        # файл не прочитался — его ошибка одна: правила соседних файлов, которым нужны его записи, по ним молчат
        self.maps_read = all(mf.read for mf in self.maps)
        self.ia_read = self.ia_file is None or (not self.ia_error and isinstance(self.ia_data, dict))
        self._broken = None
        self.u_stories, self.u_carriers, self.u_groups = {}, {}, {}
        for mf in self.maps:
            for key, dest in (("stories", self.u_stories), ("carriers", self.u_carriers),
                              ("ui-groups", self.u_groups)):
                for i, x in mf.m.by[key].items():
                    dest.setdefault(i, (mf, x))
        self._product = {}
        self._xpm = {}
        self.prep_file = folder.prep_path() if folder.prep_path().is_file() else None

    # --- служебное

    def add(self, code, file, message, item=None, stable=False, field=None):
        sev = RULES[code][1] if stable and RULES[code][1] else RULES[code][0]
        key = (code, file, message, item)
        if key in self._seen:
            return
        self._seen.add(key)
        self.items.append(Finding(self.f.label, file, code, sev, message, item, self.ref_of(file, item), field))

    def ref_of(self, file: str, item) -> str | None:
        """Адрес элемента находки: сущность карты, запись ia.yaml, подготовка или карта и архитектура целиком. Истории
        и их формы — в общем ряду поверхности, остальное у второй карты несёт её имя. Без проекта адреса нет."""
        base = self.f.map_address
        if not base:
            return None
        if file == IA_FILE:
            if item is None:
                return f"ia:map:{base}"
            for coll, kind in IA_KIND.items():
                if any(sid(as_dict(x).get("id")) == item for x in as_list(self.ia.data.get(coll))):
                    return f"ia:{kind}:{base}/{item}"
            return None
        if file == PREP_FILE:
            return f"sim:prep:{base}"
        mf = self.by_file.get(file)
        if mf is None:
            return None
        name = self.f.map_name(file)
        if item is None:
            return f"sim:map:{name}"
        coll = mf.m.any_kind(item)
        if coll is None:
            return None
        kind = KIND[coll]
        return f"sim:{kind}:{base if kind in ('story', 'realization') else name}/{item}"

    def index(self) -> dict:
        """Указатель адресов папки для общей проверки файлов контекста (канон слоёв методов §4): по файлу карты — её
        адрес, статус закрытия и элементы {адрес: {kind, file, fields, status, owner}}. status — статус закрытия у
        записей, у которых он есть (карта, история, архитектура, сценарий); owner — запись, закрытию которой мешает
        метка элемента (форма и блок — история, зона и узел — архитектура). Записи ia.yaml и подготовка — у основной
        карты: их ветки, метки и находки идут в её файлы. Без проекта адресов нет — указатель пуст; пуст он и когда
        файл карты или ia.yaml не читается или не проходит схему (broken): по неполному указателю общая проверка
        приняла бы записи живых элементов за записи удалённых, а слияние находок убрало бы решения человека."""
        base = self.f.map_address
        if not base or self.broken():
            return {}

        def status(x) -> str:
            return x if x in STATUS else "draft"

        out = {}
        for mf in self.maps:
            name, els = self.f.map_name(mf.name), {}
            for coll, kind in KIND.items():
                for i, x in mf.m.by[coll].items():
                    e = {"kind": kind, "file": mf.name, "fields": schema_fields(kind)}
                    if kind == "story":
                        e["status"] = status(x.get("status"))
                    owner = real_story(i) if kind == "realization" else sid(x.get("story")) if kind == "ui-block" \
                        else None
                    if owner:
                        e["owner"] = f"sim:story:{base}/{owner}"
                    els[f"sim:{kind}:{base if kind in ('story', 'realization') else name}/{i}"] = e
            ref = f"sim:map:{name}"
            els[ref] = {"kind": "map", "file": mf.name, "fields": schema_fields("map"),
                        "status": status(mf.m.passport.get("status"))}
            out[mf.name] = {"map": ref, "status": els[ref]["status"], "elements": els}
        main = out.setdefault(MAP_FILE, {"map": f"sim:map:{base}", "status": "draft", "elements": {}})
        els = main["elements"]
        if self.ia_file and isinstance(self.ia_data, dict):
            arch = f"ia:map:{base}"
            els[arch] = {"kind": "ia-map", "file": IA_FILE, "fields": schema_fields("ia-map"),
                         "status": status(self.ia_data.get("status"))}
            for coll, kind in IA_KIND.items():
                for x in as_list(self.ia_data.get(coll)):
                    i = sid(as_dict(x).get("id"))
                    if i is None:
                        continue
                    e = {"kind": kind, "file": IA_FILE, "fields": schema_fields(kind)}
                    if kind == "scenario":
                        e["status"] = status(as_dict(x).get("status"))
                    else:
                        e["owner"] = arch
                    els[f"ia:{kind}:{base}/{i}"] = e
        if self.prep_file:
            els[f"sim:prep:{base}"] = {"kind": "prep", "file": PREP_FILE, "fields": schema_fields("prep")}
        return out

    def broken(self) -> list[str]:
        """Файлы папки, по которым указатель адресов вышел бы неполным: карта или ia.yaml не читается, не словарь или
        не проходит свою схему. Такой папке index() отдаёт пустой указатель."""
        if self._broken is None:
            self._broken = [mf.name for mf in self.maps if not mf.read or schema_errors("story-map", mf.data)]
            if self.ia_file and (not self.ia_read or schema_errors("ia", self.ia_data)):
                self._broken.append(IA_FILE)
        return self._broken

    def run(self) -> list[Finding]:
        for mf in self.maps:
            self.check_map(mf)
        self.cross_maps()
        self.cross_items()
        if self.ia_file:
            self.check_ia()
        if self.prep_file:
            self.check_prep()
        return self.ordered(self.items)

    def ordered(self, items: list[Finding]) -> list[Finding]:
        order = {mf.name: k for k, mf in enumerate(self.maps)}
        order[IA_FILE] = len(order)
        order[PREP_FILE] = len(order)
        return sorted(items, key=lambda f: (SEV_ORDER[f.severity], order.get(f.file, 99)))

    def with_context(self, items: list[Finding]) -> tuple[list[Finding], int]:
        """Решения человека по машинным находкам и общая проверка файлов общего контекста (канон слоёв методов §4):
        предупреждения и подсказки, решённые «принята» или «ложная» в файле находок карты, не показываются и не
        считаются; на ошибке и на правиле с признаком act (ACTS) решение не действует — рядом с находкой CTX-A02;
        находки ia.yaml и подготовки решают в файле основной карты. → (находки, сколько решённых не показано)."""
        groups = {}
        for x in items:
            groups.setdefault(x.file if x.file in self.by_file else MAP_FILE, []).append(x)
        kept, extra = [], []
        for name, xs in groups.items():
            k, e = ctx.apply_decisions(xs, self.f.path / name, "sim.py", acts=ACTS)
            kept += k
            extra += e
        hidden = len(items) - len(kept)
        unread = {mf.name for mf in self.maps if mf.error}   # эту ошибку уже назвала SIM-SCHEMA — CTX-F04 о ней нет
        for f in ctx.check_folder(self.f.path, self.index() or None, reported=unread) + extra:
            kept.append(Finding(self.f.label, f.file, f.code, f.severity, f.message, f.item))
        return self.ordered(kept), hidden

    def xpm_map(self, map_slug: str):
        """Узлы, этапы и дорожки карты КПО: {вид: {id: имя}}; карты нет — None. У примера карты КПО — в одноимённом
        наборе примеров скилла xpm-deep-dive: examples/<набор>/<карта>/map.yaml."""
        if map_slug not in self._xpm:
            base = XPM_EXAMPLES / self.f.path.name if self.f.example else self.f.repo / DOCS_XPM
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
            self.add("SIM-SCHEMA", mf.name, f"файл {mf.error}; пока он не читается, остальные проверки карты молчат")
            return
        if not isinstance(mf.data, dict):
            self.add("SIM-SCHEMA", mf.name, "файл пуст или не словарь — карты в нём нет: нужна карта по схеме "
                                            "story-map.schema.json (заготовка — sim.py new)")
            return
        for path, msg in schema_errors("story-map", mf.data):
            self.add("SIM-SCHEMA", mf.name, f"{fmt_path(path)}: {msg}")
        for rule in (self.k_s01, self.k_s02, self.k_s03, self.k_s04, self.k_cards, self.k_c02_c03_d01, self.k_c04,
                     self.k_c12, self.k_real, self.k_ui, self.k_m01, self.k_m02, self.k_m03, self.k_m04, self.k_o01,
                     self.k_links, self.k_by):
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
                miss(w, "этап", s.get("stage"), "этапов", "добавьте этап или измените ссылку")
            c = card(s, "carrier")
            if c and sid(c.get("ref")) is not None and sid(c.get("ref")) not in m.by["carriers"]:
                miss(w, "носитель", c.get("ref"), "носителей", "добавьте носителя или измените ссылку")
            if sid(s.get("pair")) is not None and sid(s.get("pair")) not in m.by["stories"]:
                miss(w, "парная история", s.get("pair"), "историй", "измените ссылку или снимите пару")
            o = as_dict(card(s, "objects"))
            for side in ("in", "out"):
                for x in as_list(o.get(side)):
                    it = sid(as_dict(x).get("item"))
                    if it is not None and it not in m.by["data-items"]:
                        miss(w, "объект", it, "объектов оперирования (data-items)", "добавьте объект или измените "
                                                                                    "ссылку")
            if sid(o.get("scheme")) is not None and sid(o.get("scheme")) not in m.by["schemes"]:
                miss(w, "схема", o.get("scheme"), "схем", "добавьте схему или уберите ссылку")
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
                                       "своей истории: измените id или добавьте историю", item=rid)
        for b in m.c["ui-blocks"]:
            bid = sid(b.get("id"))
            if sid(b.get("story")) is not None and sid(b.get("story")) not in m.by["stories"]:
                miss(f"блок «{txt(b.get('name')) or bid}»", "история", b.get("story"), "историй",
                     "измените ссылку")
            for x in as_list(b.get("from")):
                x = sid(x)
                if x is not None and x not in m.by["data-items"] and x not in m.by["realizations"]:
                    miss(f"блок «{txt(b.get('name')) or bid}»", "источник", x, "объектов и форм реализации",
                         "источник блока — объект оперирования или форма реализации")
        for g in m.c["ui-groups"]:
            for x in as_list(g.get("blocks")):
                if sid(x) is not None and sid(x) not in m.by["ui-blocks"]:
                    miss(f"группа «{txt(g.get('name')) or sid(g.get('id'))}»", "блок", x, "блоков",
                         "измените ссылку")
        for sc in m.c["schemes"]:
            w = f"схема «{txt(sc.get('name')) or sid(sc.get('id'))}»"
            items = {sid(x) for x in as_list(sc.get("items"))}
            for x in items:
                if x is not None and x not in m.by["data-items"]:
                    miss(w, "объект", x, "объектов оперирования", "добавьте объект или измените ссылку")
            for ln in as_list(sc.get("links")):
                for end in ("from", "to"):
                    x = sid(as_dict(ln).get(end))
                    if x is not None and x not in items:
                        self.add("SIM-S02", f, f"{w}: связь ведёт в «{x}», которого нет среди объектов схемы (items) — "
                                               "добавьте его в items или измените связь")
        for gp in m.c["gaps"]:
            for x in as_list(gp.get("about")):
                if sid(x) is not None and m.any_kind(sid(x)) is None:
                    miss(f"пробел «{sid(gp.get('id'))}»", "предмет", x, "записей", "измените ссылку about")

    def k_s03(self, mf: MapFile):
        p = mf.m.passport
        need = (("tool", "проектируемый инструмент (tool)"), ("context", "контекст изменений (context)"),
                ("frame", "рамка шага развития (frame)"), ("scale", "масштаб (scale)"),
                ("depth", "глубина проработки (depth)"), ("authors", "авторы (authors)"))
        for key, word in need:
            v = p.get(key)
            if (texts(v) if key == "authors" else txt(v)) in ([], ""):
                self.add("SIM-S03", mf.name, f"паспорт: не заполнено — {word}: без него карту читают без рамки — "
                                             "допишите в map", field=key)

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
        elif self.ia_read and (self.maps_read or not mf.main) and mt.group(1) != self.md_hash(mf):
            self.add("SIM-S04", mf.name, f"{md.name} собран из другой версии файлов — пересоберите: sim.py build "
                                         f"{arg}")

    def md_hash(self, mf: MapFile) -> str:
        ia = self.ia if self.ia_file else None
        return view_hash(mf.data, self.ia_data if self.ia_file else None, mf.main, foreign(self.maps, mf, ia))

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
                                       "закрытый от чужих", item=i, field="goal")
            meth = card(s, "method")
            mtext = txt(as_dict(meth).get("text"))
            if card_state(g) == "заполнена" and card_state(meth) == "заполнена" and not txt(as_dict(g).get("this-way")) \
                    and not re.search(r"(?<!\w)чтобы(?!\w)", mtext, re.I):
                self.add("SIM-C06", f, f"{w}: не названо «зачем именно так» — ни в цели (this-way), ни в способе "
                                       "действия («…, чтобы …»): без него способ не с чем сверить", item=i, field="goal")
            over = [("goal", gtext), ("when", txt(as_dict(card(s, "when")).get("text"))), ("method", mtext)]
            for k, t in over:
                hits = words_outside(IT_WORDS, t, METHOD_TERMS)
                if hits:
                    self.add("SIM-C07", f, f"{w}: в карточке «{CARD_WORD[k]}» над чертой — {', '.join(hits)}: интерфейс, "
                                           "ИТ и каналы — решение, его место под чертой, в формах реализации; над "
                                           "чертой — нейтральный глагол", item=i, field=k)
            o = card(s, "objects")
            if card_state(o) == "заполнена":
                ins, outs = as_list(o.get("in")), as_list(o.get("out"))
                key = lambda xs: sorted((sid(as_dict(x).get("item")), norm(as_dict(x).get("state"))) for x in xs)  # noqa: E731
                if not ins:
                    self.add("SIM-C09", f, f"{w}: в карточке объектов нет объектов на входе — история без объектов "
                                           "слишком общая: назовите, с чем работает шаг (in)", item=i, field="objects")
                elif o.get("verb") == "преобразуя" and not outs:
                    self.add("SIM-C09", f, f"{w}: «преобразуя», а выхода нет — назовите, во что шаг превращает "
                                           "объекты (out)", item=i, field="objects")
                elif o.get("verb") == "преобразуя" and key(ins) == key(outs):
                    self.add("SIM-C09", f, f"{w}: выход совпадает со входом — объекты не меняются: назовите новое "
                                           "состояние или форму объекта на выходе", item=i, field="objects")
            if len(txt(s.get("alias")).split()) > 3:
                self.add("SIM-C10", f, f"{w}: алиас длиннее трёх слов — это тема истории в 1–3 слова, суть — в "
                                       "карточках", item=i, field="alias")
        for c in m.c["carriers"]:
            name = norm(c.get("name"))
            if name in CARRIER_BAD or name.startswith("потенциальн"):
                self.add("SIM-C08", f, f"носитель «{txt(c.get('name'))}» — не роль и не часть системы: назовите, чьи "
                                       "знания нужны шагу (роль, позиция), или часть системы, которой отдана операция",
                         item=sid(c.get("id")), field="name")
            if c.get("inversion") is True and not txt(c.get("reason")):
                self.add("SIM-C11", f, f"носитель «{txt(c.get('name'))}» — инверсия без причины: назовите интерес "
                                       "бизнеса, который несёт машина и который некому из людей защитить (reason)",
                         item=sid(c.get("id")), field="reason")

    def k_c12(self, mf: MapFile):
        m, f = mf.m, mf.name
        for s in m.stories:
            i, named = sid(s.get("id")), [x for x in as_list(s.get("refusals")) if isinstance(x, str)]
            show = [txt(b.get("name")) or sid(b.get("id")) for b in m.blocks.get(i, []) if b.get("type") in SHOW_TYPES]
            if show and named and "error-load" not in named:          # не названы — SIM-C03, пустой список — решение
                self.add("SIM-C12", f, f"история {m.word(s)}: показ ({'; '.join(show)}) берёт данные, а среди отказов "
                                       "нет error-load — экран, бот и мобильное приложение не узнают, что показать, "
                                       "когда данные не пришли: добавьте error-load в отказы (refusals); данные уже "
                                       "у шага — решите находку «принята» с этой причиной", item=i, field="refusals")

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
                self.add("SIM-D01", f, f"{w} закрыта на глубине «{d}», а форм реализации нет — добавьте хотя бы одну "
                                       "или верните историю в работу", item=i)
            car = as_dict(m.carrier_of(n))
            if d == "интерфейс" and car.get("kind") != "машина" and not m.blocks.get(i):
                self.add("SIM-D01", f, f"{w} закрыта на глубине «интерфейс», а блоков нет — выведите блоки из объектов "
                                       "и форм реализации; шаг делают не в этом инструменте — задайте истории или этапу "
                                       "свою глубину (depth)", item=i)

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
        if m.passport.get("status") == "stable":
            where = [word for word, x in entity_claim_holders(m) if unconfirmed(x)]
            if where:
                self.add("SIM-C04", f, f"карта закрыта, а в ней есть допущения — {', '.join(where[:8])}"
                                       f"{' …' if len(where) > 8 else ''}: подтвердите у владельца формулировки или "
                                       "верните карту в работу")
        for word, x in claim_holders(m):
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
            hits = words_outside(LOOK, txt(r.get("text")), A11Y_COLOR)
            if hits:
                self.add("SIM-R03", f, f"форма {rid}: облик в форме реализации — {', '.join(hits)}: облик выбирают в "
                                       "слое дизайна, здесь — что и зачем", item=rid, field="text")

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
                                           "измените источник", item=bid)
                if x in m.by["realizations"] and real_story(x) != sid(b.get("story")):
                    self.add("SIM-U02", f, f"блок «{name}»: форма {x} — другой истории: источник блока — формы его "
                                           "истории", item=bid)
                dec = as_dict(m.by["realizations"].get(x)).get("decision")
                if x in m.by["realizations"] and not dec and as_dict(m.by["stories"].get(sid(b.get("story")))).get(
                        "status") == "stable":
                    self.add("SIM-U05", f, f"блок «{name}»: история закрыта, а форма-источник «{x}» не решена — блок "
                                           "уйдёт в экраны, хотя строить его не решили: решите форму («в "
                                           "эксплуатации», «в плане») или верните историю в работу", item=bid)
                if dec in ("отложено", "отклонено"):
                    self.add("SIM-U05", f, f"блок «{name}»: источник — форма «{x}» с решением «{dec}» — блок уйдёт в "
                                           "экраны, бот и мобильное приложение, хотя строить его не решили: выведите "
                                           "блок из объекта или решённой формы («в эксплуатации», «в плане») или "
                                           "смените решение формы", item=bid)
            gs = m.groups_of.get(bid, [])
            if len(gs) != 1:
                self.add("SIM-U03", f, f"блок «{name}»: " + ("не стоит ни в одной группе — по шагу «группы с именами» "
                                                             "каждый блок получает смысловую группу" if not gs else
                                                             f"стоит в {len(gs)} группах — у блока одна смысловая "
                                                             "группа"), item=bid)
        for g in m.c["ui-groups"] if self.ia_read else []:
            gid, name = sid(g.get("id")), txt(g.get("name")) or sid(g.get("id"))
            where = placed.get(gid, [])
            if g.get("deferred") is True and where:
                pname = txt(as_dict(self.ia.place.get(where[0])).get("name")) or where[0]
                self.add("SIM-U04", f, f"группа «{name}»: место отложено, а узел навигации «{pname}» её уже держит — "
                                       "снимите deferred или уберите группу из узла", item=gid)
            elif g.get("deferred") is True and gid in self.ia.shell:
                self.add("SIM-U04", f, f"группа «{name}»: место отложено, а она уже стоит в каркасе (shell.groups) — "
                                       "снимите deferred или уберите группу из каркаса", item=gid)
            elif g.get("deferred") is not True and not where and gid not in self.ia.shell:
                self.add("SIM-U04", f, f"группа «{name}»: нет места — назовите группу в узле ia.yaml (places.groups), "
                                       "а если она видна на любом экране, где ей есть что показать, — в каркасе "
                                       "(shell.groups), или отметьте deferred: true, если место отложено", item=gid)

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

    def link_closed(self, m: StoryMap, ent: str, x: dict) -> bool:
        """Связь у закрытой записи: карта закрыта, или закрыта история — своя или формы реализации."""
        if m.passport.get("status") == "stable":
            return True
        if ent == "story":
            return x.get("status") == "stable"
        if ent == "realization":
            return as_dict(m.by["stories"].get(real_story(sid(x.get("id"))))).get("status") == "stable"
        return False

    def k_links(self, mf: MapFile):
        m, f = mf.m, mf.name
        for ent, word, i, x in entity_links(m):
            for ln in as_list(x.get("refs")):
                ln = as_dict(ln)
                ref, rel = txt(ln.get("ref")), ln.get("rel")
                if ln and "why" not in ln:
                    closed = self.link_closed(m, ent, x)
                    self.add("SIM-L07", f, f"{word}: у связи «{ref or '?'}» нет пояснения (why) — по ней не понять, "
                                           "почему связаны и что что дополняет: "
                                           + ("у закрытой записи пояснение обязательно — допишите его словами "
                                              "аналитика или верните запись в работу" if closed else
                                              "связь ставят на сессии сразу, а пояснение дописывают после — "
                                              "допишите его словами аналитика"), item=i, stable=closed)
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
                if kind.split(":")[0] in ("project", "ajtbd", "business") and not self.f.example:
                    self.check_strategy(f, word, i, kind, rest)
                if kind == "sim:story":
                    self.check_sim(mf, word, i, rest)

    def check_xpm(self, f, word, i, kind, rest):
        map_slug, _, node = rest.partition("/")
        k = self.xpm_map(map_slug)
        where = f"наборе примеров «{self.f.path.name}» скилла xpm-deep-dive" if self.f.example else "docs/xpm/"
        if k is None:
            self.add("SIM-L04", f, f"{word}: карты КПО «{map_slug}» нет в {where} — измените адрес или добавьте карту",
                     item=i)
            return
        sub = kind.split(":", 1)[1]
        if sub != "map" and node not in k[sub]:
            what = {"point": "узла", "stage": "этапа", "lane": "дорожки"}[sub]
            self.add("SIM-L04", f, f"{word}: у карты КПО «{map_slug}» нет {what} «{node}» — измените адрес", item=i)

    def check_sim(self, mf: MapFile, word, i, rest):
        """Связь в историю карты крупнее: своя поверхность, история — в другой карте её папки (story-map.<имя>.yaml).
        Поверхности изолированы, поэтому чужих папок утилита не читает; у примера проект не сверяется."""
        f = mf.name
        where, _, story = rest.partition("/")
        if self.f.map_address and where != self.f.map_address:
            self.add("SIM-L03", f, f"{word}: история «{rest}» — другого проекта или поверхности: поверхности "
                                   "изолированы, и связь в чужую карту их смешивает — раскрывают историю карты крупнее "
                                   "своей поверхности, общее с другой поверхностью сводит /cross-audit", item=i)
            return
        hit = self.u_stories.get(story)
        if hit is None and not self.maps_read:
            return
        if hit is None:
            self.add("SIM-L06", f, f"{word}: в картах поверхности нет истории «{story}» — связь ведёт в пустоту, и по "
                                   "ней не дойти до истории крупнее: измените номер или добавьте историю в карте "
                                   "крупнее (story-map.<имя>.yaml)", item=i)
        elif hit[0] is mf:
            same = "саму себя" if story == i else f"историю «{story}» той же карты"
            self.add("SIM-L06", f, f"{word}: связь «раскрывает» ведёт в {same} — раскрывают историю другой карты, "
                                   "крупнее, а внутри одной карты связь путает масштабы: уберите связь или вынесите "
                                   "историю крупнее во вторую карту (story-map.<имя>.yaml)", item=i)

    def product(self, project: str, surface: str) -> dict:
        key = (project, surface)
        if key not in self._product:
            self._product[key] = product_index(self.f.repo, project, surface)
        return self._product[key]

    def check_strategy(self, f, word, i, kind, rest):
        """Связь в продукт, AJTBD или бизнес (материал, конкурент): запись есть в файле слоя, когда файл есть."""
        sub = kind.split(":", 1)[1]
        if kind == "ajtbd:job" or kind.startswith("business:"):
            path = self.f.repo / "docs" / kind.split(":")[0] / f"{sub}.md"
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
                                       " — добавьте его через /project-deep-dive или измените адрес", item=i)
            elif attr and (obj, attr) not in pi["attribute"]:
                self.add("SIM-L05", f, f"{word}: у объекта «{obj}» нет атрибута «{attr}» в глоссарии — добавьте "
                                       "атрибут или измените адрес", item=i)
            return
        else:
            return
        if known is not None and key not in known:
            self.add("SIM-L05", f, f"{word}: «{key}» нет в {show(path, self.f.repo)} — добавьте запись или измените "
                                   "адрес", item=i)

    def k_by(self, mf: MapFile):
        """claim.by — кресло словами или адрес стейкхолдера business:stakeholder:<slug>: имени человека в слое нет, его
        читают код-репо. Адрес сверяется по форме и, когда есть docs/business/stakeholder.md, со строкой в нём."""
        known = stakeholder_slugs(self.f)
        for word, x in claim_holders(mf.m):
            for c in claims_of(x):
                self.by_check(mf.name, word, c, known)

    def by_check(self, file: str, word: str, c: dict, known):
        by = txt(c.get("by"))
        if not by.startswith(STAKEHOLDER_REF):
            return
        slug = by[len(STAKEHOLDER_REF):]
        if not SLUG.match(slug):
            self.add("SIM-L05", file, f"{word}: «{by}» — не адрес стейкхолдера: business:stakeholder:<slug> — по нему "
                                      f"кресло не найти: поставьте slug строки {STAKEHOLDERS.as_posix()} или назовите "
                                      "кресло словами")
        elif known is not None and slug not in known:
            self.add("SIM-L05", file, f"{word}: подтвердил «{by}», а строки «{slug}» нет в {STAKEHOLDERS.as_posix()} — "
                                      "подтверждение не проследить до кресла: измените адрес или добавьте строку через "
                                      "/business-deep-dive")

    def cross_maps(self):
        """SIM-S01 и SIM-S05 — id между картами поверхности. Историю, группу и блок ia.yaml, экраны и окна бота называют
        без карты, поэтому их id в другой карте не повторяют. Носитель или объект под тем же id в другой карте — та же
        запись: по id берут первую."""
        why = {"stories": ("истории", "id историй уникальны на всю поверхность: дайте одной из них другой id"),
               "ui-groups": ("группы", "ia.yaml и экраны называют группу без карты и возьмут первую: разным группам "
                                       "дайте разные id, а одну и ту же оставьте в одной карте"),
               "ui-blocks": ("блока", "экраны называют блок без карты, и какой из двух имелся в виду, не понять: "
                                      "разным блокам дайте разные id, а один и тот же оставьте в одной карте")}
        for coll, (word, risk) in why.items():
            seen = {}
            for mf in self.maps:
                for i in mf.m.by[coll]:
                    if seen.setdefault(i, mf.name) != mf.name:
                        self.add("SIM-S01", mf.name, f"id {word} «{i}» есть и в {seen[i]} — {risk}", item=i)
        for coll, kind, key, label in (("carriers", "project:user:", "kind", "вид"),
                                       ("data-items", "project:object:", "nature", "природа")):
            seen = {}
            for mf in self.maps:
                for i, x in mf.m.by[coll].items():
                    links = {r for r in (txt(as_dict(ln).get("ref")) for ln in as_list(x.get("refs")))
                             if r.startswith(kind)}
                    if i not in seen:
                        seen[i] = (mf.name, x, links)
                        continue
                    first, y, other = seen[i]
                    diff = [f"{w}: «{txt(y.get(k))}» и «{txt(x.get(k))}»" for k, w in (("name", "имя"), (key, label))
                            if norm(y.get(k)) and norm(x.get(k)) and norm(y.get(k)) != norm(x.get(k))]
                    if links and other and not links & other:
                        diff.append(f"связь с продуктом: {', '.join(sorted(other))} и {', '.join(sorted(links))}")
                    if diff:
                        self.add("SIM-S05", mf.name, f"{COLL_WORD[coll]} «{i}» есть и в {first}, но записи расходятся "
                                                     f"({'; '.join(diff)}) — узлы, сценарии и экраны возьмут первую: "
                                                     "сведите записи, если это одно и то же, иначе дайте одной другой "
                                                     "id", item=i)

    def cross_items(self):
        """SIM-O02: один объект деятельности — один id на всю поверхность. Объекты с разными id — во всех картах
        папки — не носят одного имени и не ведут в один объект глоссария (project:object); тот же id в другой карте —
        тот же объект."""
        names, links = {}, {}
        risk = "блоки и экраны возьмут данные из двух источников, которые разойдутся — слейте записи каскадом"
        for mf in self.maps:
            for x in mf.m.c["data-items"]:
                i, name, key = sid(x.get("id")), txt(x.get("name")), norm(x.get("name"))
                if i is None:
                    continue
                refs = [txt(as_dict(ln).get("ref")) for ln in as_list(x.get("refs"))]
                refs = list(dict.fromkeys(r for r in refs if r.startswith("project:object:")))
                first = names.get(key) if key else None
                hit = next((links[r] + (r,) for r in refs if r in links and links[r][1] != i), None)
                if first and first[1] != i:
                    where = f" в {first[0].name}" if first[0] is not mf else ""
                    self.add("SIM-O02", mf.name, f"объект «{first[2]}» заведён двумя записями — «{first[1]}»{where} и "
                                                 f"«{i}»: {risk} (/interface-deep-dive)", item=i)
                elif hit:
                    where = f" в {hit[0].name}" if hit[0] is not mf else ""
                    self.add("SIM-O02", mf.name, f"объекты «{hit[2]}» («{hit[1]}»){where} и «{name}» («{i}») "
                                                 f"соответствуют одному объекту глоссария «{hit[3]}» — один объект "
                                                 f"заведён двумя записями: {risk} (/interface-deep-dive) или измените "
                                                 "связь", item=i)
                if key:
                    names.setdefault(key, (mf, i, name))
                for r in refs:
                    links.setdefault(r, (mf, i, name))

    # --- информационная архитектура

    def check_ia(self):
        f = IA_FILE
        if self.ia_error:
            self.add("IA-SCHEMA", f, f"файл {self.ia_error}; пока он не читается, правила архитектуры и сценариев "
                                     "молчат")
            return
        if not isinstance(self.ia_data, dict):
            self.add("IA-SCHEMA", f, "файл пуст или не словарь — архитектуры в нём нет: нужен файл по схеме "
                                     "ia.schema.json (заготовка — sim.py new)")
            return
        ver = self.ia_data.get("ia")
        if old_ia(ver):
            self.add("IA-SCHEMA", f, f"формат ia: {ver}, а текущий — ia: {IA_VERSION}: пока файл старый, правила "
                                     "архитектуры и сценариев (IA-…) не работают и story-map.md не собирается — "
                                     f"переведите его: sim.py migrate {self.f.label}, затем sim.py build "
                                     f"{self.f.label}")
            return
        for path, msg in schema_errors("ia", self.ia_data):
            self.add("IA-SCHEMA", f, f"{fmt_path(path)}: {msg}")
        for rule in (self.i_s01, self.i_s02, self.i_s03, self.i_zones, self.i_places, self.i_scenarios, self.i_claims):
            rule()

    def i_claims(self):
        """Статус формулировки зон, узлов и сценариев: «подтверждено» — кем, у закрытой архитектуры допущений в зонах и
        узлах нет, у закрытого сценария — в нём, кресло — по форме."""
        known, guess = stakeholder_slugs(self.f), []
        for word, coll in (("зона", self.ia.zones), ("узел", self.ia.places), ("сценарий", self.ia.scenarios)):
            for x in coll:
                i, w = sid(x.get("id")), f"{word} «{txt(x.get('name')) or sid(x.get('id'))}»"
                for c in claims_of(x):
                    if c.get("state") == "подтверждено" and not txt(c.get("by")):
                        self.add("SIM-C04", IA_FILE, f"{w}: «подтверждено», а кем — не названо: допишите by — без него "
                                                     "подтверждение не проверить", item=i)
                    if c.get("state") == "допущение" and coll is not self.ia.scenarios:
                        guess.append(w)
                    elif c.get("state") == "допущение" and x.get("status") == "stable":
                        self.add("SIM-C04", IA_FILE, f"{w} закрыт, а его формулировка — допущение: подтвердите у "
                                                     "владельца формулировки или верните сценарий в работу", item=i)
                    self.by_check(IA_FILE, w, c, known)
        if guess and self.ia_data.get("status") == "stable":
            self.add("SIM-C04", IA_FILE, f"архитектура закрыта, а в ней есть допущения — {', '.join(guess[:8])}"
                                         f"{' …' if len(guess) > 8 else ''}: подтвердите у владельца формулировки "
                                         "или верните архитектуру в работу")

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
            self.add("IA-S02", f, f"{item}: {what} «{ref}» — нет среди {where} — измените ссылку")

        def lost(x, known) -> bool:                       # ссылка в карты поверхности ведёт в пустоту
            return self.maps_read and x not in known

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
                if lost(sid(x), self.u_carriers):
                    miss(w, "носитель", x, "носителей карт поверхности")
            for x in as_list(p.get("groups")):
                if lost(sid(x), self.u_groups):
                    miss(w, "группа", x, "групп карт поверхности")
        for x in ia.shell:
            if lost(x, self.u_groups):
                miss("каркас (shell)", "группа", x, "групп карт поверхности")
        st = screen_states()
        for sc in ia.scenarios:
            w = f"сценарий «{txt(sc.get('name')) or sid(sc.get('id'))}»"
            steps = as_list(sc.get("steps"))
            n = len(steps)
            for x in as_list(sc.get("carriers")):
                if lost(sid(x), self.u_carriers):
                    miss(w, "участник", x, "носителей карт поверхности")
            for k, step in enumerate(steps, 1):
                s = sid(as_dict(step).get("story"))
                if s is not None and lost(s, self.u_stories):
                    self.add("IA-S02", f, f"{w}, шаг {k}: истории «{s}» нет среди историй карт поверхности — шаг "
                                          "сценария — рабочая история: добавьте её хотя бы заготовкой или измените шаг")
            for b in as_list(sc.get("branches")):
                b = as_dict(b)
                to, step = sid(b.get("to")), b.get("to-step")
                if (to is None) == (step is None):
                    self.add("IA-S02", f, f"{w}: ветвление «{short(b.get('condition'))}» — нужна ровно одна цель: "
                                          "история (to) или шаг этого сценария (to-step)")
                elif to is not None and lost(to, self.u_stories):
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
                if sid(t.get("holder")) is not None and lost(sid(t.get("holder")), self.u_carriers):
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
                                            f"capability/{self.f.surface}.md — добавьте её через /project-deep-dive "
                                            "или измените ссылку", item=sid(sc.get("id")))
        for z in self.ia.zones:
            o = sid(z.get("object"))
            if o is not None and objs is not None and o not in objs:
                self.add("IA-S03", IA_FILE, f"зона «{txt(z.get('name'))}»: объекта «{o}» нет в глоссарии object.md — "
                                            "добавьте его или измените ссылку", item=sid(z.get("id")))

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
                                      "разделам с именами, которые человек узнает", item=zid, field="name")
        roots = [z for z in ia.zones if sid(z.get("parent")) is None and isinstance(z.get("order"), int)]
        norm_max = IA_NORMS["root_zones_max"][0]
        mark = as_dict(self.ia_data.get("root-zones")).get("max")
        lim = max(norm_max, mark) if type(mark) is int else norm_max
        if len(roots) > lim:
            over = f"больше нормы {lim} ({IA_NORMS['root_zones_max'][1]})" if lim == norm_max else \
                f"больше числа {lim} в root-zones (норма — {norm_max}, {IA_NORMS['root_zones_max'][1]})"
            self.add("IA-Z04", f, f"корневых разделов в навигации {len(roots)} — {over}: ищите разделы, которые на "
                                  "деле — фильтры или представления одного; столько задумано намеренно — отметьте "
                                  "число и причину в root-zones (max, why)")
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
        rank, scale = self.zone_freq() if self.maps_read else {}, list(FREQ)
        stable = self.ia_data.get("status") == "stable"
        sibs = {}
        for z in ia.zones:
            if isinstance(z.get("order"), int) and sid(z.get("id")) is not None and sid(z.get("id")) in rank:
                sibs.setdefault(sid(z.get("parent")), []).append(z)

        def zone_word(z) -> str:
            return f"«{txt(z.get('name')) or sid(z.get('id'))}» ({FREQ[scale[rank[sid(z.get('id'))]]]})"

        for zs in sibs.values():
            for a in zs:
                ra = rank[sid(a.get("id"))]
                more = sorted((b for b in zs if b["order"] > a["order"] and rank[sid(b.get("id"))] < ra),
                              key=lambda b: b["order"])
                if not more:
                    continue
                than = "более частой" if len(more) == 1 else "более частых"
                self.add("IA-Z07", f, f"зона {zone_word(a)} стоит раньше {than} — "
                                      f"{', '.join(zone_word(b) for b in more)}: частое прячется, редкое мешает — "
                                      "поставьте частую зону раньше (order); частота зоны — по самой частой истории, "
                                      "чьи группы живут в её узлах и узлах её подзон", item=sid(a.get("id")),
                         stable=stable)

    def zone_freq(self) -> dict:
        """Частота зоны: {id зоны: место в шкале FREQ, 0 — самая частая} — самая частая история, чьи блоки стоят в
        группах узлов зоны и её подзон; зоны без историй с частотой в ответе нет."""
        scale, own = list(FREQ), {}
        for p in self.ia.places:
            for g in as_list(p.get("groups")):
                mf, grp = self.u_groups.get(sid(g), (None, None))
                for b in as_list(as_dict(grp).get("blocks")) if mf else []:
                    st = mf.m.by["stories"].get(sid(as_dict(mf.m.by["ui-blocks"].get(sid(b))).get("story")))
                    fr = as_dict(st).get("frequency")
                    if isinstance(fr, str) and fr in FREQ:
                        z = sid(p.get("zone"))
                        own[z] = min(own.get(z, len(scale)), scale.index(fr))
        out = {}
        for zid in self.ia.zone:
            seen, todo, best = set(), [zid], None
            while todo:
                x = todo.pop()
                if x in seen:
                    continue
                seen.add(x)
                if x in own:
                    best = own[x] if best is None else min(best, own[x])
                todo += self.ia.children.get(x, [])
            if best is not None:
                out[zid] = best
        return out

    def i_places(self):
        ia, f = self.ia, IA_FILE
        if not ia.places:
            return
        stable = self.ia_data.get("status") == "stable"
        main = self.by_file.get(MAP_FILE)
        ui = main is not None and main.m.passport.get("depth") == "интерфейс"   # группы есть только у блоков
        where = {}
        for p in ia.places:
            pid, name = sid(p.get("id")), txt(p.get("name")) or sid(p.get("id"))
            hub = p.get("entry") is True and bool(as_list(p.get("to")))    # стартовый узел только ведёт дальше
            if ui and not as_list(p.get("groups")) and not hub:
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
            gname = txt(as_dict(self.u_groups.get(g, (None, {}))[1]).get("name")) or g
            nodes = f"{'узлах' if len(names) > 1 else 'узле'} {', '.join(f'«{x}»' for x in names)}"
            if g in ia.shell:
                self.add("IA-P05", f, f"группа «{gname}» живёт и в каркасе (shell.groups), и в {nodes} — у смысловой "
                                      "группы одно место: видна на любом экране, где ей есть что показать, — уберите "
                                      "её из узлов, иначе — из каркаса", item=g)
            elif len(names) > 1:
                self.add("IA-P05", f, f"группа «{gname}» живёт в {nodes} — у смысловой группы одно место: оставьте её "
                                      "в одном узле. Каркас (shell.groups) — для группы, видимой на любом экране, где "
                                      "ей есть что показать; общая для двух-трёх соседних узлов туда не подходит",
                         item=g)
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

    def outside_tool(self, story_id) -> bool:
        """Шаг делают не в этом инструменте: у истории или её этапа своя глубина, меньше глубины «интерфейс» карты."""
        mf, s = self.u_stories.get(story_id, (None, None))
        return mf is not None and mf.m.passport.get("depth") == "интерфейс" and mf.m.depth_of(s) != "интерфейс"

    def i_scenarios(self):
        f = IA_FILE
        refusal_keys = (screen_states() or ((), ()))[1]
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
                bare = [str(k) for k, st in enumerate(steps, 1)
                        if k not in have and not self.outside_tool(sid(st.get("story")))]
                if bare and sc.get("errors") and self.maps_read:
                    self.add("IA-N02", f, f"{w}: у шагов {', '.join(bare)} нет строки ошибок — ошибки описывают на "
                                          "каждом шаге, который делают в инструменте; шаг делают не в нём — задайте "
                                          "его истории или этапу свою глубину (depth)", item=sid_)
                outs = {as_dict(o).get("outcome"): as_dict(o) for o in as_list(sc.get("outcomes"))}
                lost = [o for o in OUTCOMES if o not in outs]
                if lost:
                    self.add("IA-N03", f, f"{w}: нет исходов — {', '.join(lost)}: у каждого исхода — что дальше или "
                                          "«не применимо» с причиной (na)", item=sid_)
                for o, x in outs.items():
                    if o in OUTCOMES and not texts(x.get("next")) and not txt(x.get("na")):
                        self.add("IA-N03", f, f"{w}: у исхода «{o}» нет ни действий дальше (next), ни "
                                              "причины, почему он невозможен (na)", item=sid_)
                work = {}
                for k, step in enumerate(steps, 1):
                    hit = self.u_stories.get(sid(step.get("story")))
                    if hit and hit[1].get("status") != "stable":
                        work.setdefault(sid(step.get("story")), f"шаг {k} — история {hit[0].m.word(hit[1])}")
                if work:
                    self.add("IA-N06", f, f"{w} закрыт, а истории его шагов в работе: {'; '.join(work.values())} — "
                                          "экраны строят по шагам, которые ещё поменяются: закройте истории или "
                                          "верните сценарий в работу (status: draft) — решает аналитик", item=sid_)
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
                                          "сценария — добавьте его в carriers или измените шаг", item=sid_)
            for e in as_list(sc.get("errors")):
                e = as_dict(e)
                at, key = e.get("at"), e.get("state")
                if type(at) is not int or not 1 <= at <= len(steps) or not isinstance(key, str) \
                        or key not in refusal_keys:
                    continue                                  # не отказ шага: процесс, данные или ключ вне словаря
                hit = self.u_stories.get(sid(steps[at - 1].get("story")))
                if not hit:
                    continue
                mf, s = hit
                named = [x for x in as_list(s.get("refusals")) if isinstance(x, str)]
                if key in named:
                    continue
                has = ("«отказов нет»" if s.get("refusals") == [] else f"отказы: {', '.join(named)}" if named
                       else "отказы не названы")
                self.add("IA-N07", f, f"{w}, шаг {at}: ошибка «{key}», а у истории {mf.m.word(s)} {has} — экран "
                                      f"получит состояния из двух источников, которые спорят: допишите «{key}» в "
                                      "отказы истории (refusals) или измените ключ ошибки", item=sid_)


    # --- подготовка к сессии

    def known(self):
        """Истории и носители карт поверхности для правил подготовки; карта не прочиталась — сверять не с чем."""
        return (self.u_stories, self.u_carriers) if self.maps_read else (None, None)

    def check_prep(self):
        f = PREP_FILE
        data, err = load_yaml(self.prep_file)
        if err:
            self.add("PREP-SCHEMA", f, f"файл {err}; пока он не читается, подготовку не проверить и PDF не собрать")
            return
        if not isinstance(data, dict):
            self.add("PREP-SCHEMA", f, "файл пуст или не словарь — подготовки в нём нет: нужен файл по схеме "
                                       "prep.schema.json (образец — examples/clinic/prep.yaml скилла)")
            return
        errs = schema_errors("prep", data)
        for path, msg in errs:
            self.add("PREP-SCHEMA", f, f"{fmt_path(path)}: {msg}")
        if errs:
            return
        for code, msg, item in prep_rules(data, self.f.map_address, *self.known(), stakeholder_slugs(self.f)):
            self.add(code, f, msg, item=item)


def stakeholder_slugs(folder: Folder) -> set | None:
    """slug строк docs/business/stakeholder.md репозитория папки; у примера и без файла — None: сверки нет."""
    path = folder.repo / STAKEHOLDERS
    if folder.example or not path.is_file():
        return None
    return table_slugs(path, ("slug",))


def prep_rules(prep: dict, address: str | None, stories: dict | None, carriers: dict | None,
               stakeholders: set | None) -> list:
    """Машинные правила подготовки PREP-… поверх схемы → [(код, сообщение, id записи)]. address — имя карты папки
    «<проект>.<поверхность>» (у примера — None); stories и carriers — записи карт поверхности по id, stakeholders —
    slug строк docs/business/stakeholder.md; None — сверять не с чем."""
    out = []
    mp = sid(prep.get("map"))
    if address and mp != address:
        out.append(("PREP-S01", f"подготовка к карте «{mp}», а лежит в ветке поверхности «{address}» — проверка и PDF "
                                "возьмут не ту карту: поставьте map: " + address + " или перенесите файл в ветку своей "
                                "поверхности", None))
    people = [as_dict(x) for x in as_list(prep.get("participants"))]
    blocks = [as_dict(x) for x in as_list(prep.get("blocks"))]
    sols = [as_dict(x) for x in as_list(prep.get("solutions"))]
    for what, items in (("участника", people), ("блока", blocks)):
        for i, n in Counter(sid(x.get("id")) for x in items).items():
            if i is not None and n > 1:
                out.append(("PREP-S02", f"id {what} «{i}» повторяется — ссылка на него неоднозначна: дайте одной из "
                                        "записей другой id", i))
    pids = {sid(x.get("id")) for x in people}
    for b in blocks:
        for x in as_list(b.get("for")):
            if sid(x) not in pids:
                out.append(("PREP-S02", f"блок «{txt(b.get('title'))}»: адресата «{sid(x)}» нет среди участников — "
                                        "вопросы некому задать: измените for или допишите участника",
                            sid(b.get("id"))))
    for s in sols:
        if sid(s.get("from")) is not None and sid(s.get("from")) not in pids:
            out.append(("PREP-S02", f"решение «{short(s.get('text'), 50)}»: автора «{sid(s.get('from'))}» нет среди "
                                    "участников — раскручивать решение не с кем: измените from или допишите "
                                    "участника", None))
    for b in blocks:
        for x in as_list(b.get("stories")):
            if stories is not None and sid(x) not in stories:
                out.append(("PREP-L01", f"блок «{txt(b.get('title'))}»: истории «{sid(x)}» нет в картах поверхности — "
                                        "блок углубляет пустое место: измените номер или добавьте историю "
                                        "заготовкой", sid(b.get("id"))))
    for s in sols:
        if stories is not None and sid(s.get("story")) is not None and sid(s.get("story")) not in stories:
            out.append(("PREP-L01", f"решение «{short(s.get('text'), 50)}»: истории «{sid(s.get('story'))}» нет в "
                                    "картах поверхности — решению не найти места под чертой: измените номер или "
                                    "добавьте историю заготовкой", None))
    for p in people:
        c = sid(p.get("carrier"))
        if carriers is not None and c is not None and c not in carriers:
            out.append(("PREP-L01", f"участник «{txt(p.get('name')) or txt(p.get('role'))}»: носителя «{c}» нет в картах "
                                    "поверхности — не видно, за чьи истории он говорит: измените id или добавьте "
                                    "носителя", sid(p.get("id"))))
    if stakeholders is not None:
        for p in people:
            ref = txt(p.get("stakeholder"))
            if ref and ref.rsplit(":", 1)[-1] not in stakeholders:
                out.append(("PREP-L02", f"участник «{txt(p.get('name')) or txt(p.get('role'))}»: строки "
                                        f"«{ref.rsplit(':', 1)[-1]}» нет в {STAKEHOLDERS.as_posix()} — человек не связан "
                                        "с картой стейкхолдеров: измените адрес или добавьте строку через "
                                        "/business-deep-dive", sid(p.get("id"))))
    roles = {p.get("session_role") for p in people}             # участников ещё нет — судить о составе рано
    if people and "носитель" not in roles:
        out.append(("PREP-C01", "среди участников нет носителя — человека с места, который сам делает эту работу: без "
                                "него истории выйдут выдумкой — позовите тех, кто делает шаги карты, или будущих "
                                "потребителей изменений", None))
    if people and "разработчик" not in roles:
        out.append(("PREP-C02", "среди участников нет разработчика — команда, которая не писала карту вместе со всеми, "
                                "требования не возьмёт: позовите её на сессию", None))
    session = as_dict(prep.get("session"))
    agenda = [as_dict(x) for x in as_list(prep.get("agenda"))]
    total = sum(a["minutes"] for a in agenda if type(a.get("minutes")) is int)
    dur = session.get("duration") if type(session.get("duration")) is int else 0
    if max(dur, total) > 90:
        out.append(("PREP-T01", f"сессия — {max(dur, total)} минут, дольше полутора часов: к концу люди устают и "
                                "пишут хуже — разбейте её на две, не больше двух сессий в день", None))
    if total > 60 and not any(a.get("break") is True for a in agenda):
        out.append(("PREP-T01", f"план — {total} минут без перерыва: внимание падает, а записывать надо при людях — "
                                "поставьте перерыв строкой плана (break: true)", None))
    return out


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


CLAIM_WORD = {"stages": "этап", "carriers": "носитель", "data-items": "объект", "schemes": "схема",
              "ui-blocks": "блок", "ui-groups": "группа", "gaps": "пробел"}


def entity_claim_holders(m: StoryMap):
    """Записи карты со своим статусом формулировки вне историй: паспорт, этапы, носители, объекты, схемы, блоки, группы
    и пробелы."""
    return [("паспорт карты", m.passport)] + [(f"{w} {sid(x.get('id'))}", x) for k, w in CLAIM_WORD.items()
                                               for x in m.c[k]]


def claim_holders(m: StoryMap):
    """Записи со статусом формулировки: карточки историй, формы реализации, записи карты, связи — (имя словами, запись)."""
    out = [(f"история {m.word(s)}, карточка {CARD_GEN[k]}", card(s, k)) for s in m.stories for k in CARDS]
    out += [(f"форма {sid(r.get('id'))}", r) for r in m.c["realizations"]]
    out += entity_claim_holders(m)
    for _, word, _, x in entity_links(m):
        out += [(f"{word}, связь {txt(as_dict(ln).get('ref'))}", ln) for ln in as_list(x.get("refs"))]
    return out


def check_folder(folder: Folder) -> list[Finding]:
    return check_folder_full(folder)[0]


def check_folder_full(folder: Folder) -> tuple[list[Finding], int]:
    """Находки папки и число предупреждений и подсказок, которые человек решил в файле находок."""
    c = Checker(folder)
    return c.with_context(c.run())


def print_findings(folder: Folder, items: list[Finding], hidden: int = 0):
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
    if hidden:
        print(f"  решены человеком в файле находок и не показаны: {hidden}")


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
        items, hidden = check_folder_full(fo)
        found += items
        if not as_json:
            print_findings(fo, items, hidden)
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


def render_md(folder: Folder, mf: MapFile, ia: IAModel | None, h: str, built_from: str, extra: dict) -> str:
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
    if claims_of(p):
        rows.append(("Статус формулировки", claim_words(p)))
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
            L.append(f"| {md_cell(c.get('name'))}{mark(c)} (`{sid(c.get('id'))}`) | {md_cell(kind)} | "
                     f"{md_cell(c.get('note'))} |")
    else:
        L.append("Носителей пока нет.")
    L.append("")

    L += ["## Карта", ""]
    groups = stage_groups(m)
    if not groups:
        L += ["Историй пока нет.", ""]
    for k, (st, items) in enumerate(groups, 1):
        title = f"### Этап {k}. {txt(st.get('name'))}{mark(st)}" if st else "### Без этапа"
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
        if s.get("depth") in DEPTH_RANK:
            meta.append(f"своя глубина: {s['depth']}")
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
                    place = as_dict(extra.get("places")).get(g) or group_place(ia, g)
                    where = place or ("место отложено" if gr.get("deferred") is True else "место не названо")
                    L.append(f"- 📍 {txt(gr.get('name')) or g}{mark(gr)} — {where}")
                for b in blist:
                    sign = "👀" if b.get("type") in SHOW_TYPES else "🕹"
                    src = [m.item_name(sid(x)) if sid(x) in m.by["data-items"] else f"`{sid(x)}`"
                           for x in as_list(b.get("from"))]
                    L.append(f"  - {sign} {txt(b.get('type'))} · {txt(b.get('name'))}{mark(b)}"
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
            L.append(f"| {md_cell(x.get('name'))}{mark(x)} (`{i}`) | {md_cell(x.get('nature'))} | "
                     f"{md_cell(x.get('source'))} | "
                     f"{md_cell(', '.join(used))} | {md_cell(refs)} |")
    else:
        L.append("Объектов пока нет.")
    L.append("")
    if m.c["schemes"]:
        L += ["## Схемы объектов", ""]
        for sc in m.c["schemes"]:
            L += [f"### {txt(sc.get('name'))} (`{sid(sc.get('id'))}`) — {txt(sc.get('kind'))}{mark(sc)}", ""]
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
            L.append(f"| `{sid(g.get('id'))}` | {md_cell(g.get('kind'))} | {md_cell(g.get('text'))}{mark(g)} | "
                     f"{md_cell(on or 'карта')} | {md_cell(g.get('owner'))} |")
    else:
        L.append("Пробелов нет.")
    L.append("")

    if ia is not None:
        L += render_ia(m, ia, as_dict(extra.get("names")))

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


def foreign(maps: list[MapFile], mf: MapFile, ia: IAModel | None) -> dict:
    """Что читаемый вид карты берёт не из своего файла: основная — имена групп, носителей и историй других карт, которые
    называет ia.yaml, вторая — места своих групп в нём. Брать нечего — пусто. Входит в хэш вида: сменилось имя или
    место — вид устарел, а другие правки соседнего файла его не трогают."""
    if ia is None:
        return {}
    if not mf.main:
        places = {g: group_place(ia, g) for g in mf.m.by["ui-groups"]}
        places = {g: place for g, place in places.items() if place}
        return {"places": places} if places else {}
    rows = {key: [as_dict(x) for sc in ia.scenarios for x in as_list(sc.get(key))] for key in ("steps", "branches",
                                                                                              "turns")}
    used = {"ui-groups": [g for p in ia.places for g in as_list(p.get("groups"))] + list(ia.shell),
            "carriers": [c for x in (*ia.places, *ia.scenarios) for c in as_list(x.get("carriers"))]
                        + [x.get("holder") for x in rows["turns"]],
            "stories": [x.get("story") for x in rows["steps"]] + [x.get("to") for x in rows["branches"]]}
    names = {}
    for kind, ids in used.items():
        for i in dict.fromkeys(sid(x) for x in ids):
            if i is None or i in mf.m.by[kind]:
                continue
            for other in maps:
                x = other.m.by[kind].get(i)
                if x is not None:
                    names.setdefault(kind, {})[i] = other.m.word(x) if kind == "stories" else txt(x.get("name"))
                    break
    return {"names": names} if names else {}


def view_hash(data, ia_data, main: bool, extra: dict) -> str:
    """Хэш того, из чего собран читаемый вид карты; extra — то, что он берёт из соседних файлов (foreign)."""
    return source_hash({"story-map": data, **({"ia": ia_data} if main else {}), **({"extra": extra} if extra else {})})


def named(m: StoryMap, names: dict, kind: str, i) -> str:
    """Имя записи словами: из своей карты, из другой карты поверхности (foreign), иначе — id."""
    x = as_dict(m.by[kind].get(sid(i)))
    own = (m.word(x) if kind == "stories" else txt(x.get("name"))) if x else ""
    return own or as_dict(names.get(kind)).get(sid(i)) or str(i)


def group_place(ia: IAModel | None, gid) -> str:
    """Где живёт группа — словами: узел навигации или каркас; места нет — пусто."""
    if ia is None:
        return ""
    for p in ia.places:
        if gid in {sid(x) for x in as_list(p.get("groups"))}:
            return f"узел «{txt(p.get('name')) or sid(p.get('id'))}»"
    return "каркас" if gid in ia.shell else ""


def render_ia(m: StoryMap, ia: IAModel, names: dict) -> list[str]:
    status = ia.data.get("status")
    L = ["## Информационная архитектура", ""]
    if status in STATUS:
        L += [f"Статус: {STATUS[status]} (`{status}`)", ""]
    L += ["### Зоны", ""]
    roots = as_dict(ia.data.get("root-zones"))
    if type(roots.get("max")) is int:
        L += [f"Корневых разделов намеренно до {roots['max']}: {txt(roots.get('why'))}", ""]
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
            L.append(f"{'  ' * level}- {order}**{txt(z.get('name'))}** (`{zid}`) — {'; '.join(extra)}{mark(z)}")
            tree(zid, level + 1, seen)

    seen = set()
    tree(None, 0, seen)
    rest = [z for z in ia.zones if sid(z.get("id")) not in seen]
    for z in rest:
        L.append(f"- **{txt(z.get('name'))}** (`{sid(z.get('id'))}`) — родитель «{z.get('parent')}» не найден или "
                 f"цикл{mark(z)}")
    if ia.zones:
        L.append("")
    L += ["### Узлы навигации", ""]
    if ia.places:
        L += ["| узел | зона | носители | группы | вход | переходы |", "|---|---|---|---|---|---|"]
        for p in ia.places:
            zone = txt(as_dict(ia.zone.get(sid(p.get("zone")))).get("name")) or str(p.get("zone") or "")
            carriers = ", ".join(named(m, names, "carriers", x) for x in as_list(p.get("carriers")))
            groups = ", ".join(named(m, names, "ui-groups", x) for x in as_list(p.get("groups")))
            moves = [f"→ {txt(as_dict(ia.place.get(sid(x))).get('name')) or x}" for x in as_list(p.get("to"))]
            moves += [f"из зоны «{txt(as_dict(ia.zone.get(sid(x))).get('name')) or x}»"
                      for x in as_list(p.get("from-zones"))]
            L.append(f"| {md_cell(p.get('name'))}{mark(p)} (`{sid(p.get('id'))}`) | {md_cell(zone)} | "
                     f"{md_cell(carriers)} | "
                     f"{md_cell(groups)} | {'стартовый' if p.get('entry') is True else '—'} | "
                     f"{md_cell('; '.join(moves))} |")
    else:
        L.append("Узлов навигации пока нет.")
    if ia.shell:
        shell = ", ".join(named(m, names, "ui-groups", g) for g in ia.shell)
        L += ["", f"**Каркас** — группы, видимые на любом экране, где им есть что показать: {shell}."]
    L.append("")
    L += ["## Сценарии", ""]
    if not ia.scenarios:
        L += ["Сценариев пока нет.", ""]
    for sc in ia.scenarios:
        status = sc.get("status") if sc.get("status") in STATUS else "draft"
        L += [f"### {txt(sc.get('name'))} (`{sid(sc.get('id'))}`) — {SCENARIO_STATUS[status]} (`{status}`)"
              f"{mark(sc)}", ""]
        carriers = ", ".join(named(m, names, "carriers", x) for x in as_list(sc.get("carriers")))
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
                story = named(m, names, "stories", st.get("story"))
                L.append(f"| {k} | {md_cell(story)} | {md_cell(st.get('user'))} | "
                         f"{md_cell(st.get('system'))} |")
        else:
            L.append("Шагов пока нет.")
        L.append("")
        sections = (("Ветвления", "branches", ("условие", "на шаге", "куда", "что меняется"),
                     lambda b: (b.get("condition"), b.get("at"), branch_to(m, names, b), b.get("change"))),
                    ("Ошибки", "errors", ("шаг", "что не сработало", "что видит", "как выйти"),
                     lambda e: (e.get("at"), e.get("what"), f"`{e.get('state')}` — {txt(e.get('see'))}".rstrip(" —"),
                                e.get("exit"))),
                    ("Конечные состояния", "outcomes", ("исход", "когда", "что показываем", "что дальше"),
                     lambda o: (o.get("outcome"), o.get("when"), o.get("show"),
                                "; ".join(texts(o.get("next"))) or (f"не применимо: {txt(o.get('na'))}"
                                                                     if txt(o.get("na")) else ""))),
                    ("Чей ход", "turns", ("шаг", "у кого объект", "что видят остальные", "при бездействии"),
                     lambda t: (t.get("at"), named(m, names, "carriers", t.get("holder")) if t.get("holder") else None,
                                t.get("others"), t.get("idle"))))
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


def branch_to(m: StoryMap, names: dict, b: dict) -> str:
    if sid(b.get("to")):
        return named(m, names, "stories", b.get("to"))
    return f"шаг {b.get('to-step')}" if b.get("to-step") is not None else ""


def build_folder(folder: Folder) -> int:
    rc = EXIT_OK
    paths = folder.map_paths()
    if not paths:
        print(f"не собран: в {show(folder.path, folder.repo)} нет story-map.yaml")
        return EXIT_FINDINGS
    ia_file = folder.ia_path() if folder.ia_path().is_file() else None
    ia_data, ia_err = load_yaml(ia_file) if ia_file else (None, None)
    if isinstance(ia_data, dict) and old_ia(ia_data.get("ia")):
        print(f"не собран: {show(ia_file, folder.repo)} в формате ia: {ia_data.get('ia')} — сначала sim.py migrate "
              f"{folder.label}")
        return EXIT_FINDINGS
    if ia_file and (ia_err or not isinstance(ia_data, dict) or schema_errors("ia", ia_data)):
        print(f"не собран: {show(ia_file, folder.repo)} не проходит схему — сначала sim.py check {folder.label}")
        return EXIT_FINDINGS
    ia = IAModel(ia_data) if ia_file else None
    maps = [MapFile(p) for p in paths]
    for mf in maps:
        p, data, err = mf.path, mf.data, mf.error
        if err or not isinstance(data, dict):
            print(f"не собран: {show(p, folder.repo)} {err or 'пуст или не словарь'} — исправьте файл")
            rc = EXIT_FINDINGS
            continue
        errs = schema_errors("story-map", data)
        if errs:
            print(f"не собран: {show(p, folder.repo)} не проходит схему — сначала sim.py check {folder.label}:")
            for pth, msg in errs[:20]:
                print(f"  {fmt_path(pth)}: {msg}")
            if len(errs) > 20:
                print(f"  … и ещё {len(errs) - 20}")
            rc = EXIT_FINDINGS
            continue
        extra = foreign(maps, mf, ia)
        h = view_hash(data, ia_data if ia_file else None, mf.main, extra)
        files = [p.name] + ([IA_FILE] if ia_file and (mf.main or extra) else [])
        built_from = f"{', '.join(files)} и имён из других карт" if "names" in extra else " и ".join(files)
        md = render_md(folder, mf, ia if mf.main else None, h, built_from, extra)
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
        raise UsageError(f"проекта «{project}» нет: {show(pdir, repo)}/ — сначала добавьте его через "
                         "/project-deep-dive")
    reg = surface_rows(pdir / "surface.md")
    row = reg.get(surface)
    if row is None:
        raise UsageError(f"поверхности «{surface}» нет в реестре {show(pdir / 'surface.md', repo)} — сначала "
                         f"добавьте её через /project-deep-dive {project}")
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


# ------------------------------------------------------------------ migrate

IA_VERSION_LINE = re.compile(r"^(﻿?)ia:[ \t]*(\d+)(?=[ \t]*(?:#|\r?$))", re.M)
IA_OUTCOME_VALUE = re.compile(r"(\boutcome:[ \t]*)([\"']?)([^\s\"',{}\[\]#]+)\2(?=[ \t]*(?:[,}#]|\r?$))", re.M)


def upgrade_ia_text(text: str, ver: int) -> tuple[str, bool]:
    """Текст ia.yaml версии ver → текущей версии заменой в тексте: комментарии, концы строк, BOM, порядок и вид записей
    остаются. → (текст, нашлась ли строка версии «ia: N» в начале строки)."""
    while old_ia(ver):
        table = IA_UPGRADE[ver]
        text = IA_OUTCOME_VALUE.sub(lambda m: m.group(1) + m.group(2) + table[m.group(3)] + m.group(2)
                                    if m.group(3) in table else m.group(0), text)
        for a, b in IA_UPGRADE_NOTE.get(ver, ()):
            text = re.sub(r"(#[^\r\n]*?)" + re.escape(a), lambda m: m.group(1) + b, text)
        ver += 1
    text, found = IA_VERSION_LINE.subn(lambda m: f"{m.group(1)}ia: {ver}", text, count=1)
    return text, found == 1


def upgrade_ia_data(data: dict) -> dict:
    """Разобранный ia.yaml → каким он должен стать после перевода: по нему сверяется замена в тексте."""
    d = copy.deepcopy(data)
    ver = d.get("ia")
    while old_ia(ver):
        for sc in as_list(d.get("scenarios")):
            for o in as_list(as_dict(sc).get("outcomes")):
                v = as_dict(o).get("outcome")
                if isinstance(v, str) and v in IA_UPGRADE[ver]:
                    o["outcome"] = IA_UPGRADE[ver][v]
        ver += 1
    d["ia"] = ver
    return d


def changed_outcomes(before: dict, after: dict) -> int:
    """Сколько исходов сценариев меняет перевод — по данным, а не по совпадениям в тексте с комментариями."""
    n = 0
    for sb, sa in zip(as_list(before.get("scenarios")), as_list(after.get("scenarios"))):
        for ob, oa in zip(as_list(as_dict(sb).get("outcomes")), as_list(as_dict(sa).get("outcomes"))):
            n += as_dict(ob).get("outcome") != as_dict(oa).get("outcome")
    return n


def write_atomic(p: Path, data: bytes):
    """Запись через временный файл рядом и os.replace: прерванная запись не оставит полфайла; права — как у файла."""
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=f".{p.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        if p.exists():
            shutil.copymode(p, tmp)
        os.replace(tmp, p)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


def cmd_migrate(folders: list[Folder]) -> int:
    if not folders:
        print("папок interface нет: в docs/projects/*/interface/ нет папок со story-map.yaml или ia.yaml")
        return EXIT_OK
    rc, done = EXIT_OK, []
    for folder in folders:
        p = folder.ia_path()
        where = show(p, folder.repo)
        if not p.is_file():
            print(f"без ia.yaml: {folder.label} — переводить нечего")
            continue
        data, err = load_yaml(p)
        if err or not isinstance(data, dict):
            print(f"не переведён: {where} {err or 'пуст или не словарь — исправьте файл'}")
            rc = EXIT_FINDINGS
            continue
        ver = data.get("ia")
        if type(ver) is int and ver == IA_VERSION:
            print(f"без изменений: {where} — уже ia: {IA_VERSION}")
            continue
        if not old_ia(ver):
            shown = json.dumps(_canon(ver), ensure_ascii=False, default=str)
            what = "нет ключа ia" if "ia" not in data else f"«ia: {shown}» — этот формат migrate не переводит"
            print(f"не переведён: {where} — {what}: это находка схемы — sim.py check {folder.label}")
            rc = EXIT_FINDINGS
            continue
        table = ", ".join(f"{a} → {b}" for a, b in IA_UPGRADE[ver].items())
        by_hand = (f"переведите исходы по таблице {table} и поставьте ia: {IA_VERSION}, затем sim.py check "
                   f"{folder.label}")
        new, found = upgrade_ia_text(p.read_bytes().decode("utf-8"), ver)
        if not found:
            print(f"не переведён: {where} — строки «ia: {ver}» цифрами в начале строки нет: корень записан одной "
                  f"строкой, с отступом или версия не цифрами, и замену в тексте не сделать; {by_hand}")
            rc = EXIT_FINDINGS
            continue
        want = upgrade_ia_data(data)
        try:
            same = source_hash(yaml.safe_load(new)) == source_hash(want)
        except yaml.YAMLError:
            same = False
        if not same:
            print(f"не переведён: {where} — замена в тексте разошлась с разбором файла: исход записан необычно — в "
                  f"несколько строк, с тегом или внутри текста; {by_hand}")
            rc = EXIT_FINDINGS
            continue
        write_atomic(p, new.encode("utf-8"))
        done.append(folder.label)
        print(f"переведён: {where} — ia: {ver} → ia: {IA_VERSION}, исходов: {changed_outcomes(data, want)}")
    if done:
        print(f"дальше: sim.py check {' '.join(done)} и sim.py build {' '.join(done)} — читаемый вид собирается заново")
    return rc


# ------------------------------------------------------------------ prep-pdf: подготовка к сессии

AUDIENCES = ("facilitator", "participants")
SESSION_KIND = {"картирование": "сессия картирования", "проверка": "проверка карты"}
SESSION_ROLE = {"носитель": "носитель — человек с места", "эксперт": "эксперт предметной области",
                "заказчик": "заказчик", "разработчик": "команда разработки"}
PHASES = {   # id фазы → имя по references/phases.md; ключи — перечень phase схемы prep.schema.json
    "passport": "Паспорт и старт", "hub-frames": "Каркасы сценариев хабов", "stories": "Истории над чертой",
    "stages": "Этапы, носители, пары", "objects": "Объекты «было → стало»", "realizations": "Формы реализации",
    "cleanup": "Чистка от ложных требований", "ui": "Блоки и группы", "ia": "Навигация и сценарии",
    "readiness": "Чтение вслух и готовность"}
FILLS = {    # код части карты → (слово, класс цвета слоя); ключи — перечень fills схемы prep.schema.json
    "map": ("паспорт", "n"), "goal": ("Ц — цель", "g"), "carrier": ("Н — носитель", "c"),
    "when": ("С — ситуация", "w"), "method": ("Д — способ", "m"), "objects": ("О — объекты", "o"),
    "stages": ("этапы", "n"), "pair": ("пара", "n"), "frequency": ("частота", "n"), "refusals": ("отказы", "n"),
    "data-items": ("объекты оперирования", "o"), "schemes": ("схемы объектов", "o"),
    "realizations": ("Р — формы реализации", "r"), "ui-blocks": ("блоки", "u"), "ui-groups": ("группы", "u"),
    "gaps": ("пробелы", "n"), "zones": ("зоны", "n"), "places": ("узлы навигации", "n"), "scenarios": ("сценарии", "n")}
LAYER = {"goal": "g", "carrier": "c", "when": "w", "method": "m", "objects": "o", "real": "r", "ui": "u"}
ASK = {"goal": "зачем?", "carrier": "кем? чем?", "when": "когда?", "method": "как делается?",
       "objects": "с чем? было → стало", "real": "с помощью чего?", "ui": "как организовано?"}
DECISION_CLS = {"в эксплуатации": "live", "в плане": "plan", "отложено": "later", "отклонено": "no"}
SHEET_COLS = 8      # столбцов историй на альбомном листе; последний лист — с пустыми столбцами и отдельный бланк
SHEET_ROWS = ("stage", "head", "goal", "gap", "carrier", "when", "method", "gap2", "objects", "line", "real", "ui")
ROW = {k: n for n, k in enumerate(SHEET_ROWS, 1)}
KIND_LEAD = {
    "картирование":
        "На встрече мы запишем рабочие истории — шаги работы, ради которых меняется инструмент: кто делает шаг, когда, "
        "как по сути, с чем и зачем, — а под чертой — чем это будет сделано. Карта — общий взгляд группы на то, что "
        "строим: чего на ней не записали при всех, того нет.",
    "проверка":
        "На встрече карту прочитают вслух полным составом, вместе с теми, кто делает эту работу: всё ли верно, нет ли "
        "ложных целей и пропущенных шагов. После проверки по карте строят.",
}
KIND_TALK = {
    "картирование":
        "Начнём с того, с чего всё начинается, и пойдём по ходу работы. Каждый шаг ведущий записывает при вас, на "
        "общем экране, и пересказывает своими словами — поправляйте, если записано не так. Рассказывайте, как есть, "
        "случаями из жизни. Прозвучало решение — «нужна кнопка», «пусть придёт СМС» — его запишем под чертой и вместе "
        "выясним, зачем оно. «Не знаю» — нормальный ответ: такое место останется открытым, и мы назовём, кто ответит. "
        "Ошибаться можно — из ошибок и рождается разговор. Встреча — до полутора часов с перерывом; ведётся запись, "
        "чтобы ничего не потерять.",
    "проверка":
        "Ведущий читает историю за историей: кто, когда, как, с чем и зачем делает шаг и что под чертой — чем это "
        "сделано. Слушайте, всё ли верно про вашу работу, и останавливайте, если формулировка неточна, цель ложная или "
        "чего-то не хватает. Неясное запишем открытым вопросом с тем, кто ответит. Встреча — до полутора часов с "
        "перерывом; ведётся запись.",
}
HOW_WE_WRITE = (
    "Каждый шаг работы записываем рабочей историей: кто его делает (Н — носитель), когда (С — ситуация), как по сути "
    "(Д — способ действия), с чем работает и что меняется (О — объекты) и зачем это всей работе (Ц — цель). Это пять "
    "карточек над чертой — задача. Под чертой — решение: чем шаг сделан в инструменте (Р — формы реализации) и как это "
    "собрано в интерфейсе. Читаем историю так: «Н, когда С, делает Д с О, чтобы Ц».")


def esc(s) -> str:
    return html.escape(" ".join(str(s).split()) if s is not None else "", quote=True)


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
LONG_WORD = re.compile(r"[А-Яа-яЁё]{13,}")       # длиннее, чем помещается в узкую ячейку и карточку листа


def hyphen_points(w: str) -> list[int]:
    """Места переноса: после гласной перед слогом «согласная + гласная» или между согласными; в обеих частях —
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
        w, out, last = mt.group(0), [], 0
        for k in hyphen_points(w):
            out.append(w[last:k])
            last = k
        out.append(w[last:])
        return "\u00ad".join(out)
    return LONG_WORD.sub(put, s)


def hyphenate_html(doc: str) -> str:
    return re.sub(r">([^<]+)<", lambda mt: ">" + soft(mt.group(1)) + "<", doc)


def cells_atomic(doc: str) -> str:
    """Содержимое ячейки — неразрывный блок: строка таблицы целиком переходит на следующий лист."""
    return re.sub(r"<td([^>]*)>(.*?)</td>", r'<td\1><div class="cell">\2</div></td>', doc, flags=re.S)


def html_ul(items, cls="list") -> str:
    items = [x for x in items if x]
    return f'<ul class="{cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>" if items else ""


def html_check(items) -> str:
    return ('<ul class="check">' + "".join(f'<li><span class="box"></span><span>{x}</span></li>' for x in items) +
            "</ul>") if items else ""


def kv_grid(pairs, cls="kv-grid", skip_empty=False) -> str:
    cells = []
    for k, v in pairs:
        if skip_empty and not v:
            continue
        val = esc(v) if v else '<span class="muted">—</span>'
        cells.append(f'<div class="kv"><div class="k">{esc(k)}</div><div class="v">{val}</div></div>')
    return f'<div class="{cls}">' + "".join(cells) + "</div>" if cells else ""


def swatches() -> str:
    """Пять цветов карточек над чертой — метка документов подготовки."""
    return '<span class="sws">' + "".join(f'<i class="sw sw-{c}"></i>' for c in "gcwmo") + "</span>"


def blank_strip() -> str:
    """Бланк истории полосой: Ц | Н С Д встык | О, черта и что под ней — как столбец карты, повёрнутый набок."""
    def cardlet(key, letter):
        return (f'<div class="bk bk-{LAYER[key]}"><b>{letter}</b><span>{esc(ASK[key])}</span></div>')
    return ('<div class="blank">' + cardlet("goal", "Ц") + '<div class="bk-gap"></div>' + cardlet("carrier", "Н") +
            cardlet("when", "С") + cardlet("method", "Д") + '<div class="bk-gap"></div>' + cardlet("objects", "О") +
            '<div class="bk-line"></div>' + cardlet("real", "Р") + '<div class="bk-gap"></div>' + cardlet("ui", "📍") +
            '<div class="bk-cap bk-cap-up">над чертой — задача: шаг работы</div>'
            '<div class="bk-cap bk-cap-down">под чертой — решение</div></div>')


class Prep:
    """prep.yaml и карта к нему — общее для обоих документов."""

    def __init__(self, prep: dict, m: StoryMap | None, map_rel: str, extra: int = 0):
        self.prep, self.m, self.map_rel, self.extra = prep, m, map_rel, extra
        self.session, self.passport = as_dict(prep.get("session")), as_dict(prep.get("passport"))
        self.mp = m.passport if m is not None else {}
        self.participants = [as_dict(x) for x in as_list(prep.get("participants"))]
        self.pid = {sid(p.get("id")): p for p in self.participants}
        self.kind = self.session.get("kind") if self.session.get("kind") in SESSION_KIND else "картирование"
        self.title = txt(prep.get("title")) or "Подготовка к сессии"
        self.map_name = txt(self.mp.get("name"))

    def pp(self, key) -> str:
        """Поле паспорта: из подготовки, иначе из паспорта карты."""
        return txt(self.passport.get(key)) or txt(self.mp.get(key))

    @staticmethod
    def person(p) -> str:
        return " — ".join(x for x in (txt(p.get("role")), txt(p.get("name"))) if x)

    def people(self, xs) -> str:
        return ", ".join(self.person(self.pid[sid(x)]) if sid(x) in self.pid else f"{sid(x)} (нет среди участников)"
                         for x in as_list(xs))

    def story_word(self, i) -> str:
        s = as_dict(self.m.by["stories"].get(sid(i))) if self.m is not None else {}
        return f"{i} «{txt(s.get('alias'))}»" if s else f"{i} (нет на карте)"

    def carrier_word(self, c) -> str:
        if not c:
            return ""
        x = as_dict(self.m.by["carriers"].get(c)) if self.m is not None else {}
        return txt(x.get("name")) if x else f"{c} (нет на карте)"

    def meeting(self):
        s = self.session
        return [("Встреча", SESSION_KIND[self.kind]), ("Когда", txt(s.get("when"))),
                ("Длительность", f"{s['duration']} минут" if type(s.get("duration")) is int else ""),
                ("Формат", txt(s.get("format"))), ("Ведущий", txt(s.get("facilitator"))),
                ("Кто записывает", txt(s.get("scribe"))), ("Что должно получиться", txt(s.get("goal")))]

    def frame(self):
        return [("Проектируемый инструмент", self.pp("tool")), ("Модальность", self.pp("modality")),
                ("Контекст изменений", self.pp("context")), ("Рамка шага развития", self.pp("frame")),
                ("Масштаб историй", self.pp("scale")), ("Глубина проработки", self.pp("depth"))]

    def agenda_table(self, full: bool) -> str:
        agenda = [as_dict(x) for x in as_list(self.prep.get("agenda"))]
        if not agenda:
            return ""
        t, trs = 0, []
        for a in agenda:
            mins = a.get("minutes") if type(a.get("minutes")) is int else 0
            cells = [f'<td class="num-cell">{minutes(t)}–{minutes(t + mins)}</td>', f'<td class="num-cell">{mins}</td>',
                     f'<td class="strong">{esc(a.get("topic"))}</td>']
            if full:
                cells += [f'<td class="muted">{esc(PHASES.get(a.get("phase"), ""))}</td>',
                          f'<td class="muted">{esc(a.get("goal"))}</td>']
            trs.append(f'<tr{" class=brk" if a.get("break") is True else ""}>{"".join(cells)}</tr>')
            t += mins
        dur = self.session.get("duration") if type(self.session.get("duration")) is int else None
        note = f"Всего {t} мин" + (f" из {dur}" if dur else "")
        if dur and dur != t:
            note += f" — план {'длиннее' if t > dur else 'короче'} встречи на {abs(t - dur)} мин"
        cols = ('<col style="width:13%"><col style="width:6%"><col style="width:30%"><col style="width:20%">'
                '<col style="width:31%">' if full else
                '<col style="width:16%"><col style="width:9%"><col style="width:75%">')
        head = "<th>время</th><th>мин</th><th>тема</th>" + ("<th>фаза карты</th><th>что получится</th>" if full else "")
        return (f'<table class="tbl agenda"><colgroup>{cols}</colgroup><thead><tr>{head}</tr></thead><tbody>'
                f'{"".join(trs)}</tbody></table><div class="muted small after">{esc(note)}</div>')

    def talk(self) -> str:
        t = self.prep.get("talk")
        return t.strip() if isinstance(t, str) and t.strip() else KIND_TALK[self.kind]


def map_summary(m: StoryMap) -> str:
    """Что на карте сейчас — по этапам: истории, закрытые, карточки «не выяснено»; формы, блоки, пробелы."""
    rows = []
    for st, items in stage_groups(m):
        closed = sum(1 for _, s in items if s.get("status") == "stable")
        unknown = [f"{sid(s.get('id'))} {LETTER[k]}" for _, s in items for k in CARDS
                   if card_state(card(s, k)) in ("нет", "не выяснено")]
        line = f"историй {len(items)}, закрыто {closed}" + (f"; не выяснено: {', '.join(unknown)}" if unknown else "")
        rows.append(f'<li><span class="strong">{esc(txt(st.get("name")) if st else "Без этапа")}</span>'
                    f'<div class="muted">{esc(line)}</div></li>')
    dec = Counter(r.get("decision") or "предложена" for r in m.c["realizations"])
    tail = (f"Форм реализации {len(m.c['realizations'])}" + (": " + ", ".join(f"{k} — {v}" for k, v in dec.items())
                                                            if dec else "") +
            f"; блоков {len(m.c['ui-blocks'])}, групп {len(m.c['ui-groups'])}; пробелов {len(m.c['gaps'])}.")
    gaps = [f'{esc(g.get("kind"))}: {esc(g.get("text"))}' +
            (f' <span class="muted">— отвечает {esc(g.get("owner"))}</span>' if txt(g.get("owner")) else "")
            for g in m.c["gaps"]]
    body = f'<h3>На карте сейчас</h3><ul class="list">{"".join(rows) or "<li>историй пока нет</li>"}</ul>'
    body += f'<p class="muted after">{esc(tail)}</p>'
    if gaps:
        body += '<h3>Открытые пробелы — спросить на встрече</h3>' + html_check(gaps)
    refs = [f'<li>{esc(as_dict(ln).get("rel"))} → <span class="mono">{esc(as_dict(ln).get("ref"))}</span>'
            f'<div class="muted">{esc(as_dict(ln).get("why"))}</div></li>' for ln in as_list(m.passport.get("refs"))]
    if refs:
        body += f'<h3>На что опирается карта</h3><ul class="list">{"".join(refs)}</ul>'
    return body


def card_cell(m: StoryMap, n: int, s: dict, key: str, col: int) -> str:
    """Карточка элемента истории на листе: цвет слоя; не выяснено — пунктир с заполнителем; опущена — пустое место."""
    area = f"grid-area:{ROW[key]}/{col}"
    c = card(s, key)
    state = card_state(c)
    if state in ("нет", "не выяснено"):
        note = txt(as_dict(c).get("text"))
        return (f'<div class="cd cd-{LAYER[key]} cd-open" style="{area}"><div class="cd-t"><span class="ph">'
                f'{esc(PLACEHOLDER[key])}</span>{" " + esc(note) if note else ""}</div></div>')
    if state == "опущена":
        word = "всегда" if key == "when" else "↖ как слева"
        return f'<div class="cd cd-skip" style="{area}"><div class="cd-t">{word}</div></div>'
    text, sub = card_text(m, n, s, key, compact=True), ""
    if key == "goal" and txt(c.get("this-way")):
        sub = txt(c.get("this-way"))
    elif key == "method" and txt(c.get("instead")):
        sub = "вместо: " + txt(c.get("instead"))
    elif key == "carrier":
        kind = txt(as_dict(m.by["carriers"].get(sid(c.get("ref")))).get("kind"))
        sub = kind if kind == "машина" else ""
    mark = ' <span class="as">допущение</span>' if any(x.get("state") == "допущение" for x in claims_of(c)) else ""
    return (f'<div class="cd cd-{LAYER[key]}" style="{area}"><div class="cd-t">{esc(text)}{mark}</div>'
            + (f'<div class="cd-s">{esc(sub)}</div>' if sub else "") + "</div>")


def real_cell(m: StoryMap, i, col: int) -> str:
    """Под чертой: формы реализации истории с решением — в эксплуатации, в плане, отложено, отклонено."""
    area = f"grid-area:{ROW['real']}/{col}"
    rs = m.reals.get(i, [])
    if not rs:
        return f'<div class="rs" style="{area}"><div class="r r-none">форм пока нет</div></div>'
    items = []
    for r in rs[:3]:
        dec = r.get("decision")
        num = (sid(r.get("id")) or "").rsplit(".", 1)[-1]
        var = f" · вариант {r['variant']}" if type(r.get("variant")) is int else ""
        items.append(f'<div class="r"><div class="r-h"><b>{esc(num)}</b> {esc(r.get("kind"))}{esc(var)}'
                     f'<span class="dec dec-{DECISION_CLS.get(dec, "none")}">{esc(dec or "предложена")}</span></div>'
                     f'<div class="r-t">{esc(r.get("text"))}</div></div>')
    more = f'<div class="more">и ещё {len(rs) - 3} — в story-map.md</div>' if len(rs) > 3 else ""
    return f'<div class="rs" style="{area}">{"".join(items)}{more}</div>'


def ui_cell(m: StoryMap, i, col: int) -> str:
    """Структура интерфейса истории: смысловые группы 📍 и их блоки — 👀 показ, 🕹 управление."""
    area = f"grid-area:{ROW['ui']}/{col}"
    bs = m.blocks.get(i, [])
    if not bs:
        return f'<div class="ui ui-none" style="{area}">блоков нет</div>'
    by_group = {}
    for b in bs:
        by_group.setdefault((m.groups_of.get(sid(b.get("id"))) or [None])[0], []).append(b)
    rows = []
    for g, blist in by_group.items():
        name = txt(as_dict(m.by["ui-groups"].get(g)).get("name")) if g else "вне групп"
        icons = "".join("👀" if b.get("type") in SHOW_TYPES else "🕹" for b in blist)
        rows.append(f'<div class="g"><b>📍 {esc(name)}</b> <span class="ic">{icons}</span></div>')
    return f'<div class="ui" style="{area}">{"".join(rows)}</div>'


def empty_cells(col: int) -> list[str]:
    """Пустой столбец: заготовка новой истории — карточки с вопросами слоёв, черта, место под формы."""
    out = [f'<div class="hd hd-new" style="grid-area:{ROW["head"]}/{col}"><b>РИ-…</b> новая история</div>']
    for key in ("goal", "carrier", "when", "method", "objects"):
        out.append(f'<div class="cd cd-{LAYER[key]} cd-new" style="grid-area:{ROW[key]}/{col}"><div class="cd-t">'
                   f'{esc(ASK[key])}</div></div>')
    out.append(f'<div class="rs rs-new" style="grid-area:{ROW["real"]}/{col}"><div class="r r-none">'
               f'{esc(ASK["real"])}</div></div>')
    out.append(f'<div class="ui ui-new" style="grid-area:{ROW["ui"]}/{col}">{esc(ASK["ui"])}</div>')
    return out


def sheet_legend() -> str:
    chips = [("g", "Ц — цель"), ("c", "Н — носитель"), ("w", "С — ситуация"), ("m", "Д — способ действия"),
             ("o", "О — объекты"), ("r", "Р — формы реализации"), ("u", "📍 структура: 👀 показ, 🕹 управление")]
    out = "".join(f'<span class="lg"><i class="sw sw-{c}"></i>{esc(w)}</span>' for c, w in chips)
    out += '<span class="lg"><i class="lg-line"></i>черта: над ней задача, под ней решение</span>'
    out += '<span class="lg"><i class="sw sw-open"></i>⟨…⟩ — не выяснено; ↖ — как слева</span>'
    out += "".join(f'<span class="lg"><i class="dec dec-{c}"></i>{esc(w)}</span>' for w, c in DECISION_CLS.items())
    return f'<div class="sheet-legend">{out}</div>'


def sheet_html(pr: Prep, items: list, sheet_no: int, sheets: int) -> str:
    """Альбомный лист в нотации карты: столбцы историй — Ц | Н С Д встык | О, черта, формы и структура; items — пары
    (номер столбца в карте, история); пустой items — бланк для новых историй."""
    m, blank = pr.m, not items
    cells = [f'<div class="lab lab-{LAYER[k]}" style="grid-area:{ROW[k]}/1">{w}</div>'
             for k, w in (("goal", "Ц"), ("carrier", "Н"), ("when", "С"), ("method", "Д"), ("objects", "О"),
                          ("real", "Р"), ("ui", "📍"))]
    run = []
    for col, (_, s) in enumerate(items, 2):
        st = sid(s.get("stage"))
        if run and run[-1][0] == st:
            run[-1][2] = col
        else:
            run.append([st, col, col])
    for st, a, b in run:
        name = txt(as_dict(m.by["stages"].get(st)).get("name")) if st else ""
        if name:
            cells.append(f'<div class="stage" style="grid-area:{ROW["stage"]}/{a}/{ROW["stage"] + 1}/{b + 1}">'
                         f'{esc(name)}</div>')
    for col in range(2, SHEET_COLS + 2):
        k = col - 2
        if k < len(items):
            n, s = items[k]
            i = sid(s.get("id"))
            done = ' <span class="ok">закрыта</span>' if s.get("status") == "stable" else ""
            cells.append(f'<div class="hd" style="grid-area:{ROW["head"]}/{col}"><b>{esc(i)}</b> '
                         f'{esc(s.get("alias"))}{done}</div>')
            cells += [card_cell(m, n, s, key, col) for key in ("goal", "carrier", "when", "method", "objects")]
            cells += [real_cell(m, i, col), ui_cell(m, i, col)]
        else:
            cells += empty_cells(col)
    cells.append(f'<div class="line" style="grid-area:{ROW["line"]}/1/{ROW["line"] + 1}/-1"></div>')
    if blank:
        title, sub = "Бланк историй", "новые истории — по ходу разговора: пять карточек над чертой, решение — под черту"
    else:
        sub = " · ".join(x for x in (f"«{pr.map_name}»" if pr.map_name else "", pr.pp("modality"),
                                     f"глубина «{pr.pp('depth')}»" if pr.pp("depth") else "",
                                     f"лист {sheet_no} из {sheets}") if x)
        title = "Карта сейчас"
    if pr.extra and not blank:
        sub += f" · вторых карт поверхности: {pr.extra} — в их story-map.<имя>.md"
    return (f'<section class="sheet"><div class="sheet-head"><div class="sheet-title">{title}</div>'
            f'<div class="sheet-sub">{esc(sub)}</div></div><div class="board">{"".join(cells)}</div>'
            f'{sheet_legend()}</section>')


def map_sheets(pr: Prep) -> list[str]:
    """Листы «Карта сейчас» по восемь историй — последний добран пустыми столбцами — и бланк историй."""
    stories = list(enumerate(pr.m.stories)) if pr.m is not None else []
    chunks = [stories[k:k + SHEET_COLS] for k in range(0, len(stories), SHEET_COLS)]
    out = [sheet_html(pr, ch, k, len(chunks)) for k, ch in enumerate(chunks, 1)]
    return out + [sheet_html(pr, [], 0, 0)]


def prep_html(pr: Prep) -> str:
    """Документ ведущему: всё из prep.yaml, что на карте сейчас, и альбомные листы в нотации карты."""
    prep, m = pr.prep, pr.m
    blocks = [as_dict(x) for x in as_list(prep.get("blocks"))]
    sols = [as_dict(x) for x in as_list(prep.get("solutions"))]
    nq = sum(len(as_list(b.get("questions"))) for b in blocks)
    toc, B = [], []

    def sec(title_, body):
        toc.append(title_)
        return f'<section class="sec"><h2><span class="num">{len(toc)}</span>{esc(title_)}</h2>{body}</section>'

    body = kv_grid(pr.frame())
    if m is not None:
        body += map_summary(m)
    else:
        body += '<p class="muted after">Карты ещё нет: паспорт подтверждают первым, истории начинают с вопроса «С ' \
                'чего всё начинается?».</p>'
    B.append(sec("Рамка карты", body))

    bz = as_dict(prep.get("business"))
    body = f'<p class="lead">{esc(bz.get("summary"))}</p>' if txt(bz.get("summary")) else ""
    facts = [as_dict(x) for x in as_list(bz.get("facts"))]
    if facts:
        body += ('<h3>Что знаем</h3><table class="tbl"><colgroup><col style="width:64%"><col style="width:36%">'
                 '</colgroup><thead><tr><th>факт</th><th>откуда</th></tr></thead><tbody>' +
                 "".join(f'<tr><td>{esc(f.get("text"))}</td><td class="muted">{esc(f.get("source"))}</td></tr>'
                         for f in facts) + "</tbody></table>")
    if texts(bz.get("gaps")):
        body += '<h3>Чего не знаем — спросить до встречи или в её начале</h3>' + html_check(
            [esc(x) for x in texts(bz.get("gaps"))])
    if body:
        B.append(sec("Что знаем о бизнесе и чего не знаем", body))

    if pr.participants:
        trs = []
        for p in pr.participants:
            who = f'<div class="strong">{esc(p.get("role"))}</div>' + (
                f'<div class="muted">{esc(p.get("name"))}</div>' if txt(p.get("name")) else "")
            trs.append(f'<tr><td>{who}</td><td>{esc(SESSION_ROLE.get(p.get("session_role"), ""))}</td>'
                       f'<td>{esc(pr.carrier_word(sid(p.get("carrier"))))}</td><td>{esc(p.get("area"))}</td>'
                       f'<td>{html_ul([esc(x) for x in texts(p.get("ask"))])}</td>'
                       f'<td>{html_ul([esc(x) for x in texts(p.get("dig"))])}</td></tr>')
        B.append(sec("Участники", '<table class="tbl people"><colgroup><col style="width:15%"><col style="width:12%">'
                                  '<col style="width:11%"><col style="width:16%"><col style="width:24%">'
                                  '<col style="width:22%"></colgroup><thead><tr><th>кто</th><th>роль на сессии</th>'
                                  '<th>носитель карты</th><th>что знает</th><th>что спросить</th><th>куда копать</th>'
                                  '</tr></thead><tbody>' + "".join(trs) + "</tbody></table>"))
    if pr.agenda_table(True):
        B.append(sec("План по минутам", pr.agenda_table(True)))

    if blocks:
        body = ""
        for k, b in enumerate(blocks, 1):
            qs = []
            for j, q in enumerate([as_dict(x) for x in as_list(b.get("questions"))], 1):
                probes = "".join(f"<li>{esc(x)}</li>" for x in texts(q.get("probes")))
                tags = "".join(f'<span class="tag tag-{FILLS[f][1]}">{esc(FILLS[f][0])}</span>'
                               for f in as_list(q.get("fills")) if f in FILLS)
                meta = []
                if tags:
                    meta.append(f'<span class="muted">закрывает:</span> {tags}')
                if txt(q.get("why")):
                    meta.append(f'<span class="q-why">зачем: {esc(q.get("why"))}</span>')
                meta_html = f'<div class="q-meta">{"<span class=q-sep></span>".join(meta)}</div>' if meta else ""
                qs.append(f'<li class="q"><div class="q-head"><span class="box"></span><span class="q-n">{k}.{j}</span>'
                          f'<span class="q-text">{esc(q.get("text"))}</span></div>'
                          f'{"<ul class=probes>" + probes + "</ul>" if probes else ""}{meta_html}</li>')
            sub = []
            if as_list(b.get("for")):
                sub.append(f"кому: {esc(pr.people(b.get('for')))}")
            if as_list(b.get("stories")):
                sub.append("истории: " + esc(", ".join(pr.story_word(sid(x)) for x in as_list(b.get("stories")))))
            body += (f'<div class="block"><div class="block-head"><span class="phase">'
                     f'{esc(PHASES.get(b.get("phase"), ""))}</span><span class="block-title">{esc(b.get("title"))}'
                     f'</span></div>' + "".join(f'<div class="block-for">{x}</div>' for x in sub) +
                     f'<ol class="qs">{"".join(qs)}</ol></div>')
        B.append(sec("Вопросы по фазам карты", body))

    if sols:
        trs = "".join(f'<tr><td><span class="chip chip-r">Р</span> <span class="strong">{esc(s.get("text"))}</span>'
                      '</td>'
                      f'<td class="muted">{esc(pr.people([s.get("from")])) if sid(s.get("from")) else "—"}</td>'
                      f'<td class="muted">{esc(pr.story_word(sid(s.get("story")))) if sid(s.get("story")) else "—"}'
                      f'</td><td>{html_ul([esc(x) for x in texts(s.get("probes"))])}</td></tr>' for s in sols)
        B.append(sec("Решения заказчика — под черту и вверх",
                     '<p class="muted after-0">Решение не оспаривают: его кладут формой под черту и раскручивают '
                     'вверх — с чем оно работает, что по сути делается, чтобы что, — а когда цель ясна, проверяют, '
                     'держит ли оно способ.</p><table class="tbl"><colgroup><col style="width:32%">'
                     '<col style="width:17%"><col style="width:17%"><col style="width:34%"></colgroup><thead><tr>'
                     '<th>решение</th><th>чьё</th><th>история</th><th>как раскрутить вверх</th></tr></thead>'
                     f'<tbody>{trs}</tbody></table>'))
    if texts(prep.get("materials")):
        B.append(sec("Что попросить заранее", html_check([esc(x) for x in texts(prep.get("materials"))])))
    B.append(sec("Как пройдёт разговор — так сказано участникам", f'<div class="talk">{esc(pr.talk())}</div>'))
    if texts(prep.get("memo")):
        B.append(sec("Памятка ведущему", '<ol class="memo">' + "".join(f"<li>{esc(x)}</li>"
                                                                       for x in texts(prep.get("memo"))) + "</ol>"))
    sheets = map_sheets(pr)
    sub = [f"Карта «{esc(pr.map_name)}»" if pr.map_name else f"Карта {esc(sid(prep.get('map')) or '')}"]
    sub += [esc(x) for x in (pr.pp("modality"), f"глубина «{pr.pp('depth')}»" if pr.pp("depth") else "") if x]
    items = "".join(f'<li><span class="toc-n">{n_}</span><span>{esc(t_)}</span></li>' for n_, t_ in enumerate(toc, 1))
    items += ('<li><span class="toc-n">—</span><span>' + ("Карта сейчас и бланк историй" if m is not None and m.stories
                                                         else "Бланк историй") + ' — альбомные листы</span></li>')
    counts = (f"Участников {len(pr.participants)} · блоков вопросов {len(blocks)} · вопросов {nq} · решений заказчика "
              f"{len(sols)} · историй на карте {len(m.stories) if m is not None else 0}")
    cover = (f'<section class="cover"><div class="kicker">{swatches()}<span>Подготовка к встрече · '
             f'{esc(SESSION_KIND[pr.kind])} · Карта реализации историй</span></div><h1>{esc(pr.title)}</h1>'
             f'<div class="cover-sub">{" · ".join(sub)}</div>{blank_strip()}{kv_grid(pr.meeting(), "cover-grid")}'
             f'<div class="cover-toc"><div class="k">в документе</div><ol>{items}</ol></div>'
             f'<div class="cover-foot"><div>{esc(counts)}</div><div class="muted">Карта — {esc(pr.map_rel)}. Только '
             'ведущему: участникам — отдельный документ (prep-pdf --for participants).</div></div></section>')
    return cover + "\n" + "\n".join(B + sheets)


def participants_html(pr: Prep) -> str:
    """Документ участникам — рассылают заранее: встреча, зачем она, как записывают шаг работы, кто участвует, план, что
    принести, как пройдёт разговор. Вопросов, решений заказчика, памятки и того, что известно о бизнесе, в нём нет."""
    s = pr.session
    facts = [("Когда", txt(s.get("when"))), ("Формат", txt(s.get("format"))),
             ("Сколько длится", f"{s['duration']} минут" if type(s.get("duration")) is int else "")]
    B = [f'<section class="lead-block"><div class="kicker">{swatches()}<span>Участникам встречи · '
         f'{esc(SESSION_KIND[pr.kind])} · Карта реализации историй</span></div>'
         f'<h1 class="doc-title">{esc(pr.title)}</h1>{kv_grid(facts, "facts-row", skip_empty=True)}</section>']
    num = 0

    def sec(title_, body):
        nonlocal num
        num += 1
        return f'<section class="sec"><h2><span class="num">{num}</span>{esc(title_)}</h2>{body}</section>'

    body = f'<p class="lead">{esc(KIND_LEAD[pr.kind])}</p>'
    pairs = [("Что должно получиться", txt(s.get("goal"))), ("Что проектируем", pr.pp("tool")),
             ("Где граница изменений", pr.pp("frame"))]
    body += kv_grid(pairs, "bounds", skip_empty=True)
    B.append(sec("Зачем встречаемся и что получится", body))
    B.append(sec("Как мы записываем шаг работы", f'{blank_strip()}<p class="after">{esc(HOW_WE_WRITE)}</p>'))
    if pr.participants:
        trs = "".join(f'<tr><td><div class="strong">{esc(p.get("role"))}</div>'
                      f'{"<div class=muted>" + esc(p.get("name")) + "</div>" if txt(p.get("name")) else ""}</td>'
                      f'<td>{esc(SESSION_ROLE.get(p.get("session_role"), ""))}</td><td>{esc(p.get("area"))}</td></tr>'
                      for p in pr.participants)
        B.append(sec("Кто участвует", '<table class="tbl"><colgroup><col style="width:34%"><col style="width:24%">'
                                      '<col style="width:42%"></colgroup><thead><tr><th>кто</th><th>роль на встрече'
                                      f'</th><th>что знает</th></tr></thead><tbody>{trs}</tbody></table>'))
    if pr.agenda_table(False):
        B.append(sec("План встречи", pr.agenda_table(False)))
    if texts(pr.prep.get("materials")):
        B.append(sec("Что подготовить и принести",
                     '<p class="muted after-0">Если что-то из списка есть под рукой — пришлите заранее или возьмите на '
                     'встречу.</p>' + html_check([esc(x) for x in texts(pr.prep.get("materials"))])))
    B.append(sec("Как пройдёт разговор", f'<div class="talk">{esc(pr.talk())}</div>'))
    return "\n".join(B)


def render_prep(prep: dict, m: StoryMap | None, map_rel: str, audience: str = "facilitator", extra: int = 0) -> str:
    pr = Prep(prep, m, map_rel, extra)
    template = (PREP_ASSETS / "prep.html").read_text(encoding="utf-8")
    css = (PREP_ASSETS / "prep.css").read_text(encoding="utf-8")
    running = short(pr.title, 90)
    page_css = (f"@page {{ @bottom-left {{ content: {css_string(running)}; }} "
                f"@bottom-right {{ content: \"стр. \" counter(page) \" из \" counter(pages); }} }}\n"
                f"@page sheet {{ @bottom-left {{ content: {css_string(running)}; }} "
                f"@bottom-right {{ content: \"стр. \" counter(page) \" из \" counter(pages); }} }}\n")
    if audience == "participants":
        body = participants_html(pr)
    else:
        body = prep_html(pr)
        page_css += "@page :first { @bottom-left { content: none; } @bottom-right { content: none; } }"
    body = hyphenate_html(cells_atomic(body))
    out = template
    for key, val in (("title", esc(pr.title)), ("css", css), ("page_css", page_css), ("body", body)):
        out = out.replace("{{" + key + "}}", val)
    return out.replace('<main class="prep">', f'<main class="prep prep-{audience}">')


class PrepError(Exception):
    """Подготовка, по которой PDF не собрать: why — что не так с файлом, lines — подробности по местам."""

    def __init__(self, why, lines=()):
        super().__init__("; ".join([why, *lines]))
        self.why, self.lines = why, list(lines)


def state_address(path: Path, repo: Path) -> str | None:
    """Имя карты по месту prep.yaml в ветке state: …/state/projects/<проект>/interface/<поверхность>/prep.yaml."""
    try:
        rel = path.resolve().relative_to((repo / STATE_PROJECTS).resolve()).parts
    except ValueError:
        return None
    if len(rel) == 4 and rel[1] == "interface" and rel[3] == PREP_FILE and SLUG.match(rel[0]) and SLUG.match(rel[2]):
        return f"{rel[0]}.{rel[2]}"
    return None


def resolve_prep(arg: str, repo: Path) -> Path:
    """ПОДГОТОВКА → prep.yaml: файл или папка с ним; «<проект>/<поверхность>» или «<проект>.<поверхность>» — ветка
    state поверхности; имя примера — prep.yaml рядом с его картой."""
    for c in (Path(arg), repo / arg):
        if c.is_file():
            return c.resolve()
        if c.is_dir() and (c / PREP_FILE).is_file():
            return (c / PREP_FILE).resolve()
    mt = re.fullmatch(rf"({SLUG_RE})[./]({SLUG_RE})", arg.strip("/"))
    if mt:
        p = repo / STATE_PROJECTS / mt.group(1) / "interface" / mt.group(2) / PREP_FILE
        if p.is_file():
            return p.resolve()
    if SLUG.match(arg) and (EXAMPLES / arg / PREP_FILE).is_file():
        return (EXAMPLES / arg / PREP_FILE).resolve()
    where = (repo / STATE_PROJECTS / mt.group(1) / "interface" / mt.group(2) / PREP_FILE) if mt else EXAMPLES / arg
    raise UsageError(f"подготовка «{arg}» не найдена: нет файла {arg}, папки с prep.yaml и {show(where, repo)}")


def prep_folder(path: Path, prep: dict, repo: Path) -> Folder:
    """Папка поверхности подготовки: рядом с prep.yaml лежит карта — она (пример, папка вне docs/projects/); иначе —
    по map: docs/projects/<проект>/interface/<поверхность>/, даже если её ещё не завели."""
    if is_surface_dir(path.parent):
        return folder_for(path.parent, repo)
    project, _, surface = (sid(prep.get("map")) or "").partition(".")
    return folder_for(repo / DOCS_PROJECTS / project / "interface" / surface, repo)


def load_prep(path: Path, repo: Path):
    """→ (prep, главная карта поверхности или None, путь карты для титула, вторых карт, предупреждения); файл не
    читается, не проходит схему или в нём нет участников или вопросов — PrepError. Предупреждения — находки правил
    PREP-… и нечитаемая карта."""
    data, err = load_yaml(path)
    if err or not isinstance(data, dict):
        raise PrepError(err or "пуст или не словарь — нужна подготовка по схеме prep.schema.json")
    errs = schema_errors("prep", data)
    if errs:
        raise PrepError("не проходит схему prep.schema.json", [f"{fmt_path(p)}: {msg}" for p, msg in errs])
    gaps = prep_gaps(data)
    if gaps:
        raise PrepError("заполнен не до конца", gaps)
    folder = prep_folder(path, data, repo)
    ck = Checker(folder)
    main = next((mf for mf in ck.maps if mf.main), None)
    warn = []
    if main is not None and (main.error or not isinstance(main.data, dict)):
        warn.append(f"карта {show(main.path, repo)} не читается — лист «Карта сейчас» без неё: sim.py check "
                    f"{folder.label}")
        main = None
    elif main is not None and schema_errors("story-map", main.data):
        warn.append(f"карта {show(main.path, repo)} не проходит схему — лист по тому, что читается: sim.py check "
                    f"{folder.label}")
    map_rel = show(main.path, repo) if main is not None else f"{show(folder.path / MAP_FILE, repo)} (ещё не заведена)"
    address = state_address(path, repo) or folder.map_address
    warn += [f"{msg} ({code})" for code, msg, _ in prep_rules(data, address, *ck.known(),
                                                               stakeholder_slugs(folder))]
    extra = sum(1 for mf in ck.maps if not mf.main)
    return data, (main.m if main is not None else None), map_rel, extra, warn


def default_pdf_path(repo: Path, name: str, audience: str = "facilitator") -> Path:
    """../local/interface/ у корня проекта (у родителя репозитория есть local/), иначе out/ скилла (в .gitignore)."""
    fname = f"{name}-prep.pdf" if audience == "facilitator" else f"{name}-prep-{audience}.pdf"
    local = repo.resolve().parent / "local"
    if local.is_dir():
        return local / "interface" / fname
    return repo / SKILL_OUT / fname


def cmd_prep_pdf(arg: str, out: str | None, keep_html: bool, repo: Path, audience: str = "facilitator") -> int:
    path = resolve_prep(arg, repo)
    try:
        prep, m, map_rel, extra, warn = load_prep(path, repo)
    except PrepError as e:
        print(f"PDF не собран: {show(path, repo)} {e.why}{':' if e.lines else ''}")
        for line in e.lines:
            print(f"  {line}")
        return EXIT_FINDINGS
    for w in warn:
        print(f"внимание: {w}", file=sys.stderr)
    target = Path(out).resolve() if out else default_pdf_path(repo, sid(prep.get("map")) or path.parent.name, audience)
    target.parent.mkdir(parents=True, exist_ok=True)
    doc = render_prep(prep, m, map_rel, audience, extra)
    chrome = find_chrome()
    if keep_html or not chrome:
        target.with_suffix(".html").write_text(doc, encoding="utf-8")
    if not chrome:
        print("нет Chromium: задайте CHROME или поставьте chromium (chromium-browser, google-chrome) — HTML лежит "
              f"здесь: {target.with_suffix('.html')}", file=sys.stderr)
        return EXIT_USAGE
    with tempfile.TemporaryDirectory(prefix="sim-prep-") as td:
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


# ------------------------------------------------------------------ rules

INDEX_WORD = {**ENTITY_WORD, "map": "карта", "ia-map": "архитектура", "zone": "зона", "place": "узел навигации",
              "scenario": "сценарий", "prep": "подготовка к сессии"}


def cmd_index(folders: list[Folder], as_json: bool) -> int:
    """Указатели адресов папок. Папке с нечитаемой картой или ia.yaml — пустой указатель, причина — в stderr, код 1:
    по неполному указателю слияние находок убрало бы решения человека."""
    checkers = [(fo, Checker(fo)) for fo in folders]
    rc = EXIT_OK
    for fo, c in checkers:
        if c.f.map_address and c.broken():
            rc = EXIT_FINDINGS
            print(f"Папка {fo.label}: адресов нет — {', '.join(c.broken())} не читается или не проходит схему, а по "
                  f"неполному указателю общая проверка и слияние находок потеряли бы записи: исправьте файл "
                  f"(sim.py check {fo.label})", file=sys.stderr)
    if as_json:                # ключ — путь папки от корня репозитория: по нему общая проверка узнаёт папку карты
        for fo, c in checkers:
            if not c.f.map_address:
                print(f"Папка {fo.label}: адресов нет — у примера и папки вне docs/projects/ нет имени карты, находки "
                      "в неё не сливают", file=sys.stderr)
        print(json.dumps({index_key(fo.path, fo.repo): c.index() for fo, c in checkers}, ensure_ascii=False, indent=1))
        return rc
    out = {fo.label: c for fo, c in checkers}
    for label, c in out.items():
        idx = c.index()
        if not idx:
            if not c.broken():
                print(f"Папка {label}: адресов нет — у примера и папки вне docs/projects/ нет имени карты")
            continue
        print(f"Адреса папки {label}")
        for file, part in idx.items():
            print(f"  {file} — {part['map']} ({STATUS[part['status']]}): записи общего контекста этих элементов — в "
                  f"{file.removesuffix('.yaml')}.{{comments,changes,marks,findings}}.yaml")
            for ref, e in part["elements"].items():
                tail = f" · {STATUS[e['status']]}" if "status" in e else f" · закрыть мешает: {e['owner']}" \
                    if "owner" in e else ""
                print(f"    {ref} — {INDEX_WORD.get(e['kind'], e['kind'])}{tail}")
    return rc


NO_DECISION = "решением не закрывают"


def cmd_rules(as_json: bool) -> int:
    if as_json:
        print(json.dumps([{"code": k, "severity": r.severity, "stable_severity": r.stable, "act": r.act,
                           "rule": r.checks} for k, r in ALL_RULES.items()], ensure_ascii=False, indent=1))
        return EXIT_OK
    print("| код | тяжесть | что проверяет |")
    print("|---|---|---|")
    for k, r in ALL_RULES.items():
        print(f"| {k} | {r.severity}{' → ' + r.stable + ' у закрытой записи' if r.stable else ''}"
              f"{' · ' + NO_DECISION if r.act else ''} | {r.checks} |")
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
            if x.code not in ALL_RULES:
                problems.append(f"{label}: код {x.code} вне реестра RULES и общей проверки")
                continue
            base, st = ALL_RULES[x.code][:2]
            if x.severity not in (base, st):
                problems.append(f"{label}: {x.code} с тяжестью {x.severity}, а по реестру — {base}")
        seen.update(got)

    with tempfile.TemporaryDirectory(prefix="interface-selftest-") as td:
        root = Path(td)
        proj = root / DOCS_PROJECTS / "fx"
        shutil.copytree(FIXTURES / "_project", proj)
        shutil.copytree(FIXTURES / "_xpm", root / DOCS_XPM)
        shutil.copytree(FIXTURES / "_business", (root / STAKEHOLDERS).parent)
        for name in as_dict(expected.get("check")):     # prep.yaml фикстуры — в ветку state её поверхности
            shutil.copytree(FIXTURES / name, proj / "interface" / name, ignore=shutil.ignore_patterns(PREP_FILE))
            if (FIXTURES / name / PREP_FILE).is_file():
                dst = root / STATE_PROJECTS / "fx" / "interface" / name / PREP_FILE
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(FIXTURES / name / PREP_FILE, dst)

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

        # закрытые карта и архитектура: пробелы, недостижимый узел, связь без пояснения и зона раньше более частой —
        # тяжелее
        stable = proj / "interface" / "seeded-stable"
        shutil.copytree(proj / "interface" / "seeded", stable)
        for fname, key in ((MAP_FILE, ("map", "status")), (IA_FILE, ("status",))):
            q = stable / fname
            d = yaml.safe_load(q.read_text(encoding="utf-8"))
            (d[key[0]] if len(key) == 2 else d)[key[-1]] = "stable"
            q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        items = check_folder(fo("seeded-stable"))
        for code in ("SIM-M04", "IA-P04", "SIM-L07", "IA-Z07"):
            sev = {x.severity for x in items if x.code == code}
            if sev != {RULES[code][1]}:
                problems.append(f"seeded со status: stable — {code} должна быть {RULES[code][1]}, а не {sev or 'нет'}")

        # общий контекст (канон слоёв методов §4): ветка закрытию не мешает, метки мешают закрыть карту, историю и её
        # формы; решение человека скрывает предупреждение и не снимает ошибку
        at = "2026-11-29T12:00:00+03:00"

        def ctx_file(folder: Path, kind: str, records: list):
            doc = {"context": 1, "map": f"sim:map:fx.{folder.name}", kind: records}
            (folder / f"story-map.{kind}.yaml").write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False),
                                                           encoding="utf-8")

        cc = proj / "interface" / "ctx-clean"      # копия чистой папки: связи в fx.clean у неё — чужая поверхность
        shutil.copytree(proj / "interface" / "clean", cc)
        quiet(build_folder, fo("ctx-clean"))
        base = Counter(x.code for x in check_folder(fo("ctx-clean")))

        def plus(**delta):
            return +(base + Counter({k.replace("_", "-"): v for k, v in delta.items()}))

        ctx_file(cc, "comments", [{"id": 1, "ref": "sim:story:fx.ctx-clean/РИ-1", "field": "goal", "state": "открыт",
                                   "posts": [{"by": "аналитик", "at": at, "text": "Сверить цель с заказчиком"}]}])
        compare("общий контекст: открытая ветка у закрытой карты", check_folder(fo("ctx-clean")), plus())
        ctx_file(cc, "marks", [
            {"ref": "sim:story:fx.ctx-clean/РИ-1", "field": "method", "kind": "перепроверить",
             "why": "Поменялась цель — держит ли её способ", "by": "аналитик", "at": at},
            {"ref": "sim:realization:fx.ctx-clean/РИ-1.Р1", "kind": "перепроверить",
             "why": "Поменялся способ — держит ли его форма", "by": "аналитик", "at": at}])
        compare("общий контекст: метки у закрытой карты", check_folder(fo("ctx-clean")), plus(CTX_K04=2))
        q = cc / MAP_FILE
        d = yaml.safe_load(q.read_text(encoding="utf-8"))
        d["map"]["status"] = "draft"
        q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        quiet(build_folder, fo("ctx-clean"))
        compare("общий контекст: метки у закрытой истории и её формы", check_folder(fo("ctx-clean")),
                plus(CTX_K04=2))

        cs = proj / "interface" / "ctx-seeded"
        shutil.copytree(proj / "interface" / "seeded", cs)
        before = check_folder(fo("ctx-seeded"))
        warn = next((x for x in before if x.code == "SIM-C05" and x.ref), None)
        err = next((x for x in before if x.code == "SIM-U01" and x.severity == "error" and x.ref), None)
        act = next((x for x in before if x.code == "SIM-U02" and x.ref), None)
        if warn is None or err is None or act is None:
            problems.append("общий контекст: в seeded нет SIM-C05, SIM-U01 закрытой истории и SIM-U02 с адресом "
                            "элемента")
        else:
            def decided(x):
                return {"ref": x.ref, **({"field": x.field} if x.field else {}), "audit": "sim.py", "lens": "check",
                        "code": x.code, "severity": "предупреждение", "title": short(x.message), "risk": "—",
                        "suggestion": "—", "evidence": "—", "at": at, "state": "принята",
                        "decided": {"by": "аналитик", "at": at, "why": "Так задумано"}}

            ctx_file(cs, "findings", [decided(warn), decided(err), decided(act)])
            items, hidden = check_folder_full(fo("ctx-seeded"))
            want = Counter(x.code for x in before)
            want["SIM-C05"] -= 1
            want["CTX-A02"] += 2            # ошибка SIM-U01 и SIM-U02 с признаком act — обе на месте
            compare("общий контекст: решения по машинным находкам", items, +want)
            if hidden != 1:
                problems.append(f"общий контекст: решённых и не показанных {hidden}, а ждём 1 — SIM-C05")

        # файл не прочитался — одна ошибка: правила соседних файлов по его записям молчат, CTX-F04 её не повторяет;
        # повтор ключа — как нечитаемый файл. Рядом с картой — файл меток, в ветке state — подготовка
        def unread(name, file, tail):
            d, prep = proj / "interface" / name, root / STATE_PROJECTS / "fx" / "interface" / name / PREP_FILE
            shutil.copytree(cc, d)
            shutil.copytree(root / STATE_PROJECTS / "fx" / "interface" / "clean", prep.parent)
            for q in (*d.glob("*.yaml"), prep):
                q.write_text(q.read_text(encoding="utf-8").replace("fx.ctx-clean", f"fx.{name}")
                             .replace("fx.clean", f"fx.{name}"), encoding="utf-8")
            quiet(build_folder, fo(name))
            whole = Counter(x.code for x in check_folder(fo(name)))
            q = prep if file == PREP_FILE else d / file
            q.write_text(q.read_text(encoding="utf-8") + tail, encoding="utf-8")
            return whole, q

        for word, tails in (("синтаксис", dict.fromkeys((MAP_FILE, IA_FILE, PREP_FILE), "\nx: [1\n")),
                            ("повтор ключа", {MAP_FILE: "\nmap: {}\n", IA_FILE: "\nstatus: draft\n",
                                              PREP_FILE: "\ntitle: Второй заголовок\n"})):
            for (file, tail), code in zip(tails.items(), ("SIM-SCHEMA", "IA-SCHEMA", "PREP-SCHEMA")):
                name = f"unread-{code.split('-')[0].lower()}-{'key' if 'ключ' in word else 'syntax'}"
                whole, q = unread(name, file, tail)
                # SIM-L03 — связь карты с возможностью fx/clean; метки закрытой истории (CTX-K04) сверяют по
                # указателю, а он пуст, пока не прочитаны карта и ia.yaml
                if whole != Counter({"SIM-L03": 1, "CTX-K04": 2}):
                    problems.append(f"не прочитан {file}, {word}: до порчи в папке {dict(whole)} — ждём SIM-L03 и две "
                                    "CTX-K04")
                want = {MAP_FILE: {}, IA_FILE: {"SIM-L03": 1}, PREP_FILE: whole}[file]
                compare(f"не прочитан {file}, {word}", check_folder(fo(name)), {**want, code: 1})
                err = io.StringIO()
                with contextlib.redirect_stderr(err):
                    rc_, out_ = quiet(cmd_index, [fo(name)], True)
                empty = not any(json.loads(out_).values())
                if file == PREP_FILE:
                    rc_, out_ = quiet(cmd_prep_pdf, str(q), None, False, root)
                    if rc_ != EXIT_FINDINGS or "PDF не собран" not in out_ or "не проходит схему" in out_:
                        problems.append(f"не прочитан {file}, {word}: prep-pdf — ждём код 1 и причину без слов о "
                                        f"схеме, а вышло {rc_}: {out_.strip()[:160]}")
                    try:
                        load_prep(q, root)
                        problems.append(f"не прочитан {file}, {word}: prep-pdf его принял")
                    except PrepError:
                        pass
                elif rc_ != EXIT_FINDINGS or not empty or file not in err.getvalue() \
                        or quiet(build_folder, fo(name))[0] != EXIT_FINDINGS:
                    problems.append(f"не прочитан {file}, {word}: ждём код index 1, пустой указатель, причину в stderr "
                                    f"и отказ сборки, а вышло: код {rc_}, пуст — {empty}, stderr «{err.getvalue()}»")

        # вторая карта не прочиталась: ссылки в карты поверхности, порядок зон и строки ошибок по её записям не судим
        before = check_folder(fo("seeded"))
        second = proj / "interface" / "seeded" / "story-map.vtoraya.yaml"
        second.write_text("story-map: 2\nmap: [1\n", encoding="utf-8")
        want = Counter(x.code for x in before)
        want.update({"SIM-SCHEMA": 1})
        want.subtract({"IA-S02": 6, "SIM-L06": 1, "IA-N02": 1, "IA-Z07": 1, "PREP-L01": 3})
        compare("вторая карта не прочиталась", check_folder(fo("seeded")), +want)
        second.unlink()

        # что сказано о файле, который не читается: совет — по причине, повторов показано не больше пяти
        q = root / "read.yaml"
        for text, words in (("a: [1\n", "исправьте синтаксис"), ("a: 2026-13-45\n", "возьмите значение в кавычки"),
                            ("a: !!bool abc\n", "исправьте значение"), ("a: " + "[" * 3000, "исправьте значение"),
                            ("".join(f"k{n}: 1\nk{n}: 2\n" for n in range(7)), "и ещё таких мест: 2")):
            q.write_text(text, encoding="utf-8")
            data, why = load_yaml(q)
            if data is not None or words not in (why or ""):
                problems.append(f"load_yaml, «{short(text, 20)}»: ждём «{words}», а вышло «{short(why, 200)}»")

        # своя глубина истории: шаг вне инструмента закрывают без блоков
        ds = proj / "interface" / "depth-seeded"
        shutil.copytree(proj / "interface" / "seeded", ds)
        before = check_folder(fo("depth-seeded"))
        bare = next((x for x in before if x.code == "SIM-D01" and "блоков нет" in x.message), None)
        if bare is None:
            problems.append("своя глубина истории: в seeded нет закрытой истории без блоков (SIM-D01)")
        else:
            q = ds / MAP_FILE
            d = yaml.safe_load(q.read_text(encoding="utf-8"))
            next(x for x in d["stories"] if x.get("id") == bare.item)["depth"] = "реализация"
            q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
            want = Counter(x.code for x in before)
            want["SIM-D01"] -= 1
            compare("своя глубина истории «реализация»", check_folder(fo("depth-seeded")), +want)

        # нечитаемая карта или ia.yaml: указатель пуст, код 1, а общая проверка идёт без указателя — без ложных CTX-R01
        def broken_index(name, story_map=None, ia=None):
            bd = proj / "interface" / name
            shutil.copytree(proj / "interface" / "clean", bd)
            if story_map is not None:
                (bd / MAP_FILE).write_text(story_map, encoding="utf-8")
            if ia is not None:
                (bd / IA_FILE).write_text(ia, encoding="utf-8")
            ctx_file(bd, "marks", [{"ref": f"sim:story:fx.{name}/РИ-1", "field": "method", "kind": "перепроверить",
                                    "why": "Поменялась цель — держит ли её способ", "by": "аналитик", "at": at}])
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc_, out_ = quiet(cmd_index, [fo(name)], True)
            idx = json.loads(out_)
            codes = Counter(x.code for x in check_folder(fo(name)))
            return rc_, sum(len(v) for v in idx.values()), "не проходит схему" in err.getvalue(), codes

        good = broken_index("idx-ok")
        bad = [broken_index("idx-yaml", story_map="sim: 1\nmap: {name: X\n  status: [\n"),
               broken_index("idx-schema", story_map=(proj / "interface" / "clean" / MAP_FILE).read_text(
                   encoding="utf-8").replace("stories:", "stories: 5\nstories-old:", 1)),
               broken_index("idx-ia", ia="ia: 2\nstatus: draft\nzones: [\n")]
        if good[0] != EXIT_OK or not good[1] or good[3]["CTX-R01"]:
            problems.append(f"указатель целой папки: код {good[0]}, папок {good[1]}, CTX-R01 {good[3]['CTX-R01']}")
        for name, (rc_, n_, said, codes) in zip(("idx-yaml", "idx-schema", "idx-ia"), bad):
            if rc_ != EXIT_FINDINGS or n_ or not said or codes["CTX-R01"]:
                problems.append(f"указатель папки {name} с нечитаемым файлом: ждём код 1, пустой указатель, причину в "
                                f"stderr и ни одного CTX-R01, а вышло: код {rc_}, записей {n_}, причина {said}, "
                                f"CTX-R01 {codes['CTX-R01']}")

        # ключ папки — по правилу общего модуля: путь от корня, у папки вне корня — абсолютный, без текущей папки и REPO
        elsewhere = root / "elsewhere"
        elsewhere.mkdir()
        ok_dir = (proj / "interface" / "idx-ok").resolve()
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            keys = list(json.loads(quiet(cmd_index, [fo("idx-ok"), folder_for(ok_dir, elsewhere)], True)[1]))
        want_keys = [ok_dir.relative_to(root.resolve()).as_posix(), ok_dir.as_posix()]
        if keys != want_keys:
            problems.append(f"ключи указателя: ждём {want_keys}, а вышло {keys}")
        if "адресов нет" not in err.getvalue():
            problems.append("указатель папки вне docs/projects/: причины пустого указателя нет в stderr")

        # статус формулировки у паспорта, этапа, носителя, объекта, блока, группы и сценария: «подтверждено» — кем,
        # у закрытой карты и закрытого сценария допущений нет, кресло в by — по форме адреса
        cl = proj / "interface" / "claims"
        shutil.copytree(proj / "interface" / "clean", cl)
        want = Counter(x.code for x in check_folder(fo("claims")))
        q, qi = cl / MAP_FILE, cl / IA_FILE
        d, di = yaml.safe_load(q.read_text(encoding="utf-8")), yaml.safe_load(qi.read_text(encoding="utf-8"))
        d["map"]["claim"] = {"state": "подтверждено", "by": "владелец продукта", "at": "2026-11-30"}
        d["stages"][0]["claim"] = {"state": "подтверждено"}                               # кем — не названо
        d["carriers"][0]["claim"] = {"state": "допущение", "origin": "агент"}            # закрытая карта
        d["data-items"][0]["claim"] = {"state": "подтверждено", "by": "business:stakeholder:Не Slug"}
        d["ui-blocks"][0]["claim"] = {"state": "подтверждено", "by": "аналитик", "at": "2026-11-30"}
        d["ui-groups"][0]["claim"] = {"state": "допущение", "origin": "агент"}           # та же находка карты
        di["scenarios"][0]["claim"] = {"state": "допущение", "origin": "агент"}          # закрытый сценарий
        q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        qi.write_text(yaml.safe_dump(di, allow_unicode=True, sort_keys=False), encoding="utf-8")
        want.update({"SIM-C04": 3, "SIM-L05": 1})
        compare("статус формулировки записей карты и сценария", check_folder(fo("claims")), +want)
        rc, out = quiet(build_folder, fo("claims"))
        built = (cl / "story-map.md").read_text(encoding="utf-8") if rc == EXIT_OK else ""
        if built.count("_(допущение") < 3 or "| Статус формулировки | подтверждено: владелец продукта" not in built:
            problems.append(f"читаемый вид: статусы записей карты не показаны (код build {rc})")

        def variant(name, edit_map=None, edit_ia=None, raw=None):
            vd = proj / "interface" / name
            shutil.copytree(proj / "interface" / "clean", vd)
            q, qi = vd / MAP_FILE, vd / IA_FILE
            d, di = yaml.safe_load(q.read_text(encoding="utf-8")), yaml.safe_load(qi.read_text(encoding="utf-8"))
            if edit_map:
                edit_map(d)
            if edit_ia:
                edit_ia(di)
            text = yaml.safe_dump(d, allow_unicode=True, sort_keys=False)
            q.write_text(raw(text) if raw else text, encoding="utf-8")
            qi.write_text(yaml.safe_dump(di, allow_unicode=True, sort_keys=False), encoding="utf-8")
            return Counter(x.code for x in check_folder(fo(name)))

        # claim у схемы, пробела, зоны и узла: у закрытых карты и архитектуры допущения — по находке на карту и на
        # архитектуру, «подтверждено» без имени — по находке на запись, в работе — ничего; неверный адрес кресла —
        # находка; в читаемом виде статус стоит у каждой записи, и у зоны без родителя тоже
        def claims(state, only=("schemes", "gaps", "zones", "places"), by=None, drafts=()):
            claim = {"state": state, **({"by": by} if by else {})}

            def map_edit(d):
                if "schemes" in only:
                    d["schemes"][0]["claim"] = dict(claim)
                if "gaps" in only:
                    d["gaps"].append({"id": "kto-reshaet", "kind": "вопрос", "text": "Кто решает", "owner": "аналитик",
                                      "claim": dict(claim)})
                if "map" in drafts:
                    d["map"]["status"] = "draft"

            def ia_edit(di):
                for k in ("zones", "places"):
                    if k in only:
                        di[k][0]["claim"] = dict(claim)
                if "ia" in drafts:
                    di["status"] = "draft"
            return dict(edit_map=map_edit, edit_ia=ia_edit)

        base4 = variant("claim4-base")
        guessed, named = "допущение", "подтверждено"
        for n, (label, args, code, more) in enumerate((
                ("все четыре допущением, всё закрыто", claims(guessed), "SIM-C04", 2),
                *((f"допущение только у {k}", claims(guessed, only=(k,)), "SIM-C04", 1)
                  for k in ("schemes", "gaps", "zones", "places")),
                ("допущения, а карта в работе", claims(guessed, only=("schemes", "gaps"), drafts=("map",)),
                 "SIM-C04", 0),
                ("допущения, а архитектура в работе", claims(guessed, only=("zones", "places"), drafts=("ia",)),
                 "SIM-C04", 0),
                ("«подтверждено» без имени у четырёх", claims(named), "SIM-C04", 4),
                ("«подтверждено» с именем у четырёх", claims(named, by="владелец продукта"), "SIM-C04", 0),
                ("неверный адрес кресла у четырёх", claims(named, by="business:stakeholder:Не Slug"), "SIM-L05", 4))):
            got = variant(f"claim4-{n}", **args)
            if got[code] - base4[code] != more:
                problems.append(f"claim записей, {label}: ждём новых {code} {more}, а вышло {got[code] - base4[code]}")
        sc, ia_edit = claims(guessed)["edit_map"], claims(guessed)["edit_ia"]

        def lost_zone(di):
            ia_edit(di)
            di["zones"].append({"id": "poteryannaya", "name": "Потерянная", "parent": "net-takoj",
                                "claim": {"state": guessed}})
        variant("claim4-md", edit_map=sc, edit_ia=lost_zone)
        quiet(build_folder, fo("claim4-md"))
        md = (proj / "interface" / "claim4-md" / MD_FILE).read_text(encoding="utf-8")
        for needle in (" — отношения _(допущение)_", "| Кто решает _(допущение)_ |", "узлы: Выбор велосипеда _(допущение)_",
                       "не найден или цикл _(допущение)_", "| Выбор велосипеда _(допущение)_ (`vybor`)"):
            if needle not in md:
                problems.append(f"story-map.md, claim записей: нет «{needle}»")

        # неверная дата без кавычек — находка схемы и пустой указатель с кодом 1, а не падение
        codes = variant("bad-date", raw=lambda s: s.replace("'2026-11-20'", "2026-13-45", 1))
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rc_, out_ = quiet(cmd_index, [fo("bad-date")], True)
        if not codes["SIM-SCHEMA"] or rc_ != EXIT_FINDINGS or any(json.loads(out_).values()):
            problems.append(f"неверная дата без кавычек: ждём SIM-SCHEMA, код index 1 и пустой указатель, а вышло "
                            f"SIM-SCHEMA {codes['SIM-SCHEMA']}, код {rc_}")

        # стартовый узел, который только ведёт дальше, живёт без групп; без перехода дальше — находка IA-P01
        def hub(to):
            def edit(di):
                pl = next(x for x in di["places"] if x.get("entry"))
                pl["groups"] = []
                if to:
                    pl["to"] = ["zavershenie"]
            return edit
        with_to, no_to = (variant(n, edit_ia=hub(to))["IA-P01"] for n, to in (("hub-to", True), ("hub-no-to", False)))
        if with_to != 0 or no_to != 1:
            problems.append(f"стартовый узел без групп: ждём IA-P01 0 с переходом дальше и 1 без него, а вышло "
                            f"{with_to} и {no_to}")

        # каркас (shell.groups) — место группы: без узла её хватает, рядом с узлом — лишнее место; «отложено» с ним не
        # сочетается, ссылка цела. Общая для двух соседних узлов группа остаётся находкой: каркас её не снимает.
        # Группа в своём узле, чей блок стоит ещё и в каркасах, — не находка: каркасы слоя экранов утилита не читает
        def shell(groups, keep=False, both=False, deferred=False):
            def ia_edit(di):
                if groups is not None:
                    di["shell"] = {"groups": groups}
                if not keep:
                    di["places"][0]["groups"] = []
                    di["places"][0]["to"] = ["zavershenie"]        # узел без групп только ведёт дальше
                if both:
                    di["places"][1]["groups"].append("vybor")
            def map_edit(d):
                if deferred:
                    d["ui-groups"][0]["deferred"] = True
            return ia_edit, map_edit
        for label, args, want in (
                ("группа в каркасе", dict(groups=["vybor"]), {}),
                ("группа и в каркасе, и в узле", dict(groups=["vybor"], keep=True), {"IA-P05": 1}),
                ("группа и в каркасе, и в двух узлах", dict(groups=["vybor"], keep=True, both=True), {"IA-P05": 1}),
                ("две соседние группы, каркаса нет", dict(groups=None, keep=True, both=True), {"IA-P05": 1}),
                ("две соседние группы, в каркасе другая", dict(groups=["zavershenie"], keep=True, both=True),
                 {"IA-P05": 2}),
                ("группы нет нигде", dict(groups=None), {"SIM-U04": 1}),
                ("отложена и в каркасе", dict(groups=["vybor"], deferred=True), {"SIM-U04": 1}),
                ("чужая группа в каркасе", dict(groups=["vybor", "net-takoj"]), {"IA-S02": 1})):
            name = f"shell-{len(list((proj / 'interface').glob('shell-*')))}"
            ia_edit, map_edit = shell(**args)
            base_ia = variant(f"{name}-base")                # до правки — та же копия, без каркаса
            got = variant(name, edit_map=map_edit, edit_ia=ia_edit)
            extra = {c: n for c, n in (got - base_ia).items() if c in ("IA-P05", "SIM-U04", "IA-S02", "IA-P01")}
            if extra != want:
                problems.append(f"каркас, {label}: ждём новые {want}, а вышло {extra}")
        for label, value in (("без групп", {"groups": []}), ("с лишним ключом", {"groups": ["vybor"], "shells": []})):
            name = f"shell-{len(list((proj / 'interface').glob('shell-*')))}"
            got = variant(name, edit_ia=lambda di, v=value: di.update(shell=v))
            if not got["IA-SCHEMA"]:
                problems.append(f"каркас {label}: ждём IA-SCHEMA, а вышло {dict(got)}")
        if "shell" not in schema_fields("ia-map"):
            problems.append("каркас: поля shell нет у архитектуры — запись общего контекста о нём не сверить")
        variant("shell-md", edit_ia=shell(["vybor"])[0])
        quiet(build_folder, fo("shell-md"))
        md = (proj / "interface" / "shell-md" / MD_FILE).read_text(encoding="utf-8")
        for needle in ("**Каркас** — группы, видимые на любом экране, где им есть что показать: Выбор велосипеда.",
                       "Выбор велосипеда — каркас", "Завершение поездки — узел «Завершение поездки»"):
            if needle not in md:
                problems.append(f"story-map.md с каркасом: нет «{needle}»")
        if "**Каркас**" in (proj / "interface" / "clean" / MD_FILE).read_text(encoding="utf-8"):
            problems.append("story-map.md без каркаса: строка «Каркас» лишняя")

        # слова ИТ над чертой: личный кабинет, файл и выгрузка в названную систему — находки; выгрузка товара, «выгрузки
        # из той же подготовки», «коммитом выгрузки в стратегии» и лист ожидания — нет
        base = variant("c07-base")["SIM-C07"]
        def it_words(d):
            d["stories"][0]["goal"]["text"] += " через личный кабинет"
            d["stories"][0]["method"]["text"] += " с выгрузкой накладной за день в 1С"
            d["stories"][1]["method"]["text"] += " по файлу"
        def plain_words(d):
            d["stories"][1]["goal"]["text"] += " после выгрузки товара со склада, по листу ожидания, обе выгрузки из " \
                                               "той же подготовки, коммитом выгрузки в стратегии"
        got = [variant(f"c07-{n}", edit_map=edit)["SIM-C07"] - base for n, edit in (("it", it_words),
                                                                                    ("plain", plain_words))]
        if got != [3, 0]:
            problems.append(f"SIM-C07: ждём три находки у слов ИТ — «личный кабинет», выгрузка в 1С и «файл» в разных "
                            f"карточках — и ни одной у обычных слов, а вышло {got}")

        # термин слоя метода со словом ИТ — не находка, то же слово вне термина — находка; требование доступности о цвете —
        # не облик, а цвет как облик рядом с ним — облик
        def over(text):
            return lambda d: d["stories"][0]["goal"].update(text=d["stories"][0]["goal"]["text"] + " " + text)

        def form(text):
            return lambda d: d["realizations"][0].update(text=text)
        for kind, code, cases in (
                (over, "SIM-C07", (
                    ("фильтром через ценности", 0), ("фильтр ставок через миссию, ценности и видение лидеров", 0),
                    ("с фильтром по дате", 1), ("с фильтром миссий", 1), ("через фильтр ценностей", 1),
                    ("фильтром через ценности и фильтром по дате", 1), ("кнопкой фильтра через ценности", 1))),
                (form, "SIM-R03", (
                    ("Области различаются подписями, а не одним цветом", 0), ("Статус виден не только по цвету", 0),
                    ("Статус понятен, не опираясь на цвет", 0), ("Статус читается без опоры на цвет", 0),
                    ("Статус читается независимо от цвета", 0), ("Цвет — не единственный признак статуса", 0),
                    ("Статус выделен цветом", 1), ("Статус виден не только по цвету, строка красного цвета", 1),
                    ("Не одним цветом, но крупным шрифтом", 1)))):
            base_n = variant(f"{code}-base")[code]
            for n, (text, more) in enumerate(cases):
                got = variant(f"{code}-{n}", edit_map=kind(text))[code] - base_n
                if got != more:
                    problems.append(f"{code}, «{text}»: ждём новых находок {more}, а вышло {got}")

        # показ данных без error-load — находка, только когда отказы названы: есть ключ, «отказов нет» и неназванные
        # отказы находки не дают
        def refusals(value):
            def edit(d):
                story = next(x for x in d["stories"] if x["id"] == "РИ-1")
                story.pop("refusals", None)
                if value is not None:
                    story["refusals"] = value
            return edit
        got = [variant(f"c12-{n}", edit_map=refusals(v))["SIM-C12"] for n, v in (
            ("load", ["error-load", "offline"]), ("none", []), ("unnamed", None), ("action", ["error-action"]))]
        if got != [0, 0, 0, 1]:
            problems.append("SIM-C12: у истории с показом ждём находку, только когда отказы названы без error-load, — "
                            f"[0, 0, 0, 1], а вышло {got}")

        # блок закрытой истории из нерешённой формы — SIM-U05 у каждого такого блока
        base = variant("u05-base")["SIM-U05"]
        def undecided(d):
            next(r for r in d["realizations"] if r.get("id") == "РИ-3.Р1").pop("decision", None)
        got = variant("u05-undecided", edit_map=undecided)["SIM-U05"]
        if got != base + 2:
            problems.append(f"SIM-U05: у закрытой истории два блока из нерешённой формы — ждём две находки, а вышло "
                            f"{got - base}")

        # строка ошибок нужна шагу в инструменте: своя глубина истории снимает её, а глубина всей карты — нет
        def bare_steps(name, story=None, passport=None):
            es = proj / "interface" / name
            shutil.copytree(proj / "interface" / "seeded", es)
            q = es / MAP_FILE
            d = yaml.safe_load(q.read_text(encoding="utf-8"))
            if story:
                next(x for x in d["stories"] if x.get("id") == story)["depth"] = "реализация"
            if passport:
                d["map"]["depth"] = passport
            q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
            return [m.group(1) for x in check_folder(fo(name)) if x.code == "IA-N02"
                    for m in [re.search(r"у шагов ([\d, ]+) нет строки ошибок", x.message)] if m]

        got = [bare_steps("err-all"), bare_steps("err-outside", story="РИ-4"),
               bare_steps("err-map", passport="реализация")]
        # узел без групп на карте глубины «реализация»: групп там нет — находки нет; без носителей — есть
        pd = proj / "interface" / "places-depth"
        shutil.copytree(proj / "interface" / "seeded", pd)
        q = pd / MAP_FILE
        d = yaml.safe_load(q.read_text(encoding="utf-8"))
        d["map"]["depth"] = "реализация"
        q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        p01 = [x.message for x in check_folder(fo("places-depth")) if x.code == "IA-P01"]
        if len(p01) != 1 or "носители не названы" not in p01[0]:
            problems.append(f"IA-P01 на карте глубины «реализация»: ждём одну находку о носителях, а нашлось {p01}")

        # корневые разделы сверх нормы: отметка с числом и причиной снимает находку, пока разделов не больше
        def roots_check(name, mark=False, more=0):
            rs = proj / "interface" / name
            shutil.copytree(proj / "interface" / "seeded", rs)
            q = rs / IA_FILE
            d = yaml.safe_load(q.read_text(encoding="utf-8"))
            roots = [z for z in d["zones"] if "parent" not in z and type(z.get("order")) is int]
            if mark:
                d["root-zones"] = {"max": len(roots), "why": "Разделы — отдельные рабочие места"}
            top = max(z["order"] for z in roots)
            d["zones"] += [{"id": f"lishniy-{k}", "name": f"Раздел сверх отметки {k}", "order": top + k}
                           for k in range(1, more + 1)]
            q.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
            return [x.message for x in check_folder(fo(name)) if x.code == "IA-Z04"]

        hits = [roots_check("roots-none"), roots_check("roots-marked", mark=True),
                roots_check("roots-more", mark=True, more=1)]
        if [len(h) for h in hits] != [1, 0, 1] or "root-zones (норма" not in "".join(hits[2]):
            problems.append(f"корневые разделы: без отметки — 1 находка, по отметке — 0, сверх отметки — 1 с её "
                            f"числом, а нашлось {hits}")

        if got != [["2, 3"], ["2"], ["2, 3"]]:
            problems.append(f"строка ошибок: шаги без неё — ждём 2, 3 · у шага вне инструмента 2 · при глубине карты "
                            f"«реализация» 2, 3, а нашлось {got}")

        # вторая карта поверхности: свой story-map.<имя>.md, общий счёт id историй, групп и блоков, связь в историю
        # основной карты и один id объекта на всю поверхность: тот же объект под другим id найдётся по имени из
        # основной карты, а носитель и объект под тем же id с теми же полями — та же запись
        extra = proj / "interface" / "clean" / "story-map.detail.yaml"
        d = yaml.safe_load((proj / "interface" / "clean" / MAP_FILE).read_text(encoding="utf-8"))
        d["map"]["name"] += ": подробнее"
        d["stories"][0].setdefault("refs", []).append(
            {"ref": "sim:story:fx.clean/РИ-2", "rel": "раскрывает", "why": "Шаг подробнее раскрывает историю основной "
                                                                             "карты"})
        d["data-items"].append({"id": "velosiped-detail", "name": "Велосипед", "nature": "вещь"})
        extra.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
        rc, out = quiet(build_folder, fo("clean"))
        if not (proj / "interface" / "clean" / "story-map.detail.md").is_file():
            problems.append(f"вторая карта: story-map.detail.md не собран — {out.strip()}")
        got = Counter(x.code for x in check_folder(fo("clean")) if x.file == extra.name)
        again = sum(len(d[key]) for key in ("stories", "ui-groups", "ui-blocks"))
        if got["SIM-S01"] != again:
            problems.append(f"вторая карта: SIM-S01 — ждём {again} (id историй, групп и блоков те же), нашлось "
                            f"{got['SIM-S01']}")
        if got["SIM-S05"]:
            problems.append(f"вторая карта: те же носители и объекты — ждём без SIM-S05, нашлось {got['SIM-S05']}")
        if any(code.startswith("SIM-L") for code in got):
            problems.append(f"вторая карта: связь в историю основной карты — ждём без находок связей, нашлось "
                            f"{sorted(c for c in got if c.startswith('SIM-L'))}")
        if got["SIM-O02"] != 1:
            problems.append(f"вторая карта: объект «Велосипед» под другим id — ждём SIM-O02 1, нашлось "
                            f"{got['SIM-O02']}")

        # две карты без повторов: основная показывает словами чужие группу, носителя и истории, вторая — место своей
        # группы. Вид устаревает от имени или места, которое берёт у соседа, но не от другой правки соседа
        clean, main_map = proj / "interface" / "clean", proj / "interface" / "clean" / MAP_FILE

        def put(path, data):
            path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")

        d = yaml.safe_load(main_map.read_text(encoding="utf-8"))
        own = {x["id"] for key in ("ui-groups", "ui-blocks") for x in d[key]}

        def renamed(v):
            if isinstance(v, dict):
                return {k: renamed(x) for k, x in v.items()}
            if isinstance(v, list):
                return [renamed(x) for x in v]
            if not isinstance(v, str):
                return v
            return f"{v}-detail" if v in own else re.sub(r"РИ-(\d+)", lambda n: f"РИ-{int(n[1]) + 100}", v)

        d = renamed(d)
        d["map"]["name"] += ": подробнее"
        for x in d["ui-groups"]:
            x["name"] += " (подробнее)"
        d["carriers"] += [{"id": "mehanik", "name": "Механик", "kind": "роль"},
                          {"id": "kurer", "name": "Курьер", "kind": "роль"},
                          {"id": "dispetcher", "name": "Диспетчер", "kind": "роль"}]
        put(extra, d)
        ia_path = clean / IA_FILE
        arch = yaml.safe_load(ia_path.read_text(encoding="utf-8"))
        place, scenario = arch["places"][0], arch["scenarios"][0]
        group, frame, story, other_story = d["ui-groups"][0], d["ui-groups"][1], d["stories"][0], d["stories"][2]
        place["groups"].append(group["id"])
        place["carriers"].append("mehanik")
        arch["shell"] = {"groups": [frame["id"]]}
        scenario["carriers"].append("kurer")
        scenario["steps"].append({"story": story["id"]})
        scenario["turns"].append({**scenario["turns"][0], "holder": "dispetcher"})
        branch = {k: v for k, v in scenario["branches"][0].items() if k != "to-step"}
        scenario["branches"].append({**branch, "to": other_story["id"]})
        put(ia_path, arch)
        rc, out = quiet(build_folder, fo("clean"))
        texts_ = [(clean / n).read_text(encoding="utf-8") if (clean / n).is_file() else ""
                  for n in ("story-map.md", "story-map.detail.md")]
        row = next((ln for ln in texts_[0].splitlines() if ln.startswith(f"| {place['name']} (`{place['id']}`)")), "")
        here = f"{story['id']} «{story['alias']}»"
        there = f"{other_story['id']} «{other_story['alias']}»"
        for word, ok in (("сборка обеих карт", rc == EXIT_OK),
                         ("имя группы второй карты в узле основной", group["name"] in row and group["id"] not in row),
                         ("имя группы второй карты в каркасе", f"показать: {frame['name']}." in texts_[0]),
                         ("имя носителя второй карты в узле", "Механик" in row and "mehanik" not in texts_[0]),
                         ("имя участника из второй карты", "| Участники | Арендатор, Замок стойки, Курьер |"
                          in texts_[0]),
                         ("имя носителя в «чей ход»", "| Диспетчер |" in texts_[0]
                          and "dispetcher" not in texts_[0]),
                         ("шаг второй карты с алиасом", f"| {here} |" in texts_[0]),
                         ("ветвление в историю второй карты", f"| {there} |" in texts_[0]),
                         ("место группы во второй карте", f"📍 {group['name']} — узел «{place['name']}»" in texts_[1]
                          and f"📍 {frame['name']} — каркас" in texts_[1]),
                         ("источники в шапке", "story-map.yaml, ia.yaml и имён из других карт" in texts_[0]
                          and "из story-map.detail.yaml и ia.yaml —" in texts_[1])):
            if not ok:
                problems.append(f"две карты, вид: нет — {word} ({out.strip()[:120]})")

        def stale():
            return sorted(x.file for x in check_folder(fo("clean")) if x.code == "SIM-S04")

        both = sorted([MAP_FILE, extra.name])

        def edit(label, want, *changes):
            """Правка на копии двух файлов: каждая changes — (файл, что поменять); файлы возвращаются как были."""
            keep = {q: q.read_bytes() for q in (extra, ia_path)}
            for q, change in changes:
                data = yaml.safe_load(q.read_text(encoding="utf-8"))
                change(data)
                put(q, data)
            got_ = stale()
            if got_ != want:
                problems.append(f"две карты, {label}: устарели {got_ or 'никто'}, ждём {want or 'никто'}")
            for q, raw in keep.items():
                q.write_bytes(raw)

        edit("без правок", [])
        edit("алиас истории, которой нет в ia.yaml", [extra.name],
             (extra, lambda x: x["stories"][1].update(alias="Другой алиас")))
        edit("имя группы из узла", both, (extra, lambda x: x["ui-groups"][0].update(name="Другое имя")))
        edit("имя группы из каркаса", both, (extra, lambda x: x["ui-groups"][1].update(name="Другое имя")))
        for at, where in ((-3, "узла"), (-2, "участников"), (-1, "«чей ход»")):
            edit(f"имя носителя из {where}", both, (extra, lambda x, at=at: x["carriers"][at].update(name="Слесарь")))
        edit("алиас истории из шага", both, (extra, lambda x: x["stories"][0].update(alias="Другой алиас")))
        edit("алиас истории из ветвления", both, (extra, lambda x: x["stories"][2].update(alias="Другой алиас")))
        edit("группа в другом узле", both, (ia_path, lambda x: (x["places"][0]["groups"].remove(group["id"]),
                                                                x["places"][1]["groups"].append(group["id"]))))
        edit("ia.yaml без места групп второй карты", [MAP_FILE],
             (ia_path, lambda x: x["scenarios"][0].update(name="Другое имя")))

        # файл соседа не читается — чего не хватает виду, неизвестно: устаревание не судим
        for q, label in ((extra, "вторая карта"), (ia_path, "ia.yaml")):
            raw = q.read_bytes()
            q.write_text("a: [1\n", encoding="utf-8")
            if stale():
                problems.append(f"две карты, {label} не читается: ждём без SIM-S04, нашлось {stale()}")
            q.write_bytes(raw)

        # повтор id группы и блока между картами — ошибка; носитель и объект под тем же id — та же запись, расхождение в
        # имени, виде (природе) и связи с продуктом — находка, а связь только у одной записи — нет
        main_data = yaml.safe_load(main_map.read_text(encoding="utf-8"))

        def again_(label, code, word, change):
            data = yaml.safe_load(extra.read_text(encoding="utf-8"))
            raw = extra.read_bytes()
            item = change(data)
            put(extra, data)
            hits = [x for x in check_folder(fo("clean")) if x.code in ("SIM-S01", "SIM-S05")]
            extra.write_bytes(raw)
            if word is None:
                if hits:
                    problems.append(f"две карты, {label}: ждём без находок, нашлось {[x.message for x in hits]}")
            elif [(x.code, x.file, x.item) for x in hits] != [(code, extra.name, item)] or word not in hits[0].message:
                problems.append(f"две карты, {label}: ждём одну {code} у «{item}» со словом «{word}», нашлось "
                                f"{[(x.code, x.file, x.item, x.message) for x in hits]}")
            else:
                seen.add(code)

        def twin(key):
            def change(x):
                old, new = x[key][0]["id"], main_data[key][0]["id"]
                x[key][0]["id"] = new
                for g in x["ui-groups"]:
                    g["blocks"] = [new if b == old else b for b in g["blocks"]]
                return new
            return change

        def field(key, at, name, value):
            def change(x):
                x[key][at][name] = value
                return x[key][at]["id"]
            return change

        def link(key, at, ref):
            def change(x):
                x[key][at]["refs"] = [{"ref": ref, "rel": "соответствует", "why": "Проверка"}] if ref else []
                return x[key][at]["id"]
            return change

        again_("группа с id из основной карты", "SIM-S01", "id группы", twin("ui-groups"))
        again_("блок с id из основной карты", "SIM-S01", "id блока", twin("ui-blocks"))
        again_("носитель под тем же id с другим именем", "SIM-S05", "имя: «", field("carriers", 0, "name", "Курьер"))
        again_("носитель под тем же id, имя в другом регистре", None, None, field("carriers", 0, "name", "АРЕНДАТОР"))
        again_("носитель под тем же id другого вида", "SIM-S05", "вид: «", field("carriers", 0, "kind", "группа"))
        again_("носитель под тем же id с другой связью", "SIM-S05", "связь с продуктом: ",
               link("carriers", 0, "project:user:fx/drugoy"))
        again_("носитель под тем же id без связи", None, None, link("carriers", 0, None))
        again_("объект под тем же id с другим именем", "SIM-S05", "имя: «", field("data-items", 1, "name", "Самокат"))
        again_("объект под тем же id другой природы", "SIM-S05", "природа: «",
               field("data-items", 1, "nature", "данные"))
        again_("объект под тем же id с другой связью", "SIM-S05", "связь с продуктом: ",
               link("data-items", 1, "project:object:fx/samokat"))

        # migrate: чистая фикстура в формате 1 — check и build отсылают к migrate, перевод возвращает файл как был
        prev = proj / "interface" / "clean-ia1"
        shutil.copytree(FIXTURES / "clean", prev, ignore=shutil.ignore_patterns(PREP_FILE))
        q = prev / IA_FILE
        now = q.read_text(encoding="utf-8")
        back = {b: a for a, b in IA_UPGRADE[1].items()}

        def to_v1(text: str) -> str:
            text = IA_OUTCOME_VALUE.sub(lambda m: m.group(1) + m.group(2) + back.get(m.group(3), m.group(3)) +
                                        m.group(2), text)
            for a, b in IA_UPGRADE_NOTE[1]:
                text = text.replace(b, a)
            return IA_VERSION_LINE.sub(lambda m: f"{m.group(1)}ia: 1", text, count=1)

        v1 = to_v1(now)
        q.write_text(v1, encoding="utf-8")
        got = [x for x in check_folder(fo("clean-ia1")) if x.code.startswith("IA-")]
        if [x.code for x in got] != ["IA-SCHEMA"] or "sim.py migrate" not in got[0].message:
            problems.append(f"ia: 1 — ждём одну находку IA-SCHEMA с подсказкой migrate, нашлось: "
                            f"{[x.code for x in got]}")
        rc, out = quiet(build_folder, fo("clean-ia1"))
        if rc == EXIT_OK or "sim.py migrate" not in out:
            problems.append(f"build при ia: 1 — ждём отказ с подсказкой migrate: {out.strip()}")
        rc, out = quiet(cmd_migrate, [fo("clean-ia1")])
        if rc != EXIT_OK or q.read_text(encoding="utf-8") != now or f"исходов: {len(OUTCOMES)}" not in out:
            problems.append(f"migrate: перевод ia: 1 не вернул ia.yaml чистой фикстуры — {out.strip()}")
        rc, out = quiet(cmd_migrate, [fo("clean-ia1")])
        if rc != EXIT_OK or "без изменений" not in out:
            problems.append(f"migrate: повторный перевод меняет файл — {out.strip()}")
        odd = IA_VERSION_LINE.sub("ia: 1", now.replace("outcome: успех", "outcome: !!str success", 1), count=1)
        q.write_text(odd, encoding="utf-8")
        rc, out = quiet(cmd_migrate, [fo("clean-ia1")])
        if rc == EXIT_OK or "разошлась" not in out or q.read_text(encoding="utf-8") != odd:
            problems.append(f"migrate: исход, записанный необычно, — ждём отказ и файл без правки: {out.strip()}")

        # migrate: другие записи файла — каждая в своей папке рядом с картой чистой фикстуры
        def mig(name: str, raw: bytes):
            d_ = proj / "interface" / name
            d_.mkdir()
            shutil.copyfile(FIXTURES / "clean" / MAP_FILE, d_ / MAP_FILE)
            (d_ / IA_FILE).write_bytes(raw)
            rc_, out_ = quiet(cmd_migrate, [fo(name)])
            return rc_, out_, (d_ / IA_FILE).read_bytes()

        block = ("ia: 1   # версия формата\nstatus: draft\nscenarios:\n  - id: sc\n    name: Взять велосипед\n"
                 "    outcomes:\n      - outcome: \"success\"   # главный исход\n        when: Замок открыт\n"
                 "      - {outcome: 'rejected', when: Залог не принят}\n      - { outcome: deferred }\n"
                 "      - outcome: partial\n      - outcome: cancelled\n")
        rc, out, new = mig("mig-block", block.encode("utf-8"))
        res = as_dict(yaml.safe_load(new.decode("utf-8")))
        if rc != EXIT_OK or [as_dict(o).get("outcome") for o in res["scenarios"][0]["outcomes"]] != list(OUTCOMES) \
                or 'outcome: "успех"   # главный исход' not in new.decode("utf-8") \
                or "ia: 2   # версия формата" not in new.decode("utf-8") or f"исходов: {len(OUTCOMES)}" not in out:
            problems.append(f"migrate: блочная запись, кавычки и комментарий в строке — {out.strip()}")
        rc, out, new = mig("mig-crlf", ("﻿" + v1.replace("\n", "\r\n")).encode("utf-8"))
        if rc != EXIT_OK or new != ("﻿" + now.replace("\n", "\r\n")).encode("utf-8"):
            problems.append(f"migrate: CRLF и BOM — ждём те же концы строк и BOM, а файл как у чистой фикстуры: "
                            f"{out.strip()}")
        rc, out, new = mig("mig-bom", "﻿ia: 1\nstatus: draft\nscenarios:\n  - id: sc\n    outcomes:\n"
                                      "      - {outcome: success}\n".encode("utf-8"))
        if rc != EXIT_OK or not new.decode("utf-8").startswith("﻿ia: 2\n") or "{outcome: успех}" not in \
                new.decode("utf-8"):
            problems.append(f"migrate: BOM перед «ia:» — {out.strip()}")
        rc, out, new = mig("mig-date", "ia: 1\nstatus: draft\nscenarios:\n  - id: sc\n    note:\n"
                                       "      2026-11-20: разбор на встрече\n    outcomes:\n"
                                       "      - {outcome: success}\n".encode("utf-8"))
        if rc != EXIT_OK or "{outcome: успех}" not in new.decode("utf-8") or "исходов: 1" not in out:
            problems.append(f"migrate: ключ-дата в данных — {out.strip()}")
        tpl_path = REPO / TEMPLATE / IA_FILE
        if tpl_path.is_file():
            tpl = tpl_path.read_text(encoding="utf-8")
            rc, out, new = mig("mig-template", to_v1(tpl).encode("utf-8"))
            if to_v1(tpl) == tpl or rc != EXIT_OK or new.decode("utf-8") != tpl or "исходов: 0" not in out:
                problems.append(f"migrate: заготовка ia.yaml в формате 1 — ждём её текущий текст и «исходов: 0», "
                                f"комментарии тоже переведены: {out.strip()}")
        flow = "{ia: 1, status: draft, scenarios: [{id: sc, outcomes: [{outcome: success}]}]}\n"
        rc, out, new = mig("mig-flow", flow.encode("utf-8"))
        if rc == EXIT_OK or "строки «ia: 1»" not in out or new.decode("utf-8") != flow:
            problems.append(f"migrate: корень одной строкой — ждём отказ с причиной «нет строки версии»: {out.strip()}")
        for k, ver in enumerate(("[1]", "{}", "true", "1.0", '"1"')):
            name, text = f"mig-ver{k}", f"ia: {ver}\nstatus: draft\nscenarios: []\n"
            try:
                rc, out, new = mig(name, text.encode("utf-8"))
                codes = {x.code for x in check_folder(fo(name)) if x.code.startswith("IA-")}
                rcb, outb = quiet(build_folder, fo(name))
            except Exception as e:    # noqa: BLE001 — сбой утилиты и есть находка самопроверки
                problems.append(f"ia: {ver} — сбой {type(e).__name__}: {e}")
                continue
            if rc != EXIT_FINDINGS or "находка схемы" not in out or new.decode("utf-8") != text \
                    or codes != {"IA-SCHEMA"} or rcb == EXIT_OK:
                problems.append(f"ia: {ver} — ждём находку схемы в check, отказ build и migrate без правки файла: "
                                f"migrate — {out.strip()}; check — {sorted(codes)}; build — {outb.strip()}")
        rc, out = quiet(cmd_migrate, [])
        if rc != EXIT_OK or "папок interface нет" not in out:
            problems.append(f"migrate без папок: ждём «папок interface нет» — {out.strip()}")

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

        # подготовка к сессии: ветка state по адресу поверхности, HTML чистой фикстуры с её картой
        state_prep = (root / STATE_PROJECTS / "fx" / "interface" / "clean" / PREP_FILE).resolve()
        for arg in ("fx/clean", "fx.clean"):
            try:
                if resolve_prep(arg, root) != state_prep:
                    problems.append(f"prep-pdf {arg}: ждём prep.yaml ветки state поверхности")
            except UsageError as e:
                problems.append(f"prep-pdf {arg}: {e}")
        try:
            prep, m, map_rel, extra, warn = load_prep(state_prep, root)
            doc = render_prep(prep, m, map_rel, "facilitator", extra)
            if warn or "Карта сейчас" not in doc or "Бланк историй" not in doc or "РИ-3" not in doc:
                problems.append(f"подготовка чистой фикстуры: ждём лист «Карта сейчас» с её историями и бланк без "
                                f"предупреждений — {warn}")
        except PrepError as e:
            problems.append(f"подготовка чистой фикстуры: {e}")

        # статус подготовки (канон слоёв методов §4): черновику — без статуса или «собирается» — участники и вопросы не
        # нужны, у «готова» и «проведена» обязательны они и время; PDF без участников или вопросов не собирается никогда
        shutil.copytree(proj / "interface" / "clean", proj / "interface" / "prep-status")
        ps = root / STATE_PROJECTS / "fx" / "interface" / "prep-status" / PREP_FILE
        ps.parent.mkdir(parents=True)
        full = {**as_dict(load_yaml(FIXTURES / "clean" / PREP_FILE)[0]), "map": "fx.prep-status"}
        bare = {k: v for k, v in full.items() if k not in ("participants", "blocks", "solutions")}
        buyer = [p for p in full["participants"] if p["session_role"] == "заказчик"]
        when = "2026-11-29T14:05:00+03:00"

        def status(state, at=None):
            return {"status": {"state": state, **({"at": at} if at else {})}}

        def prep_items(doc):
            ps.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), encoding="utf-8")
            return [x for x in check_folder(fo("prep-status")) if x.file == PREP_FILE]

        for label, doc, want in (
                ("без статуса", full, {}), ("собирается", {**full, **status("собирается")}, {}),
                ("готова", {**full, **status("готова", when)}, {}),
                ("проведена", {**full, **status("проведена", when)}, {}),
                ("черновик без статуса", bare, {}), ("черновик «собирается»", {**bare, **status("собирается")}, {}),
                ("черновик с пустыми списками", {**bare, "participants": [], "blocks": []}, {}),
                ("черновик, назван только заказчик", {**bare, "participants": buyer}, {"PREP-C01": 1, "PREP-C02": 1})):
            compare(f"статус подготовки, {label}", prep_items(doc), want)
        for label, doc, words in (
                ("готова без at", {**full, **status("готова")}, "status: у статуса «готова» нет времени (at)"),
                ("собирается с at", {**full, **status("собирается", when)},
                 "status: у статуса «собирается» времени (at) не бывает"),
                ("готова, участников нет", {**full, "participants": [], **status("готова", when)},
                 "participants: статус «готова» значит, что с подготовкой идут на встречу"),
                ("проведена без вопросов", {**{k: v for k, v in full.items() if k != "blocks"},
                                            **status("проведена", when)}, "о чём спрашивали, не видно"),
                ("не то слово", {**full, **status("готово", when)}, "status.state: значение \"готово\" не из списка"),
                ("только дата", {**full, **status("готова", when[:10])}, "status.at: «2026-11-29» — не дата и время"),
                ("время без кавычек", {**full, **status("готова", datetime.datetime.fromisoformat(when))},
                 f"status.at: {when} без кавычек читается датой"),
                ("тридцатое февраля", {**full, **status("готова", when.replace("11-29", "02-30"))},
                 "такой даты или времени нет")):
            got = [(x.code, x.severity, x.ref, x.message) for x in prep_items(doc)]
            if [x[:3] for x in got] != [("PREP-SCHEMA", "error", "sim:prep:fx.prep-status")] or words not in got[0][3]:
                problems.append(f"статус подготовки, {label}: ждём одну PREP-SCHEMA со словами «{words}», а вышло "
                                f"{got}")
        for label, doc, want in (
                ("черновик без участников и вопросов", bare, ["participants", "blocks"]),
                ("без статуса, участников нет", {**full, "participants": []}, ["participants"]),
                ("собирается, вопросов нет", {**full, "blocks": [], **status("собирается")}, ["blocks"])):
            prep_items(doc)
            rc_, out_ = quiet(cmd_prep_pdf, str(ps), str(ps.with_suffix(".pdf")), False, root)
            told = [k for k in READY_PART if f"  {k}: нет " in out_]
            if rc_ != EXIT_FINDINGS or "PDF не собран" not in out_ or told != want or ps.with_suffix(".pdf").exists():
                problems.append(f"PDF подготовки, {label}: ждём код 1, нехватку {want} и без файла, а вышло {rc_}: "
                                f"{out_.strip()[:200]}")
        els = as_dict(as_dict(Checker(fo("prep-status")).index().get(MAP_FILE)).get("elements"))
        if "status" not in as_list(as_dict(els.get("sim:prep:fx.prep-status")).get("fields")):
            problems.append("указатель: у подготовки нет поля status")

    # перечни схемы подготовки — те же, что знает утилита
    sch = json.loads((SCHEMAS / "prep.schema.json").read_text(encoding="utf-8"))
    q_fills = sch["properties"]["blocks"]["items"]["properties"]["questions"]["items"]["properties"]["fills"]
    p_props = sch["properties"]["participants"]["items"]["properties"]
    for what, got, want in (("phase", sch["$defs"]["phase"]["enum"], PHASES),
                            ("fills", q_fills["items"]["enum"], FILLS),
                            ("session_role", p_props["session_role"]["enum"], SESSION_ROLE),
                            ("session.kind", sch["properties"]["session"]["properties"]["kind"]["enum"], SESSION_KIND)):
        if set(got) != set(want):
            problems.append(f"prep.schema.json: перечень {what} расходится с утилитой — {sorted(set(got) ^ set(want))}")
    states = as_dict(as_dict(as_dict(sch.get("if")).get("properties")).get("status"))
    states = as_dict(as_dict(states.get("properties")).get("state")).get("enum")
    if list(READY_PART) != as_dict(sch.get("then")).get("required") or list(READY_WHY) != states \
            or any(list(unseen) != states for _, _, unseen in READY_PART.values()):
        problems.append("prep.schema.json: условие статуса расходится с READY_PART и READY_WHY утилиты")
    shared = json.loads((SKILLS / "method-context" / "schemas" / "context.schema.json").read_text(encoding="utf-8"))
    if {sch["$defs"]["at"]["pattern"], shared["$defs"]["at"]["pattern"]} != {ctx.AT.pattern}:
        problems.append("prep.schema.json: образец at не такой, как у файлов общего контекста")

    # примеры: проверка папки с подготовкой и HTML обоих документов подготовки — без печати PDF
    for name, want in as_dict(expected.get("example")).items():
        path = EXAMPLES / name
        if not is_surface_dir(path):
            problems.append(f"пример {name}: нет {show(path)}")
            continue
        compare(f"пример {name}", check_folder(folder_for(path, REPO)), want)
        if not (path / PREP_FILE).is_file():
            problems.append(f"пример {name}: нет prep.yaml")
            continue
        try:
            if resolve_prep(name, REPO) != (path / PREP_FILE).resolve():
                problems.append(f"prep-pdf {name}: ждём prep.yaml примера")
            prep, m, map_rel, extra, warn = load_prep(path / PREP_FILE, REPO)
        except (PrepError, UsageError) as e:
            problems.append(f"подготовка примера {name}: {e}")
            continue
        problems += [f"подготовка примера {name}: {w}" for w in warn]
        docs = {aud: re.sub(r"<style>.*?</style>", "", render_prep(prep, m, map_rel, aud, extra), flags=re.S)
                .replace("­", "") for aud in AUDIENCES}
        for side, keep in (("in", True), ("out", False)):
            for aud, needles in as_dict(as_dict(expected.get("prep")).get(side)).items():
                for needle in as_list(needles):
                    if (needle in docs.get(aud, "")) != keep:
                        problems.append(f"HTML {aud} подготовки примера {name}: {'нет' if keep else 'лишнее'} "
                                        f"«{needle}»")

    lost = sorted(set(RULES) - seen)
    if lost:
        problems.append(f"правила без посева в фикстурах: {', '.join(lost)}")
    rc, out = quiet(cmd_rules, False)
    rows = {line.split("|")[1].strip(): line for line in out.splitlines() if line.startswith("| ")}
    if set(ALL_RULES) - set(rows):
        problems.append("rules: в таблице не все коды реестра")
    listed = {x["code"]: x["act"] for x in json.loads(quiet(cmd_rules, True)[1])}
    odd = sorted(k for k, r in ALL_RULES.items() if listed.get(k) is not r.act
                 or (NO_DECISION in rows.get(k, "")) is not r.act)
    if odd:
        problems.append(f"rules: признак act в таблице, в --json и в реестре расходится — {', '.join(odd)}")
    odd = sorted(k for k, r in RULES.items() if r.act and r.severity == "error")
    if odd:
        problems.append(f"признак act у ошибок лишний, ошибку решением и так не снимают — {', '.join(odd)}")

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
    ap.add_argument("--selftest", action="store_true",
                    help="самопроверка на фикстурах и примерах; PDF не печатает (то же — selftest)")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo", metavar="PATH", help="корень репозитория стратегии (по умолчанию — тот, где лежит скилл)")
    sub = ap.add_subparsers(dest="cmd", metavar="команда")
    p = sub.add_parser("check", parents=[common], help="схема и машинные правила папки поверхности")
    p.add_argument("paths", nargs="*", metavar="ПУТЬ")
    p.add_argument("--json", action="store_true",
                   help="находки списком JSON: surface, file, code, severity, message, item, ref, field")
    p = sub.add_parser("build", parents=[common], help="собрать story-map.md из story-map.yaml и ia.yaml")
    p.add_argument("paths", nargs="*", metavar="ПУТЬ")
    p = sub.add_parser("new", parents=[common], help="завести папку поверхности из заготовок")
    p.add_argument("project", metavar="ПРОЕКТ")
    p.add_argument("surface", metavar="ПОВЕРХНОСТЬ")
    p = sub.add_parser("migrate", parents=[common], help="перевести ia.yaml на текущий формат (ia: 2)")
    p.add_argument("paths", nargs="*", metavar="ПУТЬ")
    p = sub.add_parser("prep-pdf", parents=[common], help="PDF подготовки к сессии из prep.yaml")
    p.add_argument("prep", metavar="ПОДГОТОВКА",
                   help="«<проект>/<поверхность>» или «<проект>.<поверхность>» (prep.yaml в ветке state), путь к "
                        "prep.yaml или его папке, имя примера")
    p.add_argument("--for", dest="audience", choices=AUDIENCES, default="facilitator",
                   help="кому документ: ведущему (по умолчанию — всё, лист «Карта сейчас» и бланк историй) или "
                        "участникам (рассылают заранее: когда, зачем, как записывают шаг, кто, план, что принести)")
    p.add_argument("--out", metavar="PATH", help="куда положить PDF")
    p.add_argument("--html", dest="html", action="store_true",
                   help="сохранить рядом с PDF и HTML, из которого он напечатан")
    p = sub.add_parser("index", parents=[common], help="адреса элементов папки для общего контекста приложения")
    p.add_argument("paths", nargs="*", metavar="ПУТЬ")
    p.add_argument("--json", action="store_true",
                   help="по папке — ключ: путь папки от корня репозитория — и файлу карты: map, status, elements "
                        "{адрес: kind, file, fields, status, owner}")
    p = sub.add_parser("rules", help="реестр машинных правил")
    p.add_argument("--json", action="store_true",
                   help="реестр списком JSON: code, severity, stable_severity, act (true — решением не закрывают), "
                        "rule")
    sub.add_parser("selftest", help="самопроверка на фикстурах и примерах; PDF не печатает")
    return ap


def main(argv=None) -> int:
    ap = parser()
    a = ap.parse_args(argv)
    if a.selftest or a.cmd == "selftest":
        return selftest()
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
        if a.cmd == "migrate":
            return cmd_migrate(resolve_folders(a.paths, repo))
        if a.cmd == "prep-pdf":
            return cmd_prep_pdf(a.prep, a.out, a.html, repo, a.audience)
        if a.cmd == "index":
            return cmd_index(resolve_folders(a.paths, repo), a.json)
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
