#!/usr/bin/env python3
"""hm.py — утилита скилла hypothesis-map-deep-dive: машинная проверка Карты гипотез, сборка её читаемого вида map.md,
заготовка новой карты, выдача номера элемента, PDF подготовки к стратсессии и самопроверка.

Карта — docs/hypothesis-map/<map>/map.yaml по схеме schemas/map.schema.json скилла; рядом — map.md, его собирает build,
и файлы общего контекста приложения — map.comments.yaml, map.changes.yaml, map.marks.yaml, map.findings.yaml
(.claude/rules/method-layers.md §4): их проверяет общий модуль ../../method-context/scripts/context.py, коды CTX-….
Рабочие файлы карты — в .claude/skills/entrypoint/state/hypothesis-map/<map>/: подготовка к встрече prep.yaml по схеме
schemas/prep.schema.json и учёт записей встреч transcripts.yaml по схеме schemas/transcripts.schema.json; сами записи —
в transcripts/. У примера и карты вне docs/hypothesis-map/ они лежат рядом с картой. Коды правил, тяжесть и «чем
грозит» — references/audit-rules.md.

Запуск — Python окружения скилла (ставит scripts/install.sh) и всегда с -I: файлы карт — данные, а не код.
  ~/.cache/hypothesis-map-deep-dive/venv/bin/python -I .claude/skills/hypothesis-map-deep-dive/scripts/hm.py <команда> …

  check [MAP…] [--all] [--json] [--today ДАТА]  схема и машинные правила карты, её рабочие файлы (HM-P…) и файлы общего
                                                контекста рядом с ней; без MAP или с --all — все карты
                                                docs/hypothesis-map/*/map.yaml и реестр проблем бизнеса (HM-S06)
  index [MAP…] [--json]                         адреса элементов карты для общего контекста приложения; --json — по
                                                папкам, ключ — путь папки карты от корня репозитория
  rules [--json]                                реестр правил check: HM-… и общей проверки CTX-… с тяжестью и тем,
                                                какие находки решением не закрывают
  build [MAP…]                                  собрать map.md рядом с map.yaml; без MAP — все карты
  new NAME [--kind КОНТУР] [--goal ТЕКСТ] [--parent КАРТА/НОМЕР]
                                                завести docs/hypothesis-map/<slug>/map.yaml и собрать map.md
  next MAP ВИД                                  следующий номер вида (Г, гипотеза, hypothesis…) с правкой issued
  prep-pdf MAP [--for facilitator|participants] [--out PATH] [--html]
                                                PDF подготовки к стратсессии из prep.yaml (headless Chromium):
                                                ведущему — всё, кто сдал домашку и карта сейчас; участникам —
                                                рассылка заранее; без участников или вопросов PDF не собирается
  selftest, --selftest                          фикстуры scripts/fixtures/ и пример examples/clinic/ на дате из
                                                fixtures/expected.yaml

MAP — slug папки docs/hypothesis-map/<slug>/, путь к папке карты, к map.yaml или к файлу общего контекста рядом с ним;
у prep-pdf — slug папки state/hypothesis-map/<slug>/ оркестратора, путь к prep.yaml или к его папке. Корень
репозитория — --repo, иначе репозиторий, в котором лежит скилл. Соседние карты (map.parent, адреса hm:) — папки рядом с
папкой карты. Дата сверки сроков (HM-R06) — --today, иначе сегодняшняя. Предупреждения и подсказки, которые человек
решил в файле находок карты («принята», «ложная»; audit: hm.py, lens: check), check не показывает и не считает; на
ошибке и на правиле, которое решением не закрывают (rules), решение не действует — рядом CTX-A02.

Коды выхода: 0 — без ошибок (предупреждения и подсказки не мешают); 1 — есть находки error, map.yaml или рабочий файл
карты не читается, читается не строго или не проходит схему (у index указатель такой карты пуст), в подготовке для PDF
нет участников или вопросов, самопроверка нашла расхождения; 2 — ошибка вызова или окружения (нет карты, нет PyYAML и
jsonschema, нет Chromium).
"""
from __future__ import annotations

import argparse
import contextlib
import copy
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
import unicodedata
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
REPO = SKILL.parents[2]
SCHEMAS = SKILL / "schemas"
PREP_ASSETS = HERE / "prep"
FIXTURES = HERE / "fixtures"
EXAMPLES = SKILL / "examples"
DOCS_HM = Path("docs") / "hypothesis-map"
DOCS = Path("docs")
REGISTRY = DOCS / "business" / "business-problem.md"        # реестр проблем бизнеса (HM-S06)
MAP_FILE = "map.yaml"
PREP_FILE = "prep.yaml"
TRANSCRIPTS_FILE, TRANSCRIPTS_DIR = "transcripts.yaml", "transcripts"      # учёт записей встреч и их папка
STATE_HM = Path(".claude") / "skills" / "entrypoint" / "state" / "hypothesis-map"
SKILL_OUT = Path(".claude") / "skills" / "hypothesis-map-deep-dive" / "out"
HM_HOME = Path(os.environ.get("HM_HOME") or (Path.home() / ".cache" / "hypothesis-map-deep-dive"))
VENV_PY = HM_HOME / "venv" / "bin" / "python"
VENVS = (
    VENV_PY,
    *(Path(os.environ[v]).expanduser() / "venv" / "bin" / "python"
      for v in ("METHOD_HOME", "HM_HOME", "XPM_HOME", "SWOT_HOME", "INTERFACE_HOME", "DDD_HOME")
      if os.environ.get(v)),
    *(Path.home() / ".cache" / name / "venv" / "bin" / "python"
      for name in ("method-context", "hypothesis-map-deep-dive", "xpm-deep-dive", "swot-deep-dive",
                   "interface-deep-dive", "design-deep-dive")),
)
EXIT_OK, EXIT_FINDINGS, EXIT_USAGE = 0, 1, 2
EXIT_INDEX_BROKEN = EXIT_FINDINGS   # код index у карты, которая не читается или не проходит схему: указатель пуст,
#                                     причина — в stderr, как у sim.py; другой код — правкой только этой строки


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
    if os.environ.get("HM_NOVENV") != "1":
        seen = set()
        for py in VENVS:
            key = str(py)
            if key in seen:
                continue
            seen.add(key)
            if _venv_ready(py):
                os.environ["HM_NOVENV"] = "1"
                os.execv(str(py), [str(py), "-I", str(Path(__file__).resolve()), *sys.argv[1:]])
    sys.stderr.write("hm.py: нет PyYAML и jsonschema — поставьте окружение: "
                     ".claude/skills/hypothesis-map-deep-dive/scripts/install.sh\n")
    sys.exit(EXIT_USAGE)


_reexec()
import yaml  # noqa: E402
from jsonschema import Draft202012Validator  # noqa: E402

SKILLS = SKILL.parent                                    # .claude/skills
sys.path.insert(0, str(SKILLS / "method-context" / "scripts"))
import context as ctx  # noqa: E402 — файлы общего контекста: одна проверка на четыре утилиты методов

TOOL = "hm.py"                  # audit решения человека по машинной находке в файле находок карты


class UsageError(Exception):
    """Ошибка вызова или окружения — код выхода 2."""


# ------------------------------------------------------------------ правила

@dataclass(frozen=True)
class Rule:
    severity: str       # тяжесть по умолчанию
    other: tuple        # другая тяжесть в случаях, которые правило называет
    checks: str         # что проверяет — коротко
    threat: str         # чем грозит
    fix: str            # как исправить, если находка не говорит точнее
    act: bool = False   # решением не закрывают: находку закрывает действие (канон слоёв методов §4)


ACT = True
RULES = {
    "HM-SCHEMA": Rule("error", (), "map.yaml читается, и строго — без повтора ключа, цикла и бомбы псевдонимов, — и "
                                   "проходит map.schema.json",
                      "остальные проверки, сборка и приложение карту не прочтут",
                      "исправьте поле по подсказке"),
    "HM-S01": Rule("warning", (), "паспорт: Владелец, рамка, контекст; ритм и следующая каденция, когда у веток есть "
                                  "ресурс",
                   "неясно, чья это стратегия и на какой ресурс она рассчитана; без Владельца и каденции карта не "
                   "живёт после сессии",
                   "рамку — из prep.yaml (contour), Владельца — назначить к сессии, ритм — по циклу деятельности", ACT),
    "HM-S02": Rule("error", (), "номер не повторяется и не больше счётчика issued своего вида",
                   "ссылки из карты, соседних карт и методов ведут не туда, а следующий номер выдадут повторно",
                   "новому элементу — следующий номер вида (hm.py next) и тот же номер в счётчик; номер удалённого не "
                   "возвращать"),
    "HM-S03": Rule("error", (), "поля связей ведут на элементы нужного вида; мотив гипотезы — из мотивов её "
                                "субъектов; нет цикла целей; родитель нижней карты есть",
                   "цепочку не собрать и не нарисовать, связь читают неверно",
                   "измените номер или добавьте элемент"),
    "HM-S04": Rule("warning", (), "адреса refs: своя карта, вид адреса hm:, соседняя карта и её элемент, строка слоя "
                                  "стратегии — запись, а не образец шаблона, — и возможность продукта, род "
                                  "«возвращает» вне карточки проверки",
                   "связь между методами рвётся молча — обратную сторону не найдут ни аудит, ни приложение",
                   "измените адрес по строке слоя или номеру", ACT),
    "HM-S05": Rule("warning", (), "списки — по номерам; ряд замеров — по датам, без повтора даты в срезе",
                   "выгрузка теряет постоянный порядок, и git показывает сдвиги вместо правок",
                   "новое — в конец, порядок — по номерам", ACT),
    "HM-S06": Rule("warning", (), "на каждую строку реестра проблем бизнеса ссылается цель какой-нибудь карты, или в "
                                  "строке записано решение не браться — deferred (при прогоне всех карт, когда "
                                  "читается каждая)",
                   "проблема повисла — её не раскрыли в признаки успеха и метрики",
                   "цель под проблему на подходящей карте или решение не браться за неё в этом горизонте — в реестре, "
                   "колонкой deferred", ACT),
    "HM-S07": Rule("warning", (), "у связи refs есть пояснение why",
                   "связь без пояснения не говорит, почему сущности связаны, — по ней не пройти цепочку причин",
                   "допишите why: почему связаны, что что дополняет, откуда идёт; на сессии связь ставят сразу, "
                   "пояснение — после", ACT),
    "HM-S08": Rule("warning", (), "адрес Владельца карты (owner_stakeholder) ведёт в строку "
                                  "docs/business/stakeholder.md с правом «владелец карты гипотез» в колонке rights",
                   "Владелец карты без права распоряжаться ресурсом контура: каденции и решения по веткам не "
                   "держатся — ресурсом распорядится кто-то другой",
                   "право — со слов заказчика: запишите его в строку стейкхолдера (/business-deep-dive) или поставьте "
                   "адрес того, у кого оно есть", ACT),
    "HM-C01": Rule("warning", (), "у цели есть метрики, у миссии — нет",
                   "цель без метрики нечем мерить — успех понимают по-разному",
                   "метрики, которые прямо мерят цель", ACT),
    "HM-C02": Rule("warning", (), "в тексте цели нет числа (эвристика)",
                   "число в цели прячет метрику и путает результат со средством",
                   "число — в метрику, в цели — признак успеха; ошибку эвристики решают «ложная» в файле находок "
                   "карты"),
    "HM-C03": Rule("warning", (), "верхняя цель ссылается на строку реестра проблем бизнеса",
                   "неясно, какую проблему бизнеса решает ветка, и аудит не разложит карту по проблемам",
                   "ссылка на проблему: ref business:business-problem:<slug>, род «служит», в пояснении — какие "
                   "признаки цели закрывают проблему"),
    "HM-C04": Rule("warning", (), "основная метрика: база или блокер, желаемое, единица, направление, отношение; "
                                  "желаемое по направлению; опережающая сигналит о запаздывающей своей цели",
                   "без базы не виден шаг, и «сейчас» двигают задним числом",
                   "база — значение, дата, источник; неизвестна — блокер и задача замера", ACT),
    "HM-C05": Rule("warning", (), "балансирующая: граница или блокер, реакция при нарушении и кто останавливает, "
                                  "частота, порог предупреждения с безопасной стороны",
                   "границу нарушат — и никто не знает, что делать и кто вправе остановить ветку",
                   "оператор и порог, частота, реакция у границы и при нарушении, кто останавливает", ACT),
    "HM-C06": Rule("warning", (), "метрика не бинарная; шкала 1–10 — только в личной и семейной карте (эвристика)",
                   "метрика мерит работу, а не результат: «запущено» не значит «помогло»",
                   "спросите «для чего?» — ответ в метрику, запуск — в задачу"),
    "HM-C07": Rule("warning", (), "у субъекта есть мотивы, у обычного — targets, у негативного — ситуация",
                   "«потому что» гипотез не на что опереть",
                   "боли и желания глазами субъекта; у обычного — на что влияет его поведение, у негативного — что "
                   "он делает против нас", ACT),
    "HM-C08": Rule("warning", (), "у гипотезы «если», «то», «потому что» и «тогда»; у формы «через субъекта» — "
                                  "субъекты и мотивы, у прямой — цель",
                   "гипотезу не прочесть без автора и не проверить, связь с субъектом и целью не видна",
                   "все четыре части; через субъекта — субъект и мотив, на который опирается «потому что»; у прямой — "
                   "цель", ACT),
    "HM-C09": Rule("warning", (), "эффекты — на метрики своей цели, на балансирующие — удержание, на основные — по "
                                  "направлению; число — с основанием; метрика не повторяется",
                   "«тогда» мимо цели нечем оценить",
                   "эффекты — на метрики своей цели, на балансирующие — удержание; число — с охватом, периодом и "
                   "основанием, иначе только направление", ACT),
    "HM-C10": Rule("warning", (), "в текстах нет заглушек вместо значения: «???», TBD, «(уточнить)», текст из одного "
                                  "прочерка",
                   "неизвестное прячется в тексте: его нет ни в статусах, ни в блокерах, и карту читают как знание",
                   "оставьте поле пустым и добавьте блокер с действиями; предложенное агентом — статусом claim, текст "
                   "чистый", ACT),
    "HM-C11": Rule("warning", (), "нет дублей целей, метрик, мотивов одного субъекта, гипотез и задач",
                   "дубль делит связи и ресурс на два элемента, вклад считают дважды",
                   "слейте в один номер, связи — к нему"),
    "HM-C12": Rule("info", ("warning",), "допущения в элементах, полях и пояснениях связей; у цели и метрики и при "
                                         "числе — warning",
                   "предложение агента читают как решение владельца",
                   "спросите владельца: подтвердить (state: подтверждено, кем и когда) или отклонить", ACT),
    "HM-C13": Rule("warning", (), "у блокера есть действия, ответственный и срок",
                   "блокер становится складом неизвестного — его никто не снимет",
                   "что сделать, кто отвечает, к какому сроку", ACT),
    "HM-C14": Rule("info", (), "у субъекта и гипотезы есть сила, у гипотезы — стоимость проверки",
                   "без ярлыков не видно приоритетных веток и «низко висящих фруктов» — ресурс делят по чину",
                   "силу и стоимость — способом, договорённым до сессии (prep.yaml → prioritization)", ACT),
    "HM-C15": Rule("warning", (), "в обычном тексте нет слов неизвестности «уточнить», «предположение» (эвристика); "
                                  "одна находка на поле",
                   "неизвестное может прятаться в тексте, и карту читают как знание",
                   "неизвестное — пустым полем и блокером; слово по делу — решение «ложная» в файле находок"),
    "HM-R01": Rule("warning", (), "у задачи есть гипотеза, иначе — парковка, обязательство или поддержание с "
                                  "основанием, исследование под блокер",
                   "ресурс уходит на работу, которая не ведёт к цели; «коробка» без ветки съедает бюджет",
                   "найдите ветку и гипотезу, иначе — парковка без ресурса", ACT),
    "HM-R02": Rule("warning", (), "задача в работе — по выбранной гипотезе и с исполнителем",
                   "работа идёт без решения о ресурсе",
                   "решение о ресурсе на каденции или пауза задачи", ACT),
    "HM-R03": Rule("warning", (), "карточка проверки у выбранной гипотезы и при сборе данных: база, окно, критерий, "
                                  "владелец вывода; у сбора данных — старт",
                   "итог подгонят под результат: без базы, окна и критерия «сработало» доказывает что угодно",
                   "карточку пишут до старта — база, окно, экспозиция, критерий, владелец вывода; после старта критерий "
                   "не правят, иначе новая версия", ACT),
    "HM-R04": Rule("warning", (), "у итога проверки — вывод, результат, дата и уверенность; уверенность без проверки; "
                                  "возврат в анализ без итога",
                   "итог без вывода не учит — неясно, сработали механизм, исполнение или данные",
                   "что увидели, когда, за счёт чего и с какой уверенностью — словами владельца", ACT),
    "HM-R05": Rule("warning", ("info",), "одно решение на гипотезу, решение не спорит с ресурсом и версией; info — "
                                         "ресурс без решения",
                   "неясно, какое решение в силе и на чём держится ресурс",
                   "в силе одно решение, история решений — в git; ресурс — по решению", ACT),
    "HM-R06": Rule("info", ("warning",), "последний замер балансирующей у порога (info) или за границей (warning); "
                                         "каденция прошла или спутана (warning); срок блокера прошёл (info)",
                   "сигнал к реакции и каденции пропустят",
                   "реакция по паспорту балансирующей; провести каденцию или сдвинуть дату решением Владельца", ACT),
    "HM-R07": Rule("warning", ("info",), "у основной метрики есть эффекты гипотез; info — субъект и мотив без гипотез; "
                                         "метрики и мотивы силы 1 — в HM-R08",
                   "цель без гипотез — фантазия: работе рано стартовать",
                   "добыть гипотезы — волной или поисковым вопросом; неприоритетное оставить на карте, а не удалять"),
    "HM-R08": Rule("warning", (), "к основной метрике и мотиву силы 1 ведёт гипотеза силы 1; гипотез нет совсем — тоже "
                                  "находка",
                   "приоритет висит в воздухе или держится на слабых идеях — сессия не закончена",
                   "найдите сильную гипотезу под приоритетную метрику или мотив либо пересмотрите приоритет", ACT),
    "HM-R09": Rule("info", (), "подсказки по ветке: у выбранной гипотезы нет открытых задач; задача воплощает гипотезу "
                               "до подтверждения проверки",
                   "ресурс выделен, а действий нет; воплощают непроверенное",
                   "задачи проверки или воплощения, решение о ресурсе на каденции; раннее воплощение — записанный "
                   "риск (заметка)"),
    "HM-F01": Rule("warning", (), "map.md собран из текущего map.yaml",
                   "читатель без приложения видит старую карту",
                   "пересоберите map.md; руками его не правят", ACT),
    "HM-P01": Rule("error", (), "prep.yaml и transcripts.yaml читаются, и строго — без повтора ключа, цикла и бомбы "
                                "псевдонимов, — и проходят свои схемы; map — своя карта; без повтора сдачи участника в "
                                "задании и записи встречи в учёте",
                   "приложение не соберёт из файла базу",
                   "исправьте поле по подсказке"),
    "HM-P02": Rule("warning", (), "участники вопросов, домашки и возражений подготовки есть в participants; сдача "
                                  "домашки — от того, кому дано задание",
                   "чьи это вопрос, задание или возражение, не видно ни в PDF, ни в приложении",
                   "измените id или добавьте участника в participants", ACT),
    "HM-P03": Rule("warning", (), "ссылки учёта записей ведут к цели: source — файл ветки или строка material.md, файл "
                                  "ветки назван путём; n — правка журнала; ref — элемент карты, паспорт или "
                                  "подготовка, field — его поле",
                   "по учёту не найти, из какого места записи пришла правка",
                   "измените ссылку по подсказке", ACT),
    "HM-P04": Rule("info", (), "записи встреч разобраны, и каждый файл transcripts/ есть в учёте; без transcripts.yaml "
                               "правило молчит",
                   "сказанное на встрече может не попасть в карту",
                   "разберите запись в карту и поставьте state: разобрана", ACT),
}
ACTS = frozenset(code for code, r in RULES.items() if r.act)   # решением не закрывают — для общей проверки
STABLE_SEVERITY = {"HM-S07": "error", "HM-C12": "warning", "HM-C14": "warning"}   # тяжесть у карты stable
SEV_ORDER = {"error": 0, "warning": 1, "info": 2}
CODE_ORDER = {code: k for k, code in enumerate(RULES)}
SEV_WORD = {"error": "ошибка", "warning": "предупреждение", "info": "к сведению"}
CTX_SEVERITY = {code: r.severity for code, r in ctx.RULES.items()}   # CTX-… — реестр общей проверки (context.py rules)

# ------------------------------------------------------------------ слова

# Значения закрытых списков схем — по-русски, словами автора метода: словарь «значение → слово показа», где слово
# показа — само значение, если не сказано иначе. Латиницей — служебный статус карты (draft, stable) и коды частей
# карты в подготовке (fills): они называют ключи файла карты.


def same(*values) -> dict:
    """Закрытый список, у которого слово показа — само значение."""
    return {v: v for v in values}


KIND_GEN = {"организационный": "организационного", "командный": "командного", "личный": "личного",
            "семейный": "семейного", "общественный": "общественного"}      # контур карты → родительный падеж
KIND = tuple(KIND_GEN)
STATUS = {"draft": "в работе", "stable": "закрыта"}
RHYTHM = {"неделя": "неделя", "месяц": "месяц", "квартал": "квартал", "свой": "свой ритм"}
ROLE = same("основная", "балансирующая")
RELATION = same("запаздывающая", "опережающая")
DIRECTION = {"вверх": "вверх", "вниз": "вниз", "удержание": "держим"}
EFFECT_DIR = {"вверх": "вверх", "вниз": "вниз", "удержание": "удержит"}
AGREEMENT = {"ориентир": "ориентир", "обязательство": "обязательство контура"}
OPS = {"<=": "≤", "<": "<", ">=": "≥", ">": ">", "=": "="}
MOTIVE_KIND = same("боль", "желание")
DECISION_ROLE = {"ЛПР": "ЛПР — решает", "ЛВР": "ЛВР — влияет на решение"}
FORM = same("через субъекта", "прямая")
RESOURCE = same("кандидат", "выбрана", "приостановлена", "закрыта")
VERIFICATION = {"не спроектирована": "не спроектирована", "сбор данных": "сбор данных",
                "подтверждена": "подтверждена в условиях проверки", "опровергнута": "опровергнута",
                "неразличимо": "неразличимо"}
CONFIDENCE = same("не проверена", "слабый сигнал", "несколько свидетельств", "воспроизведена")
EVIDENCE = same("наблюдение", "своя база", "сравнение сегментов", "поэтапное внедрение", "контролируемый опыт")
WORK = same("проверка", "воплощение", "поддержание", "обязательство", "исследование", "кандидат в ставку",
            "без объяснённой ценности", "другой контур")
EXECUTION = same("не начато", "в работе", "завершено", "заблокировано")
NOTE_KIND = same("контекст", "поисковый вопрос", "возражение", "сигнал")
DECISION_WHAT = same("масштабировать", "продолжить", "изменить", "остановить", "отложить")
OCCASION = {"каденция": "каденция", "сигнал": "по сигналу"}
ORIGIN = {"слова": "слова участника", "материал": "из материалов заказчика", "эксперт": "суждение эксперта",
          "агент": "предложил агент"}
SESSION_KIND = same("обучающая встреча", "стратсессия", "каденция")
SESSION_ROLE = {"заказчик": "Заказчик", "владелец": "Владелец карты", "эксперт": "Эксперт",
                "фасилитатор-технолог": "Фасилитатор-технолог", "технолог": "Технолог", "исполнитель": "Исполнитель"}
PRIORITIZATION = {"голосование": "голосование", "расчёт": "расчёт со смыслом", "решает заказчик": "решает заказчик",
                  "решает эксперт": "решает эксперт"}
FORMAT = same("очно", "удалённо")
FILLS = {"contour": "рамка", "goals": "цели", "metrics": "метрики", "balancing": "балансирующие",
         "observations": "замеры", "subjects": "субъекты", "motives": "мотивы", "hypotheses": "гипотезы",
         "effects": "«тогда»", "tasks": "задачи", "checks": "проверки", "priorities": "приоритеты",
         "blockers": "блокеры", "decisions": "решения"}
FIELD_WORD = {"name": "имя", "text": "текст", "contour": "рамка", "context": "контекст", "relation": "отношение",
              "leads": "опережает", "unit": "единица", "direction": "направление", "passport": "паспорт измерения",
              "reaction": "реакция", "kind": "вид", "negative": "негативный", "situation": "ситуация",
              "decision": "ЛПР или ЛВР", "targets": "влияет на", "deflects": "уводит", "form": "форма",
              "if": "если", "then": "то", "because": "потому что", "subjects": "субъекты",
              "motives": "мотивы", "goal": "цель", "effects": "тогда", "downside": "негативный эффект",
              "deadline": "срок",
              "check": "карточка проверки", "work": "тип работы", "reason": "причина", "actions": "действия"}

# номера: буквы кириллицей; двухбуквенные — раньше однобуквенных
ID_RE = re.compile(r"^(БМ|БЛ|ЗМ|ГР|Ц|М|С|Б|Ж|Г|З|Р)-([1-9][0-9]*)$")
PREFIX_ORDER = ("Ц", "М", "БМ", "С", "Б", "Ж", "Г", "З", "БЛ", "ЗМ", "Р", "ГР")
PREFIX_KIND = {"Ц": "goal", "М": "metric", "БМ": "balancing", "С": "subject", "Б": "pain", "Ж": "desire",
               "Г": "hypothesis", "З": "task", "БЛ": "blocker", "ЗМ": "note", "Р": "decision", "ГР": "group"}
KIND_PREFIX = {v: k for k, v in PREFIX_KIND.items()}
ADDR_KIND = {"goal": ("Ц",), "metric": ("М", "БМ"), "subject": ("С",), "motive": ("Б", "Ж"), "hypothesis": ("Г",),
             "task": ("З",), "blocker": ("БЛ",), "note": ("ЗМ",), "decision": ("Р",), "group": ("ГР",)}
ADDR_OF_PREFIX = {p: k for k, ps in ADDR_KIND.items() for p in ps}
GROUP_KIND = {"Ц": "цели", "М": "метрики", "БМ": "метрики", "С": "субъекты", "Б": "мотивы", "Ж": "мотивы",
              "Г": "гипотезы", "З": "задачи"}
# вид → (именительный, родительный); вид цели и субъекта уточняют kind и negative
WORDS = {"goal": ("цель", "цели"), "mission": ("миссия", "миссии"), "metric": ("метрика", "метрики"),
         "balancing": ("балансирующая", "балансирующей"), "subject": ("субъект", "субъекта"),
         "negative": ("негативный субъект", "негативного субъекта"), "pain": ("боль", "боли"),
         "desire": ("желание", "желания"), "hypothesis": ("гипотеза", "гипотезы"), "task": ("задача", "задачи"),
         "blocker": ("блокер", "блокера"), "note": ("заметка", "заметки"), "decision": ("решение", "решения"),
         "group": ("группа", "группы")}
# вид для next: английский ключ issued, буквы номера или слово
KIND_ALIASES = {"цель": "goal", "миссия": "goal", "метрика": "metric", "основная": "metric",
                "балансирующая": "balancing", "субъект": "subject", "боль": "pain", "желание": "desire",
                "гипотеза": "hypothesis", "задача": "task", "блокер": "blocker", "заметка": "note",
                "решение": "decision", "группа": "group"}
LOOKALIKE = str.maketrans({"C": "С", "M": "М", "P": "Р", "E": "Е", "O": "О", "A": "А", "H": "Н", "K": "К", "X": "Х",
                           "T": "Т", "B": "В", "3": "З"})

TRANSLIT = {"а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ж": "zh", "з": "z", "и": "i",
            "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
            "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch", "ъ": "", "ы": "y", "ь": "",
            "э": "e", "ю": "yu", "я": "ya"}
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE = re.compile(r"^[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$")
RECORDING = re.compile(DATE.pattern.removesuffix("$") + r"--[^/\\]+\.md$")   # имя файла записи встречи: дата и тема
MD_HASH = re.compile(r"sha256:([0-9a-f]{64})")
# адреса — по .claude/rules/method-layers.md: hm — код Карты гипотез, у записи слоя стратегии — <слой>:<вид>:<slug>
HM_MAP = re.compile(r"^hm:map:([a-z0-9]+(?:-[a-z0-9]+)*)$")
HM_EL = re.compile(r"^hm:([a-z]+):([a-z0-9]+(?:-[a-z0-9]+)*)/(\S+)$")
PROJECT_ADDR = re.compile(r"^project:capability:([a-z0-9]+(?:-[a-z0-9]+)*)/([a-z0-9]+(?:-[a-z0-9]+)*)/"
                          r"([a-z0-9]+(?:-[a-z0-9]+)*)$")
LAYER_ADDR = re.compile(r"^(business|ajtbd):([a-z][a-z0-9-]*):([a-z0-9]+(?:-[a-z0-9]+)*)$")
STAKEHOLDER_ADDR = re.compile(r"^business:stakeholder:([a-z0-9]+(?:-[a-z0-9]+)*)$")
CELL_BORDER = re.compile(r"(?<!\\)\|")                  # граница ячеек таблицы слоя: «|», но не «\|» внутри ячейки
# строка-образец шаблона слоя — хоть одна ячейка заглушка <что записать>, как у нетронутой строки mission профиля
# бизнеса; ссылка в угловых скобках (<https://…>) — не заглушка, а <уточнить> — заглушка черновика настоящей записи
SAMPLE_CELL = re.compile(r"^<[^<>]+>$")
MD_LINK = re.compile(r"\]\(<?([^)>]+)>?\)")                # [текст](путь) в ячейке таблицы слоя
AUTOLINK = re.compile(r"^<(?:[A-Za-z][A-Za-z0-9+.-]{1,31}:[^\s<>]*|[^\s<>@]+@[^\s<>@]+)>$")
DRAFT_MARK = "<уточнить>"
OWNER_RIGHT = "владелец карты гипотез"                  # право в колонке rights docs/business/stakeholder.md
ADDRESS_FIX = ("адрес метода — <код>:<вид>:<карта>/<id>: hm:<вид>:<карта>/<номер> (буквы номера — кириллица), "
               "xpm:<вид>:<id>, sim:<вид>:<id>, swot:bet:… или swot:factor:…; запись слоя стратегии — "
               "business:<вид>:<slug>, ajtbd:<вид>:<slug>, project:capability:<проект>/<поверхность>/<slug>")

# C02: число в тексте цели — цифра, «%», «₽», «тыс.», «млн», «млрд», «раз»
NUMBER_IN_TEXT = re.compile(r"\d+(?:[.,]\d+)?\s*%?|%|₽|(?<![а-яёa-z])(?:тыс|млн|млрд)\.?(?![а-яёa-z])|"
                            r"(?<![а-яёa-z])раза?(?![а-яёa-z])", re.I)
# C06: бинарная метрика и шкала 1–10 — осторожная эвристика, лучше пропустить, чем шуметь
BINARY_UNITS = {"да/нет", "да / нет", "да-нет", "да или нет", "есть/нет", "есть / нет", "запущено", "внедрено",
                "есть", "сделано", "бинарная", "0/1", "1/0"}
BINARY_NAME = re.compile(r"(?:^|[^а-яё])(?:да/нет|да или нет|запущен[аоы]?|внедрен[аоы]?|сделан[аоы]?)(?:$|[^а-яё])|"
                         r"^есть ли(?:$|[^а-яё])")
SCALE_10 = re.compile(r"(?:из|по)\s*10(?!\d)|(?<!\d)1\s*[–—-]\s*10(?!\d)|от\s*1\s*до\s*10(?!\d)|десятибалльн|"
                      r"10-балльн")
# C10 — заглушки вместо значения (MARKERS, LONE_MARKS), C15 — слова неизвестности в обычном тексте (WORD_MARKER)
MARKERS = (re.compile(r"\?{2,}"), re.compile(r"(?<![a-z])(?:tbd|todo|tbc)(?![a-z])", re.I),
           re.compile(r"\(\s*(?:допущение|предположение|уточнить|под вопросом)\s*\)", re.I))
WORD_MARKER = re.compile(r"(?<![а-яё])(?:уточнить|предположение)(?![а-яё])", re.I)
LONE_MARKS = {"—", "–", "-", "?", "…", "..."}


# ------------------------------------------------------------------ данные

def as_list(x):
    return x if isinstance(x, list) else []


def as_dict(x):
    return x if isinstance(x, dict) else {}


def txt(x) -> str:
    return " ".join(x.split()) if isinstance(x, str) else ""


def sid(x):
    """Номер или id как строка: число из YAML без кавычек приводится к строке (схема его всё равно отметит)."""
    if x is None or isinstance(x, bool):
        return None
    if isinstance(x, (str, int, float)):
        return str(x)
    return None


def ids(x) -> list[str]:
    """Номера из списка: строки, без повторов, в порядке файла."""
    return list(dict.fromkeys(i for i in (sid(v) for v in as_list(x)) if i))


def texts(x) -> list[str]:
    return [txt(t) for t in as_list(x) if txt(t)]


def empty(x) -> bool:
    if isinstance(x, list):
        return not texts(x)
    return not txt(x)


def is_num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def is_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def is_date(x) -> bool:
    return isinstance(x, str) and bool(DATE.match(x))


def parse_id(x):
    """→ (буквы, число) или None."""
    mt = ID_RE.match(x) if isinstance(x, str) else None
    return (mt.group(1), int(mt.group(2))) if mt else None


def plural(n, one, few, many):
    k = abs(n) % 100
    if 10 < k < 20:
        return many
    k %= 10
    return one if k == 1 else few if 2 <= k <= 4 else many


def short(s, n=60):
    s = txt(s).strip("«»\"' ")
    return s if len(s) <= n else s[: n - 1].rstrip(" ,.;:—-") + "…"


def norm(s) -> str:
    """Текст для сравнения дублей: регистр, ё, пробелы и знаки не различаются."""
    return re.sub(r"[^0-9a-zа-я]+", " ", txt(s).lower().replace("ё", "е")).strip()


def fmt_num(v) -> str:
    if not is_num(v):
        return str(v)
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).replace(".", ",")


def with_unit(v, unit) -> str:
    u = txt(unit)
    return f"{fmt_num(v)} {u}" if u else fmt_num(v)


