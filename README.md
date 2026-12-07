# business-strategy-template

Шаблон бизнес-стратегии и проектирования продуктов до кода в стандарте [`stit-core`](https://github.com/stit-core) (`v2.7.0`). Его форк `<org>/strategy` — design-time источник истины проекта: от профиля бизнеса, AJTBD, LinkedSWOT, Карты гипотез и Карты процесса-опыта до продуктового ядра, макетов без нейрослопа, FSD-карты, сервисов, DDD-доменов и ИТ-периметра. ИИ-агенты (**Claude Code, Codex, Antigravity**) работают здесь через обвязку скиллов и правил (`.claude/` и `.agents/`), детерминированные утилиты схем, дотошный поиск межслойных противоречий и чистую `forward-only` архитектуру без продуктового кода в репозитории.

[![Version](https://img.shields.io/badge/version-2.7.0-0f172a)](VERSION)
[![License](https://img.shields.io/badge/license-Apache--2.0-2563eb)](LICENSE)
[![Часть stit-core](https://img.shields.io/badge/stit--core-открытые_шаблоны-6366f1)](https://github.com/stit-core)
[![Процесс](https://img.shields.io/badge/flow-сквозной_процесс-0ea5e9)](#место-в-проекте-и-процесс)
[![Гейты](https://img.shields.io/badge/check-make_check-22c55e)](#команды-и-гейты)

> Разработка ведётся в приватном Gitea (`git.stit.tech/stit-core/business-strategy-template`), публичное зеркало — [github.com/stit-core/business-strategy-template](https://github.com/stit-core/business-strategy-template). Инструкция по работе со стандартом вне контура `stit` — в [профиле stit-core](https://github.com/stit-core).

---

## Место в проекте и процесс

Проект в стандарте `stit-core` живёт в одной папке `~/git/<org>/` — это рабочая копия корня `<org>/harness` из [`harness-template`](https://github.com/stit-core/harness-template) с единой картой проекта `CLAUDE.md` (`AGENTS.md`) и локальной папкой `~/git/<org>/local/` вне Git. Сразу после корня в `~/git/<org>/strategy` клонируется этот шаблон, а рядом соседними рабочими копиями встают хаб [`<org>/infra`](https://github.com/stit-core/project-infra-template-compose) и репозитории кода.

Проблему бизнеса не всегда решает разработка: терминалом стратегии может стать операционная **задача** (`task` в Карте гипотез). Когда нужен продукт, всё проектируется в `<org>/strategy` до первой строки кода, чтобы не переделывать архитектуру и фронтовые слайсы вслепую:

```mermaid
flowchart TD
    Root["1. Корень проекта ~/git/{org}/ (harness-template)
    Сессия агента (Claude Code · Codex · Antigravity) · черновики в local/"]
    Entry["Вход в strategy/: /entrypoint (аналитик) · /entrypoint-for-business (заказчик)"]
    Upper["Опциональные верхние бизнес-слои (пропуск фиксируется долгом):
    docs/business/ → docs/ajtbd/ → docs/swot/ → docs/hypothesis-map/ ↔ docs/xpm/"]
    Outcome{"Исход стратегии"}
    TaskOnly["Операционная задача (task)
    закрывает проблему без ИТ-продукта"]

    subgraph ProductCore["2. Обязательное ядро продукта — docs/projects/{slug}/"]
        direction LR
        Proj["Продукт (/project-deep-dive):
        vision.md · user.md · surface.md · object.md · capability/"]
        LookInit["Параллельный набросок облика (/design-deep-dive):
        facts.yaml · voice*.yaml · направления и набросок ДС (без wireframes)"]
    end

    Fork{"3. Развилка по surface.md
    (type и web-kind)"}

    subgraph RouteApp["web: app (и admin · desktop · embed)"]
        direction TB
        AppSim["КРИ и навигация: interface/{surface}/ (/interface-deep-dive)"]
        AppScr["Экраны и тексты: screens/{surface}/ (/screen-deep-dive)"]
        AppDes["Компоненты ДС, локальный макет с листами «Было | Стало» и ready.yaml:
        design/{surface}/ (/design-deep-dive)"]
        AppFsd["FSD-карта строго ПОСЛЕ принятого макета:
        fsd/{surface}/ (/fsd-deep-dive)"]
        AppSim --> AppScr --> AppDes --> AppFsd
    end

    subgraph RouteSite["web: site | landing"]
        direction TB
        SiteLayer["Слой страницы без КРИ, screens и fsd:
        site/{surface}/ — бриф, смысл, карта, планы секций, copy deck"]
        SiteDes["Облик, ассеты, локальный макет и ready.yaml:
        design/{surface}/ (/design-deep-dive)"]
        SiteLayer --> SiteDes
    end

    subgraph RouteBotMob["type: bot | mobile"]
        direction TB
        NatSim["КРИ: interface/{surface}/ (/interface-deep-dive)"]
        NatFlow["telegram-bot-flow/{surface}/ или mobile/{surface}/
        + токены ДС и голос voice*.yaml"]
        NatSim --> NatFlow
    end

    Arch["4. DDD-домены, паспорта сервисов и ИТ-периметр:
    services/ (/service-deep-dive · /domain-deep-dive) → docs/projects/infrastructure/"]
    Audit["Гейт стратегии: узкие /*-audit каждого слоя + роевой /cross-audit"]
    CodeHub["5. Реализация из корня через хаб infra/:
    /init-project и программы в infra/.claude/plans/ → код-репо читают stable-артефакты read-only → make bump"]

    Root --> Entry --> Upper --> Outcome
    Entry -. "быстрый старт сразу с продукта (пропуск в долг)" .-> ProductCore
    Outcome -- "задача без кода" --> TaskOnly
    Outcome -- "нужен продукт" --> ProductCore
    ProductCore --> Fork
    Fork -- "web-kind: app" --> RouteApp --> Arch
    Fork -- "web-kind: site | landing" --> RouteSite --> Arch
    Fork -- "bot | mobile" --> RouteBotMob --> Arch
    Arch --> Audit --> CodeHub
```

### Слои, скиллы и проверки

| Слой | Папка в `docs/` | Скилл-исполнитель | Скрипт и скилл проверки |
|---|---|---|---|
| Бизнес, проблемы, стейкхолдеры | [`docs/business/`](docs/business/README.md) | `/business-deep-dive` | `/cross-audit` (`refcheck.py`) |
| Сегменты и графы работ (AJTBD) | [`docs/ajtbd/`](docs/ajtbd/README.md) | `/segment-deep-dive` · `/job-graph-deep-dive` · `/jtbd-interview` | `/ajtbd-audit` |
| Связанный SWOT (LinkedSWOT) | [`docs/swot/<analysis>/`](docs/swot/README.md) | `/swot-deep-dive` | `swot.py check` (`context.py`) · `/swot-audit` |
| Карта гипотез | [`docs/hypothesis-map/<map>/`](docs/hypothesis-map/README.md) | `/hypothesis-map-deep-dive` | `hm.py check` (`context.py`) · `/hypothesis-map-audit` |
| Карта процесса-опыта (КПО) | [`docs/xpm/<map>/`](docs/xpm/README.md) | `/xpm-deep-dive` | `xpm.py check` (`context.py`) · `/xpm-audit` |
| Продуктовое ядро и поверхности | [`docs/projects/<slug>/`](docs/projects/_template/project/README.md) | `/project-deep-dive <slug>` | `/project-audit <slug>` |
| Карта реализации историй (КРИ) | [`…/interface/<surface>/`](docs/projects/_template/interface/README.md) | `/interface-deep-dive <slug> [<surface>]` | `sim.py check` (`context.py`) · `/interface-audit <slug>` |
| Экраны и тексты кабинета | [`…/screens/<surface>/`](docs/projects/_template/screens/README.md) | `/screen-deep-dive <slug> [<surface>]` | `screen_map.py check` · `copy_lint.py` · `/screen-audit <slug>` |
| Слой страницы сайта и лендинга | [`…/site/<surface>/`](docs/projects/_template/site/README.md) | `/design-deep-dive <slug> [<surface>]` | `site_validate.py` · `copydeck.py` · `/design-audit <slug>` |
| Облик, ДС, ассеты и макет | [`…/design/`](docs/projects/_template/design/README.md) | `/design-deep-dive <slug> [<surface>]` | `ds_build.py` · `ready.py` · `design_audit.py` · `/design-audit <slug>` |
| FSD-карта кабинета | [`…/fsd/<surface>/`](docs/projects/_template/fsd/README.md) | `/fsd-deep-dive <slug> [<surface>]` | `fsd.py check` · `/fsd-audit <slug>` |
| Диалоги Telegram-бота | [`…/telegram-bot-flow/<surface>/`](docs/projects/_template/telegram-bot-flow/README.md) | `/telegram-bot-flow-deep-dive <slug> [<surface>]` | `/telegram-bot-flow-audit <slug>` |
| Мобильное приложение | [`…/mobile/<surface>/`](docs/projects/_template/mobile/README.md) | `/mobile-deep-dive <slug> [<surface>]` | `/mobile-audit <slug>` |
| Сервисы и DDD-домены | [`…/services/`](docs/projects/_template/services/README.md) | `/service-deep-dive <slug>` · `/domain-deep-dive <slug> <ctx>` | `/service-audit <slug>` |
| ИТ-периметр бизнеса | [`docs/projects/infrastructure/`](docs/projects/infrastructure/README.md) | `/infrastructure-deep-dive` | `/infrastructure-audit` |
| Межслойная консистентность | `docs/business/` … `docs/projects/` | `/entrypoint` (восходящая сверка `--upstream`) | `/cross-audit` (рой из 54 смысловых углов) |

### Что `<org>/strategy` отдаёт соседям и связь с `stit-core`

Соседние форки читают `stable`-артефакты и манифесты `ready.yaml` из `../strategy` **односторонне и read-only** (полный контракт и ворота после сборки — [`docs/README.md`](docs/README.md), «Что docs отдаёт соседям»; карта соседей — [`docs/reference/ecosystem.md`](docs/reference/ecosystem.md)):

- **Хаб и выкатка** — [`project-infra-template-compose`](https://github.com/stit-core/project-infra-template-compose) (`<org>/infra`): читает `vision.md`, `surface.md` (`web-kind` выбирает код-репо), паспорта `services/`, `docs/projects/infrastructure/` и `ready.yaml`; ведёт сквозные программы в `<org>/infra/.claude/plans/` и выкатку (`make bump`). Там же лежат каноны [`docs/reference/ecosystem.md`](https://github.com/stit-core/project-infra-template-compose/blob/main/docs/reference/ecosystem.md) и [`docs/reference/project-root.md`](https://github.com/stit-core/project-infra-template-compose/blob/main/docs/reference/project-root.md).
- **Корень проекта** — [`harness-template`](https://github.com/stit-core/harness-template) (`<org>/harness`, сама папка `~/git/<org>/`).
- **Репозитории кода** — [`go-backend-template`](https://github.com/stit-core/go-backend-template) (`services/<svc>/domains/<ctx>/` и паспорта сервисов), [`spa-frontend-template`](https://github.com/stit-core/spa-frontend-template) (`fsd/`, `screens/`, `design/` и `ready.yaml`), [`seo-frontend-template`](https://github.com/stit-core/seo-frontend-template) (`site/`, `facts.yaml`, `voice*.yaml`, `design/` и каталоги базы скилла — снимком с локом отпечатков), [`telegram-bot-template`](https://github.com/stit-core/telegram-bot-template) (`telegram-bot-flow/` и `voice*.yaml`), [`mobile-template`](https://github.com/stit-core/mobile-template) (`mobile/`, токены ДС и `voice*.yaml`).
- **Инфраструктурные киты** — [`golibinfra`](https://github.com/stit-core/golibinfra) (Go) и [`pylibinfra`](https://github.com/stit-core/pylibinfra) (Python), используются сервисами кода.
- **Визуальное приложение методов** — **[`stit-core-app`](https://github.com/stit-core-app)**: единый кабинет и бэкенд для четырёх авторских методов (`xpm`, `sim`, `hm`, `swot`), работающий поверх файлов `<org>/strategy` без дублирования правил методов ([`.claude/rules/method-layers.md`](.claude/rules/method-layers.md) §4). В нём выпущена Карта процесса-опыта, остальные методы подключаются по её образцу.
- **Открытая витрина стандарта** — **[github.com/stit-core](https://github.com/stit-core)** (Apache-2.0, фундамент «-1 уровня»); по вопросам методологии и командной работы — **[Telegram @gommgo](https://t.me/gommgo)**.

---

## Что внутри

- **Два входных оркестратора и 33 скилла** (`.claude/skills/` и симлинки `.agents/skills/` для Claude Code, Codex и Antigravity): `/entrypoint` принимает нелинейное сырьё любого объёма (трёхчасовой созвон, пачку документов), строит карту «где мы» с меткой «вы здесь» и маршрутизирует к исполнителям слоёв; `/entrypoint-for-business` ведёт самого основателя или PO на чистом бизнес-языке без технического жаргона и с согласия клиента отправляет наработанное в ветку `client`.
- **Четыре авторских метода в едином машинно-читаемом каркасе** ([`.claude/rules/method-layers.md`](.claude/rules/method-layers.md)): Карта процесса-опыта и Карта реализации историй (методы Андрея Шапиро), Карта гипотез и LinkedSWOT (методы Александра Бындю). У каждого метода — строгая JSON Schema, устойчивые авторские идентификаторы, связи снизу вверх `refs: [{ref, rel, why, claim}]`, общий контекст рядом с картой (`.comments.yaml`, `.changes.yaml`, `.marks.yaml`, `.findings.yaml`), генерация читаемого `.md` и PDF подготовки к сессии.
- **Проектирование облика против нейрослопа (`/design-deep-dive`):** 8 профильных баз знаний `kb/`, реестр 72 анти-нейрослоп примет с опорой на [Hallmark](https://github.com/nutlope/hallmark) и [Impeccable](https://github.com/pbakaus/impeccable), локальный показ макета и дизайн-системы по умолчанию, приёмка правок строго парными листами «Было | Стало» (`before_after.py`). База и утилиты скилла дизайна — **опора, а не догма**: если стандартный приём скилла жмёт и модель видит решение сильнее, агент отступает, делает лучше и фиксирует причину в `.claude/backlog/` (жёсткими гейтами остаются утверждения владельца, достоверность фактов, приватность и денежные траты).
- **Инженерные гарантии, дотошность и гигиена:**
  - **Экспертиза священна (`CLAUDE.md` §3):** агент не выдумывает бизнес-факты, метрики, психографику стейкхолдеров и доменные инварианты. Черновики формулировок несут структурный статус `claim: {state: допущение, …}` (без мусорных подстрок в тексте методов) до подтверждения владельцем; для фактов без источника ставится явная заглушка и вопрос.
  - **Юридическая рамка:** гарантируется доставка проекта по scope (продукт или задача); метрики Карты гипотез — совместный с бизнесом **best-effort таргет**, а не гарантия бизнес-исхода.
  - **Дотошная самопроверка сквозь слои:** узкие `/*-audit` и роевой `/cross-audit` обязаны активно искать смысловые противоречия, расхождения цифр, ролей, граничных состояний и обещаний страниц от бизнес-карт до экранов, FSD и DDD-доменов — формальный «галочный» аудит запрещён.
  - **Чистая `forward-only` архитектура и гигиена репозитория:** в текстах и схемах хранится только актуальное устройство без хроник прошлого; продуктовые решения меняются сначала в `<org>/strategy`, без ручных правок кода в обход стратегии. При смене решения устаревшие артефакты и ссылки удаляются тем же коммитом, а черновики, выгрузки и временные файлы уводятся во внешний `~/git/<org>/local/` корня проекта.

---

## Быстрый старт и форк

1. **Заведите корень проекта и клон стратегии с историей.** Сначала поднимается корень `~/git/<org>/` из [`harness-template`](https://github.com/stit-core/harness-template) (`/init-root`), затем внутрь клонируется этот шаблон **с историей** (чтобы забирать обновления шаблона слиянием тегов), а push в `template` сразу закрывается:

   ```bash
   cd ~/git/<org>
   git clone -o template https://github.com/stit-core/business-strategy-template.git strategy
   git -C strategy remote set-url --push template no_push
   git -C strategy remote add origin <URL-вашего-репо-strategy>
   git -C strategy config branch.main.remote origin
   ```

2. **Разверните окружение проверок.** Утилиты методов и скилл `design-deep-dive` используют изолированное Python-окружение в `~/.cache/` (ставится через `uv` или стандартный `venv` и автоматически переиспользуется всеми 5 утилитами методов):

   ```bash
   (cd ~/git/<org>/strategy && .claude/skills/xpm-deep-dive/scripts/install.sh)
   # Полное окружение скилла дизайна (аудит вёрстки, ворота страниц, сборка макетов):
   (cd ~/git/<org>/strategy && .claude/skills/design-deep-dive/scripts/install.sh)
   ```

3. **Откройте сессию агента.** Запустите Claude Code, Codex или Antigravity в корне `~/git/<org>/` (попросив «прочитай strategy/CLAUDE.md») либо прямо в `~/git/<org>/strategy` и вызовите `/entrypoint` (для аналитика/инженера) или `/entrypoint-for-business` (для заказчика; готовые инструкции клиенту под Windows и Mac лежат в [`client-onboarding/`](client-onboarding/README.md)). Подробный маршрут — в [`docs/getting-started.md`](docs/getting-started.md).

4. **Обновление форка из шаблона.** Собственные вехи форка тегируются `app-vX.Y.Z`, а релизы шаблона `vX.Y.Z` вливаются в ветку проекта:

   ```bash
   git -C ~/git/<org>/strategy fetch template --tags
   git -C ~/git/<org>/strategy tag -n99 -l --no-merged HEAD --sort=v:refname 'v*'
   git -C ~/git/<org>/strategy merge v2.7.0
   ```

---

## Команды и гейты

Все проверки запускаются из папки репозитория (или из корня проекта в подоболочке `(cd strategy && …)`):

```bash
make check                 # единый гейт шаблона (= ./scripts/check.sh): симлинки, 5 утилит методов, fsd/refcheck, sync_check, accept
./scripts/check.sh         # прямой запуск того же полного проверочного контура без make

# Точечные проверки утилит методов (поддерживают и selftest, и --selftest):
python3 -I .claude/skills/method-context/scripts/context.py selftest
python3 -I .claude/skills/xpm-deep-dive/scripts/xpm.py check
python3 -I .claude/skills/hypothesis-map-deep-dive/scripts/hm.py check
python3 -I .claude/skills/swot-deep-dive/scripts/swot.py check
python3 -I .claude/skills/interface-deep-dive/scripts/sim.py check

# Обслуживание и приёмка шаблона (скилл design-deep-dive):
~/.cache/design-deep-dive/venv/bin/python .claude/skills/design-deep-dive/scripts/maint/fixture_gen.py build --all
~/.cache/design-deep-dive/venv/bin/python .claude/skills/design-deep-dive/scripts/maint/sync_check.py all
~/.cache/design-deep-dive/venv/bin/python .claude/skills/design-deep-dive/scripts/maint/accept.py --base HEAD
```

Перед коммитом аналитических артефактов в форке прогоняются узкие аудиты затронутых слоёв (`/*-audit`), а при правке нескольких слоёв — `/cross-audit`. Перед выпуском новой версии самого шаблона обновляется `VERSION` (синхронный с `.claude/skills/design-deep-dive/VERSION`), пересобираются фикстуры `fixture_gen.py build --all`, проходит `make check` и `gitleaks`, после чего с подтверждения владельца ставится аннотированный тег `vX.Y.Z` и публикуется GitHub Release.

---

## Документация и статус

| Документ | Содержание |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) / [`AGENTS.md`](AGENTS.md) | системный канон для агента: роутер слоёв, священность экспертизы, клиент-режим, зоны правок, дотошность и гигиена |
| [`docs/README.md`](docs/README.md) | карта всех слоёв `docs/`, семантические связи снизу вверх, handoff-контракт с код-репо и ворота после сборки |
| [`docs/getting-started.md`](docs/getting-started.md) | пошаговый путь форка, настройка окружений и прохождение маршрутов |
| [`docs/reference/ecosystem.md`](docs/reference/ecosystem.md) | справочник всех 8 шаблонов и 2 библиотек `stit-core`, структура корня `~/git/<org>/` и операционный флоу |
| [`.claude/rules/method-layers.md`](.claude/rules/method-layers.md) | единый канон четырёх слоёв методов (`xpm`, `hm`, `swot`, `sim`), адресации `refs`, `claim` и обмена со `stit-core-app` |
| [`client-onboarding/`](client-onboarding/README.md) | самодостаточные памятки заказчику (`windows.md`, `macos.md`) для старта в `/entrypoint-for-business` |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | правила развития шаблона, базы знаний `design-deep-dive`, мультиагентной обвязки и приёмки PR |
| [`ROADMAP.md`](ROADMAP.md) | актуальный план развития шаблона и сцепки со `stit-core-app` (источник — полевой `.claude/backlog/`) |

**Статус (`v2.7.0`):** методологический каркас, схемы и утилиты всех четырёх авторских методов, продуктовые маршруты поверхностей, пакет передачи в код (`ready.yaml`) и мультиагентная обвязка (`Claude Code, Codex, Antigravity`) стабильны и используются в бою. В приложении методов [`stit-core-app`](https://github.com/stit-core-app) работает Карта процесса-опыта; Карта реализации историй, Карта гипотез и LinkedSWOT переносятся в него по тому же контракту. Плановые задачи по ужатию базы знаний `design-deep-dive`, калибровке на маршруте кабинета и расширению проверок ведутся в [`ROADMAP.md`](ROADMAP.md).

**Лицензия:** [Apache-2.0](LICENSE).