def shift_words(v, unit) -> str:
    """Величина сдвига: у доли — в процентных пунктах."""
    return f"{fmt_num(v)} п.п." if txt(unit) == "%" else with_unit(v, unit)


def jd(x) -> str:
    return json.dumps(x, ensure_ascii=False, default=str)


def quoted(xs) -> str:
    return ", ".join(f"«{x}»" for x in xs)


def nfc(s: str) -> str:
    """Имя файла для сравнения: тема записи бывает кириллицей, а «й» и «ё» macOS хранит двумя знаками (NFD)."""
    return unicodedata.normalize("NFC", s)


class _Loader(yaml.SafeLoader):
    """SafeLoader без неявных дат и чисел по основанию 60: «2026-11-17», «2026-11-27T18:30:00+03:00» и «41:10» без
    кавычек остаются строками — так их и ждут схемы. YAML 1.1 читает «41:10» числом 2470, и подсказка «возьмите в
    кавычки» назвала бы уже его. Остальные числа читаются как у SafeLoader."""


YAML_TAG = "tag:yaml.org,2002:"
NO_COLON = "(?!.*:)"            # двоеточие в числе YAML 1.1 — только запись по основанию 60
_Loader.yaml_implicit_resolvers = {
    k: [(tag, re.compile(NO_COLON + rx.pattern, rx.flags) if tag in (YAML_TAG + "int", YAML_TAG + "float") else rx)
        for tag, rx in v if tag != YAML_TAG + "timestamp"]
    for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}


def yaml_load(text: str):
    return yaml.load(text, Loader=_Loader)  # noqa: S506 — SafeLoader без дат и чисел по основанию 60


def load_yaml(path: Path):
    """→ (данные, None) или (None, что не так словами)."""
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return None, "не в UTF-8 — пересохраните файл в UTF-8"
    except OSError as e:
        return None, f"не читается: {e.strerror or e}"
    try:
        return yaml_load(text), None
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        where = f" (строка {mark.line + 1}, столбец {mark.column + 1})" if mark is not None else ""
        problem = getattr(e, "problem", None) or str(e).splitlines()[0]
        return None, f"не читается как YAML{where}: {problem}"
    except (ArithmeticError, AttributeError, LookupError, TypeError, ValueError) as e:
        return None, f"не читается как YAML: значение с тегом !! не строится ({type(e).__name__})"
    except RecursionError:
        return None, "не читается как YAML: вложенность глубже, чем можно разобрать"


def loose_yaml(src: Path | str) -> list[tuple]:
    """Чем файл, прочитанный load_yaml, или его текст — карта, подготовка, учёт записей — читается не строго: повтор
    ключа (YAML молча берёт последнее значение, элементы и поля теряются), цикл и бомба псевдонимов; слияние <<
    разрешено. Разбор и слова («что не так — чем грозит: как исправить») — общего модуля (его README, «Строгое чтение
    своих файлов»), а его данные не нужны: дату без кавычек он строит датой и на дате вне календаря файл не читает —
    форму даты проверяет схема. → [(что не так, чем грозит, как исправить)]."""
    try:
        errors = ctx.parse_yaml(src if isinstance(src, str) else src.read_text(encoding="utf-8"), merge=True)[1]
    except yaml.YAMLError:
        return []
    out = []
    for e in errors:
        what, _, tail = e.partition(" — ")
        threat, _, fix = tail.rpartition(": ")
        out.append((what, threat or None, fix or None))
    return out


def load_own(path: Path):
    """load_yaml своего файла там, где по нему собирают, печатают, выдают номер или сверяют с ним другую карту: читается
    не строго (loose_yaml) — тоже «не читается», иначе потерянного никто не заметит."""
    data, err = load_yaml(path)
    loose = [] if err else loose_yaml(path)
    return (None, "читается не строго: " + "; ".join(what for what, _, _ in loose)) if loose else (data, err)


def _canon(x):
    if isinstance(x, dict):
        return {str(k): _canon(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_canon(v) for v in x]
    return x


def source_hash(data) -> str:
    """Хэш содержимого map.yaml: разобранный YAML без комментариев и форматирования."""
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


def index_key(folder: Path, repo: Path | None = None) -> str:
    """Ключ папки карты в указателе по папкам (index --json) — по правилу общей проверки (context.py, folder_key):
    путь от корня репозитория в POSIX; корень — --repo (repo), без него — репозиторий, где лежит скилл (REPO); у
    папки вне корня — её абсолютный путь. Текущая папка, ближайший .git и хвост пути ключа не дают: иначе ключ
    разойдётся с модулем и слияние не узнает папку. Так же — sim.py index --json."""
    f, root = Path(folder).resolve(), Path(repo or REPO).resolve()
    return f.relative_to(root).as_posix() if f.is_relative_to(root) else f.as_posix()


def is_sample_cell(cell: str) -> bool:
    """Ячейка строки-образца шаблона: заглушка <что записать>; ссылка <https://…> и заглушка черновика <уточнить> —
    не образец."""
    return bool(SAMPLE_CELL.match(cell)) and not AUTOLINK.match(cell) and cell != DRAFT_MARK


def layer_table(path: Path) -> tuple[list[dict], set]:
    """Строки таблиц слоя стратегии, у которых первая колонка — slug, и slug строк-образцов шаблона среди них:
    (строки — колонка → ячейка без бэктиков по краям, образцы). Заготовка `<slug>` не в счёт; slug повторился — в счёт
    первая строка; «\\|» внутри ячейки — не граница. Образец — строка шаблона, у которой хоть одна ячейка — заглушка
    <…>, как у нетронутой строки mission профиля бизнеса: записью она не считается."""
    out, samples, seen, head = [], set(), set(), None
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return out, samples
    for line in lines:
        s = line.strip()
        if not s.startswith("|"):
            head = None
            continue
        cells = [c.strip() for c in CELL_BORDER.split(s.strip().removeprefix("|").removesuffix("|"))]
        if cells and cells[0].lower() == "slug":
            head = [c.lower() for c in cells]
            continue
        if head and cells:
            v = cells[0].strip("`").strip()
            if SLUG.match(v) and v not in seen:
                seen.add(v)
                row = {k: c.strip("`").strip() for k, c in zip(head, cells)}
                row["slug"] = v
                out.append(row)
                if any(is_sample_cell(c) for c in row.values()):
                    samples.add(v)
    return out, samples


def layer_rows(path: Path) -> list[dict]:
    """Строки таблиц слоя стратегии, у которых первая колонка — slug (`layer_table`), с образцами шаблона."""
    return layer_table(path)[0]


def rights_of(cell) -> set:
    """Права строки стейкхолдера (колонка rights): значения в бэктиках — [`вкладываем`, `владелец карты гипотез`] —
    или через запятую; «—» — прав нет. Слова — без регистра и знаков (norm)."""
    s = txt(cell)
    vals = re.findall(r"`([^`]+)`", s) or re.split(r"[,;]", s.strip("[] "))
    return {norm(v) for v in vals if norm(v)}


def deferred_decision(value) -> bool:
    """В строке реестра проблем записано решение не браться (`deferred`): не пусто, не прочерк и не заготовка
    в угловых скобках — `<уточнить>` значит, что решение ещё не спросили."""
    s = txt(value).strip("`").strip()
    return bool(s) and s not in LONE_MARKS and not (s.startswith("<") and s.endswith(">"))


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


TYPE_WANT = {"string": "строка", "integer": "целое число", "number": "число", "boolean": "да/нет (true/false)",
             "array": "список", "object": "словарь"}


def type_word(x) -> str:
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


def id_prefixes(pattern: str):
    """Буквы номера из шаблона схемы: «^(М|БМ)-[1-9]…» → ['М', 'БМ']; не номер — None."""
    mt = re.match(r"^\^\(?([А-ЯЁ|]+)\)?-\[1-9\]", pattern)
    return mt.group(1).split("|") if mt else None


AT_HINT = "по RFC 3339 с часовым поясом, строкой в кавычках: \"2026-11-27T18:30:00+03:00\""
WHERE_HINT = ("место — как в docs/business/material.md, строкой в кавычках: \"[14:32]\", \"[1:05:10]\", \"стр. 12\" "
              "или \"слайд 7\"")
# значения учёта записей не по образцу: ключ → (что не так, как исправить)
TRANSCRIPT_HINT = {
    "source": ("не запись встречи", "путь в ветке карты — transcripts/<YYYY-MM-DD>--<тема>.md, а если файла в ней "
                                    "нет — адрес материала business:material:<slug>"),
    "where": ("не место в записи", WHERE_HINT),
    "ref": ("не адрес элемента", "адрес элемента — hm:<вид>:<карта>/<номер>, карты целиком — hm:map:<карта>, "
                                 "подготовки — hm:prep:<карта>"),
    "field": ("не поле элемента", "поле — ключ первого уровня по схеме: then, text, status")}


def pattern_message(pattern: str, inst, path) -> tuple[str, str]:
    s = str(inst)
    if path[:1] == ["transcripts"] and path[-1] in TRANSCRIPT_HINT:
        what, fix = TRANSCRIPT_HINT[path[-1]]
        return f"«{s}» — {what}", fix
    if "hm:map:" in pattern:
        return f"«{s}» — не адрес", ADDRESS_FIX
    if pattern == ctx.AT.pattern:
        return f"«{s}» — не дата и время с часовым поясом", f"время — {AT_HINT}"
    if "[0-9]{4}" in pattern:
        return f"«{s}» — не дата", "дата — строка YYYY-MM-DD, например \"2026-11-29\""
    if pattern.startswith("^https?"):
        return f"«{s}» — не ссылка", "ссылка на задачу в трекере начинается с http:// или https://"
    alts = id_prefixes(pattern)
    if alts:
        cand = s.strip().upper()
        head, sep, tail = cand.partition("-")
        cand = head.translate(LOOKALIKE) + sep + tail
        if cand != s and re.match(pattern, cand):
            return f"«{s}» — в номере не те буквы", f"буквы номера — кириллица: «{cand}»"
        if path[:1] == ["metrics"] and path[-1:] == ["id"]:
            return (f"«{s}» — не номер метрики этой роли",
                    "у основной метрики (role: основная) номер М-N, у балансирующей (role: балансирующая) — БМ-N: "
                    "исправьте номер или роль")
        if "motives" in path and path[-1:] == ["id"]:
            return (f"«{s}» — не номер мотива этого вида",
                    "у боли (kind: боль) номер Б-N, у желания (kind: желание) — Ж-N: исправьте номер или вид")
        want = " или ".join(f"{a}-N" for a in alts)
        return f"«{s}» — не номер нужного вида", f"здесь номер {want}: буквы кириллицей, дефис и число без нуля впереди"
    if pattern.startswith("^business:stakeholder:"):
        return (f"«{s}» — не адрес стейкхолдера",
                "нужен адрес строки docs/business/stakeholder.md: business:stakeholder:<slug>, slug — латиница в "
                "нижнем регистре, цифры и дефисы")
    if pattern.startswith("^[a-z0-9]"):
        return f"«{s}» — не slug", "латиница в нижнем регистре, цифры и дефисы (kebab-case)"
    if "А-Я" in pattern:
        return f"«{s}» — не id", "буквы, цифры, точка, дефис и подчёркивание; начало — буква или цифра"
    return f"«{s}» не по форме", "исправьте по схеме"


def not_message(path, inst) -> tuple[str, str]:
    """Поле не своего вида: граница у основной метрики, база у балансирующей, субъекты у прямой, цель у субъектной,
    время у статуса «собирается»."""
    d = as_dict(inst)
    if path == ["status"]:
        return ("у статуса «собирается» времени (at) не бывает",
                "уберите at или поставьте «готова» или «проведена»")
    if path[:1] == ["metrics"]:
        if d.get("role") == "основная":
            bad = [k for k in ("bound", "reaction") if k in d]
            return (f"у основной метрики не бывает полей {quoted(bad)}",
                    "граница и реакция — у балансирующей (role: балансирующая, номер БМ-N): уберите поля или смените "
                    "роль и номер")
        if d.get("role") == "балансирующая":
            bad = [k for k in ("base", "target", "direction") if k in d]
            return (f"у балансирующей не бывает полей {quoted(bad)}",
                    "база, желаемое и направление — у основной метрики; у балансирующей — граница (bound) и реакция "
                    "(reaction)")
    if path[:1] == ["hypotheses"]:
        if d.get("form") == "прямая":
            bad = [k for k in ("subjects", "motives") if k in d]
            return (f"у прямой гипотезы не бывает полей {quoted(bad)}",
                    "прямая бьёт в цель через процесс или систему без чужого выбора: уберите субъектов и мотивы и "
                    "назовите цель (goal) — или смените форму на «через субъекта»")
        if d.get("form") == "через субъекта":
            return ("у гипотезы через субъекта не бывает поля «goal»",
                    "цель видна через субъектов и эффекты: уберите goal или смените форму на «прямая»")
    return "поле не своего вида", "уберите его по схеме"


def place_message(v, place: dict) -> tuple[str, str]:
    """Место в учёте записей — единственное, у чего в схемах есть oneOf, anyOf и dependentRequired: ровно одно из n и
    ref, хотя бы одно из where и quote, field — только при ref."""
    if v == "anyOf":
        return ("у места нет ни where, ни quote",
                f"добавьте where или quote — цитату до ~10 слов; {WHERE_HINT}")
    if v == "dependentRequired":
        return ("у места есть field, а ref нет",
                "уберите field: элемент и поле называет сама правка n" if "n" in place else
                "добавьте ref — адрес элемента, чьё это поле")
    if "n" in place:
        return ("у места есть и n, и ref",
                "оставьте одно: n — номер правки в журнале карты, ref — адрес элемента, когда журнала нет")
    return ("у места нет ни n, ни ref",
            "добавьте n — номер правки в журнале карты, а когда журнала нет, ref — адрес элемента")


def required_name(e) -> str:
    mt = re.search(r"'(.+?)' is a required property", e.message)
    return mt.group(1) if mt else "?"


# условие в корне prep.schema.json (then): у «готова» и «проведена» есть участники и вопросы.
# Ключ → (чего нет, что добавить); статус → (что он значит, чего без этого ключа не видно)
READY_PART = {"participants": ("участников", "добавьте участников"), "blocks": ("вопросов", "добавьте блок вопросов")}
READY_WHY = {"готова": ("с подготовкой идут на встречу", {"participants": "кого звать", "blocks": "о чём спрашивать"}),
             "проведена": ("встреча прошла", {"participants": "кто на ней был", "blocks": "о чём спрашивали"})}


def ready_error(e, prep):
    """Ошибка условия в корне prep.schema.json → (путь, (что не так, как исправить))."""
    key = required_name(e) if e.validator == "required" else e.absolute_path[0]
    state = prep["status"]["state"]
    (none, add), (means, unseen) = READY_PART[key], READY_WHY[state]
    return [key], (f"статус «{state}» значит, что {means}, а {none} в подготовке нет: {unseen[key]}, не видно",
                   f"{add} или верните статус «собирается» — без at")


def schema_message(e, path) -> tuple[str, str]:
    """Ошибка схемы словами: (что не так, как исправить)."""
    v, inst = e.validator, e.instance
    if "propertyNames" in list(e.absolute_schema_path):
        allowed = ", ".join(str(x) for x in as_list(e.validator_value)) if v == "enum" else ""
        return (f"поле «{inst}» в claims — не поле этого элемента",
                f"статус ставят полям: {allowed}" if allowed else "уберите его")
    if v == "required":
        name = required_name(e)
        if name == "negative" and path[:1] == ["subjects"]:
            return ("у субъекта со списком deflects нет negative: true",
                    "уводит наших субъектов только негативный субъект: поставьте negative: true или уберите deflects")
        if name == "at" and path == ["status"]:
            return (f"у статуса «{as_dict(inst).get('state')}» нет времени (at)",
                    f"добавьте at — когда статус поставили, {AT_HINT}")
        return f"нет обязательного поля «{name}»", "допишите его"
    if v == "additionalProperties":
        tail = e.message.split("(", 1)[1] if "(" in e.message else ""
        extra = ", ".join(f"«{x}»" for x in re.findall(r"'([^']+)'", tail))
        return f"лишнее поле {extra}", "в схеме такого нет: уберите его или назовите по схеме"
    if v == "enum":
        allowed = ", ".join(str(x) for x in e.validator_value)
        return f"значение {jd(inst)} не из списка", f"возьмите одно из: {allowed}"
    if v == "const":
        if "check" in path and "refs" in path:
            return ("в карточке проверки род связи — только «возвращает»",
                    "итог проверки возвращают в анализ: rel: возвращает; другие связи — в refs самой гипотезы")
        if path[:1] == ["subjects"] and path[-1:] == ["negative"]:
            return ("у субъекта со списком deflects negative не true",
                    "уводит наших субъектов только негативный субъект: поставьте negative: true или уберите deflects")
        return f"здесь должно быть {jd(e.validator_value)}, а стоит {jd(inst)}", "поставьте значение из схемы"
    if v in ("oneOf", "anyOf", "dependentRequired") and isinstance(inst, dict):
        return place_message(v, inst)
    if v in ("type", "oneOf"):              # oneOf у места, которое не словарь: слова — как у ошибки типа рядом
        want = e.validator_value if v == "type" else "object"
        if path[:1] == ["transcripts"] and path[-1] == "where":
            bare = f"[{', '.join(map(str, inst))}]" if isinstance(inst, list) else ""   # [14:32] YAML читает списком
            if re.search(e.schema["pattern"], bare):
                return f"место {bare} без кавычек прочитано списком", f"возьмите его в кавычки — \"{bare}\""
            return f"здесь нужна строка, а стоит «{type_word(inst)}»", WHERE_HINT
        if want in ("number", "integer") and isinstance(inst, str) and re.fullmatch(r"\s*-?\d+,\d+\s*", inst):
            return f"«{inst}» — строка, а нужно число", f"дробную часть отделяют точкой: {inst.strip().replace(',', '.')}"
        if want == "string" and is_num(inst):
            return f"значение {inst} — число, а нужна строка", f"возьмите в кавычки — \"{inst}\""
        return f"здесь нужен тип «{TYPE_WANT.get(want, want)}», а стоит «{type_word(inst)}»", "исправьте значение"
    if v == "minLength":
        return "пустая строка", "напишите текст или уберите поле"
    if v == "minItems" and path == ["transcripts"]:
        return "список записей пуст", "добавьте запись или удалите файл: пустого учёта не бывает"
    if v == "minItems":
        return ("список пуст" if not inst else f"в списке меньше {e.validator_value}",
                f"нужно хотя бы {e.validator_value}")
    if v == "uniqueItems":
        return "в списке повторы", "оставьте по одному"
    if v in ("minimum", "maximum"):
        if path and path[-1] in ("weight", "cost"):
            return (f"значение {inst} вне шкалы 1–3",
                    "сила (weight): 1 — сильнее, 3 — слабее; стоимость проверки (cost): 1 — дорого, 3 — дёшево")
        if v == "minimum":
            return f"значение {inst} меньше {e.validator_value}", f"поставьте не меньше {e.validator_value}"
        return f"значение {inst} больше {e.validator_value}", f"поставьте не больше {e.validator_value}"
    if v == "exclusiveMinimum":
        return (f"значение {inst} не больше нуля",
                "change — величина сдвига без знака, а куда — в direction: вверх, вниз или удержание")
    if v == "pattern":
        return pattern_message(str(e.validator_value), inst, path)
    if v == "not":
        return not_message(path, inst)
    return e.message, "исправьте по схеме"


def by_path(errs: list) -> list:
    return sorted(errs, key=lambda x: [str(p) for p in x[0]])


def schema_errors(kind: str, data, ready=True):
    """→ [(путь, (что не так, как исправить))] по схеме kind (map · prep · transcripts). У времени подготовки — ещё
    календарь: вид at держит схема, а день, которого в календаре нет, находит общий модуль. ready=False — без условия
    «у „готова“ и „проведена“ есть участники и вопросы»: в PDF они нужны при любом статусе, их нехватку называет
    prep_gaps."""
    out = []
    for e in validator(kind).iter_errors(data):
        path = list(e.absolute_path)
        if kind != "prep" or list(e.absolute_schema_path)[:1] != ["then"]:
            out.append((path, schema_message(e, path)))
        elif ready:
            out.append(ready_error(e, data))
    out = by_path(out)
    for path, _ in ctx.bad_times(data) if kind == "prep" else ():
        at = data
        for key in path:
            at = at[key]
        out.append((path, (f"«{at}» — такой даты в календаре нет", "измените дату в at")))
    return out


def prep_gaps(prep: dict) -> list[tuple]:
    """Чего подготовке не хватает для PDF при любом статусе — участников и блоков вопросов: то же условие схемы, что у
    «готова» и «проведена» (then). → [(путь, (что не так, как исправить))]."""
    full = validator("prep")
    return [(list(e.absolute_path), schema_message(e, list(e.absolute_path)))
            for e in full.evolve(schema=full.schema["then"]).iter_errors(prep)]


# ------------------------------------------------------------------ подготовка

def prep_people(prep: dict) -> list[tuple]:
    """Сверка участников подготовки — одна на check (HM-P02) и prep-pdf: те, кому вопросы и домашка и чьи возражения,
    есть в participants, а сдача — от того, кому дано задание. → [(ключ корня, что не так, чем грозит, как
    исправить)]; чем грозит и как исправить — None, когда хватает слов правила."""
    people = {sid(p.get("id")): p for p in map(as_dict, as_list(prep.get("participants")))}
    out = []

    def who(i):
        name = txt(as_dict(people.get(i)).get("name")) or txt(as_dict(people.get(i)).get("role"))
        return f"«{i}» ({name})" if name else f"«{i}»"

    def known(field, label, xs):
        out.extend((field, f"{label}: участника «{i}» нет в participants", None, None)
                   for i in ids(xs) if i not in people)

    for k, b in enumerate(map(as_dict, as_list(prep.get("blocks"))), 1):
        known("blocks", f"блок {k} «{short(b.get('title'))}»", b.get("for"))
    for k, h in enumerate(map(as_dict, as_list(prep.get("homework"))), 1):
        label, given = f"задание {k} домашки «{short(h.get('text'))}»", ids(h.get("for"))
        known("homework", label, given)
        for i in ids([as_dict(x).get("from") for x in as_list(h.get("submitted"))]):
            if i not in given:
                out.append(("homework", f"{label}: отмечена сдача участника {who(i)}, а задание дано другим: "
                                        f"{', '.join(map(who, given)) or 'в for никого нет'}",
                            "кто сдал, а кто молчит, не видно, а тишина в домашке — риск подготовки",
                            "перенесите отметку к заданию этого участника, измените from или добавьте участника в for"))
    for o in map(as_dict, as_list(prep.get("objections"))):
        known("objections", f"возражение «{short(o.get('text'))}»", [o.get("from")])
    return out


# ------------------------------------------------------------------ модель карты

LISTS = ("goals", "metrics", "subjects", "hypotheses", "tasks", "blockers", "notes", "groups", "decisions")


class Model:
    """Карта, приведённая к безопасной форме: правила и сборка не падают на битых данных."""

    def __init__(self, data):
        d = as_dict(data)
        self.data = d
        self.passport = as_dict(d.get("map"))
        self.issued = as_dict(d.get("issued"))
        for key in LISTS:
            setattr(self, key, [x for x in as_list(d.get(key)) if isinstance(x, dict)])
        self.motives = [(s, mo) for s in self.subjects for mo in as_list(s.get("motives")) if isinstance(mo, dict)]
        self.all = []                   # все элементы в порядке файла, мотивы — следом за субъектом
        for g in self.goals + self.metrics:
            self.all.append(g)
        for s in self.subjects:
            self.all.append(s)
            self.all += [mo for mo in as_list(s.get("motives")) if isinstance(mo, dict)]
        for key in ("hypotheses", "tasks", "blockers", "notes", "groups", "decisions"):
            self.all += getattr(self, key)
        self.el, self.order, self.owner = {}, {}, {}
        for k, e in enumerate(self.all):
            i = sid(e.get("id"))
            if i is not None and i not in self.el:
                self.el[i], self.order[i] = e, k
        for s, mo in self.motives:
            i = sid(mo.get("id"))
            if i and i not in self.owner:
                self.owner[i] = sid(s.get("id"))
        # связи — по номерам
        self.metrics_of, self.hyps_on_metric, self.hyps_on_subject, self.hyps_on_motive = {}, {}, {}, {}
        self.tasks_of, self.blockers_on, self.notes_on, self.decisions_on = {}, {}, {}, {}
        for x in self.metrics:
            self.metrics_of.setdefault(sid(x.get("goal")), []).append(x)
        for h in self.hypotheses:
            for mid in ids([as_dict(e).get("metric") for e in as_list(h.get("effects"))]):
                self.hyps_on_metric.setdefault(mid, []).append(h)
            for i in ids(h.get("subjects")):
                self.hyps_on_subject.setdefault(i, []).append(h)
            for i in ids(h.get("motives")):
                self.hyps_on_motive.setdefault(i, []).append(h)
        for t in self.tasks:
            for i in ids(t.get("hypotheses")):
                self.tasks_of.setdefault(i, []).append(t)
        for b in self.blockers:
            for i in ids(b.get("about")):
                self.blockers_on.setdefault(i, []).append(b)
        for n in self.notes:
            about = ids(n.get("about"))
            for i in about or [None]:
                self.notes_on.setdefault(i, []).append(n)
        for x in self.decisions:
            self.decisions_on.setdefault(sid(x.get("about")), []).append(x)

    # --- слова

    def kind(self, i) -> str | None:
        p = parse_id(i)
        if not p:
            return None
        k = PREFIX_KIND[p[0]]
        e = as_dict(self.el.get(i))
        if k == "goal" and e.get("kind") == "миссия":
            return "mission"
        if k == "subject" and e.get("negative") is True:
            return "negative"
        return k

    def label(self, i) -> str:
        e = as_dict(self.el.get(i))
        k = PREFIX_KIND.get((parse_id(i) or ("",))[0])
        if k == "goal":
            return txt(e.get("name")) or short(e.get("text"), 48)
        if k in ("metric", "balancing", "subject", "group"):
            return short(e.get("name"), 60)
        if k in ("pain", "desire"):
            return short(e.get("text"), 48)
        if k == "hypothesis":
            return txt(e.get("name")) or short(e.get("then") or e.get("if"), 48).rstrip(" ,;:")
        if k == "task":
            return short(e.get("text"), 48)
        return ""

    def who(self, i, case: int = 0) -> str:
        """Элемент словами: «гипотеза Г-1 «Обратный звонок»»; case 1 — родительный падеж."""
        if i is None:
            return "элемент без номера"
        w = WORDS.get(self.kind(i) or "", ("элемент", "элемента"))[case]
        lab = self.label(i)
        return f"{w} {i} «{lab}»" if lab else f"{w} {i}"

    def tag(self, i) -> str:
        """Элемент коротко, без вида: «Г-1 «Обратный звонок»»."""
        lab = self.label(i)
        return f"{i} «{lab}»" if lab else str(i)

    # --- связи

    def motive_ids(self, s) -> list[str]:
        return [i for i in (sid(mo.get("id")) for mo in as_list(as_dict(s).get("motives")) if isinstance(mo, dict))
                if i]

    def goal_of(self, i) -> str | None:
        """Цель элемента: цель — сама, метрика — её goal."""
        p = parse_id(i)
        if not p:
            return None
        if p[0] == "Ц":
            return i if i in self.el else None
        if p[0] in ("М", "БМ"):
            g = sid(as_dict(self.el.get(i)).get("goal"))
            return g if g in self.el else None
        return None

    def subject_goals(self, s, seen=None) -> list[str]:
        """Цели, которые двигает поведение субъекта: по targets; у негативного без targets — цели тех, кого он уводит."""
        s = as_dict(s)
        out = []
        for t in ids(s.get("targets")):
            g = self.goal_of(t)
            if g and g not in out:
                out.append(g)
        if not out and s.get("negative") is True:
            seen = set() if seen is None else seen
            seen.add(sid(s.get("id")))
            for o in ids(s.get("deflects")):
                if o not in seen and o in self.el:
                    out += [g for g in self.subject_goals(self.el[o], seen) if g not in out]
        return out

    def hyp_goals(self, h) -> list[str]:
        if h.get("form") == "прямая":
            g = sid(h.get("goal"))
            return [g] if g in self.el else []
        out = []
        for i in ids(h.get("subjects")):
            for g in self.subject_goals(self.el.get(i)):
                if g not in out:
                    out.append(g)
        return out

    def refs(self):
        """→ [(номер элемента или None — паспорт, 'refs' | 'check', ссылка)] в порядке файла."""
        out = [(None, "refs", r) for r in as_list(self.passport.get("refs")) if isinstance(r, dict)]
        for e in self.all:
            i = sid(e.get("id"))
            out += [(i, "refs", r) for r in as_list(e.get("refs")) if isinstance(r, dict)]
            if e in self.hypotheses:
                out += [(i, "check", r) for r in as_list(as_dict(e.get("check")).get("refs")) if isinstance(r, dict)]
        return out

    def claims(self):
        """→ [(номер или None, о чём словами, claim, 'element' | 'field' | 'ref', поле claims, поле элемента)] в
        порядке файла. Поле элемента — ключ первого уровня, о котором статус (поле field записей общего контекста):
        у статуса элемента целиком — None, у пояснения связи — refs, у связи карточки проверки — check."""
        out = []
        p = self.passport
        for f, c in as_dict(p.get("claims")).items():
            out.append((None, f"поле «{FIELD_WORD.get(f, f)}» ({f})", c, "field", f, f))
        for r in as_list(p.get("refs")):
            if isinstance(r, dict) and "claim" in r:
                out.append((None, f"пояснение связи с {txt(r.get('ref'))}", r["claim"], "ref", None, "refs"))
        for e in self.all:
            i = sid(e.get("id"))
            if "claim" in e:
                out.append((i, "формулировка", e["claim"], "element", None, None))
            for f, c in as_dict(e.get("claims")).items():
                out.append((i, f"поле «{FIELD_WORD.get(f, f)}» ({f})", c, "field", f, f))
            rs = [("refs", r) for r in as_list(e.get("refs"))]
            if e in self.hypotheses:
                rs += [("check", r) for r in as_list(as_dict(e.get("check")).get("refs"))]
            for key, r in rs:
                if isinstance(r, dict) and "claim" in r:
                    out.append((i, f"пояснение связи с {txt(r.get('ref'))}", r["claim"], "ref", None, key))
        return out

    def text_fields(self):
        """→ [(номер или None, поле словами, текст, искать ли слова неизвестности, поле элемента)] — тексты для HM-C10
        и HM-C15; поле элемента — ключ первого уровня схемы, в котором текст. Слова «уточнить» и «предположение»
        (HM-C15) законны в причине и действиях блокера и в тексте задачи."""
        out = []

        def put(i, label, val, key, words=True):
            if isinstance(val, list):
                for v in val:
                    if isinstance(v, str):
                        out.append((i, label, v, words, key))
            elif isinstance(val, str):
                out.append((i, label, val, words, key))

        def refs(i, rs, key="refs"):
            for r in as_list(rs):
                put(i, f"пояснение связи с {txt(as_dict(r).get('ref'))}", as_dict(r).get("why"), key)

        p = self.passport
        c = as_dict(p.get("contour"))
        for key, label in (("name", "название"), ("owner", "Владелец"), ("context", "контекст"), ("authors", "авторы")):
            put(None, label, p.get(key), key)
        for key in ("decides", "horizon", "resource", "boundary"):
            put(None, f"рамка ({key})", c.get(key), "contour")
        put(None, "пояснение каденции", as_dict(p.get("cadence")).get("note"), "cadence")
        refs(None, p.get("refs"))
        for g in self.goals:
            i = sid(g.get("id"))
            put(i, "имя", g.get("name"), "name")
            put(i, "текст", g.get("text"), "text")
            refs(i, g.get("refs"))
        for x in self.metrics:
            i = sid(x.get("id"))
            for key, label in (("name", "имя"), ("unit", "единица"), ("basis", "основание")):
                put(i, label, x.get(key), key)
            put(i, "источник базы", as_dict(x.get("base")).get("source"), "base")
            for key, val in as_dict(x.get("passport")).items():
                put(i, f"паспорт ({key})", val, "passport")
            for key in ("warn", "breach", "stop"):
                put(i, f"реакция ({key})", as_dict(x.get("reaction")).get(key), "reaction")
            for o in as_list(x.get("observations")):
                for key in ("source", "segment", "quality"):
                    put(i, f"замер ({key})", as_dict(o).get(key), "observations")
            refs(i, x.get("refs"))
        for s in self.subjects:
            i = sid(s.get("id"))
            put(i, "имя", s.get("name"), "name")
            put(i, "ситуация", s.get("situation"), "situation")
            refs(i, s.get("refs"))
            for mo in as_list(s.get("motives")):
                j = sid(as_dict(mo).get("id"))
                put(j, "текст", as_dict(mo).get("text"), "text")
                refs(j, as_dict(mo).get("refs"))
        for h in self.hypotheses:
            i = sid(h.get("id"))
            for key, label in (("name", "имя"), ("if", "«если»"), ("then", "«то»"), ("because", "«потому что»"),
                               ("downside", "негативный эффект"), ("apply_cost", "цена применения"),
                               ("conclusion", "вывод")):
                put(i, label, h.get(key), key)
            for e in as_list(h.get("effects")):
                for key, label in (("reach", "охват"), ("period", "период"), ("basis", "основание")):
                    put(i, f"«тогда» ({label})", as_dict(e).get(key), "effects")
            ch = as_dict(h.get("check"))
            for key in ("base", "min_effect", "window", "exposure", "criterion", "alternatives", "budget", "owner",
                        "result"):
                put(i, f"карточка проверки ({key})", ch.get(key), "check")
            refs(i, ch.get("refs"), "check")
            refs(i, h.get("refs"))
        for t in self.tasks:
            i = sid(t.get("id"))
            put(i, "текст", t.get("text"), "text", words=False)
            for key, label in (("basis", "основание"), ("executor", "исполнитель"), ("spend", "расход")):
                put(i, label, t.get(key), key)
            refs(i, t.get("refs"))
        for b in self.blockers:
            i = sid(b.get("id"))
            put(i, "причина", b.get("reason"), "reason", words=False)
            put(i, "действия", b.get("actions"), "actions", words=False)
            put(i, "ответственный", b.get("owner"), "owner")
        for n in self.notes:
            put(sid(n.get("id")), "текст", n.get("text"), "text")
        for g in self.groups:
            put(sid(g.get("id")), "имя", g.get("name"), "name")
        for x in self.decisions:
            put(sid(x.get("id")), "основание", x.get("basis"), "basis")
            put(sid(x.get("id")), "кто решил", x.get("by"), "by")
        return out


def find_placeholder(text: str) -> str | None:
    """Заглушка вместо значения (HM-C10): текст из одного прочерка, «?» или многоточия; «???», TBD, TODO, TBC;
    «(допущение)», «(предположение)», «(уточнить)», «(под вопросом)». Нет её — None."""
    s = text.strip()
    if s in LONE_MARKS:
        return s
    for rx in MARKERS:
        mt = rx.search(s)
        if mt:
            return mt.group(0)
    return None


def bal_zone(value, bound: dict, warn_at) -> str:
    """Где замер балансирующей: 'ok', 'warn' — у порога предупреждения, 'breach' — за границей."""
    op, lim = bound.get("op"), bound.get("value")
    if not (is_num(value) and is_num(lim)) or op not in OPS:
        return "ok"
    breach = {"<=": value > lim, "<": value >= lim, ">=": value < lim, ">": value <= lim, "=": value != lim}[op]
    if breach:
        return "breach"
    if is_num(warn_at) and op in ("<=", "<") and value >= warn_at:
        return "warn"
    if is_num(warn_at) and op in (">=", ">") and value <= warn_at:
        return "warn"
    return "ok"


# ------------------------------------------------------------------ check

@dataclass
class Finding:
    map: str | None
    code: str
    severity: str
    element: str | None
    message: str
    what: str
    threat: str
    fix: str
    ref: str | None = None      # адрес элемента по канону слоёв методов (§1, §4) — ключ решения в файле находок
    field: str | None = None    # поле первого уровня по ключу схемы, когда находка о нём одном
    file: str = MAP_FILE        # файл находки: карта, её рабочий файл, файл общего контекста, реестр проблем бизнеса
    item: str | None = None     # запись файла общего контекста: «ветка 3», «правка 5», «метка …», «находка …»


def make_finding(slug, code, what, element=None, fix=None, threat=None, severity=None, ref=None, field=None,
                 file=MAP_FILE) -> Finding:
    rule = RULES[code]
    threat, fix = threat or rule.threat, fix or rule.fix
    return Finding(slug, code, severity or rule.severity, element, f"{what} — {threat}; исправить: {fix}", what,
                   threat, fix, ref, field, file)


def ctx_finding(slug, f) -> Finding:
    """Находка общей проверки файлов общего контекста (context.Finding) в форме находок утилиты: что нарушено, чем
    грозит и как исправить — одной строкой модуля в message и what, файл и запись — в file и item."""
    return Finding(slug, f.code, f.severity, None, f.message, f.message, "", "", file=f.file, item=f.item)


_FIELDS = {}


def schema_fields(kind: str) -> list[str]:
    """Поля первого уровня элемента по схеме слоя (поле field записей общего контекста): у карты целиком — поля
    паспорта, у подготовки — ключи корня prep.yaml, у элемента — свойства его определения в map.schema.json."""
    if kind not in _FIELDS:
        if kind == "prep":
            props = validator("prep").schema.get("properties", {})
        else:
            props = validator("map").schema.get("$defs", {}).get("passport" if kind == "map" else kind, {})\
                .get("properties", {})
        _FIELDS[kind] = list(props)
    return _FIELDS[kind]


class Checker:
    def __init__(self, path: Path, repo: Path, today: str):
        self.path, self.repo, self.today = path, repo, today
        self.slug = path.parent.name
        self.items: list[Finding] = []
        self._seen = set()
        self.data, self.yaml_error = load_yaml(path)
        self.loose = [] if self.yaml_error else loose_yaml(path)
        self.m = Model(None if self.loose else self.data)
        self.under = (repo / DOCS_HM / self.slug / "map.yaml").resolve() == path.resolve()
        self.arg = self.slug if self.under else show(path.parent, repo)      # как назвать карту в подсказках
        self.map_ref = f"hm:map:{self.slug}" if SLUG.match(self.slug) else None   # адрес карты (method-layers §1)
        self.prep_ref = f"hm:prep:{self.slug}" if self.map_ref else None          # адрес её подготовки
        self._siblings, self._layers = {}, {}
        self._broken = None

    # --- служебное

    def add(self, code, what, element=None, fix=None, threat=None, severity=None, field=None, whole=True):
        """Находка правила. element — номер элемента, None — карта целиком (паспорт); field — поле первого уровня по
        ключу схемы, когда находка о нём одном; whole=False — находка без элемента и не о карте целиком (запись
        без номера): адреса у неё нет."""
        self.put(code, what, element, fix, threat, severity,
                 self.ref_of(element) if element is not None or whole else None, field, MAP_FILE)

    def add_work(self, file, code, what, fix=None, threat=None, field=None):
        """Находка о рабочем файле карты: у подготовки адрес — hm:prep:<карта>, field — ключ корня файла; учёт
        записей — не элемент, поэтому его находки — о карте целиком и без поля."""
        ref, field = (self.prep_ref, field) if file == PREP_FILE else (self.map_ref, None)
        self.put(code, what, None, fix, threat, None, ref, field, file)

    def put(self, code, what, element, fix, threat, severity, ref, field, file):
        key = (code, what, element, file)
        if key not in self._seen:
            self._seen.add(key)
            self.items.append(make_finding(self.slug, code, what, element, fix, threat, severity, ref,
                                           field if ref else None, file))

    def ref_of(self, element) -> str | None:
        """Адрес элемента находки (канон слоёв методов §1, §4): карта целиком — hm:map:<карта>, элемент —
        hm:<вид>:<карта>/<номер>; номер не по форме или имя карты не slug — адреса нет."""
        if self.map_ref is None:
            return None
        if element is None:
            return self.map_ref
        p = parse_id(element)
        return f"hm:{ADDR_OF_PREFIX[p[0]]}:{self.slug}/{element}" if p else None

    def branch(self) -> Path:
        """Папка рабочих файлов карты — подготовки, учёта записей и самих записей: ветка state карты, у примера и
        карты вне docs/hypothesis-map/ — папка карты."""
        return self.repo / STATE_HM / self.slug if self.under else self.path.parent

    def prep_path(self) -> Path | None:
        """Подготовка к сессии этой карты: prep.yaml в папке её рабочих файлов."""
        p = self.branch() / PREP_FILE
        return p if p.is_file() else None

    def recordings(self) -> list[str]:
        """Имена файлов записей встреч в transcripts/ (nfc) по порядку; скрытые — не записи."""
        folder = self.branch() / TRANSCRIPTS_DIR
        return sorted(nfc(p.name) for p in folder.glob("*.md") if p.is_file() and not p.name.startswith(".")) \
            if folder.is_dir() else []

    def severity(self, code) -> str:
        """Тяжесть правила у этой карты: у закрытой (stable) часть правил строже — STABLE_SEVERITY."""
        stable = self.m.passport.get("status") == "stable"
        return (STABLE_SEVERITY.get(code) if stable else None) or RULES[code].severity

    def links(self) -> list[str]:
        """Записи, на которые карта ссылается (links индекса общего контекста): адреса refs, адрес Владельца карты,
        верхняя карта и её элемент из map.parent."""
        m, out = self.m, set()
        for _, _, r in m.refs():
            out.add(txt(r.get("ref")))
        out.add(txt(m.passport.get("owner_stakeholder")))
        par = as_dict(m.passport.get("parent"))
        pmap, pel = sid(par.get("map")), sid(par.get("element"))
        if pmap and SLUG.match(pmap):
            out.add(f"hm:map:{pmap}")
            p = parse_id(pel)
            if p:
                out.add(f"hm:{ADDR_OF_PREFIX[p[0]]}:{pmap}/{pel}")
        return sorted(a for a in out if ctx.ADDRESS.match(a))

    def index(self) -> dict:
        """Указатель адресов карты для общей проверки файлов общего контекста (канон слоёв методов §4):
        {map.yaml: {map, status, elements, links}}. Статус закрытия — у карты целиком: у элементов Карты гипотез его
        нет, поэтому открытая метка мешает закрыть только карту. У элемента — вид и поля первого уровня по схеме;
        подготовка (hm:prep:<карта>) — у карты, её ветки и правки идут в файлы карты. Без имени карты (имя папки не
        slug) указатель пуст; пуст он и у карты, которая не читается строго или не проходит схему (broken), как у
        sim.py: по неполному указателю общая проверка приняла бы записи живых элементов за записи удалённых, а слияние
        находок убрало бы решения человека."""
        if self.map_ref is None or self.broken():
            return {}
        m = self.m
        status = m.passport.get("status") if m.passport.get("status") in STATUS else "draft"
        els = {self.map_ref: {"kind": "map", "fields": schema_fields("map"), "status": status}}
        for e in m.all:
            i = sid(e.get("id"))
            p = parse_id(i)
            if p:
                kind = ADDR_OF_PREFIX[p[0]]
                els.setdefault(f"hm:{kind}:{self.slug}/{i}", {"kind": kind, "fields": schema_fields(kind)})
        if self.prep_path():
            els[self.prep_ref] = {"kind": "prep", "fields": schema_fields("prep")}
        return {self.path.name: {"map": self.map_ref, "status": status, "elements": els, "links": self.links()}}

    def broken(self) -> str | None:
        """Почему указатель адресов карты вышел бы неполным: map.yaml не читается, читается не строго (loose_yaml),
        пуст, не словарь или не проходит схему map.schema.json; карта цела — None."""
        if self._broken is None:
            self._broken = (f"map.yaml {self.yaml_error}" if self.yaml_error else
                            "map.yaml читается не строго: " + "; ".join(x[0] for x in self.loose) if self.loose else
                            "map.yaml пуст или не словарь" if not isinstance(self.data, dict) else
                            "map.yaml не проходит схему map.schema.json" if schema_errors("map", self.data) else "")
        return self._broken or None

    def order_key(self, f: Finding):
        """Порядок вывода: тяжесть, находки карты впереди находок других файлов, элементы — по файлу."""
        return (SEV_ORDER[f.severity], f.file != self.path.name, self.m.order.get(f.element, -1),
                CODE_ORDER.get(f.code, 99))

    def with_context(self, items: list[Finding]) -> tuple[list[Finding], int]:
        """Решения человека по машинным находкам и общая проверка файлов общего контекста рядом с картой (канон слоёв
        методов §4): предупреждения и подсказки, решённые «принята» или «ложная» в файле находок карты (audit: hm.py,
        lens: check), не показываются и не считаются; на ошибке и на правиле с признаком act (ACTS) решение не
        действует — рядом с находкой CTX-A02. → (находки, сколько решённых не показано)."""
        kept, extra = ctx.apply_decisions(items, self.path, TOOL, acts=ACTS)
        hidden = len(items) - len(kept)
        unread = {self.path.name} if self.yaml_error or self.loose else ()     # ошибку чтения карты назвал run
        found = ctx.check_folder(self.path.parent, self.index() or None, reported=unread)
        kept += [ctx_finding(self.slug, f) for f in found + extra]
        return sorted(kept, key=self.order_key), hidden

    def sibling(self, slug) -> Path:
        return self.path.parent.parent / slug

    def sibling_ids(self, slug) -> tuple[bool, set | None]:
        """Соседняя карта: есть ли её файл и её номера. Не читается, читается не строго или пуста — номеров не понять
        (None), и с ними не сверяют: причину называет её собственная проверка."""
        if slug not in self._siblings:
            p = self.sibling(slug) / MAP_FILE
            data = load_own(p)[0] if p.is_file() else None
            self._siblings[slug] = p.is_file(), set(Model(data).el) if isinstance(data, dict) else None
        return self._siblings[slug]

    def layer(self, f: Path) -> tuple[dict, set]:
        """Строки файла слоя стратегии: ({slug: строка}, slug строк-образцов шаблона)."""
        if f not in self._layers:
            rows, samples = layer_table(f)
            self._layers[f] = ({r["slug"]: r for r in rows}, samples)
        return self._layers[f]

    def sorted_items(self):
        return sorted(self.items, key=self.order_key)

    def run(self) -> list[Finding]:
        self.work()                 # рабочие файлы приложение читает отдельно: сломанная карта их не заслоняет
        if self.yaml_error:
            self.add("HM-SCHEMA", f"map.yaml {self.yaml_error}", fix="исправьте синтаксис YAML")
            return self.sorted_items()
        for what, threat, fix in self.loose:
            self.add("HM-SCHEMA", what, fix=fix, threat=threat)
        if self.loose:              # по остатку карты правила дали бы ложные находки: ссылки в пустоту, пустые ветки
            return self.sorted_items()
        if not isinstance(self.data, dict):
            self.add("HM-SCHEMA", "map.yaml пуст или не словарь",
                     fix="нужна карта по схеме map.schema.json — заготовка: hm.py new «название карты»")
            return self.sorted_items()
        self.schema()
        for rule in (self.s01, self.s02, self.s03, self.s04, self.s05, self.s08, self.c01, self.c02, self.c03,
                     self.c04, self.c05, self.c06, self.c07, self.c08, self.c09, self.c10, self.c11, self.c12, self.c13,
                     self.c14, self.c15, self.r01, self.r02, self.r03, self.r04, self.r05, self.r06, self.r07, self.r08,
                     self.r09, self.f01):
            rule()
        return self.sorted_items()

    def element_at(self, path):
        if len(path) >= 2 and path[0] in LISTS and isinstance(path[1], int):
            items = as_list(self.data.get(path[0]))
            if path[1] < len(items):
                x = as_dict(items[path[1]])
                if path[0] == "subjects" and len(path) >= 4 and path[2] == "motives" and isinstance(path[3], int):
                    mos = as_list(x.get("motives"))
                    if path[3] < len(mos) and sid(as_dict(mos[path[3]]).get("id")):
                        return sid(as_dict(mos[path[3]]).get("id"))
                return sid(x.get("id"))
        return None

    @staticmethod
    def field_at(path, el):
        """Поле первого уровня элемента по пути ошибки схемы: у мотива — ключ после его номера в списке, у паспорта —
        ключ после map; запись списка без номера или ключ корня файла — без поля."""
        if el is None:
            return path[1] if path[:1] == ["map"] and len(path) > 1 and isinstance(path[1], str) else None
        k = 4 if (parse_id(el) or ("",))[0] in ("Б", "Ж") else 2
        return path[k] if len(path) > k and isinstance(path[k], str) else None

    def schema(self):
        for path, (what, fix) in schema_errors("map", self.data):
            el = self.element_at(path)
            where = f"{self.m.who(el)}, поле {fmt_path(path)}" if el and parse_id(el) else fmt_path(path)
            self.add("HM-SCHEMA", f"{where}: {what}", element=el, fix=fix, field=self.field_at(path, el),
                     whole=path[:1] == ["map"])

    # --- S: паспорт, номера, ссылки, порядок

    def s01(self):
        p = self.m.passport
        c = as_dict(p.get("contour"))
        fields = (
            ("owner", "Владелец карты", p.get("owner"),
             "без Владельца карта не живёт после сессии: некому держать бюджет, целостность и каденции",
             "назначьте Владельца к сессии — роль и имя"),
            ("contour.decides", "чья стратегия и кто решает", c.get("decides"), "неясно, чья это стратегия",
             "запишите, чья стратегия и кто решает о цели и ресурсе — из prep.yaml (contour.decides)"),
            ("contour.horizon", "горизонт", c.get("horizon"), "неясно, на какой срок рассчитаны цель и прогноз",
             "запишите горизонт — из prep.yaml (contour.horizon)"),
            ("contour.resource", "ресурс контура", c.get("resource"), "неясно, на какой ресурс рассчитана стратегия",
             "запишите людей, деньги и время контура — из prep.yaml (contour.resource)"),
            ("contour.boundary", "граница", c.get("boundary"), "неясно, что карта не меняет, — спорят о лишнем",
             "запишите, что вне карты, — из prep.yaml (contour.boundary)"),
            ("context", "контекст", p.get("context"),
             "читатель, который не был на сессиях, не поймёт, о каком бизнесе карта и что болит",
             "два-три предложения: бизнес, как сейчас, что болит"),
        )
        for key, label, val, threat, fix in fields:
            if empty(val):
                self.add("HM-S01", f"паспорт: не заполнено поле «{label}» ({key})", threat=threat, fix=fix,
                         field=key.split(".")[0])
        if any(h.get("resource") in ("выбрана", "приостановлена") for h in self.m.hypotheses):
            cad = as_dict(p.get("cadence"))
            threat = "у веток есть ресурс, а сверки с реальностью не назначено — карта не живёт после сессии"
            if cad.get("rhythm") not in RHYTHM:
                self.add("HM-S01", "паспорт: не задан ритм каденции (cadence.rhythm)", threat=threat,
                         fix="ритм — по циклу деятельности: обычно квартал, личная карта — месяц, быстрая динамика — "
                             "неделя", field="cadence")
            if not txt(cad.get("next")):
                self.add("HM-S01", "паспорт: не назначена следующая каденция (cadence.next)", threat=threat,
                         fix="дата следующей сверки — решение Владельца карты", field="cadence")

    def s02(self):
        m = self.m
        cnt = Counter(i for i in (sid(e.get("id")) for e in m.all) if i)
        for i, c in cnt.items():
            if c > 1:
                self.add("HM-S02", f"номер {i} повторяется в карте {c} {plural(c, 'раз', 'раза', 'раз')}", element=i,
                         fix=f"второму элементу — следующий номер вида (hm.py next {self.arg} …), связи — к нужному "
                             "номеру", field="id")
        top = {}
        for i in cnt:
            p = parse_id(i)
            if p:
                top[p[0]] = max(top.get(p[0], 0), p[1])
        for prefix in PREFIX_ORDER:
            if prefix not in top:
                continue
            n, key = top[prefix], PREFIX_KIND[prefix]
            have = m.issued.get(key)
            if is_int(have) and n <= have:
                continue
            what = (f"номера {prefix}-… доходят до {prefix}-{n}, а в issued нет счётчика {key}" if not is_int(have)
                    else f"номера {prefix}-… доходят до {prefix}-{n}, а счётчик issued.{key} — {have}")
            self.add("HM-S02", what, element=f"{prefix}-{n}" if f"{prefix}-{n}" in m.el else None,
                     fix=f"поставьте issued.{key}: {n}; новый номер выдаёт hm.py next {self.arg} {key}")

    def s03(self):
        m = self.m

        def check(owner, field, ref):
            if ref is None or ref in m.el or not parse_id(ref):
                return
            key = re.search(r"\(([a-z_]+)", field)           # поле связи — в скобках: «эффект «тогда» (effects.metric)»
            self.add("HM-S03", f"{m.who(owner)}: {field} ведёт на {ref} — такого элемента в карте нет", element=owner,
                     field=key.group(1) if key else None)

        for x in m.metrics:
            i = sid(x.get("id"))
            check(i, "цель метрики (goal)", sid(x.get("goal")))
            for r in ids(x.get("leads")):
                check(i, "итог опережающей (leads)", r)
        for g in m.goals:
            check(sid(g.get("id")), "родитель (parent)", sid(g.get("parent")))
        for s in m.subjects:
            i = sid(s.get("id"))
            for r in ids(s.get("targets")):
                check(i, "влияние (targets)", r)
            for r in ids(s.get("deflects")):
                check(i, "кого уводит (deflects)", r)
        for h in m.hypotheses:
            i = sid(h.get("id"))
            for r in ids(h.get("subjects")):
                check(i, "субъект (subjects)", r)
            for r in ids(h.get("motives")):
                check(i, "мотив (motives)", r)
            check(i, "цель прямой (goal)", sid(h.get("goal")))
            for e in as_list(h.get("effects")):
                check(i, "эффект «тогда» (effects.metric)", sid(as_dict(e).get("metric")))
            check(i, "метрика карточки проверки (check.metric)", sid(as_dict(h.get("check")).get("metric")))
            subs = ids(h.get("subjects"))
            own = {mo for s_ in subs for mo in m.motive_ids(m.el.get(s_))}
            for r in ids(h.get("motives")):
                if r in m.el and r not in own:
                    holder = m.owner.get(r)
                    self.add("HM-S03", f"{m.who(i)}: мотив {r} — мотив {('субъекта ' + holder) if holder else '?'}, а "
                                       f"не её субъектов ({', '.join(subs) or 'субъектов нет'})", element=i,
                             fix="опирайтесь на мотивы своих субъектов: добавьте субъекта в subjects или измените "
                                 "мотив", field="motives")
        for t in m.tasks:
            i = sid(t.get("id"))
            for r in ids(t.get("hypotheses")):
                check(i, "гипотеза (hypotheses)", r)
            check(i, "блокер (blocker)", sid(t.get("blocker")))
        for x in m.blockers + m.notes:
            for r in ids(x.get("about")):
                check(sid(x.get("id")), "запись о (about)", r)
        for x in m.decisions:
            check(sid(x.get("id")), "ветка решения (about)", sid(x.get("about")))
        for g in m.groups:
            i = sid(g.get("id"))
            kinds = []
            for r in ids(g.get("members")):
                check(i, "член группы (members)", r)
                p = parse_id(r)
                if p and r in m.el and GROUP_KIND.get(p[0]) not in kinds:
                    kinds.append(GROUP_KIND.get(p[0]))
            if len(kinds) > 1:
                self.add("HM-S03", f"{m.who(i)}: в группе элементы разных видов — {', '.join(kinds)}", element=i,
                         fix="группа — набор одного вида: разделите её по видам", field="members")
        # цикл целей по parent
        parent = {sid(g.get("id")): sid(g.get("parent")) for g in m.goals if sid(g.get("id"))}
        reported = set()
        for start in parent:
            seen, cur = [], start
            while cur in parent and cur not in seen:
                seen.append(cur)
                cur = parent[cur]
            if cur in seen:
                cyc = seen[seen.index(cur):]
                if frozenset(cyc) not in reported:
                    reported.add(frozenset(cyc))
                    self.add("HM-S03", f"цели {' → '.join(cyc + [cur])}: цикл по parent", element=cyc[0],
                             fix="ближняя цель ссылается на дальнюю или миссию, а не наоборот: разорвите цикл",
                             field="parent")
        # родитель нижней карты
        par = as_dict(m.passport.get("parent"))
        pmap, pel = sid(par.get("map")), sid(par.get("element"))
        if pmap and SLUG.match(pmap):
            if pmap == self.slug:
                self.add("HM-S03", "паспорт: карта названа родителем самой себе (map.parent.map)",
                         fix="родитель — задача или гипотеза верхней карты, другой папки docs/hypothesis-map/",
                         field="parent")
                return
            there, other = self.sibling_ids(pmap)
            if not there:
                self.add("HM-S03", f"паспорт: верхней карты {pmap} нет — нет файла "
                                   f"{show(self.sibling(pmap) / 'map.yaml', self.repo)}",
                         fix="измените map.parent.map или добавьте верхнюю карту (hm.py new)", field="parent")
            elif other is not None and pel and parse_id(pel) and pel not in other:
                self.add("HM-S03", f"паспорт: в верхней карте {pmap} нет {pel} — родителя этой карты (map.parent)",
                         fix="родитель — задача или гипотеза верхней карты: измените map.parent.element",
                         field="parent")

    def s04(self):
        m = self.m
        for owner, where, r in m.refs():
            addr, rel = txt(r.get("ref")), r.get("rel")
            whom = m.who(owner) if owner else "паспорт"
            if not txt(r.get("why")):
                stable = m.passport.get("status") == "stable"
                self.add("HM-S07", f"{whom}: у связи с {addr or '?'} нет пояснения (why)", element=owner,
                         severity=self.severity("HM-S07"),
                         threat=RULES["HM-S07"].threat + (", а карта уже закрыта (stable)" if stable else ""),
                         field=where)
            if rel == "возвращает" and where != "check":
                self.add("HM-S04", f"{whom}: связь с {addr} родом «возвращает» — вне карточки проверки",
                         element=owner,
                         fix="возврат итога — в check.refs гипотезы; у элемента — другой род: источник, раскрывает, "
                             "соответствует, служит, проверяет, воплощает", field=where)
            mm, me = HM_MAP.match(addr), HM_EL.match(addr)
            if mm or me:
                slug = mm.group(1) if mm else me.group(2)
                if slug == self.slug:
                    self.add("HM-S04", f"{whom}: адрес {addr} ведёт в эту же карту — внутренняя связь записана "
                                       "ссылкой", element=owner,
                             fix="связь внутри карты — полем нижнего элемента (goal, targets, subjects, motives, "
                                 "effects, hypotheses), а не refs", field=where)
                    continue
                if me:
                    p = parse_id(me.group(3))
                    if p and p[0] not in ADDR_KIND.get(me.group(1), ()):
                        self.add("HM-S04", f"{whom}: в адресе {addr} вид «{me.group(1)}» не совпадает с номером "
                                           f"{me.group(3)}", element=owner,
                                 fix=f"вид — по буквам номера: у {p[0]}-… это «{ADDR_OF_PREFIX[p[0]]}»", field=where)
                        continue
                there, other = self.sibling_ids(slug)
                if not there:
                    self.add("HM-S04", f"{whom}: адрес {addr} ведёт в карту {slug}, которой нет", element=owner,
                             fix="измените slug карты в адресе или добавьте карту", field=where)
                elif other is not None and me and parse_id(me.group(3)) and me.group(3) not in other:
                    self.add("HM-S04", f"{whom}: в карте {slug} нет {me.group(3)} — адрес {addr} ведёт в пустоту",
                             element=owner, fix="измените номер в адресе", field=where)
                continue
            ml = LAYER_ADDR.match(addr)
            if ml and self.under:
                layer, kind, slug = ml.groups()
                folder = self.repo / DOCS / layer
                f = folder / f"{kind}.md"
                if not folder.is_dir():
                    continue
                if not f.is_file():
                    self.add("HM-S04", f"{whom}: в адресе {addr} вид «{kind}» — в слое docs/{layer}/ нет файла "
                                       f"{kind}.md", element=owner,
                             fix="вид — имя файла слоя: business-problem, profile, current-metric, material, "
                                 "stakeholder, segment, job, segment-problem", field=where)
                else:
                    self.row_finding("HM-S04", whom, addr, f, f"docs/{layer}/{kind}.md", slug, owner, where,
                                     "измените slug по строке слоя или добавьте строку его исполнителем")
                continue
            mp = PROJECT_ADDR.match(addr)
            if mp and self.under and (self.repo / DOCS / "projects").is_dir():
                project, surface, slug = mp.groups()
                folder = self.repo / DOCS / "projects" / project
                f = folder / "capability" / f"{surface}.md"
                if not folder.is_dir():
                    self.add("HM-S04", f"{whom}: адрес {addr} ведёт в проект {project}, которого нет в docs/projects/",
                             element=owner, field=where,
                             fix="измените slug проекта в адресе или добавьте проект (/project-deep-dive)")
                elif not f.is_file():
                    self.add("HM-S04", f"{whom}: у проекта {project} нет возможностей поверхности {surface} — нет файла "
                                       f"docs/projects/{project}/capability/{surface}.md", element=owner,
                             fix="поверхность — из реестра surface.md проекта: измените адрес", field=where)
                else:
                    self.row_finding("HM-S04", whom, addr, f, f"docs/projects/{project}/capability/{surface}.md",
                                     slug, owner, where,
                                     "измените slug по строке возможности или добавьте её исполнителем продукта")

    def row_gap(self, addr, f, rel, slug, fix) -> tuple | None:
        """Адрес ведёт в строку файла слоя: строки нет или это образец шаблона — (что не так, как исправить), строка
        на месте — None."""
        rows, samples = self.layer(f)
        if slug in samples:
            return (f"строка {slug} в {rel} — образец шаблона с заглушками <…>, а не запись: адрес {addr} опирается на "
                    "пустое место", "заполните строку в её слое — его исполнителем — или измените адрес")
        return None if slug in rows else (f"строки {slug} нет в {rel} — адрес {addr} ведёт в пустоту", fix)

    def row_finding(self, code, whom, addr, f, rel, slug, owner, field, fix) -> dict | None:
        """Находка code о строке, в которую ведёт адрес (row_gap); → строка-запись или None."""
        gap = self.row_gap(addr, f, rel, slug, fix)
        if gap is None:
            return self.layer(f)[0][slug]
        self.add(code, f"{whom}: {gap[0]}", element=owner, fix=gap[1], field=field)
        return None

    def s08(self):
        """Владелец карты по адресу (map.owner_stakeholder) — строка стейкхолдера с правом «владелец карты гипотез».
        Карта вне docs/hypothesis-map/ и слой бизнеса без папки — сверки нет; форму адреса называет схема."""
        addr = txt(self.m.passport.get("owner_stakeholder"))
        mt = STAKEHOLDER_ADDR.match(addr)
        folder = self.repo / DOCS / "business"
        if not mt or not self.under or not folder.is_dir():
            return
        f, rel = folder / "stakeholder.md", "docs/business/stakeholder.md"
        if not f.is_file():
            self.add("HM-S08", f"паспорт: адрес Владельца карты {addr} — в слое docs/business/ нет файла "
                               "stakeholder.md", fix="добавьте строку стейкхолдера (/business-deep-dive) или уберите "
                                                     "адрес", field="owner_stakeholder")
            return
        row = self.row_finding("HM-S08", "паспорт: Владелец карты", addr, f, rel, mt.group(1), None,
                               "owner_stakeholder", "измените адрес по строке стейкхолдера или добавьте строку "
                                                    "(/business-deep-dive)")
        if row is not None and "rights" in row and norm(OWNER_RIGHT) not in rights_of(row["rights"]):
            have = row["rights"] or "—"
            self.add("HM-S08", f"паспорт: у Владельца карты {addr} в колонке rights {rel} нет права "
                               f"«{OWNER_RIGHT}» (там: {have})", field="owner_stakeholder")

    def s05(self):
        m = self.m
        lists = [("целей", m.goals), ("метрик", m.metrics), ("субъектов", m.subjects), ("гипотез", m.hypotheses),
                 ("задач", m.tasks), ("блокеров", m.blockers), ("заметок", m.notes), ("групп", m.groups),
                 ("решений", m.decisions)]
        lists += [(f"мотивов субъекта {sid(s.get('id'))}", [x for x in as_list(s.get("motives"))
                                                             if isinstance(x, dict)]) for s in m.subjects]
        for word, items in lists:
            last = {}
            for x in items:
                p = parse_id(sid(x.get("id")))
                if not p:
                    continue
                prev = last.get(p[0])
                if prev is not None and p[1] < prev:
                    self.add("HM-S05", f"в списке {word} {p[0]}-{p[1]} стоит после {p[0]}-{prev} — не по номерам",
                             element=f"{p[0]}-{p[1]}", fix="переставьте элемент на место по номеру; новое — в конец")
                    break
                last[p[0]] = max(prev or 0, p[1])
        for x in m.metrics:
            i = sid(x.get("id"))
            prev, seen = None, set()
            for o in as_list(x.get("observations")):
                o = as_dict(o)
                at = o.get("at")
                if not is_date(at):
                    continue
                if prev and at < prev:
                    self.add("HM-S05", f"{m.who(i)}: ряд замеров не по датам — {at} стоит после {prev}", element=i,
                             fix="замеры — по датам, новый — в конец", field="observations")
                seg = txt(o.get("segment"))
                if (at, seg) in seen:
                    self.add("HM-S05", f"{m.who(i)}: два замера на {at}" + (f" в срезе «{seg}»" if seg else ""),
                             element=i, threat="два значения на одну дату — конфликт данных",
                             fix="оставьте замер с источником, второй уберите", field="observations")
                seen.add((at, seg))
                prev = max(prev, at) if prev else at

    # --- C: содержание элементов

    def c01(self):
        m = self.m
        for g in m.goals:
            i = sid(g.get("id"))
            ms = m.metrics_of.get(i, [])
            if g.get("kind") == "миссия":
                if ms:
                    self.add("HM-C01", f"{m.who(i)}: у миссии есть метрики — "
                                       f"{', '.join(sid(x.get('id')) or '?' for x in ms)}", element=i,
                             threat="миссия с метриками — уже цель",
                             fix="метрики — у целей под миссией; миссии оставьте направление")
            elif not ms:
                self.add("HM-C01", f"{m.who(i)}: у цели нет метрик", element=i)

    def c02(self):
        m = self.m
        for g in m.goals:
            mt = NUMBER_IN_TEXT.search(txt(g.get("text")))
            if mt:
                i = sid(g.get("id"))
                self.add("HM-C02", f"{m.who(i)}: в тексте цели число («{mt.group(0).strip()}»)", element=i,
                         field="text")

    def c03(self):
        m = self.m
        if as_dict(m.passport.get("parent")):
            return
        for g in m.goals:
            if g.get("kind") == "миссия":
                continue
            par = sid(g.get("parent"))
            if par and par in m.el and as_dict(m.el[par]).get("kind") != "миссия":
                continue
            if par and par not in m.el:
                continue                    # битого родителя ловит S03
            if any(txt(as_dict(r).get("ref")).startswith("business:business-problem:") for r in as_list(g.get("refs"))):
                continue
            i = sid(g.get("id"))
            self.add("HM-C03", f"{m.who(i)}: верхняя цель не ссылается на проблему бизнеса", element=i, field="refs")

    def c04(self):
        m = self.m
        for x in m.metrics:
            if x.get("role") != "основная":
                continue
            i = sid(x.get("id"))
            w = m.who(i)
            base = as_dict(x.get("base"))
            if not base and not m.blockers_on.get(i):
                self.add("HM-C04", f"{w}: нет базы (base) и нет блокера на ней", element=i, field="base")
            for key, label, threat, fix in (
                    ("target", "желаемого", "неясно, куда двигаем и когда шаг сделан",
                     "желаемое значение — ориентир с основанием (basis)"),
                    ("unit", "единицы", "число без единицы читают по-разному",
                     "единица: %, мин, ₽, звонков за смену; сдвиг доли — в процентных пунктах"),
                    ("direction", "направления", "неясно, что считать успехом — рост или снижение",
                     "направление: вверх, вниз или удержание"),
                    ("relation", "отношения", "неясно, итог это или ранний сигнал итога",
                     "отношение: запаздывающая — итог, опережающая — ранний сигнал названного итога")):
                if x.get(key) is None or (isinstance(x.get(key), str) and not txt(x.get(key))):
                    self.add("HM-C04", f"{w}: нет {label} ({key})", element=i, threat=threat, fix=fix, field=key)
            b, t, d = base.get("value"), x.get("target"), x.get("direction")
            if is_num(b) and is_num(t) and ((d == "вверх" and t <= b) or (d == "вниз" and t >= b)):
                self.add("HM-C04", f"{w}: желаемое {fmt_num(t)} против направления «{DIRECTION[d]}» от базы "
                                   f"{fmt_num(b)}", element=i, threat="шаг читают наоборот",
                         fix="измените желаемое или направление", field="target")
            if x.get("relation") == "опережающая":
                leads = ids(x.get("leads"))
                if not leads:
                    self.add("HM-C04", f"{w}: опережающая без итога (leads)", element=i,
                             threat="опережающая без итога — сигнал ни о чём",
                             fix="в leads — итоговую метрику, о которой она сигналит", field="leads")
                for r in leads:
                    lm = as_dict(m.el.get(r))
                    if not lm:
                        continue
                    if lm.get("role") != "основная" or lm.get("relation") == "опережающая" or \
                            sid(lm.get("goal")) != sid(x.get("goal")):
                        self.add("HM-C04", f"{w}: опережает {r}, а это не запаздывающая основная метрика той же цели",
                                 element=i, threat="сигнал о чужом итоге — связь читают неверно",
                                 fix="в leads — запаздывающую основную метрику той же цели", field="leads")

    def c05(self):
        m = self.m
        for x in m.metrics:
            if x.get("role") != "балансирующая":
                continue
            i = sid(x.get("id"))
            w = m.who(i)
            bound, react = as_dict(x.get("bound")), as_dict(x.get("reaction"))
            if not bound and not m.blockers_on.get(i):
                self.add("HM-C05", f"{w}: нет границы (bound) и нет блокера на ней", element=i,
                         fix="граница — оператор и порог: «≤ 140 звонков»; неизвестна — блокер и замер", field="bound")
            if not txt(react.get("breach")):
                self.add("HM-C05", f"{w}: не сказано, что делаем при нарушении границы (reaction.breach)", element=i,
                         fix="реакция при нарушении: какие ветки на паузу, что чиним", field="reaction")
            if not txt(react.get("stop")):
                self.add("HM-C05", f"{w}: не названо, кто вправе остановить ветку (reaction.stop)", element=i,
                         fix="кто вправе остановить ветку — роль и имя", field="reaction")
            if not txt(as_dict(x.get("passport")).get("frequency")):
                self.add("HM-C05", f"{w}: нет частоты замера (passport.frequency)", element=i,
                         threat="нарушение границы заметят поздно", fix="как часто снимают число", field="passport")
            wa, op, lim = react.get("warn_at"), bound.get("op"), bound.get("value")
            if is_num(wa) and is_num(lim) and op in ("<=", "<", ">=", ">"):
                safe = wa < lim if op in ("<=", "<") else wa > lim
                if not safe:
                    self.add("HM-C05", f"{w}: порог предупреждения {fmt_num(wa)} не с безопасной стороны границы "
                                       f"{OPS[op]} {fmt_num(lim)}", element=i,
                             threat="предупреждение придёт, когда граница уже нарушена",
                             fix=f"порог — до границы: {'ниже' if op in ('<=', '<') else 'выше'} {fmt_num(lim)}",
                             field="reaction")

    def c06(self):
        m = self.m
        personal = m.passport.get("kind") in ("личный", "семейный")
        for x in m.metrics:
            i = sid(x.get("id"))
            unit, name = txt(x.get("unit")).lower().replace("ё", "е"), txt(x.get("name")).lower().replace("ё", "е")
            if unit in BINARY_UNITS or BINARY_NAME.search(name):
                self.add("HM-C06", f"{m.who(i)}: бинарная метрика — "
                                   f"{'единица «' + txt(x.get('unit')) + '»' if unit in BINARY_UNITS else 'имя'}",
                         element=i, field="unit" if unit in BINARY_UNITS else "name")
            elif not personal and (SCALE_10.search(unit) or SCALE_10.search(name)):
                self.add("HM-C06", f"{m.who(i)}: шкала 1–10 на карте {KIND_GEN.get(m.passport.get('kind'), '')} "
                                   "контура",
                         element=i, threat="оценка по шкале — мнение, а не замер результата",
                         fix="субъективная шкала — только в личной и семейной карте; здесь — объективный замер",
                         field="unit" if SCALE_10.search(unit) else "name")

    def c07(self):
        m = self.m
        for s in m.subjects:
            i = sid(s.get("id"))
            w = m.who(i)
            if not [mo for mo in as_list(s.get("motives")) if isinstance(mo, dict)]:
                self.add("HM-C07", f"{w}: нет мотивов", element=i,
                         fix="боли и желания глазами субъекта — почему он сам сменит поведение, по мотиву на пункт",
                         field="motives")
            if s.get("negative") is not True and not ids(s.get("targets")):   # негативный уводит — deflects
                self.add("HM-C07", f"{w}: не сказано, на что влияет его поведение (targets)", element=i,
                         threat="субъект висит без влияния на цель", field="targets",
                         fix="цели или метрики, которые двигает его поведение")
            if s.get("negative") is True and not txt(s.get("situation")):
                self.add("HM-C07", f"{w}: у негативного субъекта нет ситуации — что он делает против нас",
                         element=i, threat="негативного не отличить от несогласного",
                         fix="ситуация: что он делает, чтобы увести наших субъектов или нас", field="situation")

    def c08(self):
        m = self.m
        for h in m.hypotheses:
            i = sid(h.get("id"))
            w = m.who(i)
            gaps = [(key, word) for key, word in (("if", "«если»"), ("then", "«то»"), ("because", "«потому что»"))
                    if not txt(h.get(key))]
            if not [e for e in as_list(h.get("effects")) if isinstance(e, dict)]:
                gaps.append(("effects", "«тогда» (effects)"))
            if gaps:
                self.add("HM-C08", f"{w}: пусто {', '.join(word for _, word in gaps)}", element=i,
                         fix="все четыре части; пустое «если» — приём сборки, но с ним гипотеза не готова",
                         field=gaps[0][0] if len(gaps) == 1 else None)
            if h.get("form") == "через субъекта":
                for key, word, fix in (
                        ("subjects", "субъектов", "субъект, чьё поведение меняется"),
                        ("motives", "мотивов", "мотив субъекта, на который опирается «потому что»")):
                    if not ids(h.get(key)):
                        self.add("HM-C08", f"{w}: у гипотезы через субъекта нет {word}", element=i, fix=fix,
                                 field=key)
            if h.get("form") == "прямая" and not sid(h.get("goal")):
                self.add("HM-C08", f"{w}: у прямой гипотезы нет цели (goal)", element=i,
                         fix="цель, в которую бьёт прямая гипотеза", field="goal")

    def c09(self):
        m = self.m
        for h in m.hypotheses:
            i = sid(h.get("id"))
            w = m.who(i)
            goals = m.hyp_goals(h)
            effects = [as_dict(e) for e in as_list(h.get("effects")) if isinstance(e, dict)]
            known = [e for e in effects if sid(e.get("metric")) in m.el]
            for mid, c in Counter(sid(e.get("metric")) for e in effects if sid(e.get("metric"))).items():
                if c > 1:
                    self.add("HM-C09", f"{w}: эффект на {mid} записан {c} {plural(c, 'раз', 'раза', 'раз')}",
                             element=i, threat="вклад в метрику считают дважды",
                             fix="один эффект на метрику: направление, величина, охват, период", field="effects")
            for e in known:
                mid = sid(e.get("metric"))
                x = as_dict(m.el.get(mid))
                d = e.get("direction")
                if goals and sid(x.get("goal")) not in goals:
                    self.add("HM-C09", f"{w}: эффект на {mid} — метрику не её цели "
                                       f"({', '.join(goals)})", element=i,
                             fix="эффект — на метрику цели, которую двигают субъекты гипотезы (у прямой — её goal)",
                             field="effects")
                if x.get("role") == "балансирующая" and d in ("вверх", "вниз"):
                    self.add("HM-C09", f"{w}: эффект на балансирующую {mid} — «{EFFECT_DIR[d]}», а не удержание",
                             element=i, threat="гипотеза против балансирующей — брак",
                             fix="на балансирующую — только удержание (direction: удержание); сдвиг границы — "
                                 "решение Владельца", field="effects")
                if x.get("role") == "основная" and ((x.get("direction") == "вверх" and d == "вниз") or
                                                    (x.get("direction") == "вниз" and d == "вверх")):
                    self.add("HM-C09", f"{w}: эффект на {mid} «{EFFECT_DIR[d]}» против направления метрики "
                                       f"«{DIRECTION[x['direction']]}»", element=i,
                             threat="гипотеза уводит цель назад", fix="измените направление эффекта или гипотезу",
                             field="effects")
                if is_num(e.get("change")) and not txt(e.get("basis")):
                    self.add("HM-C09", f"{w}: у числа эффекта на {mid} нет основания (basis)", element=i,
                             threat="число без основания — выдумка или безопасное занижение",
                             fix="основание числа — расчёт, данные, пилот; нет его — только направление",
                             field="effects")
            if known and not any(as_dict(m.el.get(sid(e.get("metric")))).get("role") == "основная" for e in known):
                self.add("HM-C09", f"{w}: нет эффекта ни на одну основную метрику — только удержание", element=i,
                         threat="гипотеза ничего не двигает к цели",
                         fix="«тогда» — сдвиг основной метрики своей цели и удержание балансирующих",
                         field="effects")

    def c10(self):
        m = self.m
        for i, label, text, words, key in m.text_fields():
            mk = find_placeholder(text)
            if mk:
                whom = m.who(i) if i else "паспорт"
                what = (f"{whom}: поле «{label}» — заглушка «{mk}»" if text.strip() == mk else
                        f"{whom}: в поле «{label}» заглушка «{mk}» вместо значения")
                self.add("HM-C10", what, element=i, field=key)

    def c15(self):
        """Слова неизвестности в обычном тексте — одна находка на поле элемента: решение «ложная» снимает её одну.
        Текст с заглушкой — у HM-C10; в причине и действиях блокера и в тексте задачи слова законны."""
        m = self.m
        found = {}
        for i, label, text, words, key in m.text_fields():
            mt = WORD_MARKER.search(text) if words and not find_placeholder(text) else None
            if mt:
                found.setdefault((i, key), []).append((label, mt.group(0).lower()))
        for (i, key), hits in found.items():
            whom = m.who(i) if i else "паспорт"
            labels = list(dict.fromkeys(label for label, _ in hits))
            words = list(dict.fromkeys(word for _, word in hits))
            where = f"в поле «{labels[0]}»" if len(labels) == 1 else "в полях " + ", ".join(f"«{x}»" for x in labels)
            say = "слово неизвестности" if len(words) == 1 else "слова неизвестности"
            self.add("HM-C15", f"{whom}: {where} — {say} {', '.join(f'«{x}»' for x in words)}", element=i,
                     field=key)

    def c11(self):
        m = self.m

        def dups(items, key, word, field=None):
            groups = {}
            for x in items:
                k = key(x)
                if k:
                    groups.setdefault(k, []).append(sid(x.get("id")) or "?")
            for nums in groups.values():
                if len(nums) > 1:
                    self.add("HM-C11", f"{word} {', '.join(nums)}: одинаковый текст", element=nums[1], field=field)

        dups(m.goals, lambda g: norm(g.get("text")), "цели", "text")
        dups(m.metrics, lambda x: norm(x.get("name")), "метрики", "name")
        for s in m.subjects:
            dups([mo for mo in as_list(s.get("motives")) if isinstance(mo, dict)], lambda mo: norm(mo.get("text")),
                 f"мотивы субъекта {sid(s.get('id'))}", "text")
        dups(m.hypotheses, lambda h: (norm(h.get("if")), norm(h.get("then"))) if norm(h.get("then")) else None,
             "гипотезы (по «если» и «то»)")
        dups(m.tasks, lambda t: norm(t.get("text")), "задачи", "text")

    def c12(self):
        m = self.m
        stable = m.passport.get("status") == "stable"
        for owner, what, c, holder, field, key in m.claims():
            c = as_dict(c)
            if c.get("state") != "допущение":
                continue
            kind = m.kind(owner) if owner else None
            gm = holder in ("element", "field") and kind in ("goal", "mission", "metric", "balancing")
            number = holder == "field" and field == "effects" and any(
                is_num(as_dict(e).get("change")) for e in as_list(as_dict(m.el.get(owner)).get("effects")))
            threat = "предложение агента читают как решение владельца"
            if gm:
                threat += "; цель и метрики даёт человек"
            if number:
                threat += "; число допущением не бывает"
            if stable and not (gm or number):
                threat += ", а карта уже закрыта (stable)"
            fix = RULES["HM-C12"].fix + ("; числу change — источник в basis или блокер" if number else "")
            by = ", ".join(x for x in (txt(c.get("by")), txt(c.get("at"))) if x)
            whom = m.who(owner) if owner else "паспорт"
            self.add("HM-C12", f"{whom}: {what} — допущение" + (f" ({by})" if by else ""), element=owner,
                     threat=threat, fix=fix, severity="warning" if gm or number else self.severity("HM-C12"), field=key)

    def c13(self):
        m = self.m
        for b in m.blockers:
            i = sid(b.get("id"))
            miss = [(key, word) for key, word in (("actions", "действий"), ("owner", "ответственного"),
                                                  ("deadline", "срока")) if empty(b.get(key))]
            if miss:
                self.add("HM-C13", f"{m.who(i)}: нет {', '.join(word for _, word in miss)}", element=i,
                         field=miss[0][0] if len(miss) == 1 else None)

    def c14(self):
        m = self.m
        sev = self.severity("HM-C14")
        for s in m.subjects:
            if not is_int(s.get("weight")):
                i = sid(s.get("id"))
                self.add("HM-C14", f"{m.who(i)}: нет силы (weight)", element=i, severity=sev, field="weight")
        for h in m.hypotheses:
            miss = [(key, word) for key, word in (("weight", "силы (weight)"), ("cost", "стоимости проверки (cost)"))
                    if not is_int(h.get(key))]
            if miss:
                i = sid(h.get("id"))
                self.add("HM-C14", f"{m.who(i)}: нет {' и '.join(word for _, word in miss)}", element=i,
                         severity=sev, field=miss[0][0] if len(miss) == 1 else None)

    # --- R: реализация

    def r01(self):
        m = self.m
        for t in m.tasks:
            i = sid(t.get("id"))
            w = m.who(i)
            hyps, work, parked = ids(t.get("hypotheses")), t.get("work") or "проверка", t.get("parked") is True
            if work in ("проверка", "воплощение") and not hyps:
                self.add("HM-R01", f"{w}: {WORK[work]} без гипотезы", element=i,
                         fix="гипотеза, которую задача проверяет или воплощает; ветки нет — тип работы по делу и "
                             "парковка", field="hypotheses")
            elif not hyps and not parked:
                if work in ("обязательство", "поддержание"):
                    if not txt(t.get("basis")):
                        self.add("HM-R01", f"{w}: {WORK[work]} без основания (basis)", element=i,
                                 fix="основание: закон, договор, безопасность или способ, который поддерживаем",
                                 field="basis")
                elif work == "исследование":
                    if not sid(t.get("blocker")):
                        self.add("HM-R01", f"{w}: исследование без блокера (blocker)", element=i,
                                 fix="блокер, который снимает исследование", field="blocker")
                else:
                    self.add("HM-R01", f"{w}: задача без ветки не на парковке — {WORK.get(work, work)}", element=i,
                             fix="найдите ветку и гипотезу, иначе — парковка без ресурса (parked: true) с основанием",
                             field="hypotheses")
            if parked and (hyps or t.get("execution") == "в работе"):
                why = "с гипотезой" if hyps else "в работе"
                self.add("HM-R01", f"{w}: задача на парковке — {why}", element=i,
                         threat="ресурс уходит на работу без ветки, а ветку с парковки не видно",
                         fix="ветка есть — снимите с парковки; нет — уберите гипотезу и остановите работу",
                         field="parked")

    def r02(self):
        m = self.m
        for t in m.tasks:
            i = sid(t.get("id"))
            if t.get("execution") != "в работе":
                continue
            for hid in ids(t.get("hypotheses")):
                h = as_dict(m.el.get(hid))
                if h and h.get("resource") != "выбрана":
                    self.add("HM-R02", f"{m.who(i)}: в работе, а у {m.who(hid, 1)} ресурс — "
                                       f"{RESOURCE.get(h.get('resource') or 'кандидат', '?')}", element=i,
                             field="execution")
            if not txt(t.get("executor")):
                self.add("HM-R02", f"{m.who(i)}: в работе без исполнителя (executor)", element=i,
                         threat="неясно, кто делает и с кого спросить", fix="исполнитель — роль или имя",
                         field="executor")

    def r09(self):
        """Подсказки по ветке — одна на гипотезу или задачу: при сборе данных задач может не быть, а раннее
        воплощение допустимо записанным риском, поэтому их закрывают и решением."""
        m = self.m
        for h in m.hypotheses:
            hid = sid(h.get("id"))
            if h.get("resource") == "выбрана":
                open_ = [t for t in m.tasks_of.get(hid, []) if t.get("execution") != "завершено"]
                if not open_:
                    self.add("HM-R09", f"{m.who(hid)}: ресурс выбран, а открытых задач нет", element=hid,
                             threat="ресурс выделен, а действий нет",
                             fix="задачи проверки или воплощения — или решение о ресурсе на каденции; данные копятся "
                                 "без задач — решение «принята» в файле находок", field="resource")
        for t in m.tasks:
            if t.get("work") != "воплощение":
                continue
            early = []                                    # неподтверждённые гипотезы задачи — одной находкой
            for hid in ids(t.get("hypotheses")):
                h = as_dict(m.el.get(hid))
                if h and h.get("verification") != "подтверждена":
                    early.append((hid, h.get("verification") or "не спроектирована"))
            if early:
                i = sid(t.get("id"))
                what = ", ".join(f"{hid} — {VERIFICATION.get(ver, '?')}" for hid, ver in early)
                self.add("HM-R09", f"{m.who(i)}: воплощает до подтверждения проверки ({what})", element=i,
                         threat="воплощают непроверенное",
                         fix="сначала проверка, потом воплощение; воплощают сразу — риск заметкой и решение «принята» "
                             "в файле находок", field="work")

    def r03(self):
        m = self.m
        for h in m.hypotheses:
            if h.get("resource") != "выбрана" and h.get("verification") != "сбор данных":
                continue
            i = sid(h.get("id"))
            ch = as_dict(h.get("check"))
            miss = [f"{word} ({key})" for key, word in (("base", "базы"), ("window", "окна"),
                                                        ("criterion", "критерия"), ("owner", "владельца вывода"))
                    if not txt(ch.get(key))]
            if miss:
                why = "ресурс выбран" if h.get("resource") == "выбрана" else "идёт сбор данных"
                self.add("HM-R03", f"{m.who(i)}: {why}, а в карточке проверки нет {', '.join(miss)}", element=i,
                         field="check")
            if h.get("verification") == "сбор данных" and not txt(ch.get("start")):
                self.add("HM-R03", f"{m.who(i)}: идёт сбор данных, а старт проверки не записан (check.start)",
                         element=i, fix="дата старта: с неё критерий не правят", field="check")

    def r04(self):
        m = self.m
        for h in m.hypotheses:
            i = sid(h.get("id"))
            v, ch = h.get("verification") or "не спроектирована", as_dict(h.get("check"))
            if v in ("подтверждена", "опровергнута", "неразличимо"):
                miss = [(key, word) for ok, key, word in (
                    (txt(h.get("conclusion")), "conclusion", "вывода (conclusion)"),
                    (txt(ch.get("result")), "check", "результата (check.result)"),
                    (txt(ch.get("at")), "check", "даты итога (check.at)"),
                    (h.get("confidence") in CONFIDENCE, "confidence", "уверенности (confidence)")) if not ok]
                if miss:
                    keys = {key for key, _ in miss}
                    self.add("HM-R04", f"{m.who(i)}: итог «{VERIFICATION[v]}» без {', '.join(w for _, w in miss)}",
                             element=i, field=keys.pop() if len(keys) == 1 else None)
            if v == "не спроектирована" and h.get("confidence") in ("слабый сигнал", "несколько свидетельств",
                                                                    "воспроизведена"):
                self.add("HM-R04", f"{m.who(i)}: уверенность «{CONFIDENCE[h['confidence']]}», а проверка не "
                                   "спроектирована", element=i, threat="догадку выдают за знание",
                         fix="уверенность растёт только от проверки: «не проверена» — или спроектируйте проверку",
                         field="confidence")
            if v in ("не спроектирована", "сбор данных") and as_list(ch.get("refs")):
                self.add("HM-R04", f"{m.who(i)}: возврат в анализ (check.refs) без итога проверки", element=i,
                         threat="возврат в анализ без итога — догадка",
                         fix="возвращают итог: сначала результат и вывод, потом связь «возвращает»", field="check")

    def r05(self):
        m = self.m
        need = {"масштабировать": "выбрана", "продолжить": "выбрана", "остановить": "закрыта",
                "отложить": "приостановлена"}
        for hid, ds in m.decisions_on.items():
            h = as_dict(m.el.get(hid))
            if not h:
                continue
            if len(ds) > 1:
                self.add("HM-R05", f"{m.who(hid)}: решений по ветке {len(ds)} — "
                                   f"{', '.join(sid(d.get('id')) or '?' for d in ds)}", element=hid,
                         fix="в силе одно решение, история решений — в git")
            res = h.get("resource") or "кандидат"
            for d in ds:
                di, what = sid(d.get("id")), d.get("what")
                if what in need and res != need[what]:
                    self.add("HM-R05", f"{m.who(di)}: «{DECISION_WHAT[what]}» по {hid}, а ресурс ветки — "
                                       f"«{RESOURCE.get(res, res)}»", element=di,
                             fix=f"ресурс — по решению: при «{DECISION_WHAT[what]}» — «{RESOURCE[need[what]]}»",
                             field="what")
                v, hv = d.get("version"), h.get("version") if is_int(h.get("version")) else 1
                if is_int(v) and v > hv:
                    self.add("HM-R05", f"{m.who(di)}: версия решения {v} больше версии гипотезы {hv}", element=di,
                             fix="решение — к версии, которая есть: измените версию решения или гипотезы",
                             field="version")
        for h in m.hypotheses:
            hid, res = sid(h.get("id")), h.get("resource")
            if res in ("выбрана", "приостановлена", "закрыта") and not m.decisions_on.get(hid):
                self.add("HM-R05", f"{m.who(hid)}: ресурс «{RESOURCE[res]}» без решения", element=hid,
                         severity="info", fix="решение каденции: что, кто, когда и на каких данных",
                         field="resource")

    def r06(self):
        m = self.m
        for x in m.metrics:
            if x.get("role") != "балансирующая":
                continue
            i = sid(x.get("id"))
            bound, react = as_dict(x.get("bound")), as_dict(x.get("reaction"))
            obs = [as_dict(o) for o in as_list(x.get("observations")) if is_date(as_dict(o).get("at"))
                   and is_num(as_dict(o).get("value"))]
            if not obs or not bound:
                continue
            last = max(o["at"] for o in obs)
            for o in [o for o in obs if o["at"] == last]:
                zone = bal_zone(o["value"], bound, react.get("warn_at"))
                seg = f", {txt(o.get('segment'))}" if txt(o.get("segment")) else ""
                head = f"{m.who(i)}: последний замер {with_unit(o['value'], x.get('unit'))} ({last}{seg})"
                lim = f"{OPS.get(bound.get('op'), '?')} {with_unit(bound.get('value'), x.get('unit'))}"
                if zone == "breach":
                    self.add("HM-R06", f"{head} — за границей {lim}", element=i, severity="warning",
                             fix=f"реакция при нарушении по паспорту: {txt(react.get('breach')) or 'не записана'}",
                             field="observations")
                elif zone == "warn":
                    self.add("HM-R06", f"{head} — в зоне предупреждения: порог {fmt_num(react.get('warn_at'))}, "
                                       f"граница {lim}", element=i, severity="info",
                             fix=f"реакция у порога по паспорту: {txt(react.get('warn')) or 'не записана'}",
                             field="observations")
        cad = as_dict(m.passport.get("cadence"))
        nxt, last = cad.get("next"), cad.get("last")
        if is_date(nxt) and nxt < self.today:
            self.add("HM-R06", f"паспорт: следующая каденция {nxt} прошла (дата сверки {self.today})",
                     severity="warning",
                     fix="проведите каденцию и запишите её в cadence.last, следующую — в cadence.next; перенос — "
                         "решение Владельца", field="cadence")
        if is_date(nxt) and is_date(last) and last > nxt:
            self.add("HM-R06", f"паспорт: последняя каденция {last} позже следующей {nxt}", severity="warning",
                     threat="неясно, когда сверка была и когда будет", fix="назначьте следующую после последней",
                     field="cadence")
        for b in m.blockers:
            dl = b.get("deadline")
            if is_date(dl) and dl < self.today:
                i = sid(b.get("id"))
                self.add("HM-R06", f"{m.who(i)}: срок {dl} прошёл (дата сверки {self.today})", element=i,
                         severity="info", fix="блокер — снять или переназначить: ответственный и новый срок",
                         field="deadline")

    @staticmethod
    def top(e) -> bool:
        """Сила 1 — приоритет: о метрике и мотиве силы 1 без гипотез говорит R08, об остальных — R07."""
        return e.get("weight") == 1

    def r07(self):
        m = self.m
        for x in m.metrics:
            i = sid(x.get("id"))
            if x.get("role") == "основная" and not self.top(x) and not m.hyps_on_metric.get(i):
                self.add("HM-R07", f"{m.who(i)}: ни одна гипотеза её не двигает", element=i)
        for s in m.subjects:
            i = sid(s.get("id"))
            if not m.hyps_on_subject.get(i):
                self.add("HM-R07", f"{m.who(i)}: гипотез нет", element=i, severity="info",
                         threat="подвисший субъект — непроработанная ветка",
                         fix="гипотеза волной или поисковым вопросом; неприоритетное оставьте на карте")
        for s, mo in m.motives:
            i = sid(mo.get("id"))
            if i and not self.top(mo) and not m.hyps_on_motive.get(i):
                self.add("HM-R07", f"{m.who(i)}: ни одна гипотеза на него не опирается", element=i, severity="info",
                         threat="подвисший мотив — непроработанная ветка",
                         fix="гипотеза на этот мотив — или оставьте его на карте как неприоритетный")

    def r08(self):
        m = self.m
        strong = [(x, m.hyps_on_metric.get(sid(x.get("id")), [])) for x in m.metrics
                  if x.get("role") == "основная" and self.top(x)]
        strong += [(mo, m.hyps_on_motive.get(sid(mo.get("id")), [])) for _, mo in m.motives
                   if sid(mo.get("id")) and self.top(mo)]       # мотив без номера называет HM-SCHEMA
        for e, hs in strong:
            i = sid(e.get("id"))
            if not hs:
                self.add("HM-R08", f"{m.who(i)}: сила 1, а гипотез на этом звене нет", element=i,
                         threat="приоритет висит в воздухе — сессия не закончена")
            elif not any(self.top(h) for h in hs):
                self.add("HM-R08", f"{m.who(i)}: сила 1, а среди гипотез на этом звене "
                                   f"({', '.join(sid(h.get('id')) or '?' for h in hs)}) нет ни одной силы 1",
                         element=i, threat="приоритетная цепочка держится на слабых идеях — сессия не закончена")

    # --- F: сборка

    def f01(self):
        md = self.path.parent / "map.md"
        cmd = f"hm.py build {self.arg}"
        if not md.is_file():
            self.add("HM-F01", "рядом нет map.md — читаемый вид карты не собран", fix=cmd,
                     threat="читатель без приложения карту не увидит")
            return
        try:
            first = md.read_text(encoding="utf-8").split("\n", 1)[0]
        except (OSError, UnicodeDecodeError):
            first = ""
        mt = MD_HASH.search(first)
        if not mt:
            self.add("HM-F01", "в map.md нет пометки сборки — файл правили руками или собирали не hm.py",
                     fix=f"пересоберите — {cmd}")
        elif mt.group(1) != source_hash(self.data):
            self.add("HM-F01", "map.md собран из другой версии map.yaml", fix=f"пересоберите — {cmd}")

    # --- P: рабочие файлы карты

    def work(self):
        """Подготовка к встрече и учёт записей встреч: P01 — форма файла, остальные правила — по тому, что читается."""
        prep = self.work_file(PREP_FILE, "prep", "подготовка")
        if prep is not None:
            self.p01_submitted(prep)
            self.p02(prep)
        book = self.work_file(TRANSCRIPTS_FILE, "transcripts", "учёт записей")
        if book is not None and isinstance(book.get("transcripts"), list):
            records = []                                # (как назвать запись, её source, строка учёта)
            for k, x in enumerate(map(as_dict, book["transcripts"]), 1):
                src = nfc(x["source"]) if isinstance(x.get("source"), str) else ""
                records.append((f"запись «{src}»" if src else f"запись {k}", src, x))
            self.p01_sources(records)
            self.p04(records, self.p03(records))

    def work_file(self, file, kind, label) -> dict | None:
        """P01 рабочего файла: читается, проходит схему kind, map — своя карта. → его данные; файла нет, он не
        читается или читается не строго (каким значениям верить, неизвестно) — None."""
        path = self.branch() / file
        if not path.is_file():
            return None
        data, err = load_yaml(path)
        loose = [] if err else loose_yaml(path)
        for what, threat, fix in loose:
            key = re.match(r"[a-z]*", what).group()
            self.add_work(file, "HM-P01", what, fix=fix, threat=threat,
                          field=key if key in schema_fields("prep") else None)
        if loose:
            return None
        if not isinstance(data, dict):
            self.add_work(file, "HM-P01", f"{label}: файл {err or 'пуст или не словарь'}",
                          fix="исправьте синтаксис YAML" if err else
                          f"нужен файл по схеме {kind}.schema.json; держать нечего — удалите его")
            return None
        for at, (what, fix) in schema_errors(kind, data):
            self.add_work(file, "HM-P01", f"{fmt_path(at)}: {what}", fix=fix,
                          field=at[0] if at and at[0] in schema_fields("prep") else None)
        own = sid(data.get("map"))
        if self.map_ref and own and SLUG.match(own) and own != self.slug:
            self.add_work(file, "HM-P01", f"map: {label} карты {own} лежит у карты {self.slug}", field="map",
                          fix=f"измените map на {self.slug} или перенесите файл к карте {own}")
        return data

    def p01_submitted(self, prep):
        for k, h in enumerate(map(as_dict, as_list(prep.get("homework")))):
            for i, n in Counter(sid(as_dict(x).get("from")) for x in as_list(h.get("submitted"))).items():
                if i and n > 1:
                    self.add_work(PREP_FILE, "HM-P01", f"homework[{k}].submitted: сдача участника «{i}» записана {n} "
                                                       f"{plural(n, 'раз', 'раза', 'раз')}", field="homework",
                                  fix="оставьте по одной записи на участника")

    def p02(self, prep):
        for field, what, threat, fix in prep_people(prep):
            self.add_work(PREP_FILE, "HM-P02", what, fix=fix, threat=threat, field=field)

    def p01_sources(self, records):
        for src, n in Counter(src for _, src, _ in records).items():
            if src and n > 1:
                self.add_work(TRANSCRIPTS_FILE, "HM-P01", f"transcripts: запись «{src}» стоит в учёте {n} "
                                                          f"{plural(n, 'раз', 'раза', 'раз')}",
                              fix="оставьте одну строку и соберите места (places) в ней")

    def p03(self, records) -> set:
        """Ссылки учёта: запись (source), правка (n), элемент и его поле (ref, field); значение не по схеме называет
        P01. → имена файлов ветки, которые учёт называет адресом материала: о них сказано здесь, P04 о них молчит."""
        here, by_address = self.recordings(), set()
        numbers = self.change_numbers()
        elements = as_dict(self.index().get(self.path.name)).get("elements")      # указатель пуст — не с чем сверять
        for whom, src, x in records:
            file, ml = src.removeprefix(f"{TRANSCRIPTS_DIR}/"), LAYER_ADDR.match(src)
            gaps = []
            if file != src and RECORDING.match(file) and file not in here:
                gaps.append((f"такого файла нет в {show(self.branch(), self.repo)}/",
                             "верните файл в ветку или измените source; файл в другом месте — назовите запись адресом "
                             "business:material:<slug>"))
            elif ml and ml.group(1, 2) == ("business", "material"):
                name, gap = self.material_gap(src, ml.group(3), here)
                gaps.append(gap)
                if name:
                    by_address.add(name)
            places = [as_dict(p) for p in as_list(x.get("places"))]
            gaps.append(self.change_gap(places, numbers))
            gaps += [self.element_gap(txt(p.get("ref")), txt(p.get("field")), elements) for p in places if elements]
            for what, fix in filter(None, gaps):
                self.add_work(TRANSCRIPTS_FILE, "HM-P03", f"{whom}: {what}", fix=fix)
        return by_address

    def material_gap(self, addr, slug, here) -> tuple:
        """Запись названа адресом материала: строка сверяется, как у HM-S04, а файл ветки, к которому ведёт её uri,
        называют путём. → (имя этого файла или None, (что не так, как исправить) или None)."""
        folder = self.repo / DOCS / "business"
        f, rel = folder / "material.md", "docs/business/material.md"
        fix = "измените адрес по строке слоя или добавьте строку его исполнителем (/business-deep-dive)"
        if not self.under or not folder.is_dir():
            return None, None
        if not f.is_file():
            return None, (f"в слое docs/business/ нет файла material.md — адрес {addr} ведёт в пустоту", fix)
        gap = self.row_gap(addr, f, rel, slug, fix)
        if gap:
            return None, gap
        uri = self.layer(f)[0][slug].get("uri", "")
        link = MD_LINK.search(uri)
        path = (link.group(1) if link else uri).strip()
        own = (self.branch() / TRANSCRIPTS_DIR).resolve()
        for base in (self.repo, folder) if path and "://" not in path else ():
            target = base / path
            if nfc(target.name) in here and target.parent.resolve() == own:
                return nfc(target.name), (f"её файл лежит в ветке карты — {TRANSCRIPTS_DIR}/{nfc(target.name)}, а файл "
                                          "ветки называют путём", "измените source на этот путь")
        return None, None

    def change_numbers(self) -> set | None:
        """Номера правок журнала карты; журнала нет — пусто, не читается — None: о нём скажет общая проверка."""
        path = ctx.context_paths(self.path)["changes"]
        if not path.is_file():
            return set()
        data, err, keys = ctx.load_context(path)
        changes = None if err or keys else as_dict(data).get("changes")
        return {ctx.num(as_dict(c).get("n")) for c in changes} if isinstance(changes, list) else None

    def change_gap(self, places, numbers) -> tuple | None:
        """Номера правок, которых нет в журнале карты, — одной находкой на запись: (что не так, как исправить)."""
        used = {p.get("n") for p in places if is_int(p.get("n")) and p["n"] > 0}
        lost = [] if numbers is None else sorted(used - numbers)
        if not lost:
            return None
        journal, nums, one = ctx.context_paths(self.path)["changes"], ", ".join(map(str, lost)), len(lost) == 1
        if journal.is_file():
            return (f"{'правки' if one else 'правок'} {nums} нет в журнале {journal.name}",
                    "измените n на номер из журнала или назовите элемент адресом (ref)")
        return (f"{'номер правки' if one else 'номера правок'} {nums} есть, а "
                f"{'самой правки' if one else 'самих правок'} рядом с картой нет: нет журнала {journal.name}",
                "верните журнал или назовите элемент адресом (ref)")

    def element_gap(self, ref, field, elements) -> tuple | None:
        """Место по элементу: ref — адрес из указателя карты или удалённый элемент с выданным номером (номера не
        переиспользуются, поля — по его виду), field — его поле. → (что не так, как исправить) или None."""
        fields = as_dict(elements.get(ref)).get("fields")
        mt = HM_EL.match(ref)
        num = parse_id(mt.group(3)) if mt and mt.group(2) == self.slug else None
        if fields is None and num and num[0] in ADDR_KIND.get(mt.group(1), ()):
            issued = self.m.issued.get(PREFIX_KIND[num[0]])
            fields = schema_fields(mt.group(1)) if is_int(issued) and num[1] <= issued else None
        if fields is None and ctx.ADDRESS.match(ref):
            return (f"адрес {ref} ведёт к подготовке, а файла {PREP_FILE} нет" if ref == self.prep_ref else
                    f"{ref} — не элемент этой карты, не сама карта и не её подготовка",
                    f"измените ref: адреса показывает hm.py index {self.arg}")
        if fields and field and field not in fields:
            return f"у {ref} нет поля «{field}»", f"измените field — {', '.join(fields)} — или уберите его"
        return None

    def p04(self, records, by_address):
        for whom, _, x in records:
            if x.get("state") == "не разобрана":
                self.add_work(TRANSCRIPTS_FILE, "HM-P04", f"{whom} не разобрана")
        listed = {src for _, src, _ in records}
        for name in self.recordings():
            if f"{TRANSCRIPTS_DIR}/{name}" not in listed and name not in by_address:
                self.add_work(TRANSCRIPTS_FILE, "HM-P04", f"файла {TRANSCRIPTS_DIR}/{name} нет в учёте",
                              fix=("" if RECORDING.match(name) else "переименуйте файл в <YYYY-MM-DD>--<тема>.md и ") +
                              "добавьте запись в учёт — разобрана она или нет")


def check_map_full(path: Path, repo: Path, today: str) -> tuple[list[Finding], int]:
    """Находки карты с общей проверкой файлов общего контекста рядом с ней и число предупреждений и подсказок, которые
    человек решил в файле находок."""
    c = Checker(path, repo, today)
    return c.with_context(c.run())


def check_map(path: Path, repo: Path, today: str) -> list[Finding]:
    return check_map_full(path, repo, today)[0]


def registry_findings(maps: list[Path], repo: Path):
    """HM-S06 при прогоне всех карт: строки реестра проблем без цели и без решения не браться (`deferred`). Реестра
    нет — None; None и когда карта не читается, читается не строго или пуста: её целей не видно, и проблемы, на которые
    они ссылаются, вышли бы повисшими."""
    f = repo / REGISTRY
    if not f.is_file():
        return None
    used = set()
    for p in maps:
        data = load_own(p)[0]
        if not isinstance(data, dict):
            return None
        for g in Model(data).goals:
            for r in as_list(g.get("refs")):
                ml = LAYER_ADDR.match(txt(as_dict(r).get("ref")))
                if ml and ml.group(1) == "business" and ml.group(2) == "business-problem":
                    used.add(ml.group(3))
    return [make_finding(None, "HM-S06", f"проблема бизнеса {r['slug']}: ни одна цель ни одной карты на неё не "
                                         "ссылается, и решения не браться (deferred) в строке нет", element=r["slug"],
                         file=REGISTRY.name)
            for r in layer_rows(f) if r["slug"] not in used and not deferred_decision(r.get("deferred"))]


def print_findings(title: str, items: list[Finding], hidden: int = 0, file: str = MAP_FILE):
    """Находки раздела словами; file — файл из заголовка раздела: у находки другого файла имя файла — впереди."""
    print(title)
    if not items:
        print("  находок нет")
    for f in items:
        where = f"{f.file} · " if f.file != file else ""
        print(f"  • {where}{f.message} ({f.code}, {SEV_WORD[f.severity]})")
    c = Counter(f.severity for f in items)
    print(f"  итог: ошибок {c['error']} · предупреждений {c['warning']} · к сведению {c['info']}")
    if hidden:
        print(f"  решены человеком в файле находок и не показаны: {hidden}")


def cmd_check(maps: list[Path], repo: Path, as_json: bool, today: str, all_mode: bool) -> int:
    if not maps:
        msg = (f"карт нет: в {show(repo / DOCS_HM, repo)}/ нет */map.yaml — заготовка: "
               "hm.py new «название карты»")
        if as_json:
            print("[]")
            print(msg, file=sys.stderr)
        else:
            print(msg)
        return EXIT_OK
    found = []
    for p in maps:
        checker = Checker(p, repo, today)
        items, hidden = checker.with_context(checker.run())
        found += items
        if not as_json:
            name = txt(checker.m.passport.get("name"))
            head = f"Карта «{name}» ({p.parent.name})" if name else p.parent.name
            print_findings(f"{head} — {show(p, repo)} · дата сверки {today}", items, hidden)
    if all_mode:
        reg, title = registry_findings(maps, repo), f"Реестр проблем бизнеса — {show(repo / REGISTRY, repo)}"
        if reg is not None:
            found += reg
            if not as_json:
                print_findings(title, reg, file=REGISTRY.name)
        elif (repo / REGISTRY).is_file() and not as_json:
            print(f"{title}\n  не сверен: у карты, которая не читается, целей не видно (HM-SCHEMA)")
    if as_json:
        print(json.dumps([asdict(f) for f in found], ensure_ascii=False, indent=1))
    elif len(maps) > 1 or all_mode:
        c = Counter(f.severity for f in found)
        print(f"всего карт {len(maps)}: ошибок {c['error']} · предупреждений {c['warning']} · к сведению {c['info']}")
    return EXIT_FINDINGS if any(f.severity == "error" for f in found) else EXIT_OK


INDEX_WORD = {"map": "карта целиком", "prep": "подготовка к сессии", "goal": "цель", "metric": "метрика",
              "subject": "субъект", "motive": "мотив", "hypothesis": "гипотеза", "task": "задача", "blocker": "блокер",
              "note": "заметка", "decision": "решение", "group": "группа"}


def registry() -> list[dict]:
    """Реестр правил check: свои HM-… и общей проверки файлов общего контекста CTX-… (method-context). Тяжесть — по
    правилу; other — другая в случаях, которые правило называет, stable_severity — у карты stable; act — находку
    решением не закрывают."""
    out = [{"code": k, "severity": r.severity, "other": list(r.other), "stable_severity": STABLE_SEVERITY.get(k),
            "act": r.act, "rule": r.checks, "threat": r.threat, "fix": r.fix, "source": TOOL}
           for k, r in RULES.items()]
    out += [{"code": k, "severity": r.severity, "other": [], "stable_severity": None, "act": r.act,
             "rule": r.checks, "threat": "", "fix": "", "source": "method-context", "canon": r.canon}
            for k, r in ctx.RULES.items()]
    return out


NO_DECISION = "решением не закрывают"


def rule_row(r: dict) -> str:
    """Строка правила в таблице: код, тяжесть — «info, warning → warning у карты stable · решением не закрывают», —
    что проверяет."""
    sev = ", ".join([r["severity"], *r["other"]])
    sev += (f" → {r['stable_severity']} у карты stable" if r["stable_severity"] else "") + \
        (f" · {NO_DECISION}" if r["act"] else "")
    tail = " — общая проверка файлов общего контекста (method-context)" if r["source"] != TOOL else ""
    return f"| {r['code']} | {sev} | {r['rule']}{tail} |"


def cmd_rules(as_json: bool) -> int:
    rows = registry()
    if as_json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        return EXIT_OK
    print("| код | тяжесть | что проверяет |")
    print("|---|---|---|")
    for r in rows:
        print(rule_row(r))
    return EXIT_OK


def cmd_index(maps: list[Path], repo: Path, as_json: bool) -> int:
    """Указатели адресов карт: с --json — {<путь папки карты от корня репозитория>: {map.yaml: {map, status,
    elements, links}}}, по нему общая проверка и слияние находок аудита (context.py check, merge --index) находят
    указатель своей карты; корень ключа — repo (index_key). Карте, которая не читается или не проходит схему, —
    пустой указатель, причина — в stderr, код EXIT_INDEX_BROKEN, как у sim.py: по неполному указателю слияние
    находок убрало бы решения человека."""
    if not maps:
        msg = f"карт нет: в {show(repo / DOCS_HM, repo)}/ нет */map.yaml"
        print("{}" if as_json else msg)
        if as_json:
            print(msg, file=sys.stderr)
        return EXIT_OK
    checkers = [(p, Checker(p, repo, date.today().isoformat())) for p in maps]
    rc = EXIT_OK
    for p, c in checkers:
        if c.map_ref and c.broken():
            rc = EXIT_INDEX_BROKEN
            print(f"Карта {c.arg}: адресов нет — {c.broken()}, а по неполному указателю общая проверка и слияние "
                  f"находок потеряли бы записи: исправьте карту (hm.py check {c.arg})", file=sys.stderr)
    if as_json:
        print(json.dumps({index_key(p.parent, repo): c.index() for p, c in checkers}, ensure_ascii=False, indent=1))
        return rc
    for p, c in checkers:
        label, idx = c.arg, c.index()
        if not idx:
            if not c.map_ref:
                print(f"Карта {label}: адресов нет — имя папки карты не slug, а адрес карты — hm:map:<slug папки>")
            continue
        for file, part in idx.items():
            print(f"Адреса карты {label} — {part['map']} ({STATUS[part['status']]}): записи общего контекста её "
                  f"элементов — в {file.removesuffix('.yaml')}.{{comments,changes,marks,findings}}.yaml")
            for ref, e in part["elements"].items():
                tail = f" · {STATUS[e['status']]} — открытая метка не даёт её закрыть" if "status" in e else ""
                print(f"  {ref} — {INDEX_WORD.get(e['kind'], e['kind'])}{tail}")
            if part["links"]:
                print(f"  ссылки карты: {', '.join(part['links'])}")
    return rc


# ------------------------------------------------------------------ build

CHECK_FIELDS = (("metric", "метрика"), ("base", "база"), ("min_effect", "минимальный эффект"), ("window", "окно"),
                ("exposure", "экспозиция"), ("evidence", "доказательность"), ("criterion", "критерий решения"),
                ("alternatives", "иные причины"), ("budget", "ресурс проверки"), ("owner", "владелец вывода"),
                ("start", "старт"))
HOW_TO_READ = (
    "Цепочки идут от цели к задачам: цель и её метрики → субъекты с мотивами → гипотезы → задачи. Причинность "
    "обратная: задача проверяет или воплощает гипотезу, гипотеза меняет поведение субъекта (прямая — процесс или "
    "систему), поведение двигает метрики цели. Сила: 1 — сильнее, 3 — слабее; стоимость проверки: 1 — дорого, 3 — "
    "дёшево. Номера постоянные: по ним на элементы ссылаются соседние карты, слои и приложения. Блокеры и заметки — у "
    "своих элементов; статус формулировки — курсивом в скобках.")


def md_cell(s) -> str:
    return txt(s).replace("|", "\\|") or "—"


def claim_note(c) -> str:
    c = as_dict(c)
    st = c.get("state")
    if st not in ("допущение", "подтверждено"):
        return ""
    who = ", ".join(x for x in (txt(c.get("by")), txt(c.get("at"))) if x)
    origin = ORIGIN.get(c.get("origin"))
    if c.get("origin") == "агент" and txt(c.get("by")).lower() == "агент":
        origin = None                   # предложил и записал агент — второй раз не называем
    return f" _({st}{' — ' + who if who else ''}{'; ' + origin if origin else ''})_"


def field_claim(e, field) -> str:
    return claim_note(as_dict(as_dict(e).get("claims")).get(field))


def ref_words(r) -> str:
    r = as_dict(r)
    s = f"{txt(r.get('rel')) or '?'} — `{txt(r.get('ref'))}`"
    if txt(r.get("why")):
        s += f": {txt(r.get('why'))}"
    return s + claim_note(r.get("claim"))


def bullets(title: str, items: list[str], many: str | None = None) -> list[str]:
    """«- **Заголовок:** пункт» или список под заголовком."""
    items = [x for x in items if x]
    if not items:
        return []
    if len(items) == 1:
        return [f"- **{title}:** {items[0]}"]
    return [f"- **{many or title}:**"] + [f"  - {x}" for x in items]


def blocker_words(b) -> str:
    parts = [f"{sid(b.get('id')) or '?'} — {txt(b.get('reason')) or 'причина не записана'}"]
    acts = texts(b.get("actions"))
    if acts:
        parts.append("что сделать: " + "; ".join(acts))
    if txt(b.get("owner")):
        parts.append(f"отвечает {txt(b.get('owner'))}")
    if is_date(b.get("deadline")):
        parts.append(f"срок {b['deadline']}")
    return " · ".join(parts) + claim_note(b.get("claim"))


def note_words(n, here=None) -> str:
    kind = NOTE_KIND.get(n.get("kind") or "контекст", "контекст")
    other = [a for a in ids(n.get("about")) if a != here]
    tail = f" (о связи с {', '.join(other)})" if here and other else ""
    return f"{sid(n.get('id')) or '?'} · {kind}{tail} — {txt(n.get('text'))}" + claim_note(n.get("claim"))


def side_lines(m: Model, i) -> list[str]:
    """Блокеры и заметки рядом с элементом."""
    return (bullets("Блокер", [blocker_words(b) for b in m.blockers_on.get(i, [])], "Блокеры") +
            bullets("Заметка", [note_words(n, i) for n in m.notes_on.get(i, [])], "Заметки"))


def effect_words(m: Model, e) -> str:
    e = as_dict(e)
    mid = sid(e.get("metric")) or "?"
    s = f"{mid} {EFFECT_DIR.get(e.get('direction'), '?')}"
    if is_num(e.get("change")):
        s += f" на {shift_words(e['change'], as_dict(m.el.get(mid)).get('unit'))}"
    extra = [f"{w} — {txt(e.get(k))}" for k, w in (("reach", "охват"), ("period", "срок"), ("basis", "основание"))
             if txt(e.get(k))]
    return s + (f" ({'; '.join(extra)})" if extra else "")


def lead_bold(text: str, word: str) -> str:
    """Связка части гипотезы — жирным: «**Если** брать…»; нет связки в тексте — дописать."""
    t = txt(text)
    if t.lower().startswith(word) and (len(t) == len(word) or not t[len(word)].isalpha()):
        return f"**{t[:len(word)]}**{t[len(word):]}"
    return f"**{word}** {t}"


def exec_words(tasks) -> str:
    c = Counter(t.get("execution") or "не начато" for t in tasks)
    return ", ".join(f"{k} {c[k]}" for k in EXECUTION if c[k]) or "задач нет"


def hyp_list(m: Model, hs) -> str:
    return "; ".join(m.tag(sid(h.get("id"))) for h in hs)


class Layout:
    """Где показать элемент в map.md: цепочка первой цели (в порядке файла), к которой он относится."""

    def __init__(self, m: Model):
        self.m = m
        self.goal_ids = [i for i in (sid(g.get("id")) for g in m.goals) if i]
        pos = {g: k for k, g in enumerate(self.goal_ids)}

        def first(gs):
            gs = [g for g in gs if g in pos]
            return min(gs, key=pos.get) if gs else None

        self.home = {}
        for x in m.metrics:
            self.home[sid(x.get("id"))] = first([sid(x.get("goal"))])
        for s in m.subjects:
            self.home[sid(s.get("id"))] = first(m.subject_goals(s))
        for h in m.hypotheses:
            eff = [m.goal_of(sid(as_dict(e).get("metric"))) for e in as_list(h.get("effects"))]
            self.home[sid(h.get("id"))] = first([g for g in eff if g]) or first(m.hyp_goals(h))
        for t in m.tasks:
            g = first([self.home.get(x) for x in ids(t.get("hypotheses"))])
            b = m.el.get(sid(t.get("blocker")))
            if not g and b:
                g = first([self.of(a) for a in ids(b.get("about"))])
            self.home[sid(t.get("id"))] = g

    def of(self, i):
        p = parse_id(i)
        if not p:
            return None
        if p[0] == "Ц":
            return i if i in self.m.el else None
        if p[0] in ("Б", "Ж"):
            return self.home.get(self.m.owner.get(i))
        return self.home.get(i)


def metric_md(m: Model, x: dict) -> list[str]:
    i = sid(x.get("id")) or "?"
    unit = x.get("unit")
    L = [f"#### {i}. {txt(x.get('name'))}{field_claim(x, 'name')}", ""]
    if x.get("role") == "балансирующая":
        bound, react = as_dict(x.get("bound")), as_dict(x.get("reaction"))
        lim = f"{OPS.get(bound.get('op'), '?')} {with_unit(bound.get('value'), unit)}" if bound else ""
        tags = ["балансирующая", f"граница {lim}" if lim else "границы нет"]
        if is_int(x.get("weight")):
            tags.append(f"сила {x['weight']}")
        L += [" · ".join(tags) + claim_note(x.get("claim")), ""]
        if lim:
            L.append(f"- **Граница:** {lim}" + (f" — основание: {txt(x.get('basis'))}" if txt(x.get("basis")) else ""))
        parts = []
        if is_num(react.get("warn_at")):
            parts.append(f"с {with_unit(react['warn_at'], unit)} — {txt(react.get('warn')) or 'что делаем, не записано'}")
        elif txt(react.get("warn")):
            parts.append(f"у границы — {txt(react.get('warn'))}")
        if txt(react.get("breach")):
            parts.append(f"при нарушении — {txt(react.get('breach'))}")
        if txt(react.get("stop")):
            parts.append(f"остановить вправе — {txt(react.get('stop'))}")
        if parts:
            L.append(f"- **Реакция:** {'; '.join(parts)}{field_claim(x, 'reaction')}")
    else:
        tags = ["основная"]
        if x.get("relation") in RELATION:
            tags.append(RELATION[x["relation"]] + field_claim(x, "relation"))
        if x.get("direction") in DIRECTION:
            tags.append(DIRECTION[x["direction"]] + field_claim(x, "direction"))
        if is_int(x.get("weight")):
            tags.append(f"сила {x['weight']}")
        if x.get("agreement") in AGREEMENT:
            tags.append(AGREEMENT[x["agreement"]])
        L += [" · ".join(tags) + claim_note(x.get("claim")), ""]
        base = as_dict(x.get("base"))
        if base:
            now = f"{with_unit(base.get('value'), unit)} на {base.get('at')}" + \
                  (f" ({txt(base.get('source'))})" if txt(base.get("source")) else "")
        else:
            bl = [sid(b.get("id")) or "?" for b in m.blockers_on.get(i, [])]
            now = "базы нет" + (f" — держит блокер {', '.join(bl)}" if bl else "")
        want = with_unit(x["target"], unit) if is_num(x.get("target")) else "желаемое не записано"
        L.append(f"- **Сейчас → желаемое:** {now} → {want}" +
                 (f" — основание: {txt(x.get('basis'))}" if txt(x.get("basis")) else ""))
        if ids(x.get("leads")):
            L.append(f"- **Ранний сигнал итога:** {'; '.join(m.tag(r) for r in ids(x.get('leads')))}"
                     f"{field_claim(x, 'leads')}")
    ps = as_dict(x.get("passport"))
    pp = [f"{w} — {txt(ps.get(k))}" for k, w in (("meaning", "что мерит"), ("calc", "расчёт"), ("frequency", "частота"),
                                                  ("owner", "кто снимает"), ("quality", "качество данных"))
          if txt(ps.get(k))]
    if pp:
        L.append(f"- **Паспорт измерения:** {'; '.join(pp)}{field_claim(x, 'passport')}")
    obs = []
    for o in as_list(x.get("observations")):
        o = as_dict(o)
        extra = [txt(o.get(k)) for k in ("segment", "source", "quality") if txt(o.get(k))]
        obs.append(f"{o.get('at')} — {with_unit(o.get('value'), unit)}" + (f" ({'; '.join(extra)})" if extra else ""))
    if obs:
        L.append(f"- **Замеры:** {' · '.join(obs)}")
    if x.get("role") == "балансирующая":
        good = [as_dict(o) for o in as_list(x.get("observations")) if is_date(as_dict(o).get("at"))
                and is_num(as_dict(o).get("value"))]
        if good and as_dict(x.get("bound")):
            last = max(o["at"] for o in good)
            words = {"ok": "в границе", "warn": "в зоне предупреждения", "breach": "за границей"}
            for o in [o for o in good if o["at"] == last]:
                zone = bal_zone(o["value"], as_dict(x.get("bound")), as_dict(x.get("reaction")).get("warn_at"))
                seg = f", {txt(o.get('segment'))}" if txt(o.get("segment")) else ""
                L.append(f"- **Последний замер:** {with_unit(o['value'], unit)} ({last}{seg}) — {words[zone]}")
    hs = m.hyps_on_metric.get(i, [])
    if hs and x.get("role") == "балансирующая":
        L.append(f"- **Удерживают гипотезы:** {hyp_list(m, hs)}")
    elif hs:
        moves = []
        for h in hs:
            e = next((as_dict(e) for e in as_list(h.get("effects")) if sid(as_dict(e).get("metric")) == i), {})
            d = EFFECT_DIR.get(e.get("direction"), "?")
            ch = f" на {shift_words(e['change'], unit)}" if is_num(e.get("change")) else ""
            moves.append(f"{m.tag(sid(h.get('id')))} — {d}{ch}")
        L.append(f"- **Двигают гипотезы:** {'; '.join(moves)}")
    L += bullets("Связь", [ref_words(r) for r in as_list(x.get("refs"))], "Связи")
    L += side_lines(m, i)
    return L + [""]


def subject_md(m: Model, s: dict) -> list[str]:
    i = sid(s.get("id")) or "?"
    L = [f"#### {i}. {txt(s.get('name'))}{field_claim(s, 'name')}", ""]
    tags = ["негативный субъект" + field_claim(s, "negative") if s.get("negative") is True else "субъект"]
    if s.get("decision") in DECISION_ROLE:
        tags.append(DECISION_ROLE[s["decision"]] + field_claim(s, "decision"))
    if is_int(s.get("weight")):
        tags.append(f"сила {s['weight']}")
    if ids(s.get("targets")):
        tags.append(f"влияет на {', '.join(ids(s.get('targets')))}{field_claim(s, 'targets')}")
    if ids(s.get("deflects")):
        tags.append(f"уводит {', '.join(ids(s.get('deflects')))}{field_claim(s, 'deflects')}")
    L += [" · ".join(tags) + claim_note(s.get("claim")), ""]
    if txt(s.get("situation")):
        L.append(f"- **Ситуация:** {txt(s.get('situation'))}{field_claim(s, 'situation')}")
    mos = [mo for mo in as_list(s.get("motives")) if isinstance(mo, dict)]
    if mos:
        L.append("- **Мотивы:**")
        for mo in mos:
            j = sid(mo.get("id")) or "?"
            tags = [j, MOTIVE_KIND.get(mo.get("kind"), "?") + field_claim(mo, "kind")]
            if is_int(mo.get("weight")):
                tags.append(f"сила {mo['weight']}")
            line = f"  - {' · '.join(tags)} — {txt(mo.get('text'))}{field_claim(mo, 'text')}{claim_note(mo.get('claim'))}"
            hs = m.hyps_on_motive.get(j, [])
            if hs:
                line += f"; на него опирается {', '.join(sid(h.get('id')) or '?' for h in hs)}"
            L.append(line)
            L += [f"    - {ref_words(r)}" for r in as_list(mo.get("refs")) if isinstance(r, dict)]
            for extra in side_lines(m, j):
                L.append("    " + extra)
    hs = m.hyps_on_subject.get(i, [])
    if hs:
        L.append(f"- **Гипотезы:** {hyp_list(m, hs)}")
    L += bullets("Связь", [ref_words(r) for r in as_list(s.get("refs"))], "Связи")
    L += side_lines(m, i)
    return L + [""]


def hypothesis_md(m: Model, h: dict) -> list[str]:
    i = sid(h.get("id")) or "?"
    title = txt(h.get("name")) or short(h.get("then") or h.get("if"), 60) or i
    version = f" в{h['version']}" if is_int(h.get("version")) and h["version"] > 1 else ""   # рядом с номером, без «·»
    L = [f"#### {i}{version}. {title}{field_claim(h, 'name')}", ""]
    tags = [FORM.get(h.get("form"), "?") + field_claim(h, "form")]
    if h.get("form") == "прямая":
        if sid(h.get("goal")):
            tags.append(f"бьёт в {sid(h.get('goal'))}{field_claim(h, 'goal')}")
    else:
        if ids(h.get("subjects")):
            tags.append(f"субъект {', '.join(ids(h.get('subjects')))}{field_claim(h, 'subjects')}")
        if ids(h.get("motives")):
            tags.append(f"опирается на {', '.join(ids(h.get('motives')))}{field_claim(h, 'motives')}")
    if is_int(h.get("weight")):
        tags.append(f"сила {h['weight']}")
    if is_int(h.get("cost")):
        tags.append(f"стоимость проверки {h['cost']}")
    L += [" · ".join(tags) + claim_note(h.get("claim")), ""]
    for key, word in (("if", "если"), ("then", "то"), ("because", "потому что")):
        L += [f"> {lead_bold(h.get(key), word)}{field_claim(h, key)}" if txt(h.get(key)) else f"> _«{word}» не записано_",
              ">"]
    effects = [effect_words(m, e) for e in as_list(h.get("effects")) if isinstance(e, dict)]
    L += [f"> **тогда:** {'; '.join(effects) if effects else '_не записано_'}{field_claim(h, 'effects')}", ""]
    # строка состояний — пары «поле: слово» столбиком, как в нотации (notation.md § 8)
    res, ver = h.get("resource") or "кандидат", h.get("verification") or "не спроектирована"
    st = [f"ресурс: {RESOURCE.get(res, res)}", f"проверка: {VERIFICATION.get(ver, ver)}"]
    if h.get("confidence") in CONFIDENCE:
        st.append(f"уверенность: {CONFIDENCE[h['confidence']]}")
    ts = m.tasks_of.get(i, [])
    st.append(f"задачи: {exec_words(ts) if ts else 'нет'}")
    L += ["- **Состояние:**"] + [f"  - {x}" for x in st]
    if txt(h.get("downside")):
        L.append(f"- **Негативный эффект:** {txt(h.get('downside'))}{field_claim(h, 'downside')}")
    if txt(h.get("apply_cost")):
        L.append(f"- **Цена применения:** {txt(h.get('apply_cost'))}")
    ch = as_dict(h.get("check"))
    card = []
    for key, word in CHECK_FIELDS:
        v = ch.get(key)
        if key == "metric" and sid(v):
            card.append(f"{word} — {m.tag(sid(v))}")
        elif key == "evidence" and v in EVIDENCE:
            card.append(f"{word} — {EVIDENCE[v]}")
        elif key == "alternatives" and texts(v):
            card.append(f"{word} — {'; '.join(texts(v))}")
        elif isinstance(v, str) and txt(v):
            card.append(f"{word} — {txt(v)}")
    if card:
        L.append(f"- **Карточка проверки:**{field_claim(h, 'check')}")
        L += [f"  - {x}" for x in card]
    if txt(ch.get("result")):
        L.append(f"- **Итог проверки:** {txt(ch.get('result'))}" + (f" ({ch['at']})" if is_date(ch.get("at")) else ""))
    if txt(h.get("conclusion")):
        L.append(f"- **Вывод:** {txt(h.get('conclusion'))}")
    L += bullets("Возврат в анализ", [ref_words(r) for r in as_list(ch.get("refs"))])
    for d in m.decisions_on.get(i, []):
        L.append(f"- **Решение в силе:** {decision_words(d)}")
    if ts:
        L.append("- **Задачи:** " + "; ".join(
            f"{sid(t.get('id')) or '?'} «{txt(t.get('text'))}» — {WORK.get(t.get('work') or 'проверка', '?')}, "
            f"{EXECUTION.get(t.get('execution') or 'не начато', '?')}" for t in ts))
    L += bullets("Связь", [ref_words(r) for r in as_list(h.get("refs"))], "Связи")
    L += side_lines(m, i)
    return L + [""]


def decision_words(d) -> str:
    what = d.get("what")
    s = f"{sid(d.get('id')) or '?'} — {DECISION_WHAT.get(what, '?')}"
    if is_int(d.get("version")):
        s += f", к версии {d['version']}"
    s += f": {txt(d.get('basis'))}"
    who = ", ".join(x for x in (txt(d.get("by")), d.get("at") if is_date(d.get("at")) else "",
                                OCCASION.get(d.get("occasion") or "каденция", "")) if x)
    return s + (f" ({who})" if who else "")


def task_rows(m: Model, ts) -> list[str]:
    L = ["| № | задача | тип | ветка | исполнитель | срок | расход | исполнение |", "|---|---|---|---|---|---|---|---|"]
    for t in ts:
        text = md_cell(t.get("text")) + field_claim(t, "text") + claim_note(t.get("claim"))
        if isinstance(t.get("url"), str) and t["url"]:
            text += f" ([трекер]({t['url']}))"
        branch = ", ".join(ids(t.get("hypotheses"))) or (f"снимает {sid(t.get('blocker'))}" if sid(t.get("blocker"))
                                                         else "—")
        work = t.get("work") or "проверка"
        L.append(f"| {sid(t.get('id')) or '?'} | {text} | {WORK.get(work, work)} | {branch} | "
                 f"{md_cell(t.get('executor'))} | {t.get('deadline') if is_date(t.get('deadline')) else '—'} | "
                 f"{md_cell(t.get('spend'))} | {EXECUTION.get(t.get('execution') or 'не начато', '?')} |")
    return L


def render_md(m: Model, slug: str, h: str) -> str:
    p = m.passport
    lay = Layout(m)
    L = [f"<!-- Собрано утилитой hm.py build из map.yaml — руками не править: правьте map.yaml и соберите заново "
         f"(hm.py build). Хэш map.yaml: sha256:{h} -->", ""]
    L += [f"# {txt(p.get('name')) or slug}{field_claim(p, 'name')}", ""]
    head = ["Карта гипотез"]
    if p.get("kind") in KIND:
        head.append(f"{p['kind']} контур")
    if p.get("status") in STATUS:
        head.append(f"{STATUS[p['status']]} (`{p['status']}`)")
    L += [" · ".join(head), ""]
    nb = sum(1 for x in m.metrics if x.get("role") == "балансирующая")
    L += [f"Целей {len(m.goals)} · метрик {len(m.metrics)}: основных {len(m.metrics) - nb}, балансирующих {nb} · "
          f"субъектов {len(m.subjects)}, мотивов {len(m.motives)} · гипотез {len(m.hypotheses)} · задач {len(m.tasks)} · "
          f"блокеров {len(m.blockers)} · заметок {len(m.notes)} · решений {len(m.decisions)}", "",
          HOW_TO_READ, ""]

    # паспорт
    c, cad, par = as_dict(p.get("contour")), as_dict(p.get("cadence")), as_dict(p.get("parent"))
    cadence = ""
    if cad.get("rhythm") in RHYTHM:
        cadence = RHYTHM[cad["rhythm"]]
        when = [f"последняя {cad['last']}" if is_date(cad.get("last")) else "",
                f"следующая {cad['next']}" if is_date(cad.get("next")) else ""]
        cadence += "".join(f" · {w}" for w in when if w)
        if txt(cad.get("note")):
            cadence += f" — {txt(cad.get('note'))}"
    parent = None
    if sid(par.get("map")):
        pel = sid(par.get("element"))
        word = "гипотеза" if (parse_id(pel) or ("",))[0] == "Г" else "задача"
        parent = f"{word} {pel or '?'} карты `{sid(par.get('map'))}`" + (f" — {txt(par.get('why'))}"
                                                                          if txt(par.get("why")) else "")
    contour_claim = field_claim(p, "contour")
    owner, owner_at = txt(p.get("owner")), txt(p.get("owner_stakeholder"))
    rows = [("Карта", txt(p.get("name"))),
            ("Контур", p["kind"] if p.get("kind") in KIND else ""),
            ("Статус", f"{STATUS[p['status']]} (`{p['status']}`)" if p.get("status") in STATUS else ""),
            ("Владелец карты", f"{owner} (`{owner_at}`)" if owner and owner_at else owner or
             (f"`{owner_at}`" if owner_at else "")),
            ("Чья стратегия и кто решает", txt(c.get("decides")) + (contour_claim if txt(c.get("decides")) else "")),
            ("Горизонт", txt(c.get("horizon"))), ("Ресурс", txt(c.get("resource"))),
            ("Граница", txt(c.get("boundary"))), ("Родитель", parent), ("Каденция", cadence),
            ("Авторы", "; ".join(texts(p.get("authors"))))]
    L += ["## Паспорт", "", "| поле | значение |", "|---|---|"]
    L += [f"| {k} | {md_cell(v) if v else ('—' if v is None else '— не заполнено')} |" for k, v in rows]
    L.append("")
    if txt(p.get("context")):
        L += [f"**Контекст.** {txt(p.get('context'))}{field_claim(p, 'context')}", ""]
    L += bullets("Связь карты", [ref_words(r) for r in as_list(p.get("refs"))], "Связи карты")
    L += bullets("Заметка о карте", [note_words(n) for n in m.notes_on.get(None, [])], "Заметки о карте")
    if L[-1] != "":
        L.append("")

    # цепочки по целям
    shown_subjects = set()
    for g in m.goals:
        gi = sid(g.get("id")) or "?"
        mission = g.get("kind") == "миссия"
        name = txt(g.get("name")) or short(g.get("text"), 60)
        L += [f"## {'Миссия' if mission else 'Цель'} {gi}. {name}{field_claim(g, 'name')}", ""]
        meta = ["миссия" if mission else "цель"]
        if is_date(g.get("deadline")):
            meta.append(f"срок {g['deadline']}")
        if sid(g.get("parent")):
            meta.append(f"работает на {m.who(sid(g.get('parent')))}")
        kids = [sid(x.get("id")) for x in m.goals if sid(x.get("parent")) == gi and sid(x.get("id"))]
        if kids:
            meta.append(f"на неё работают {', '.join(kids)}")
        L += [" · ".join(meta) + claim_note(g.get("claim")), ""]
        if txt(g.get("text")):
            L += [f"{txt(g.get('text'))}{field_claim(g, 'text')}", ""]
        side = bullets("Связь", [ref_words(r) for r in as_list(g.get("refs"))], "Связи") + side_lines(m, gi)
        if side:
            L += side + [""]
        ms = [x for x in m.metrics if lay.home.get(sid(x.get("id"))) == gi]
        if ms:
            L += ["### Метрики", ""]
            for x in ms:
                L += metric_md(m, x)
        hs = [x for x in m.hypotheses if lay.home.get(sid(x.get("id"))) == gi]
        ss = [x for x in m.subjects if lay.home.get(sid(x.get("id"))) == gi]
        near = []
        for h in hs:
            for si in ids(h.get("subjects")):
                if si in m.el and lay.home.get(si) != gi and si not in near:
                    near.append(si)
        if ss or near:
            L += ["### Субъекты и мотивы", ""]
            for s in ss:
                L += subject_md(m, s)
                shown_subjects.add(sid(s.get("id")))
            if near:
                L += [f"Ещё гипотезы цели опираются на {', '.join(m.who(si) for si in near)} — "
                      f"{'он описан' if len(near) == 1 else 'они описаны'} у своих целей.", ""]
        if hs:
            L += ["### Гипотезы", ""]
            for h in hs:
                L += hypothesis_md(m, h)
        ts = [t for t in m.tasks if lay.home.get(sid(t.get("id"))) == gi and t.get("parked") is not True]
        if ts:
            L += ["### Задачи", ""] + task_rows(m, ts) + [""]

    # вне цепочек целей
    loose = [t for t in m.tasks if not lay.home.get(sid(t.get("id"))) and t.get("parked") is not True]
    if loose:
        L += ["## Задачи вне веток", "", "Обязательства, поддержание и работа без гипотезы — с основанием.", ""]
        L += task_rows(m, loose) + [""]
    parked = [t for t in m.tasks if t.get("parked") is True]
    if parked:
        L += ["## Парковка", "", "Задачи без ветки и без ресурса: их не удаляют, пока не найдётся ветка.", "",
              "| № | задача | тип | почему на парковке |", "|---|---|---|---|"]
        for t in parked:
            work = t.get("work") or "проверка"
            L.append(f"| {sid(t.get('id')) or '?'} | {md_cell(t.get('text'))} | {WORK.get(work, work)} | "
                     f"{md_cell(t.get('basis'))} |")
        L.append("")
    orphans = [x for x in m.metrics + m.subjects + m.hypotheses if not lay.home.get(sid(x.get("id")))]
    if orphans:
        L += ["## Вне цепочек", "", "Элементы, которые не дошли до цели карты: связь не записана или ведёт в пустоту.",
              ""]
        for x in orphans:
            if x in m.metrics:
                L += metric_md(m, x)
            elif x in m.subjects:
                L += subject_md(m, x)
            else:
                L += hypothesis_md(m, x)

    # блокеры
    if m.blockers:
        L += ["## Блокеры", "", "Неизвестное, которое держит проработку: снимают действиями, а не догадкой.", "",
              "| № | у чего | чего не знаем | что сделать | кто | срок |", "|---|---|---|---|---|---|"]
        for b in m.blockers:
            L.append(f"| {sid(b.get('id')) or '?'} | {', '.join(ids(b.get('about'))) or '—'} | "
                     f"{md_cell(b.get('reason'))} | {md_cell('; '.join(texts(b.get('actions'))))} | "
                     f"{md_cell(b.get('owner'))} | {b.get('deadline') if is_date(b.get('deadline')) else '—'} |")
        L.append("")

    # итоги проверок
    checked = [h for h in m.hypotheses if (h.get("verification") or "не спроектирована") != "не спроектирована"]
    if checked:
        L += ["## Итоги проверок", "", "Сделанные задачи гипотезу не подтверждают: итог — по карточке проверки.", "",
              "| гипотеза | проверка | уверенность | итог | вывод | решение |", "|---|---|---|---|---|---|"]
        for h in checked:
            hi, ch = sid(h.get("id")) or "?", as_dict(h.get("check"))
            ver = h.get("verification")
            res = txt(ch.get("result")) + (f" ({ch['at']})" if is_date(ch.get("at")) else "")
            if not txt(ch.get("result")) and txt(ch.get("window")):
                res = f"окно — {txt(ch.get('window'))}"
            dec = "; ".join(f"{sid(d.get('id')) or '?'} — {DECISION_WHAT.get(d.get('what'), '?')}"
                            for d in m.decisions_on.get(hi, []))
            L.append(f"| {md_cell(m.tag(hi))} | {VERIFICATION.get(ver, ver)} | "
                     f"{CONFIDENCE.get(h.get('confidence'), '—')} | {md_cell(res)} | {md_cell(h.get('conclusion'))} | "
                     f"{md_cell(dec)} |")
        L.append("")

    # решения
    if m.decisions:
        L += ["## Решения", "", "В силе — одно решение на ветку; история решений — в git.", "",
              "| № | ветка | решение | основание | кто | когда | повод |", "|---|---|---|---|---|---|---|"]
        for d in m.decisions:
            what = d.get("what")
            ver = f", версия {d['version']}" if is_int(d.get("version")) else ""
            L.append(f"| {sid(d.get('id')) or '?'} | {sid(d.get('about')) or '?'}{ver} | "
                     f"{DECISION_WHAT.get(what, '?')} | {md_cell(d.get('basis'))} | {md_cell(d.get('by'))} | "
                     f"{d.get('at') if is_date(d.get('at')) else '—'} | "
                     f"{OCCASION.get(d.get('occasion') or 'каденция', '—')} |")
        L.append("")

    # каденция
    L += ["## Каденция", ""]
    if cadence:
        L += [f"Ритм — {cadence}.", ""]
    else:
        L += ["Ритм каденции не задан.", ""]
    pack = []
    for h in m.hypotheses:
        if h.get("resource") in ("выбрана", "приостановлена"):
            hi, ch = sid(h.get("id")), as_dict(h.get("check"))
            ver = h.get("verification") or "не спроектирована"
            pack.append(f"{m.tag(hi)} — ресурс: {RESOURCE[h['resource']]}, проверка: {VERIFICATION.get(ver, ver)}" +
                        (f", окно — {txt(ch.get('window'))}" if txt(ch.get("window")) and ver == "сбор данных" else ""))
    for x in m.metrics:
        if x.get("role") != "балансирующая" or not as_dict(x.get("bound")):
            continue
        good = [as_dict(o) for o in as_list(x.get("observations")) if is_date(as_dict(o).get("at"))
                and is_num(as_dict(o).get("value"))]
        if good:
            last = max(o["at"] for o in good)
            zones = {bal_zone(o["value"], as_dict(x.get("bound")), as_dict(x.get("reaction")).get("warn_at"))
                     for o in good if o["at"] == last}
            word = "за границей" if "breach" in zones else "в зоне предупреждения" if "warn" in zones else "в границе"
            pack.append(f"{m.tag(sid(x.get('id')))} — последний замер {last}: {word}")
    for b in m.blockers:
        if is_date(b.get("deadline")):
            pack.append(f"блокер {sid(b.get('id'))} — срок {b['deadline']}")
    busy = [sid(t.get("id")) for t in m.tasks if t.get("execution") == "в работе" and sid(t.get("id"))]
    if busy:
        pack.append(f"задачи в работе — {', '.join(busy)}")
    if pack:
        L += ["К следующей каденции — что сверить:", ""] + [f"- {x}" for x in pack] + [""]

    # группы
    if m.groups:
        L += ["## Группы", "", "| № | имя | элементы |", "|---|---|---|"]
        L += [f"| {sid(g.get('id')) or '?'} | {md_cell(g.get('name'))} | {', '.join(ids(g.get('members'))) or '—'} |"
              for g in m.groups]
        L.append("")

    # связи
    refs = m.refs()
    if refs:
        L += ["## Связи с другими слоями и методами", "", "Связь живёт у элемента ниже по потоку; обратную сторону "
              "сводят аудит и приложения.", "", "| элемент | род | адрес | пояснение |", "|---|---|---|---|"]
        for owner, where, r in refs:
            whom = (m.tag(owner) if owner else "карта") + (" — карточка проверки" if where == "check" else "")
            L.append(f"| {md_cell(whom)} | {md_cell(r.get('rel'))} | `{md_cell(r.get('ref'))}` | "
                     f"{md_cell(r.get('why'))} |")
        L.append("")
    return "\n".join(L).rstrip() + "\n"


def build_one(path: Path, repo: Path) -> int:
    data, err = load_own(path)
    if err or not isinstance(data, dict):
        print(f"не собран: {show(path, repo)} {err or 'пуст или не словарь'} — исправьте map.yaml")
        return EXIT_FINDINGS
    errs = schema_errors("map", data)
    if errs:
        print(f"не собран: {show(path, repo)} не проходит схему — сначала hm.py check:")
        for pth, (what, fix) in errs[:20]:
            print(f"  {fmt_path(pth)}: {what} — {fix}")
        if len(errs) > 20:
            print(f"  … и ещё {len(errs) - 20}")
        return EXIT_FINDINGS
    md = render_md(Model(data), path.parent.name, source_hash(data))
    target = path.parent / "map.md"
    old = target.read_text(encoding="utf-8") if target.is_file() else None
    if old == md:
        print(f"без изменений: {show(target, repo)}")
    else:
        target.write_text(md, encoding="utf-8")
        print(f"собран: {show(target, repo)}")
    return EXIT_OK


def cmd_build(maps: list[Path], repo: Path) -> int:
    if not maps:
        print(f"карт нет: в {show(repo / DOCS_HM, repo)}/ нет */map.yaml")
        return EXIT_OK
    rc = EXIT_OK
    for p in maps:
        rc = max(rc, build_one(p, repo))
    return rc


# ------------------------------------------------------------------ new, next

def slugify(name: str, limit: int = 48) -> str:
    s = "".join(TRANSLIT.get(ch, ch) for ch in name.lower())
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if len(s) > limit:
        s = s[:limit].rsplit("-", 1)[0] if "-" in s[:limit] else s[:limit]
    return s.strip("-")


def yq(s: str) -> str:
    """Строка YAML в двойных кавычках (JSON-строка — валидный YAML)."""
    return json.dumps(s, ensure_ascii=False)


def new_map_text(name: str, kind: str, goal: str | None, parent: tuple | None) -> str:
    L = ["# Карта гипотез: элементы и связи по схеме .claude/skills/hypothesis-map-deep-dive/schemas/map.schema.json.",
         "# Читаемый вид — map.md рядом, его собирает hm.py build; номер нового элемента выдаёт hm.py next <карта> <вид>.",
         "hm: 1",
         "issued: {goal: 1}",
         "map:",
         f"  name: {yq(name)}",
         f"  kind: {kind}",
         "  status: draft",
         "  # owner: Владелец карты — роль и имя: бюджет, целостность, каденции, запросы на изменение",
         "  # owner_stakeholder: business:stakeholder:<slug> — его строка в docs/business/stakeholder.md, с правом "
         "«владелец карты гипотез»",
         "  # contour:",
         "  #   decides: чья стратегия и кто решает о цели и ресурсе",
         "  #   horizon: на какой срок цель и прогноз",
         "  #   resource: люди, деньги и время контура",
         "  #   boundary: что вне карты и ею не меняется",
         "  # cadence: {rhythm: квартал, next: \"YYYY-MM-DD\"}",
         "  # authors: [кто строит карту — роль и имя]",
         "  # context: бизнес, как сейчас, что болит — для читателя, который на сессиях не был"]
    if parent:
        L += ["  parent:", f"    map: {parent[0]}", f"    element: {parent[1]}",
              "    # why: что раскрывает нижняя карта"]
    L += ["goals:", "  - id: Ц-1"]
    if goal:
        L.append(f"    text: {yq(goal)}")
    else:
        L += ["    # признаки, по которым поймём, что успех достигнут, — словами заказчика, без чисел: числа — в метриках",
              f"    text: {yq('—')}"]
    if not parent:
        L += ["    # refs:", "    #   - ref: business:business-problem:<slug>", "    #     rel: служит",
              "    #     why: какие признаки цели закрывают проблему"]
    return "\n".join(L) + "\n"


def cmd_new(name: str, kind: str, goal: str | None, parent: str | None, repo: Path) -> int:
    base = slugify(name)
    if not base:
        raise UsageError(f"из имени «{name}» не выходит slug: нужны буквы или цифры")
    root = repo / DOCS_HM
    par = None
    if parent:
        pmap, _, pel = parent.partition("/")
        p = parse_id(pel)
        if not SLUG.match(pmap) or not p or p[0] not in ("З", "Г"):
            raise UsageError(f"--parent {parent}: нужно «карта/номер» задачи или гипотезы верхней карты, например "
                             "clinic/З-3")
        upper = root / pmap / "map.yaml"
        if not upper.is_file():
            raise UsageError(f"--parent {parent}: верхней карты нет — нет файла {show(upper, repo)}")
        data, err = load_own(upper)
        if err or not isinstance(data, dict):
            raise UsageError(f"--parent {parent}: верхняя карта {show(upper, repo)} {err or 'пуста или не словарь'} — "
                             "сначала hm.py check")
        if pel not in Model(data).el:
            raise UsageError(f"--parent {parent}: в карте {pmap} нет {pel}")
        par = (pmap, pel)
    slug, k = base, 1
    while (root / slug).exists():
        k += 1
        slug = f"{base}-{k}"
    print(f"завожу как `{slug}`")
    folder = root / slug
    folder.mkdir(parents=True)
    path = folder / "map.yaml"
    path.write_text(new_map_text(name, kind, goal, par), encoding="utf-8")
    print(f"создан: {show(path, repo)}")
    build_one(path, repo)
    print("дальше: паспорт — Владелец, рамка, контекст" + ("" if goal else ", текст цели словами заказчика") +
          f"; что не заполнено, покажет hm.py check {slug}")
    return EXIT_OK


def kind_key(arg: str) -> str:
    a = arg.strip()
    if a.upper() in PREFIX_KIND:
        return PREFIX_KIND[a.upper()]
    if a.lower() in KIND_PREFIX:
        return a.lower()
    if a.lower().replace("ё", "е") in KIND_ALIASES:
        return KIND_ALIASES[a.lower().replace("ё", "е")]
    raise UsageError(f"вид «{arg}» не знаю: буквы номера ({', '.join(PREFIX_ORDER)}), слово (гипотеза, задача, "
                     f"блокер…) или ключ issued ({', '.join(KIND_PREFIX)})")


def set_issued(text: str, key: str, n: int) -> str:
    """issued.<key> = n правкой текста: комментарии, порядок и вид файла остаются как были."""
    lines = text.split("\n")
    start = next((k for k, ln in enumerate(lines) if re.match(r"^issued\s*:", ln)), None)
    if start is None:
        at = next((k for k, ln in enumerate(lines) if re.match(r"^hm\s*:", ln)), None)
        lines.insert(at + 1 if at is not None else 0, f"issued: {{{key}: {n}}}")
        return "\n".join(lines)
    rest = lines[start].split(":", 1)[1]
    body = rest.split("#", 1)[0].strip()
    item = re.compile(rf"(?<![\w-]){key}(['\"]?\s*:\s*)\d+")           # ключ бывает и в кавычках
    if body.startswith("{"):
        depth, end, close, inner = 0, None, None, ""
        for k in range(start, len(lines)):
            offset = len(lines[k]) - len(rest) if k == start else 0
            seg = (rest if k == start else lines[k]).split("#", 1)[0]
            for j, ch in enumerate(seg):
                if ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        end, close = k, offset + j
                        break
                elif depth:
                    inner += ch
            if end is not None:
                break
        if end is None:
            raise UsageError("issued: не закрыта фигурная скобка — исправьте map.yaml")
        found = False
        for k in range(start, end + 1):
            if item.search(lines[k].split("#", 1)[0]):
                lines[k] = item.sub(lambda mt: f"{key}{mt.group(1)}{n}", lines[k], count=1)
                found = True
                break
        if not found:
            ln = lines[end]
            sep = ", " if inner.strip() else ""
            lines[end] = ln[:close].rstrip() + f"{sep}{key}: {n}" + ln[close:]
        return "\n".join(lines)
    if body:
        raise UsageError("issued в map.yaml — не словарь: исправьте его по схеме")
    k, last, indent = start + 1, start, None
    while k < len(lines):
        ln = lines[k]
        if not ln.strip() or ln.lstrip().startswith("#"):
            k += 1
            continue
        if not ln[:1].isspace():
            break
        mt = re.match(rf"^(\s+['\"]?){key}(['\"]?\s*:\s*)\d+(.*)$", ln)
        if mt:
            lines[k] = f"{mt.group(1)}{key}{mt.group(2)}{n}{mt.group(3)}"
            return "\n".join(lines)
        indent = indent or re.match(r"^(\s+)", ln).group(1)
        last = k
        k += 1
    lines.insert(last + 1, f"{indent or '  '}{key}: {n}")
    return "\n".join(lines)


def cmd_next(map_arg: str, kind_arg: str, repo: Path) -> int:
    path = resolve_maps([map_arg], repo)[0]
    key = kind_key(kind_arg)
    prefix = KIND_PREFIX[key]
    text = path.read_text(encoding="utf-8")
    data, err = load_own(path)
    if err or not isinstance(data, dict):
        print(f"номер не выдан: {show(path, repo)} {err or 'пуст или не словарь'} — сначала hm.py check",
              file=sys.stderr)
        return EXIT_FINDINGS
    used = max([p[1] for p in (parse_id(sid(e.get("id"))) for e in Model(data).all) if p and p[0] == prefix],
               default=0)
    have = as_dict(data.get("issued")).get(key)
    have = have if is_int(have) else 0
    n = max(have, used) + 1
    new, err2 = set_issued(text, key, n), None
    try:                                                # правка текста не должна добавить второй такой же ключ
        check = None if loose_yaml(new) else yaml_load(new)
    except yaml.YAMLError:
        check = None
    before, after = copy.deepcopy(data), copy.deepcopy(as_dict(check))
    as_dict(before.get("issued")).pop(key, None)
    as_dict(after.get("issued")).pop(key, None)
    if not before.get("issued"):
        before.pop("issued", None)
    if not after.get("issued"):
        after.pop("issued", None)
    if as_dict(as_dict(check).get("issued")).get(key) != n or _canon(before) != _canon(after):
        err2 = "правка счётчика задела другие поля"
    if err2:
        print(f"номер не выдан: {err2} — измените issued.{key} руками: {n}", file=sys.stderr)
        return EXIT_FINDINGS
    path.write_text(new, encoding="utf-8")
    note = f" (счётчик отставал: {have}, а номера доходили до {prefix}-{used})" if used > have else ""
    arg = path.parent.name if path == (repo / DOCS_HM / path.parent.name / "map.yaml").resolve() else show(path.parent, repo)
    print(f"выдан {prefix}-{n}: issued.{key} в {show(path, repo)} — {n}{note}; запишите элемент и соберите map.md — "
          f"hm.py build {arg}", file=sys.stderr)
    print(f"{prefix}-{n}")
    return EXIT_OK


# ------------------------------------------------------------------ prep-pdf

AUDIENCES = ("facilitator", "participants")
KIND_LEAD = {
    "обучающая встреча":
        "На обучающей встрече разберём, как устроена карта гипотез, на вашей же цели: одну цепочку доведём от цели и "
        "чисел до людей, их мотивов, идеи и пары задач — так, чтобы её мог прочесть тот, кого на встрече не было.",
    "стратсессия":
        "На стратсессии соберём стратегию явно: какой результат нужен, по каким числам его видно, чьё поведение эти "
        "числа двигает и почему наши идеи изменят это поведение. Итог — карта с приоритетами, задачами проверки и "
        "Владельцем, который ведёт её дальше.",
    "каденция":
        "На каденции сверим карту с тем, что произошло: что сработало и почему, где числа подошли к границам, что "
        "застряло, — и по каждой ветке решим, продолжить, изменить, остановить или масштабировать.",
}
KIND_TALK = {
    "обучающая встреча":
        "Это учебная встреча: ведущий подсказывает форму — где цель, где число, где человек и его мотив, — а "
        "содержание ваше. Ошибиться нельзя: неточные места сразу видно, и их правят вместе. После встречи будет "
        "домашка — свои цепочки на общей карте, — и станет понятно, как её делать.",
    "стратсессия":
        "Каждую часть карты сначала обдумывает каждый сам, потом обсуждаем вместе — так слышно всех, а не самого "
        "громкого. Говорите своими словами: ведущий запишет их на карту как есть и будет вслух сверять связи. "
        "«Не знаю» — нормальный ответ: такое место станет вопросом или задачей исследования, а не догадкой. "
        "Спорим об идеях, а не о людях; приоритеты расставим способом, о котором договорились заранее, — по "
        "влиянию и цене проверки, а не по должности.",
    "каденция":
        "Сначала смотрим на факты — замеры метрик и границ, итоги проверок, сделанные и застрявшие задачи, — "
        "потом решаем. Сделанная задача ещё не значит, что идея сработала: решают числа и итоги проверок. По "
        "каждому решению записываем, кто решил и на каких данных.",
}


def esc(s) -> str:
    return html.escape(txt(s) if not isinstance(s, str) else s.strip(), quote=True)


def css_string(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def when_words(at: str) -> str:
    """Время записи для человека: «2026-11-20, 17:40 (+03:00)»; не по форме — как есть."""
    t = ctx.parse_at(at)
    return f"{t:%Y-%m-%d, %H:%M} ({'UTC' if at.endswith('Z') else at[-6:]})" if t else at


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


def kv_grid(pairs, cls="cover-grid", skip_empty=False) -> str:
    cells = []
    for k, v in pairs:
        if skip_empty and not v:
            continue
        val = esc(v) if v else '<span class="muted">—</span>'
        cells.append(f'<div class="kv"><div class="k">{esc(k)}</div><div class="v">{val}</div></div>')
    return f'<div class="{cls}">' + "".join(cells) + "</div>" if cells else ""


class Prep:
    """prep.yaml и карта к нему — общее для обоих документов."""

    def __init__(self, prep: dict, m: Model | None, map_rel: str):
        self.prep, self.m, self.map_rel = prep, m, map_rel
        self.session, self.contour = as_dict(prep.get("session")), as_dict(prep.get("contour"))
        self.passport = m.passport if m is not None else {}
        self.participants = [as_dict(x) for x in as_list(prep.get("participants"))]
        self.pid = {sid(p.get("id")): p for p in self.participants}
        self.kind = self.session.get("kind") if self.session.get("kind") in SESSION_KIND else "стратсессия"
        self.title = txt(prep.get("title")) or "Подготовка к стратсессии"
        self.map_name = txt(self.passport.get("name"))

    def fr(self, key):
        """Рамка: из prep.yaml, иначе из паспорта карты."""
        return txt(self.contour.get(key)) or txt(as_dict(self.passport.get("contour")).get(key))

    @staticmethod
    def person(p) -> str:
        return " — ".join(x for x in (txt(p.get("role")), txt(p.get("name"))) if x)

    def people(self, xs) -> str:
        return ", ".join(self.person(self.pid[sid(x)]) if sid(x) in self.pid else f"{sid(x)} (нет среди участников)"
                         for x in as_list(xs))

    def meeting(self):
        s = self.session
        return [("Встреча", SESSION_KIND[self.kind]), ("Когда", txt(s.get("when"))),
                ("Длительность", f"{s['duration']} минут" if is_int(s.get("duration")) else ""),
                ("Формат", FORMAT.get(s.get("format"), "")), ("Фасилитатор-технолог", txt(s.get("facilitator"))),
                ("Технолог", txt(s.get("technologist"))), ("Заказчик", txt(s.get("customer"))),
                ("Владелец карты", txt(s.get("owner")) or txt(self.passport.get("owner")))]

    def frame(self):
        return [("Чья стратегия и кто решает", self.fr("decides")),
                ("Цель — словами заказчика", txt(self.contour.get("goal"))),
                ("Почему сейчас", txt(self.contour.get("why_now"))), ("Горизонт", self.fr("horizon")),
                ("Ресурс", self.fr("resource")), ("Граница", self.fr("boundary"))]

    def agenda_table(self, with_goal: bool) -> str:
        agenda = [as_dict(x) for x in as_list(self.prep.get("agenda"))]
        if not agenda:
            return ""
        t, trs = 0, []
        for a in agenda:
            mins = a.get("minutes") if is_int(a.get("minutes")) else 0
            goal = f'<td class="muted">{esc(a.get("goal"))}</td>' if with_goal else ""
            trs.append(f'<tr><td class="num-cell">{minutes(t)}–{minutes(t + mins)}</td><td class="num-cell">{mins}</td>'
                       f'<td class="strong">{esc(a.get("topic"))}</td>{goal}</tr>')
            t += mins
        dur = self.session.get("duration") if is_int(self.session.get("duration")) else None
        note = f"Всего {t} мин" + (f" из {dur}" if dur else "")
        if dur and dur != t:
            note += f" — план {'длиннее' if t > dur else 'короче'} встречи на {abs(t - dur)} мин"
        cols = ('<col style="width:14%"><col style="width:7%"><col style="width:37%"><col style="width:42%">'
                if with_goal else '<col style="width:16%"><col style="width:9%"><col style="width:75%">')
        head = "<th>время</th><th>мин</th><th>тема</th>" + ("<th>зачем</th>" if with_goal else "")
        return (f'<table class="tbl agenda"><colgroup>{cols}</colgroup><thead><tr>{head}</tr></thead><tbody>'
                f'{"".join(trs)}</tbody></table><div class="muted small after">{esc(note)}</div>')

    def prioritization(self) -> str:
        pr = as_dict(self.prep.get("prioritization"))
        if not pr:
            return ""
        pairs = [("Способ", PRIORITIZATION.get(pr.get("method"), "")), ("Кто приоритизирует", txt(pr.get("who")))]
        body = kv_grid(pairs, "bounds", skip_empty=True)
        if txt(pr.get("rule")):
            body += f'<p class="after">{esc(pr.get("rule"))}</p>'
        return body + ('<p class="muted small after">Способ договорён до встречи: на ней по нему считают, а не спорят '
                       'о нём. Силу ветки спрашивают до того, как придумывают гипотезу.</p>')

    def month(self) -> str:
        rows = [as_dict(x) for x in as_list(self.prep.get("month"))]
        if not rows:
            return ""
        trs = "".join(f'<tr><td class="num-cell">неделя {w.get("week")}</td><td class="strong">{esc(w.get("focus"))}'
                      f'</td><td class="muted">{esc(w.get("outcome"))}</td></tr>' for w in rows)
        return ('<table class="tbl"><colgroup><col style="width:14%"><col style="width:46%"><col style="width:40%">'
                '</colgroup><thead><tr><th>когда</th><th>что делаем</th><th>что должно быть к концу недели</th></tr>'
                f'</thead><tbody>{trs}</tbody></table>'
                '<p class="muted small after">План — пример, а не регламент: недели сдвигают под людей и данные.</p>')

    def handed(self, h) -> str:
        """Кому задание и кто его сдал: у каждого участника — когда или что ещё не сдано."""
        done = {sid(x.get("from")): txt(x.get("at")) for x in map(as_dict, as_list(h.get("submitted")))}
        who = [esc(self.people([i])) + (f'<div class="muted">сдано {esc(when_words(done[i]))}</div>' if i in done else
                                        '<div class="strong">ещё не сдано</div>') for i in ids(h.get("for"))]
        return html_ul(who) if len(who) > 1 else "".join(who)

    def homework(self, with_submitted: bool) -> str:
        """Домашка. Кто сдал, видит только ведущий (with_submitted): сдачи — не повод для упрёка."""
        rows = [as_dict(x) for x in as_list(self.prep.get("homework"))]
        if not rows:
            return ""
        trs = "".join(f'<tr><td>{self.handed(h) if with_submitted else esc(self.people(h.get("for")))}</td>'
                      f'<td>{esc(h.get("text"))}</td>'
                      f'<td class="muted">{esc(h.get("branch"))}</td><td class="num-cell">{esc(h.get("due"))}</td></tr>'
                      for h in rows)
        return ('<table class="tbl"><colgroup><col style="width:24%"><col style="width:46%"><col style="width:16%">'
                '<col style="width:14%"></colgroup><thead><tr><th>кому</th><th>что сделать</th><th>ветка</th>'
                f'<th>к сроку</th></tr></thead><tbody>{trs}</tbody></table>')

    def pack(self, with_materials: bool) -> str:
        items = [esc(p.get("text")) + (f' <span class="muted">— {esc(p.get("who"))}</span>' if txt(p.get("who")) else "")
                 for p in (as_dict(x) for x in as_list(self.prep.get("pack")))]
        if with_materials:
            items += [esc(x) for x in texts(self.prep.get("materials"))]
        return html_check(items)

    def talk(self) -> str:
        t = self.prep.get("talk")
        return t.strip() if isinstance(t, str) and t.strip() else KIND_TALK[self.kind]


def map_summary(m: Model) -> str:
    """Что на карте сейчас — коротко, для рамки ведущего."""
    rows = []
    for g in m.goals:
        gi = sid(g.get("id"))
        ms = []
        for x in m.metrics_of.get(gi, []):
            xi, unit = sid(x.get("id")), x.get("unit")
            if x.get("role") == "балансирующая":
                b = as_dict(x.get("bound"))
                ms.append(f"{xi} — граница {OPS.get(b.get('op'), '?')} {with_unit(b.get('value'), unit)}" if b
                          else f"{xi} — границы нет")
            else:
                base = as_dict(x.get("base"))
                now = with_unit(base.get("value"), unit) if base else "базы нет"
                want = with_unit(x["target"], unit) if is_num(x.get("target")) else "?"
                ms.append(f"{xi} — {now} → {want}")
        rows.append(f'<li><span class="strong">{esc(m.who(gi))}</span>'
                    + (f'<div class="muted">{esc("; ".join(ms))}</div>' if ms else "") + "</li>")
    res = Counter(h.get("resource") or "кандидат" for h in m.hypotheses)
    tail = (f"Субъектов {len(m.subjects)}, гипотез {len(m.hypotheses)}: "
            + ", ".join(f"{RESOURCE[k]} — {res[k]}" for k in RESOURCE if res[k])
            + f"; задач {len(m.tasks)}, блокеров {len(m.blockers)}, решений {len(m.decisions)}.")
    return f'<h3>На карте сейчас</h3><ul class="list">{"".join(rows)}</ul><p class="muted after">{esc(tail)}</p>'


SHEET_CARDS = 7     # карточек в столбце листа «Карта сейчас»; остальное — строкой «и ещё N»


def map_sheet(pr: Prep) -> str:
    """Альбомный лист: карта сейчас — цели и метрики, субъекты и мотивы, гипотезы, задачи; без облика нотации."""
    m = pr.m

    def card(num, kind, title, meta="", sub=None, cls=""):
        sub_html = "".join(f'<div class="card-sub">{esc(s)}</div>' for s in (sub or []))
        meta_html = f'<div class="card-m">{esc(meta)}</div>' if meta else ""
        return (f'<div class="card {cls}"><div class="card-n"><b>{esc(num)}</b> · {esc(kind)}</div>'
                f'<div class="card-t">{esc(title)}</div>{meta_html}{sub_html}</div>')

    def column(name, cards, new_word):
        more = len(cards) - SHEET_CARDS
        body = "".join(cards[:SHEET_CARDS])
        if more > 0:
            body += f'<div class="card-more">и ещё {more} — в map.md</div>'
        body += f'<div class="card card-new">{esc(new_word)}</div>'
        return f'<div class="col"><div class="col-head">{esc(name)}</div>{body}</div>'

    goals, subjects, hyps, tasks, strip = [], [], [], [], []
    if m is None:
        g = txt(pr.contour.get("goal"))
        goals.append(card("Ц-1", "цель словами заказчика", g or "цель — на сессии", cls="card-draft"))
    else:
        for g in m.goals:
            gi = sid(g.get("id")) or "?"
            meta = f"срок {g['deadline']}" if is_date(g.get("deadline")) else ""
            goals.append(card(gi, "миссия" if g.get("kind") == "миссия" else "цель",
                              txt(g.get("name")) or txt(g.get("text")), meta))
            for x in m.metrics_of.get(gi, []):
                xi, unit = sid(x.get("id")) or "?", x.get("unit")
                if x.get("role") == "балансирующая":
                    b = as_dict(x.get("bound"))
                    meta = f"граница {OPS.get(b.get('op'), '?')} {with_unit(b.get('value'), unit)}" if b else ""
                    goals.append(card(xi, "балансирующая", txt(x.get("name")), meta, cls="card-sm"))
                else:
                    base = as_dict(x.get("base"))
                    now = with_unit(base.get("value"), unit) if base else "базы нет"
                    want = with_unit(x["target"], unit) if is_num(x.get("target")) else "?"
                    w = f" · сила {x['weight']}" if is_int(x.get("weight")) else ""
                    goals.append(card(xi, f"{RELATION.get(x.get('relation'), 'основная')}{w}", txt(x.get("name")),
                                      f"{now} → {want}", cls="card-sm"))
        for s in m.subjects:
            si = sid(s.get("id")) or "?"
            w = f" · сила {s['weight']}" if is_int(s.get("weight")) else ""
            mos = [f"{sid(mo.get('id'))} {MOTIVE_KIND.get(mo.get('kind'), '')}: {short(mo.get('text'), 70)}"
                   for mo in as_list(s.get("motives")) if isinstance(mo, dict)]
            subjects.append(card(si, ("негативный" if s.get("negative") is True else "субъект") + w,
                                 txt(s.get("name")), sub=mos))
        for h in m.hypotheses:
            hi = sid(h.get("id")) or "?"
            lab = [FORM.get(h.get("form"), "")]
            if is_int(h.get("weight")):
                lab.append(f"сила {h['weight']}")
            if is_int(h.get("cost")):
                lab.append(f"стоимость {h['cost']}")
            st = f"{RESOURCE.get(h.get('resource') or 'кандидат', '')} · " \
                 f"{VERIFICATION.get(h.get('verification') or 'не спроектирована', '')}"
            done = h.get("verification") in ("подтверждена", "опровергнута", "неразличимо")
            hyps.append(card(hi, " · ".join(x for x in lab if x), txt(h.get("name")) or short(h.get("then"), 80), st,
                             cls="card-done" if done else ""))
        for t in m.tasks:
            ti = sid(t.get("id")) or "?"
            branch = ", ".join(ids(t.get("hypotheses"))) or (f"снимает {sid(t.get('blocker'))}"
                                                             if sid(t.get("blocker")) else "без ветки")
            kind = f"{WORK.get(t.get('work') or 'проверка', '')} · {branch}"
            state = "на парковке" if t.get("parked") is True else EXECUTION.get(t.get("execution") or "не начато", "")
            tasks.append(card(ti, kind, txt(t.get("text")), state, cls="card-sm"))
        strip = [f"<span><b>{esc(sid(b.get('id')))}</b> {esc(short(b.get('reason'), 90))}</span>" for b in m.blockers]
        strip += [f"<span><b>{esc(sid(n.get('id')))}</b> {esc(NOTE_KIND.get(n.get('kind') or 'контекст', ''))}: "
                  f"{esc(short(n.get('text'), 90))}</span>" for n in m.notes
                  if n.get("kind") in ("поисковый вопрос", "возражение")]
    board = (column("Цели и метрики", goals, "новая метрика") + column("Субъекты и мотивы", subjects, "новый субъект")
             + column("Гипотезы", hyps, "новая гипотеза") + column("Задачи", tasks, "новая задача"))
    title = "Карта сейчас" if m is not None else "Заготовка карты"
    sub = (f"«{esc(pr.map_name)}» — из map.yaml; связи и облик нотации — на доске и в приложении"
           if m is not None else "карты ещё нет: цель и ветки появятся на сессии")
    strip_html = (f'<div class="strip"><span class="strip-k">Блокеры и вопросы</span>{"".join(strip)}</div>'
                  if strip else "")
    return (f'<section class="sheet"><div class="sheet-head"><div class="sheet-title">{title}</div>'
            f'<div class="sheet-sub">{sub}</div></div><div class="board">{board}</div>{strip_html}'
            '<div class="sheet-legend">Читается справа налево: задача проверяет гипотезу, гипотеза меняет поведение '
            'субъекта, поведение двигает метрики цели. Сила: 1 — сильнее; стоимость проверки: 1 — дорого.</div>'
            '</section>')


def prep_html(pr: Prep) -> str:
    prep, m = pr.prep, pr.m
    blocks = [as_dict(x) for x in as_list(prep.get("blocks"))]
    nq = sum(len(as_list(b.get("questions"))) for b in blocks)
    toc, B = [], []

    def sec(title_, body, cls=""):
        toc.append((len(toc) + 1, title_))
        return f'<section class="sec {cls}"><h2><span class="num">{len(toc)}</span>{esc(title_)}</h2>{body}</section>'

    body = kv_grid(pr.frame(), "bounds")
    if m is not None:
        body += map_summary(m)
    B.append(sec("Рамка стратегии", body))

    bz = as_dict(prep.get("business"))
    body = f'<p class="lead">{esc(bz.get("summary"))}</p>' if txt(bz.get("summary")) else ""
    facts = [as_dict(x) for x in as_list(bz.get("facts"))]
    if facts:
        body += ('<h3>Что знаем</h3><table class="tbl"><colgroup><col style="width:64%"><col style="width:36%">'
                 '</colgroup><thead><tr><th>факт</th><th>откуда</th></tr></thead><tbody>' +
                 "".join(f'<tr><td>{esc(f.get("text"))}</td><td class="muted">{esc(f.get("source"))}</td></tr>'
                         for f in facts) + "</tbody></table>")
    if texts(bz.get("gaps")):
        body += '<h3>Чего не знаем — закрыть до сессии</h3>' + html_check([esc(x) for x in texts(bz.get("gaps"))])
    if body:
        B.append(sec("Что знаем о бизнесе и чего не знаем", body))

    if pr.participants:
        trs = []
        for p in pr.participants:
            who = f'<div class="strong">{esc(p.get("role"))}</div>' + (
                f'<div class="muted">{esc(p.get("name"))}</div>' if txt(p.get("name")) else "")
            trs.append(f'<tr><td>{who}</td><td>{esc(SESSION_ROLE.get(p.get("session_role"), ""))}</td>'
                       f'<td>{esc(p.get("branch"))}</td><td>{html_ul([esc(x) for x in texts(p.get("ask"))])}</td>'
                       f'<td>{html_ul([esc(x) for x in texts(p.get("dig"))])}</td></tr>')
        B.append(sec("Участники", '<table class="tbl people"><colgroup><col style="width:17%"><col style="width:12%">'
                                  '<col style="width:17%"><col style="width:28%"><col style="width:26%"></colgroup>'
                                  '<thead><tr><th>кто</th><th>роль на сессии</th><th>с какой веткой</th>'
                                  '<th>что спросить</th><th>куда копать</th></tr></thead><tbody>' + "".join(trs) +
                     "</tbody></table>"))
    if pr.prioritization():
        B.append(sec("Как приоритизируем", pr.prioritization()))
    if pr.agenda_table(True):
        B.append(sec("План по минутам", pr.agenda_table(True)))
    if pr.month():
        B.append(sec("Месяц подготовки", pr.month()))
    if pr.homework(True):
        B.append(sec("Домашка", pr.homework(True)))
    if pr.pack(False):
        B.append(sec("Что принести на сессию", pr.pack(False)))

    if blocks:
        body = ""
        for k, b in enumerate(blocks, 1):
            qs = []
            for j, q in enumerate([as_dict(x) for x in as_list(b.get("questions"))], 1):
                probes = "".join(f"<li>{esc(x)}</li>" for x in texts(q.get("probes")))
                fills = [f for f in as_list(q.get("fills")) if f in FILLS]
                tags = "".join(f'<span class="tag{" tag-accent" if f == "blockers" else ""}">{FILLS[f]}</span>'
                               for f in fills)
                meta = []
                if tags:
                    meta.append(f'<span class="muted">закрывает:</span> {tags}')
                if txt(q.get("why")):
                    meta.append(f'<span class="q-why">зачем: {esc(q.get("why"))}</span>')
                meta_html = f'<div class="q-meta">{"<span class=q-sep></span>".join(meta)}</div>' if meta else ""
                qs.append(f'<li class="q"><div class="q-head"><span class="box"></span><span class="q-n">{k}.{j}</span>'
                          f'<span class="q-text">{esc(q.get("text"))}</span></div>'
                          f'{"<ul class=probes>" + probes + "</ul>" if probes else ""}{meta_html}</li>')
            who = f'<div class="block-for">кому: {esc(pr.people(b.get("for")))}</div>' if as_list(b.get("for")) else ""
            body += (f'<div class="block"><div class="block-head"><span class="block-n">Блок {k}</span>'
                     f'<span class="block-title">{esc(b.get("title"))}</span></div>{who}<ol class="qs">{"".join(qs)}'
                     '</ol></div>')
        B.append(sec("Вопросы по шагам и веткам", body))

    obj = [as_dict(x) for x in as_list(prep.get("objections"))]
    if obj:
        trs = "".join(f'<tr><td class="strong">{esc(o.get("text"))}</td><td class="muted">'
                      f'{esc(pr.people([o.get("from")])) if sid(o.get("from")) else "—"}</td>'
                      f'<td>{esc(o.get("plan"))}</td></tr>' for o in obj)
        B.append(sec("Возражения и как с ними работать",
                     '<table class="tbl"><colgroup><col style="width:38%"><col style="width:20%"><col style="width:42%">'
                     '</colgroup><thead><tr><th>возражение</th><th>чьё</th><th>что делаем</th></tr></thead>'
                     f'<tbody>{trs}</tbody></table>'))
    if texts(prep.get("politics")):
        B.append(sec("Политика и интересы", '<p class="muted after-0">Только ведущему: не зачитывать и не пересылать.'
                                            '</p>' + html_ul([esc(x) for x in texts(prep.get("politics"))])))
    if texts(prep.get("materials")):
        B.append(sec("Что попросить заранее", html_check([esc(x) for x in texts(prep.get("materials"))])))
    B.append(sec("Как пройдёт разговор — так сказано участникам", f'<div class="talk">{esc(pr.talk())}</div>'))
    if texts(prep.get("memo")):
        B.append(sec("Памятка ведущему", '<ol class="memo">' + "".join(f"<li>{esc(x)}</li>"
                                                                       for x in texts(prep.get("memo"))) + "</ol>"))
    B.append(map_sheet(pr))

    sub = [f"Карта «{esc(pr.map_name)}»" if pr.map_name else f"Карта {esc(sid(prep.get('map')) or '')}",
           esc(SESSION_KIND[pr.kind])]
    items = "".join(f'<li><span class="toc-n">{n_}</span><span>{esc(t_)}</span></li>' for n_, t_ in toc)
    items += ('<li><span class="toc-n">—</span><span>' + ("Карта сейчас" if m is not None else "Заготовка карты") +
              ' — альбомный лист</span></li>')
    counts = (f"Участников {len(pr.participants)} · блоков вопросов {len(blocks)} · вопросов {nq} · "
              f"возражений {len(obj)}")
    cover = (f'<section class="cover"><div class="kicker">Подготовка · {esc(SESSION_KIND[pr.kind])} · Карта гипотез'
             f'</div><h1>{esc(pr.title)}</h1><div class="cover-sub">{" · ".join(sub)}</div>'
             f'{kv_grid(pr.meeting())}<div class="cover-toc"><div class="k">в документе</div><ol>{items}</ol></div>'
             f'<div class="cover-foot"><div>{counts}</div><div class="muted">Карта — {esc(pr.map_rel)}. Только '
             'ведущему: участникам — отдельный документ (prep-pdf --for participants).</div></div></section>')
    return cover + "\n" + "\n".join(B)


def participants_html(pr: Prep) -> str:
    """Документ участникам — рассылают заранее: встреча, рамка, люди, способ приоритизации, план, месяц, домашка, что
    принести, как пройдёт разговор. Вопросов, возражений, политики, памятки и того, что известно о бизнесе, в нём нет."""
    s = pr.session
    facts = [("Когда", txt(s.get("when"))), ("Формат", FORMAT.get(s.get("format"), "")),
             ("Сколько длится", f"{s['duration']} минут" if is_int(s.get("duration")) else "")]
    B = [f'<section class="lead-block"><div class="kicker">Участникам · {esc(SESSION_KIND[pr.kind])} · Карта гипотез'
         f'</div><h1 class="doc-title">{esc(pr.title)}</h1>{kv_grid(facts, "facts-row", skip_empty=True)}</section>']
    num = 0

    def sec(title_, body):
        nonlocal num
        num += 1
        return f'<section class="sec"><h2><span class="num">{num}</span>{esc(title_)}</h2>{body}</section>'

    body = f'<p class="lead">{esc(KIND_LEAD[pr.kind])}</p>'
    goal, why = txt(pr.contour.get("goal")), txt(pr.contour.get("why_now"))
    pairs = [("Цель", goal), ("Почему сейчас", why)]
    if pr.map_name:
        pairs.append(("Карта", pr.map_name))
    body += kv_grid(pairs, "bounds", skip_empty=True)
    B.append(sec("Зачем встречаемся и что получится", body))
    frame = [(k, v) for k, v in pr.frame() if k not in ("Цель — словами заказчика", "Почему сейчас")]
    if any(v for _, v in frame):
        B.append(sec("Рамка", kv_grid(frame, "bounds", skip_empty=True)))
    if pr.participants:
        trs = "".join(f'<tr><td><div class="strong">{esc(p.get("role"))}</div>'
                      f'{"<div class=muted>" + esc(p.get("name")) + "</div>" if txt(p.get("name")) else ""}</td>'
                      f'<td>{esc(SESSION_ROLE.get(p.get("session_role"), ""))}</td><td>{esc(p.get("branch"))}</td></tr>'
                      for p in pr.participants)
        B.append(sec("Кто участвует", '<table class="tbl"><colgroup><col style="width:36%"><col style="width:24%">'
                                      '<col style="width:40%"></colgroup><thead><tr><th>кто</th><th>роль на встрече</th>'
                                      f'<th>с какой веткой</th></tr></thead><tbody>{trs}</tbody></table>'))
    if pr.prioritization():
        B.append(sec("Как расставим приоритеты", pr.prioritization()))
    if pr.agenda_table(False):
        B.append(sec("План встречи", pr.agenda_table(False)))
    if pr.month():
        B.append(sec("Месяц до встречи", pr.month()))
    if pr.homework(False):
        B.append(sec("Домашка", pr.homework(False)))
    if pr.pack(True):
        B.append(sec("Что подготовить и принести",
                     '<p class="muted after-0">Если что-то из списка есть под рукой — пришлите заранее или возьмите на '
                     'встречу.</p>' + pr.pack(True)))
    B.append(sec("Как пройдёт разговор", f'<div class="talk">{esc(pr.talk())}</div>'))
    return "\n".join(B)


def render_prep(prep: dict, m: Model | None, map_rel: str, audience: str = "facilitator") -> str:
    pr = Prep(prep, m, map_rel)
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
    def __init__(self, lines):
        super().__init__("\n".join(lines))
        self.lines = lines


def resolve_prep(arg: str, repo: Path) -> Path:
    for c in (Path(arg), repo / arg):
        if c.is_file():
            return c.resolve()
        if c.is_dir() and (c / "prep.yaml").is_file():
            return (c / "prep.yaml").resolve()
    if SLUG.match(arg):
        p = repo / STATE_HM / arg / "prep.yaml"
        if p.is_file():
            return p.resolve()
    raise UsageError(f"подготовка «{arg}» не найдена: нет файла {arg}, папки с prep.yaml и "
                     f"{show(repo / STATE_HM / arg / 'prep.yaml', repo)}")


def load_prep(path: Path, repo: Path):
    """→ (prep, модель карты или None, путь карты для титула, предупреждения); не проходит схему, нет участников или
    вопросов (prep_gaps) — PrepError."""
    data, err = load_own(path)
    if err or not isinstance(data, dict):
        raise PrepError([f"{show(path, repo)} {err or 'пуст или не словарь'}"])
    errs = by_path(schema_errors("prep", data, ready=False) + prep_gaps(data))
    if errs:
        raise PrepError([f"{fmt_path(p)}: {what} — {fix}" for p, (what, fix) in errs])
    warn = []
    slug = sid(data.get("map")) or ""
    m, map_rel = None, f"docs/hypothesis-map/{slug}/map.yaml (ещё не заведена)"
    for cand in (path.parent / "map.yaml", repo / DOCS_HM / slug / "map.yaml"):
        if cand.is_file():
            mdata, merr = load_own(cand)
            if merr or not isinstance(mdata, dict):
                warn.append(f"карта {show(cand, repo)} {merr or 'пуста'} — лист «Карта сейчас» без неё")
            else:
                if schema_errors("map", mdata):
                    warn.append(f"карта {show(cand, repo)} не проходит схему — лист по тому, что читается "
                                "(hm.py check)")
                m = Model(mdata)
                map_rel = show(cand, repo)
            break
    return data, m, map_rel, warn + [what for _, what, _, _ in prep_people(data)]


def default_pdf_path(repo: Path, slug: str, audience: str = "facilitator") -> Path:
    """../local/hypothesis-map/ у корня проекта (у родителя репозитория есть local/), иначе out/ скилла (в .gitignore)."""
    name = f"{slug}-prep.pdf" if audience == "facilitator" else f"{slug}-prep-{audience}.pdf"
    local = repo.resolve().parent / "local"
    if local.is_dir():
        return local / "hypothesis-map" / name
    return repo / SKILL_OUT / name


def cmd_prep_pdf(arg: str, out: str | None, keep_html: bool, repo: Path, audience: str = "facilitator") -> int:
    path = resolve_prep(arg, repo)
    try:
        prep, m, map_rel, warn = load_prep(path, repo)
    except PrepError as e:
        print(f"PDF не собран: {show(path, repo)} не проходит схему prep.schema.json:")
        for line in e.lines:
            print(f"  {line}")
        return EXIT_FINDINGS
    for w in warn:
        print(f"внимание: {w}", file=sys.stderr)
    slug = sid(prep.get("map")) or path.parent.name
    target = Path(out).resolve() if out else default_pdf_path(repo, slug, audience)
    target.parent.mkdir(parents=True, exist_ok=True)
    doc = render_prep(prep, m, map_rel, audience)
    chrome = find_chrome()
    if keep_html or not chrome:
        target.with_suffix(".html").write_text(doc, encoding="utf-8")
    if not chrome:
        print("нет Chromium: задайте CHROME или поставьте chromium (chromium-browser, google-chrome) — HTML лежит "
              f"здесь: {target.with_suffix('.html')}", file=sys.stderr)
        return EXIT_USAGE
    with tempfile.TemporaryDirectory(prefix="hm-prep-") as td:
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

def _run(fn, *a):
    """→ (код, stdout, stderr) вызова команды без вывода в терминал."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = fn(*a)
    return rc, out.getvalue(), err.getvalue()


def _quiet(fn, *a):
    rc, out, err = _run(fn, *a)
    return rc, out + err


def _patch(data, set_=None, del_=None):
    """Правка разобранной карты по путям «metrics.2.observations.0.value»: set — значение, del — удалить."""
    def walk(path):
        keys = [int(k) if k.isdigit() else k for k in str(path).split(".")]
        cur = data
        for k in keys[:-1]:
            cur = cur[k] if isinstance(cur, list) else cur.setdefault(k, {})
        return cur, keys[-1]
    for path, val in as_dict(set_).items():
        parent, k = walk(path)
        if isinstance(parent, list) and k == len(parent):
            parent.append(val)
        else:
            parent[k] = val
    for path in as_list(del_):
        parent, k = walk(path)
        del parent[k]
    return data


def _fill(x, name: str, at: str):
    """Значения случая общего контекста из expected.yaml: {map} — имя карты случая, {at} — время записи."""
    if isinstance(x, str):
        return x.replace("{map}", name).replace("{at}", at)
    if isinstance(x, list):
        return [_fill(v, name, at) for v in x]
    if isinstance(x, dict):
        return {k: _fill(v, name, at) for k, v in x.items()}
    return x


def _write_layers(root: Path, layers: dict):
    """Строки слоёв стратегии во временном репозитории: файл слоя → строки — slug или {slug, колонка: значение}.
    Колонки сверх slug, name и status встают между name и status; значения нет — «—»."""
    def line(cells):
        return "| " + " | ".join(cells) + " |\n"
    for rel, items in as_dict(layers).items():
        rows = [{"slug": r} if isinstance(r, str) else as_dict(r) for r in as_list(items)]
        extra = list(dict.fromkeys(k for r in rows for k in r if k not in ("slug", "name", "status")))
        body = [line(["slug", "name", *extra, "status"]), line(["---"] * (len(extra) + 3)),
                line(["`<slug>`", "<имя>", *(["—"] * len(extra)), "`draft`"])]
        for r in rows:
            s = txt(r.get("slug"))
            body.append(line([f"`{s}`", txt(r.get("name")) or s,
                              *(txt(r.get(k)).replace("|", "\\|") or "—" for k in extra), "`draft`"]))
        f = root / DOCS / f"{rel}.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f"# {Path(rel).name}\n\n" + "".join(body), encoding="utf-8")


def selftest() -> int:
    problems, seen = [], set()
    expected = yaml_load((FIXTURES / "expected.yaml").read_text(encoding="utf-8"))
    today = str(expected.get("today"))
    if not is_date(today):
        print(f"fixtures/expected.yaml: today — не дата YYYY-MM-DD: {today}")
        return EXIT_FINDINGS

    def compare(label, items, want, only=None):
        got, got_sev = Counter(), Counter()
        for f in items:
            got[f.code] += 1
            got_sev[(f.code, f.severity)] += 1
            seen.add(f.code)
        want = as_dict(want)
        codes = set(got) | set(want)
        if only:
            codes &= set(only)
        for code in sorted(codes):
            w = want.get(code, 0)
            if isinstance(w, dict):
                for sev in sorted(set(w) | {s for (c, s) in got_sev if c == code}):
                    if got_sev[(code, sev)] != int(w.get(sev, 0)):
                        problems.append(f"{label}: {code} ({sev}) — ждём {w.get(sev, 0)}, нашлось "
                                        f"{got_sev[(code, sev)]}")
            elif got[code] != int(w):
                problems.append(f"{label}: {code} — ждём {w}, нашлось {got[code]}")
        for f in items:
            rule = RULES.get(f.code)
            if f.code in CTX_SEVERITY:                    # общая проверка: тяжесть — по реестру модуля
                if f.severity != CTX_SEVERITY[f.code]:
                    problems.append(f"{label}: {f.code} с тяжестью {f.severity}, а по реестру общей проверки — "
                                    f"{CTX_SEVERITY[f.code]}")
                continue
            if rule is None:
                problems.append(f"{label}: код {f.code} — не из таблицы правил")
            elif f.severity not in (rule.severity, *rule.other, STABLE_SEVERITY.get(f.code)):
                problems.append(f"{label}: {f.code} с тяжестью {f.severity}, а по таблице — {rule.severity}")
            if "None" in f.message or "{" in f.message:
                problems.append(f"{label}: {f.code} — сообщение собрано с пропуском: {f.message}")
            if re.search(r" (?:is|are|was|does|has|should) ", f.message):
                problems.append(f"{label}: {f.code} — текст jsonschema вместо своих слов: {f.message}")
            if f.code.startswith("HM-P") and \
                    (f.file, (f.ref or ":").split(":")[1]) not in ((PREP_FILE, "prep"), (TRANSCRIPTS_FILE, "map")):
                problems.append(f"{label}: {f.code} — файл {f.file} и адрес {f.ref} не сходятся: {f.message}")
            if f.map is not None and f.ref is None and (f.element is None or parse_id(f.element)) and \
                    f.code != "HM-SCHEMA":
                problems.append(f"{label}: {f.code} без адреса элемента (ref): {f.message}")
            if f.field is not None and f.ref is not None:
                kind = f.ref.split(":")[1]
                if f.field not in schema_fields(kind):
                    problems.append(f"{label}: {f.code} — поле «{f.field}» не из полей первого уровня {kind}: "
                                    f"{f.message}")

    def yaml_dump(d) -> str:
        return yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=120)

    with tempfile.TemporaryDirectory(prefix="hm-selftest-") as td:
        root = Path(td)
        _write_layers(root, expected.get("layers"))
        fx = root / DOCS_HM
        shutil.copytree(FIXTURES, fx, ignore=shutil.ignore_patterns(
            "expected.yaml", PREP_FILE, TRANSCRIPTS_FILE, TRANSCRIPTS_DIR, "map.changes.yaml"))

        def put_work(base: str, name: str) -> Path:
            """Рабочие файлы фикстуры base — карте name: в её ветку state, журнал правок — рядом с картой; имя карты в
            них — name. → ветка."""
            branch = root / STATE_HM / name
            shutil.copytree(FIXTURES / base, branch, ignore=shutil.ignore_patterns("*.yaml"))
            for f in (FIXTURES / base).glob("*.yaml"):
                if f.name != MAP_FILE:
                    to = (fx / name if ctx.is_context_file(f) else branch) / f.name
                    to.write_text(re.sub(rf"\b{base}\b", name, f.read_text(encoding="utf-8")), encoding="utf-8")
            return branch

        def say(label, items, phrases):
            """Слова находок: фраза или {файл находки: фраза}."""
            for x in as_list(phrases):
                for file, phrase in x.items() if isinstance(x, dict) else [(None, x)]:
                    if not any(phrase in f.message and file in (None, f.file) for f in items):
                        problems.append(f"{label}: в находках {file or ''} нет слов «{phrase}»")

        def bare_dates(d) -> str:
            """YAML, где даты и время — без кавычек."""
            return re.sub(r"'([0-9]{4}-[0-9]{2}-[0-9]{2}(?:T[^'\s]*)?)'", r"\1", yaml_dump(d))

        bared = set()               # в каких файлах было что раскрыть: иначе круг повторил бы обычный YAML

        def circle(label, map_path: Path, branch: Path, whole=True):
            """Круг «прочитать → записать → прочитать» карты и её рабочих файлов: данные до типа и порядка ключей и
            ошибки схемы те же, whole — и находки check. Записывают YAML, YAML с датами и временем без кавычек и JSON —
            так данные уходят в приложение и возвращаются выгрузкой. Файл, который читается не строго, — мимо круга."""
            kinds = {branch / PREP_FILE: "prep", branch / TRANSCRIPTS_FILE: "transcripts"}
            if whole:
                kinds[map_path] = "map"
            before = {f: f.read_text(encoding="utf-8") for f in kinds if f.is_file()}
            data = {f: load_own(f)[0] for f in before}
            data = {f: d for f, d in data.items() if isinstance(d, dict)}
            bared.update(kinds[f] for f, d in data.items() if bare_dates(d) != yaml_dump(d))
            found = [asdict(f) for f in check_map(map_path, root, today)] if whole else []
            for form, write in (("YAML", yaml_dump), ("YAML с датами без кавычек", bare_dates),
                                ("JSON", lambda d: json.dumps(d, ensure_ascii=False, indent=1))):
                for f, d in data.items():
                    f.write_text(write(d), encoding="utf-8")
                    back, err = load_own(f)
                    if jd(back) != jd(d) or schema_errors(kinds[f], back) != schema_errors(kinds[f], d):
                        problems.append(f"{label}, круг «{form}»: {f.name} прочитан не так, как записан {err or ''}")
                if whole and [asdict(f) for f in check_map(map_path, root, today)] != found:
                    problems.append(f"{label}, круг «{form}»: находки check изменились")
            for f, text in before.items():
                f.write_text(text, encoding="utf-8")

        for name in as_list(expected.get("build")):
            rc, out = _quiet(build_one, fx / name / "map.yaml", root)
            if rc != EXIT_OK:
                problems.append(f"build {name}: код {rc} — {out.strip()}")
        for name, want in as_dict(expected.get("check")).items():
            branch = put_work(name, name)
            items = check_map(fx / name / "map.yaml", root, today)
            compare(f"фикстура {name}", items, want)
            say(f"фикстура {name}", items, as_dict(expected.get("says")).get(name))
            circle(f"фикстура {name}", fx / name / MAP_FILE, branch)
            for f in ctx.context_paths(fx / name / MAP_FILE).values():      # в копиях карты журнал был бы чужим
                f.unlink(missing_ok=True)
        maps = sorted(p for p in fx.glob("*/map.yaml"))
        compare("все карты: реестр проблем", registry_findings(maps, root) or [], expected.get("all"))

        # подслучаи реестра проблем: свои строки business-problem вместо строк из layers → HM-S06 прогона всех карт
        reg_file = "business/business-problem"
        for case in as_list(expected.get("registry")):
            case = as_dict(case)
            _write_layers(root, {reg_file: case.get("rows")})
            compare(f"реестр «{case.get('name')}»", registry_findings(maps, root) or [], case.get("expect"))
        _write_layers(root, {reg_file: as_dict(expected.get("layers")).get(reg_file)})

        # подслучаи правил: правка фикстуры → точные находки
        for k, case in enumerate(as_list(expected.get("cases")), 1):
            case = as_dict(case)
            base = case.get("base") or "clean"
            d = yaml_load((fx / base / "map.yaml").read_text(encoding="utf-8"))
            try:
                _patch(d, case.get("set"), case.get("del"))
            except (KeyError, IndexError, TypeError) as e:
                problems.append(f"случай «{case.get('name')}»: правка не легла — {e}")
                continue
            folder = fx / f"case-{k}"
            folder.mkdir()
            (folder / "map.yaml").write_text(yaml_dump(d), encoding="utf-8")
            _quiet(build_one, folder / "map.yaml", root)
            compare(f"случай «{case.get('name')}»", check_map(folder / "map.yaml", root, today), case.get("expect"),
                    case.get("only"))
            md = (folder / "map.md").read_text(encoding="utf-8") if (folder / "map.md").is_file() else ""
            problems += [f"случай «{case.get('name')}»: в map.md нет «{needle}»" for needle in as_list(case.get("md"))
                         if needle not in md]
            shutil.rmtree(folder)

        # общий контекст рядом с картой (канон слоёв методов §4): общая проверка method-context по адресам карты и
        # решения человека по машинным находкам; случаи — expected.yaml → context
        cx = as_dict(expected.get("context"))
        at = str(cx.get("at"))
        for k, case in enumerate(as_list(cx.get("cases")), 1):
            case = as_dict(case)
            label = f"общий контекст «{case.get('name')}»"
            folder = fx / f"ctx-{k}"
            shutil.copytree(fx / (case.get("base") or "clean"), folder)
            if case.get("set") or case.get("del"):
                d = yaml_load((folder / "map.yaml").read_text(encoding="utf-8"))
                _patch(d, case.get("set"), case.get("del"))
                (folder / "map.yaml").write_text(yaml_dump(d), encoding="utf-8")
            _quiet(build_one, folder / "map.yaml", root)
            base = Counter(f.code for f in check_map(folder / "map.yaml", root, today))
            for kind, records in as_dict(case.get("files")).items():
                doc = _fill({"context": 1, "map": f"hm:map:{folder.name}", kind: records}, folder.name, at)
                (folder / f"map.{kind}.yaml").write_text(yaml_dump(doc), encoding="utf-8")
            for name, text in as_dict(case.get("extra")).items():   # файлы рядом с картой
                (folder / name).write_text(_fill(text, folder.name, at), encoding="utf-8")
            for name, text in as_dict(case.get("state")).items():   # файлы ветки state карты: подготовка к сессии
                branch = root / STATE_HM / folder.name
                branch.mkdir(parents=True, exist_ok=True)
                (branch / name).write_text(_fill(text, folder.name, at), encoding="utf-8")
            items, hidden = check_map_full(folder / "map.yaml", root, today)
            if "delta" in case:                              # находки базы и сдвиг по кодам
                want = Counter(base)
                want.update({c: int(v) for c, v in as_dict(case.get("delta")).items()})
                compare(label, items, {c: n for c, n in want.items() if n})
            else:
                compare(label, items, case.get("expect"), case.get("only"))
            if hidden != int(case.get("hidden", 0)):
                problems.append(f"{label}: решённых человеком и не показанных {hidden}, ждём {case.get('hidden', 0)}")
            shutil.rmtree(folder)

        # act по реестру на всём посеве: решения «принята» и «ложная» — на каждом ключе находки. Решение действует
        # только там, где правило без act и находка не ошибка; у act и у ошибки рядом одна CTX-A02 на решение, сколько
        # бы находок ни было с его ключом
        folder = fx / "ctx-act"
        shutil.copytree(fx / "seeded", folder)
        put_work("seeded", folder.name)
        found = check_map(folder / "map.yaml", root, today)
        keys = list(dict.fromkeys((f.code, f.ref, f.field) for f in found if f.ref))
        (folder / "map.findings.yaml").write_text(yaml_dump(
            {"context": 1, "map": f"hm:map:{folder.name}", "findings": [
                {"ref": ref, **({"field": field} if field else {}), "audit": TOOL, "lens": "check", "code": code,
                 "severity": "предупреждение", "title": code, "risk": "—", "suggestion": "—", "evidence": "—",
                 "at": at, "state": ("принята", "ложная")[k % 2],
                 "decided": {"by": "аналитик", "at": at, "why": "Проба"}}
                for k, (code, ref, field) in enumerate(keys)]}), encoding="utf-8")
        acted = [key for key in keys if key[0] in ACTS]
        errors = {(f.code, f.ref, f.field) for f in found if f.ref and f.severity == "error" and f.code not in ACTS}
        gone = [f for f in found if f.ref and f.severity != "error" and f.code not in ACTS]
        want = Counter(f.code for f in found) - Counter(f.code for f in gone)
        want["CTX-A02"] = len(acted) + len(errors)
        items, hidden = check_map_full(folder / "map.yaml", root, today)
        compare("решения на всех находках посева", items, want)
        if hidden != len(gone) or not acted or not errors or not gone:
            problems.append(f"решения на всех находках посева: не показано {hidden}, ждём {len(gone)}; находок act "
                            f"{len(acted)}, ошибок {len(errors)} — каждого рода нужна хотя бы одна")
        shutil.rmtree(folder)

        # рабочие файлы карты и строгое чтение: правка файлов фикстуры или файл целиком → точные находки, их слова,
        # отказы prep-pdf, build, next и index; у каждого случая — ещё и круг рабочих файлов
        for k, case in enumerate(as_list(expected.get("work")), 1):
            case = as_dict(case)
            base, name, label = case.get("base") or "clean", f"work-{k}", f"рабочие файлы «{case.get('name')}»"
            folder = fx / name
            shutil.copytree(fx / base, folder)
            branch = put_work(base, name)
            for rel, edit in as_dict(case.get("files")).items():
                f = (folder if rel.startswith("map.") else branch) / rel
                if edit is None:
                    f.unlink()
                    continue
                edit = _fill(edit, name, at)
                text = edit["text"] if "text" in edit else f.read_text(encoding="utf-8")
                if edit.get("set") or edit.get("del"):
                    text = yaml_dump(_patch(yaml_load(text), edit.get("set"), edit.get("del")))
                f.write_text(text + edit.get("add", ""), encoding="utf-8")
            for rel, rows in as_dict(case.get("layers")).items():
                if rows is None:
                    (root / DOCS / f"{rel}.md").unlink()
                else:
                    _write_layers(root, {rel: _fill(rows, name, at)})
            if MAP_FILE in as_dict(case.get("files")):
                _quiet(build_one, folder / MAP_FILE, root)
            items = check_map(folder / MAP_FILE, root, today)
            compare(label, items, case.get("expect"))
            say(label, items, _fill(case.get("says"), name, at))
            if "refuse" in case:        # карта не читается: нет ни map.md, ни номера, ни адресов, ни её листа в PDF
                for what, (rc, out, err) in (("build", _run(build_one, folder / MAP_FILE, root)),
                                             ("next", _run(cmd_next, name, "гипотеза", root)),
                                             ("index", _run(cmd_index, [folder / MAP_FILE], root, True))):
                    if rc != EXIT_FINDINGS or case["refuse"] not in (err if what == "index" else out + err) or \
                            what == "index" and json.loads(out) != {(DOCS_HM / name).as_posix(): {}}:
                        problems.append(f"{label}: {what} — ждём отказ со словами «{case['refuse']}», а вышло код "
                                        f"{rc}: {(out + err).strip()}")
                _, sheet, _, warn = load_prep(branch / PREP_FILE, root)
                if sheet is not None or not any(case["refuse"] in w for w in warn):
                    problems.append(f"{label}: prep-pdf — ждём PDF без листа карты и предупреждение со словами "
                                    f"«{case['refuse']}», а вышло {warn}")
            if "pdf" in case:
                try:
                    load_prep(branch / PREP_FILE, root)
                    got = []
                except PrepError:
                    rc, out = _quiet(cmd_prep_pdf, str(branch / PREP_FILE), None, False, root)
                    got = [line.strip() for line in out.splitlines()[1:]] if rc == EXIT_FINDINGS else [f"код {rc}"]
                want = case["pdf"]
                if (want not in " ".join(got)) if isinstance(want, str) else (got != as_list(want)):
                    problems.append(f"{label}: prep-pdf — ждём {want or 'без отказа'}, а вышло {got}")
            circle(label, folder / MAP_FILE, branch, whole=bool(case.get("whole")))
            _write_layers(root, expected.get("layers"))
            shutil.rmtree(folder)
            shutil.rmtree(branch)

        # соседняя карта: нет её, не читается или читается — для нижней карты это разное; нечитаемая даёт одну ошибку,
        # свою, и ни одной находки о нижней карте и реестре проблем
        near = as_dict(expected.get("neighbor"))
        for case in map(as_dict, as_list(near.get("cases"))):
            label, upper, low = f"соседняя карта «{case.get('name')}»", fx / "upper", fx / "low"
            for d_ in (upper, low):
                shutil.copytree(fx / "clean", d_)
            text = (upper / MAP_FILE).read_text(encoding="utf-8")
            (low / MAP_FILE).write_text(yaml_dump(_patch(yaml_load(text), near.get("set"))), encoding="utf-8")
            _quiet(build_one, low / MAP_FILE, root)
            if case.get("upper") is None:
                shutil.rmtree(upper)
            else:
                (upper / MAP_FILE).write_text(case["upper"].get("text", text) + case["upper"].get("add", ""),
                                              encoding="utf-8")
            pair = [p for p in (upper / MAP_FILE, low / MAP_FILE) if p.is_file()]
            rc, out, _ = _run(cmd_check, pair, root, True, today, True)
            compare(label, [Finding(**f) for f in json.loads(out)], case.get("expect"))
            unread = "HM-SCHEMA" in as_dict(case.get("expect"))
            if rc != EXIT_FINDINGS or ("не сверен" in _run(cmd_check, pair, root, False, today, True)[1]) != unread:
                problems.append(f"{label}: check — код {rc}, ждём {EXIT_FINDINGS}; что реестр проблем не сверен, он "
                                f"говорит, только когда карта не читается: ждём {unread}")
            try:
                _quiet(cmd_new, "Ещё одна", "командный", None, "upper/З-99", root)
                problems.append(f"{label}: new --parent — ждём отказ")
            except UsageError as e:
                if txt(case.get("new")) not in str(e):
                    problems.append(f"{label}: new --parent — ждём отказ со словами «{case.get('new')}», а вышло: {e}")
            for d_ in (upper, low):
                shutil.rmtree(d_, ignore_errors=True)

        # слияние находок прогона hypothesis-map-audit с файлом находок карты по указателю hm.py (context.merge_file):
        # новая — в конец со state: открыта, прогон без неё убирает свои открытые; записи других аудитов — находки
        # /cross-audit у элементов карты (held) — прогон не трогает, и файл с ними остаётся; проверка после слияния
        # чистая
        def index_json(*maps, repo_=None):
            """Вывод index --json по картам: (код, указатель, stderr)."""
            rc_, out_, err_ = _run(cmd_index, list(maps), repo_ or root, True)
            return rc_, json.loads(out_), err_

        mg = as_dict(cx.get("merge"))
        bounds = {"audit": "hypothesis-map-audit", "lenses": as_list(mg.get("lenses"))}
        for held in ([], as_list(mg.get("held"))):
            label = "слияние находок аудита" + (" рядом с находками /cross-audit" if held else "")
            folder = fx / "ctx-merge"
            shutil.copytree(fx / "clean", folder)
            path = folder / "map.findings.yaml"
            kept = _fill(held, folder.name, at)
            if kept:
                path.write_text(yaml_dump({"context": 1, "map": f"hm:map:{folder.name}", "findings": kept}),
                                encoding="utf-8")
            rc_i, idx, _ = index_json(folder / "map.yaml")
            if rc_i != EXIT_OK or list(idx) != [(DOCS_HM / folder.name).as_posix()]:
                problems.append(f"{label}: index --json — код {rc_i}, ключи {list(idx)}, ждём 0 и путь папки от "
                                f"корня репозитория {(DOCS_HM / folder.name).as_posix()}")
            run = _fill(as_list(mg.get("findings")), folder.name, at)
            try:
                res = ctx.merge_file(path, run, bounds, index=idx, write=True, repo=root)
                if (len(res.added), len(res.report), len(res.neighbor)) != (int(mg.get("added", 0)),
                                                                             int(mg.get("report", 0)),
                                                                             int(mg.get("neighbor", 0))):
                    problems.append(f"{label}: добавлено {len(res.added)}, только в отчёт {len(res.report)}, "
                                    f"соседней карте {len(res.neighbor)} — ждём {mg.get('added', 0)}, "
                                    f"{mg.get('report', 0)} и {mg.get('neighbor', 0)}")
                got = [f.code for f in check_map(folder / "map.yaml", root, today)]
                if got:
                    problems.append(f"{label}: после слияния находки проверки {got}")
                res = ctx.merge_file(path, [], bounds, index=idx, write=True, repo=root)
                left = as_list(as_dict(ctx.read_doc(path)).get("findings")) if path.exists() else []
                if len(res.removed) != int(mg.get("added", 0)) or left != kept:
                    problems.append(f"{label}: прогон без находок убрал {len(res.removed)}, в файле осталось "
                                    f"{len(left)} — ждём {mg.get('added', 0)} и только записи других аудитов "
                                    f"({len(kept)})")
            except ctx.MergeError as e:
                problems.append(f"{label}: {e}")
            shutil.rmtree(folder)

        # указатель по папкам (index --json): ключ — путь папки карты от корня репозитория, как у общей проверки: корень
        # — --repo, без него — репозиторий скилла, у папки вне корня — абсолютный путь; модулю передают тот же корень.
        # По ключу слияние находит указатель своей карты, а файл находок чужой папки с тем же именем и копии карты
        # глубже отвергает; указатель двух карт подходит обеим
        rc_i, two, err_i = index_json(fx / "clean" / "map.yaml", fx / "seeded" / "map.yaml")
        keys = [(DOCS_HM / "clean").as_posix(), (DOCS_HM / "seeded").as_posix()]
        if rc_i != EXIT_OK or list(two) != keys or err_i:
            problems.append(f"index --json по двум картам: код {rc_i}, ключи {list(two)}, stderr «{err_i.strip()}» — "
                            f"ждём 0, {keys} и пустой stderr")
        for name in ("clean", "seeded"):
            if any(f.code == "CTX-M02" for f in ctx.check_folder(fx / name, two, repo=root)):
                problems.append(f"указатель двух карт: общая проверка {name} не нашла в нём свою карту (CTX-M02)")
        own, foreign, deeper = fx / "idx-own", root / "elsewhere" / "idx-own", root / "copy" / DOCS_HM / "idx-own"
        for d_ in (own, foreign, deeper):
            shutil.copytree(fx / "clean", d_)
            (d_ / "map.findings.yaml").write_text(yaml_dump({"context": 1, "map": "hm:map:idx-own", "findings": [
                {"ref": "hm:goal:idx-own/Ц-1", "field": "text", "audit": "hypothesis-map-audit", "lens": "goal-shape",
                 "code": "goal-shape", "severity": "подсказка", "title": "Признак успеха не назван",
                 "risk": "Успех понимают по-разному", "suggestion": "Назвать признак", "evidence": "map.yaml: Ц-1",
                 "at": at, "state": "принята", "decided": {"by": "аналитик", "at": at, "why": "Признак в паспорте"}}]}),
                encoding="utf-8")
        rc_i, idx_own, _ = index_json(own / "map.yaml")
        try:
            ctx.merge_file(own / "map.findings.yaml", [], bounds, index=idx_own, repo=root)
        except ctx.MergeError as e:
            problems.append(f"слияние находок своей карты по index --json не прошло: {e}")
        for d_, what in ((foreign, "чужой папки с тем же именем"), (deeper, "копии карты глубже")):
            before = (d_ / "map.findings.yaml").read_text(encoding="utf-8")
            try:
                ctx.merge_file(d_ / "map.findings.yaml", [], bounds, index=idx_own, write=True, repo=root)
                problems.append(f"слияние: файл находок {what} слился по указателю другой карты")
            except ctx.MergeError:
                pass
            if (d_ / "map.findings.yaml").read_text(encoding="utf-8") != before:
                problems.append(f"слияние: файл находок {what} изменён")
            if not any(f.code == "CTX-M02" for f in ctx.check_folder(d_, idx_own, repo=root)):
                problems.append(f"общая проверка {what} приняла указатель другой карты — нет CTX-M02")
        _, by_repo, _ = index_json(fx / "clean" / "map.yaml", repo_=root / "docs")
        if list(by_repo) != ["hypothesis-map/clean"]:
            problems.append(f"index --json с --repo: ключи {list(by_repo)}, ждём путь от --repo — hypothesis-map/clean")
        _, outside, _ = index_json(foreign / "map.yaml", repo_=root / "docs")
        if list(outside) != [foreign.resolve().as_posix()]:
            problems.append(f"index --json по карте вне корня --repo: ключи {list(outside)}, ждём абсолютный путь "
                            f"{foreign.resolve().as_posix()}")
        try:
            ctx.merge_file(foreign / "map.findings.yaml", [], bounds, index=outside, repo=root / "docs")
        except ctx.MergeError as e:
            problems.append(f"слияние карты вне корня по абсолютному ключу не прошло: {e}")

        # карта не читается, читается не строго или не проходит схему: указатель пуст, причина — в stderr, код
        # EXIT_INDEX_BROKEN; слияние по такому указателю отказывает, а check идёт без указателя — без CTX-M02 и ложных
        # CTX-R01, как у sim.py. У нечитаемой карты ошибка одна — HM-SCHEMA: своей CTX-F04 общая проверка не добавляет
        text = (fx / "clean" / "map.yaml").read_text(encoding="utf-8")
        for name, body in (("idx-yaml", "hm: 1\nmap: {name: Проба\n  status: [\n"),
                           ("idx-loose", text + "\nhypotheses: []\n"),
                           ("idx-schema", text.replace("hypotheses:\n", "hypotheses: 5\nhypotheses-old:\n", 1))):
            bd = fx / name
            bd.mkdir()
            (bd / "map.yaml").write_text(body, encoding="utf-8")
            (bd / "map.marks.yaml").write_text(yaml_dump({"context": 1, "map": f"hm:map:{name}", "marks": [
                {"ref": f"hm:hypothesis:{name}/Г-1", "field": "if", "kind": "перепроверить", "by": "аналитик",
                 "at": at, "why": "Поменялась цель — держится ли принцип «если»"}]}), encoding="utf-8")
            rc_i, idx_b, err_i = index_json(bd / "map.yaml")
            empty_b = {(DOCS_HM / name).as_posix(): {}}
            codes = Counter(f.code for f in check_map(bd / "map.yaml", root, today))
            try:
                ctx.merge_file(bd / "map.findings.yaml", [], bounds, index=idx_b, repo=root)
                merged = True
            except ctx.MergeError:
                merged = False
            if rc_i != EXIT_INDEX_BROKEN or idx_b != empty_b or "адресов нет" not in err_i or \
                    merged or not codes["HM-SCHEMA"] or codes["CTX-M02"] or codes["CTX-R01"] or \
                    name != "idx-schema" and codes != {"HM-SCHEMA": 1}:
                problems.append(f"index --json по карте {name}: ждём код {EXIT_INDEX_BROKEN}, пустой указатель, "
                                f"причину в stderr, отказ слияния и check без CTX-M02 и CTX-R01, а у нечитаемой карты "
                                f"— с одной HM-SCHEMA; вышло: код {rc_i}, указатель {idx_b}, слияние "
                                f"{'прошло' if merged else 'отказано'}, check {dict(codes)}")
        nb = fx / "Bez_Slug"
        shutil.copytree(fx / "clean", nb)
        rc_i, idx_n, err_i = index_json(nb / "map.yaml")
        if rc_i != EXIT_OK or idx_n != {(DOCS_HM / "Bez_Slug").as_posix(): {}} or err_i:
            problems.append(f"index --json по папке не slug: ждём код 0, пустой указатель и пустой stderr, а вышло "
                            f"код {rc_i}, указатель {idx_n}, stderr «{err_i.strip()}»")

        # map.md после правки map.yaml — F01
        edit = fx / "clean-edit"
        shutil.copytree(fx / "clean", edit)
        d = yaml_load((edit / "map.yaml").read_text(encoding="utf-8"))
        d["map"]["name"] += " (правка)"
        (edit / "map.yaml").write_text(yaml_dump(d), encoding="utf-8")
        compare("clean после правки map.yaml", check_map(edit / "map.yaml", root, today), {"HM-F01": 1})
        shutil.rmtree(edit)

        # сборка снимает F01 у посева, остальное на месте
        want = dict(as_dict(as_dict(expected.get("check")).get("seeded")))
        want.pop("HM-F01", None)
        rc, out = _quiet(build_one, fx / "seeded" / "map.yaml", root)
        if rc != EXIT_OK:
            problems.append(f"build seeded: код {rc} — {out.strip()}")
        compare("seeded после build", check_map(fx / "seeded" / "map.yaml", root, today), want)
        rc, out = _quiet(build_one, fx / "broken" / "map.yaml", root)
        if rc != EXIT_FINDINGS or (fx / "broken" / "map.md").exists():
            problems.append("build broken: карта не проходит схему — map.md собираться не должен")

        # вид map.md
        md = (fx / "clean" / "map.md").read_text(encoding="utf-8")
        first = md.split("\n", 1)[0]
        if not (first.startswith("<!-- Собрано утилитой hm.py build") and MD_HASH.search(first) and
                "руками не править" in first):
            problems.append("map.md: первая строка — не пометка сборки с хэшем")
        for needle in as_list(expected.get("md")):
            if needle not in md:
                problems.append(f"map.md чистой фикстуры: нет «{needle}»")
        if _quiet(build_one, fx / "clean" / "map.yaml", root)[1].startswith("собран"):
            problems.append("build clean второй раз: map.md изменился — сборка не детерминирована")

        # new: slug, коллизия, форма; нижняя карта
        repo2 = root / "repo"
        (repo2 / DOCS_HM).mkdir(parents=True)
        shutil.copytree(fx / "clean", repo2 / DOCS_HM / "clean")
        new = as_dict(expected.get("new"))
        name = txt(new.get("name")) or "Карта"
        slug0 = slugify(name)
        for k in (1, 2):
            rc, out = _quiet(cmd_new, name, "организационный", None, None, repo2)
            slug = slug0 + ("" if k == 1 else "-2")
            if f"завожу как `{slug}`" not in out or not (repo2 / DOCS_HM / slug / "map.yaml").is_file():
                problems.append(f"new: ждём «завожу как `{slug}`» и файл — вывод: {out.strip()}")
        p = repo2 / DOCS_HM / slug0 / "map.yaml"
        if p.is_file():
            compare("новая карта", check_map(p, repo2, today), new.get("expect"))
        rc, out = _quiet(cmd_new, f"{name} нижняя", "командный", "Команда записи отвечает пациенту за минуту",
                         new.get("parent"), repo2)
        p = repo2 / DOCS_HM / slugify(f"{name} нижняя") / "map.yaml"
        if rc != EXIT_OK or not p.is_file():
            problems.append(f"new --parent: код {rc} — {out.strip()}")
        else:
            compare("новая нижняя карта", check_map(p, repo2, today), new.get("expect_parent"))
        try:
            _quiet(cmd_new, "Ещё одна", "командный", None, "clean/З-99", repo2)
            problems.append("new --parent clean/З-99: ждём отказ — такой задачи в карте clean нет")
        except UsageError:
            pass

        # next: номер, счётчик, вид файла
        nx = repo2 / DOCS_HM / "clean" / "map.yaml"
        before = nx.read_text(encoding="utf-8")
        for arg, want_id in as_dict(expected.get("next")).items():
            rc, out, err = _run(cmd_next, "clean", arg, repo2)
            if rc != EXIT_OK or out.strip() != want_id:
                problems.append(f"next clean {arg}: ждём {want_id} — вывод: {out.strip()} {err.strip()}")
        after = nx.read_text(encoding="utf-8")
        if after.split("\n")[:2] != before.split("\n")[:2]:
            problems.append("next: пропали комментарии в начале map.yaml")
        d0, d1 = yaml_load(before), yaml_load(after)
        for key in ("hypothesis", "blocker"):
            d0["issued"].pop(key, None)
            d1["issued"].pop(key, None)
        if d0 != d1:
            problems.append("next: правка счётчика задела другие поля map.yaml")
        block = repo2 / DOCS_HM / "block"
        block.mkdir()
        (block / "map.yaml").write_text("hm: 1\nissued:\n  goal: 1  # цели\n  task: 2\nmap: {name: Проба, "
                                        "kind: командный, status: draft}\ngoals:\n  - {id: Ц-1, text: Команда "
                                        "выпускает релиз без ночных смен}\ntasks:\n  - {id: З-1, text: Первая, work: "
                                        "исследование}\n  - {id: З-4, text: Четвёртая, work: исследование}\n",
                                        encoding="utf-8")
        for arg, want_id in (("метрика", "М-1"), ("task", "З-5"), ("Ц", "Ц-2")):
            rc, out, err = _run(cmd_next, str(block), arg, repo2)
            if rc != EXIT_OK or out.strip() != want_id:
                problems.append(f"next {arg} (issued блоком): ждём {want_id} — вывод: {out.strip()} {err.strip()}")
        got = as_dict(yaml_load((block / "map.yaml").read_text(encoding="utf-8")).get("issued"))
        if got != {"goal": 2, "task": 5, "metric": 1} or "# цели" not in (block / "map.yaml").read_text("utf-8"):
            problems.append(f"next (issued блоком): счётчики {got} или пропал комментарий")
        bare = repo2 / DOCS_HM / "bare"
        bare.mkdir()
        (bare / "map.yaml").write_text("hm: 1\nmap: {name: Проба, kind: командный, status: draft}\ngoals:\n"
                                       "  - {id: Ц-1, text: Команда выпускает релиз без ночных смен}\n", encoding="utf-8")
        rc, out = _quiet(cmd_next, str(bare), "гипотеза", repo2)
        got = as_dict(yaml_load((bare / "map.yaml").read_text(encoding="utf-8")).get("issued"))
        if rc != EXIT_OK or got != {"hypothesis": 1}:
            problems.append(f"next без issued: ждём issued {{hypothesis: 1}}, вышло {got} — {out.strip()}")
        for text, want_id in (("hm: 1\nissued: {\"goal\": 1}\n", "Ц-2"), ("hm: 1\nissued:\n  'goal': 1\n", "Ц-2"),
                              ("hm: 1\nissued: {goal: null}\n", ""),               # вышел бы второй ключ goal
                              ("{\"hm\": 1, \"issued\": {\"goal\": 1}}", "")):     # JSON: правка текста не ложится
            (bare / "map.yaml").write_text(text, encoding="utf-8")
            rc, out, _ = _run(cmd_next, str(bare), "цель", repo2)
            after = (bare / "map.yaml").read_text(encoding="utf-8")
            if out.strip() != want_id or (rc == EXIT_OK) != bool(want_id) or loose_yaml(after) or \
                    (after != text) != bool(want_id):
                problems.append(f"next, файл {text!r}: ждём {want_id or 'отказ'}, вышло «{out.strip()}», код {rc}, "
                                f"файл: {after!r}")
        if slugify("Ёлка: щука и съезд!") != "elka-shchuka-i-sezd":
            problems.append(f"slugify: «Ёлка: щука и съезд!» → {slugify('Ёлка: щука и съезд!')}")

        # пример: круг и подготовка без статуса, сдач и учёта записей — находки те же
        for name, want in as_dict(expected.get("example")).items():
            copy_ = root / "example" / name
            shutil.copytree(EXAMPLES / name, copy_)
            circle(f"пример {name}", copy_ / MAP_FILE, copy_)
            prep = load_yaml(copy_ / PREP_FILE)[0]
            prep.pop("status")
            for h in prep["homework"]:
                h.pop("submitted", None)
            (copy_ / PREP_FILE).write_text(yaml_dump(prep), encoding="utf-8")
            (copy_ / TRANSCRIPTS_FILE).unlink()
            compare(f"пример {name} без статуса, сдач и учёта", check_map(copy_ / MAP_FILE, root, today), want)
        if not {"map", "prep"} <= bared:
            problems.append(f"круг: даты без кавычек были только в {', '.join(sorted(bared)) or 'ни одном файле'}, "
                            "ждём карту и подготовку")

    # пример
    for name, want in as_dict(expected.get("example")).items():
        path = EXAMPLES / name / "map.yaml"
        if not path.is_file():
            problems.append(f"пример {name}: нет {show(path)}")
            continue
        compare(f"пример {name}", check_map(path, REPO, today), want)
        part = as_dict(Checker(path, REPO, today).index().get("map.yaml"))
        els = as_dict(part.get("elements"))
        owner_at = txt(as_dict(as_dict(load_yaml(path)[0]).get("map")).get("owner_stakeholder"))
        if part.get("map") != f"hm:map:{name}" or \
                not {"status", "homework"} <= set(as_list(as_dict(els.get(f"hm:prep:{name}")).get("fields"))) or \
                "text" not in as_list(as_dict(els.get(f"hm:motive:{name}/Б-1")).get("fields")) or \
                (owner_at and owner_at not in as_list(part.get("links"))):
            problems.append(f"пример {name}: указатель адресов (hm.py index) — без карты, подготовки рядом с полями "
                            "status и homework, полей мотива или адреса Владельца карты среди ссылок")
        data, _ = load_yaml(path)
        md_path = path.parent / "map.md"
        if not md_path.is_file() or md_path.read_text(encoding="utf-8") != render_md(Model(data), name,
                                                                                    source_hash(data)):
            problems.append(f"пример {name}: map.md расходится со сборкой — hm.py build {show(path.parent)}")
        prep_path = EXAMPLES / name / "prep.yaml"
        if not prep_path.is_file():
            problems.append(f"пример {name}: нет prep.yaml")
            continue
        try:
            prep, m, map_rel, warn = load_prep(prep_path, REPO)
        except PrepError as e:
            problems.append(f"prep.yaml примера {name} не проходит схему: {'; '.join(e.lines)}")
            continue
        for w in warn:
            problems.append(f"подготовка {name}: {w}")
        docs = {aud: re.sub(r"<style>.*?</style>", "", render_prep(prep, m, map_rel, aud), flags=re.S)
                .replace("\u00ad", "") for aud in AUDIENCES}
        for aud, needles in as_dict(as_dict(expected.get("prep")).get("in")).items():
            for needle in as_list(needles):
                if needle not in docs.get(aud, ""):
                    problems.append(f"HTML {aud} примера {name}: нет «{needle}»")
        for aud, needles in as_dict(as_dict(expected.get("prep")).get("out")).items():
            for needle in as_list(needles):
                if needle in docs.get(aud, ""):
                    problems.append(f"HTML {aud} примера {name}: лишнее «{needle}»")

    # YAML: числа по основанию 60, даты и время без кавычек — строки, остальные числа — как у SafeLoader
    for raw in ("41:10", "1:02:03", "10:12:40", "-1:30", "190:20:30.15", "2026-11-27T18:30:00+03:00", "2026-11-27"):
        if yaml_load(raw) != raw:
            problems.append(f"YAML: {raw} без кавычек прочитано как {yaml_load(raw)!r}, ждём строку")
    for raw in ("42", "-7", "+3", "0", "1_000", "0x1F", "0b101", "017", "3.5", "-0.25", ".5", "1.5e+3", "1_000.5"):
        got, num = yaml_load(raw), yaml.safe_load(raw)
        if not is_num(got) or (type(got), got) != (type(num), num):
            problems.append(f"YAML: {raw} прочитано как {got!r}, ждём {num!r}")

    # образцы схем, общие с файлами общего контекста и с утилитой; фикстура clean заполняет каждое поле подготовки и
    # учёта — иначе круг нового поля не проверит
    defs = {kind: validator(kind).schema["$defs"] for kind in ("prep", "transcripts")}
    place, common = defs["transcripts"]["place"]["properties"], ctx.schema()["$defs"]
    for what, got, want in (("at подготовки", defs["prep"]["at"]["pattern"], common["at"]["pattern"]),
                            ("ref места", place["ref"]["pattern"], common["address"]["pattern"]),
                            ("field места", place["field"]["pattern"], common["field"]["pattern"]),
                            ("source записи", defs["transcripts"]["transcript"]["properties"]["source"]["pattern"],
                             f"^({TRANSCRIPTS_DIR}/{RECORDING.pattern[1:-1]}|business:material:{SLUG.pattern[1:-1]})$"
                             .replace("(?:", "("))):
        if got != want:
            problems.append(f"образец {what} разошёлся: в схеме {got}, ждём {want}")

    def unused(kind, node, values, at_) -> list[str]:
        """Поля схемы, которых нет ни у одного из значений."""
        while "$ref" in node:
            node = defs[kind][node["$ref"].rsplit("/", 1)[1]]
        if "items" in node:
            return unused(kind, node["items"], [x for v in values for x in as_list(v)], f"{at_}[]")
        out_ = []
        for key, sub in node.get("properties", {}).items():
            got_ = [v[key] for v in values if key in as_dict(v)]
            out_ += unused(kind, sub, got_, f"{at_}.{key}") if got_ else [f"{at_}.{key}"]
        return out_

    for kind, file in (("prep", PREP_FILE), ("transcripts", TRANSCRIPTS_FILE)):
        lost = unused(kind, validator(kind).schema, [load_yaml(FIXTURES / "clean" / file)[0]], file)
        if lost:
            problems.append(f"фикстура clean: не заполнены поля {', '.join(lost)}")

    # реестр правил: каждый код check, свой и общей проверки, — в выводе rules; каждое своё правило — в правилах
    # проверки, в фикстурах и случаях самопроверки, а таблица README утилиты — слово в слово с rules (обратные
    # кавычки README не в счёт)
    rc, out = _quiet(cmd_rules, False)
    problems += [f"rules: в таблице нет {code}" for code in [*RULES, *ctx.RULES] if f"| {code} |" not in out]
    cells = {line.split("|")[1].strip(): line.split("|")[2] for line in out.splitlines() if line.startswith("| ")}
    listed = {r["code"]: r["act"] for r in json.loads(_run(cmd_rules, True)[1])}
    odd = [k for k, r in [*RULES.items(), *ctx.RULES.items()]
           if listed.get(k) is not r.act or (NO_DECISION in cells.get(k, "")) is not r.act]
    if odd:
        problems.append(f"rules: act в таблице, в --json и в реестре расходится — {', '.join(odd)}")
    odd = [k for k, r in RULES.items() if r.act and r.severity == "error"]
    if odd:
        problems.append(f"act у ошибок лишний: ошибку решением и так не снимают — {', '.join(odd)}")
    docs = {"references/audit-rules.md": (SKILL / "references" / "audit-rules.md").read_text(encoding="utf-8"),
            "scripts/README.md": (HERE / "README.md").read_text(encoding="utf-8")}
    readme = docs["scripts/README.md"].replace("`", "")
    for r in registry():
        if r["source"] != TOOL:
            continue
        if f"**{r['code']}**" not in docs["references/audit-rules.md"]:
            problems.append(f"references/audit-rules.md: нет правила {r['code']}")
        if rule_row(r).replace("`", "") not in readme:
            problems.append(f"scripts/README.md: строка правила {r['code']} расходится с rules — {rule_row(r)}")
    lost = sorted(set(RULES) - seen)
    if lost:
        problems.append(f"правила без находки в фикстурах и случаях самопроверки: {', '.join(lost)}")

    if problems:
        print(f"расхождений: {len(problems)}")
        for line in problems:
            print(f"  {line}")
        return EXIT_FINDINGS
    print("ок")
    return EXIT_OK


# ------------------------------------------------------------------ CLI

def resolve_maps(args: list[str], repo: Path) -> list[Path]:
    if not args:
        base = repo / DOCS_HM
        return sorted(p.resolve() for p in base.glob("*/map.yaml") if p.is_file()) if base.is_dir() else []
    out = []
    for a in args:
        found = None
        for c in (Path(a), repo / a):
            if c.is_file() and ctx.is_context_file(c):           # map.marks.yaml и соседи — это карта рядом
                c = c.parent / ctx.layer_name(c.name, ctx.context_kind(c.name))
            if c.is_file():
                found = c.resolve()
                break
            if c.is_dir() and (c / "map.yaml").is_file():
                found = (c / "map.yaml").resolve()
                break
        if found is None and SLUG.match(a) and (repo / DOCS_HM / a / "map.yaml").is_file():
            found = (repo / DOCS_HM / a / "map.yaml").resolve()
        if found is None:
            raise UsageError(f"карта «{a}» не найдена: нет файла, папки с map.yaml и "
                             f"{show(repo / DOCS_HM / a / 'map.yaml', repo)}")
        out.append(found)
    return out


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="hm.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true", help="самопроверка на фикстурах и примере (то же — selftest)")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo", metavar="PATH", help="корень репозитория стратегии (по умолчанию — тот, где лежит скилл)")
    sub = ap.add_subparsers(dest="cmd", metavar="команда")
    p = sub.add_parser("check", parents=[common], help="схема и машинные правила карты, подготовки и учёта записей")
    p.add_argument("maps", nargs="*", metavar="MAP")
    p.add_argument("--all", action="store_true", help="все карты docs/hypothesis-map/ и реестр проблем бизнеса (HM-S06)")
    p.add_argument("--json", action="store_true",
                   help="находки списком JSON: map, code, severity, element, message, what, threat, fix, ref, field, "
                        "file, item")
    p.add_argument("--today", metavar="ДАТА", help="дата сверки сроков YYYY-MM-DD (по умолчанию — сегодня)")
    p = sub.add_parser("index", parents=[common], help="адреса элементов карты для общего контекста приложения")
    p.add_argument("maps", nargs="*", metavar="MAP")
    p.add_argument("--json", action="store_true",
                   help="указатель JSON {путь папки карты от корня репозитория: {map.yaml: {map, status, elements, "
                        "links}}} — для context.py check и merge --index; карта не читается — указатель пуст, код 1")
    p = sub.add_parser("build", parents=[common], help="собрать map.md из map.yaml")
    p.add_argument("maps", nargs="*", metavar="MAP")
    p = sub.add_parser("new", parents=[common], help="завести docs/hypothesis-map/<slug>/map.yaml")
    p.add_argument("name", metavar="NAME", help="название карты словами")
    p.add_argument("--kind", choices=KIND, default="организационный", help="контур (по умолчанию организационный)")
    p.add_argument("--goal", metavar="ТЕКСТ", help="цель Ц-1 словами заказчика; без неё — видимая заглушка «—»")
    p.add_argument("--parent", metavar="КАРТА/НОМЕР", help="родитель нижней карты: задача или гипотеза верхней, "
                                                         "например clinic/З-3")
    p = sub.add_parser("next", parents=[common], help="следующий номер вида с правкой issued")
    p.add_argument("map", metavar="MAP")
    p.add_argument("kind", metavar="ВИД", help="буквы номера (Г), слово (гипотеза) или ключ issued (hypothesis)")
    p = sub.add_parser("prep-pdf", parents=[common], help="PDF подготовки к стратсессии из prep.yaml")
    p.add_argument("map", metavar="MAP")
    p.add_argument("--for", dest="audience", choices=AUDIENCES, default="facilitator",
                   help="кому: ведущему (по умолчанию — всё и лист «Карта сейчас») или участникам (рассылка заранее)")
    p.add_argument("--out", metavar="PATH", help="куда положить PDF")
    p.add_argument("--html", action="store_true", help="сохранить рядом с PDF и HTML, из которого он напечатан")
    p = sub.add_parser("rules", help="реестр правил check: HM-… и общей проверки CTX-…")
    p.add_argument("--json", action="store_true",
                   help="реестр списком JSON: code, severity, other, stable_severity, act (true — решением не "
                        "закрывают), rule, threat, fix, source, у CTX-… ещё canon")
    sub.add_parser("selftest", help="самопроверка на фикстурах и примере")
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
            today = a.today or date.today().isoformat()
            if not is_date(today):
                raise UsageError(f"--today {a.today}: нужна дата YYYY-MM-DD")
            all_mode = a.all or not a.maps
            maps = resolve_maps([] if a.all else a.maps, repo)
            return cmd_check(maps, repo, a.json, today, all_mode)
        if a.cmd == "index":
            return cmd_index(resolve_maps(a.maps, repo), repo, a.json)
        if a.cmd == "build":
            return cmd_build(resolve_maps(a.maps, repo), repo)
        if a.cmd == "new":
            return cmd_new(a.name, a.kind, a.goal, a.parent, repo)
        if a.cmd == "next":
            return cmd_next(a.map, a.kind, repo)
        if a.cmd == "prep-pdf":
            return cmd_prep_pdf(a.map, a.out, a.html, repo, a.audience)
        if a.cmd == "rules":
            return cmd_rules(a.json)
        if a.cmd == "selftest":
            return selftest()
    except UsageError as e:
        print(f"hm.py: {e}", file=sys.stderr)
        return EXIT_USAGE
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
