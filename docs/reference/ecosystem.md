# Экосистема — карта репозиториев и операционный флоу

Справочник экосистемы `stit-core` для этого репозитория: устройство единой папки проекта, состав шаблонов и библиотек, сквозной порядок работы от корня до выкатки и контракты чтения из `<org>/strategy`. Полный операционный контракт выкатки и блока `=== INFRA HANDOFF ===` живёт в хабе `../infra/docs/reference/ecosystem.md` ([шаблон `project-infra-template-compose`](https://github.com/stit-core/project-infra-template-compose/blob/main/docs/reference/ecosystem.md)), устройство корня проекта — в [`docs/reference/project-root.md`](https://github.com/stit-core/project-infra-template-compose/blob/main/docs/reference/project-root.md) там же.

## Роль репозитория

`business-strategy-template` форкается в `<org>/strategy` — **design-time источник истины** проекта: бизнес заказчика (профиль, реестр проблем, стейкхолдеры), AJTBD, LinkedSWOT, Карта гипотез, Карта процесса-опыта (КПО), а когда стратегия требует продукта — его проектирование (`vision` и `surface`, Карта реализации историй `interface/`, экраны `screens/`, FSD-карта `fsd/`, страницы сайта и лендинга `site/`, облик и макет `design/`, диалоги бота `telegram-bot-flow/`, мобильное приложение `mobile/`, паспорта сервисов и DDD-домены `services/`) и ИТ-периметр бизнеса (`docs/projects/infrastructure/`). Продуктового кода, образов и деплоя здесь нет: код пишут соседние репозитории по `stable`-артефактам и манифестам `ready.yaml`.

## Карта шаблонов и репозиториев проекта

Шаблоны `stit-core/*` форкаются в организацию проекта `<org>/*`. Проект живёт в единой папке `~/git/<org>/` — рабочей копии корня `<org>/harness` из `harness-template`: в корне лежат карта проекта `CLAUDE.md` (`AGENTS.md`), общие настройки сессии (`.claude/`, `.agents/`) и локальная папка `~/git/<org>/local/` (вне Git), а остальные форки организации клонируются внутрь соседними рабочими копиями (`../<name>`):

```text
~/git/<org>/   ← harness-template (<org>/harness): CLAUDE.md, AGENTS.md, .claude/, .agents/, local/
├─ strategy/   ← business-strategy-template (этот репо)
├─ infra/      ← project-infra-template-compose (хаб)
├─ backend/    ← go-backend-template
├─ frontend/   ← spa-frontend-template
├─ site/       ← seo-frontend-template
├─ <bot>/      ← telegram-bot-template
└─ mobile/     ← mobile-template
```

| Шаблон → форк | Роль |
|---|---|
| `harness-template` → `<org>/harness` | корень проекта (`~/git/<org>/`): карта `CLAUDE.md` (`AGENTS.md`), запреты и скиллы корня (`/init-root`, `/root-status`, `/plan-fact`) |
| `business-strategy-template` → `<org>/strategy` | **этот репо** — design-time источник истины: стратегия бизнеса, продуктовые слои, облик и макеты, ИТ-периметр |
| `project-infra-template-compose` → `<org>/infra` | рантайм проекта (Docker Compose на VPS с `zram` и `mem_limit`) и **хаб**: программы сквозных задач, выкатка тегов (`make bump`) |
| `go-backend-template` → `<org>/backend` | Go-бэкенд по паспортам сервисов и DDD-доменам |
| `spa-frontend-template` → `<org>/frontend` | React SPA (кабинет за логином на FSD-архитектуре) |
| `seo-frontend-template` → `<org>/site` | индексируемый сайт и лендинг на Astro |
| `telegram-bot-template` → `<org>/<bot>` | Telegram-бот (Python, aiogram) |
| `mobile-template` → `<org>/mobile` | нативное KMP-приложение Android + iOS |

Инфраструктурные библиотеки не форкаются, а подключаются зависимостью в код-репо: `golibinfra` (Go-киты) и `pylibinfra` (Python-киты); этот репозиторий их не потребляет. Итого **8 шаблонов и 2 библиотеки**.

У корня и каждого форка сразу закрывается push в шаблон (`git remote set-url --push template no_push`). Стратегия заводится клоном шаблона с историей, поэтому обновления обвязки и базы знаний `design-deep-dive` приходят в `<org>/strategy` слиянием тегов `vX.Y.Z` (`docs/getting-started.md` §0).

Слои четырёх методов (Карта процесса-опыта, Карта гипотез, LinkedSWOT и Карта реализации историй) работают файлами; общее визуальное приложение для них живёт в организации `stit-core-app` (корень `harness`, `strategy`, `frontend`, `backend`, `infra`): в нём работает Карта процесса-опыта, остальные методы подключаются по её образцу ([`.claude/rules/method-layers.md`](../../.claude/rules/method-layers.md) §4).

## Операционный флоу

1. **Корень проекта — первым.** Папка `~/git/<org>/` заводится из `harness-template` (`/init-root`), сразу после неё клонируется `<org>/strategy`. Работа ведётся сессией агента (Claude Code, Codex, Antigravity) из корня проекта или напрямую в папке репозитория. В каждом вложенном репо агент работает **его обвязкой**: сначала читает `CLAUDE.md` (`AGENTS.md`) и правила (`.claude/rules/` / `.agents/rules/`), затем действует его скиллами и гейтами в подоболочке `(cd <репо> && …)`.
2. **Вход и верхние слои стратегии.** В `<org>/strategy` аналитик и дизайнер входят через `/entrypoint`, заказчик — через `/entrypoint-for-business`. Профиль и проблемы бизнеса (`docs/business/`), AJTBD (`docs/ajtbd/`), LinkedSWOT (`docs/swot/`), Карта гипотез (`docs/hypothesis-map/`) и Карта процесса-опыта (`docs/xpm/`) опциональны для старта продукта: пропуск фиксируется долгом и работу ниже не держит. Если проблему закрывает операционная задача (`task`), продуктовая ветка не заводится.
3. **Продуктовое ядро и параллельный набросок облика.** Ветка `docs/projects/<slug>/` начинается с `/project-deep-dive` (`vision.md`, роли `user.md`, реестр поверхностей `surface.md` с `type` и `web-kind`, глоссарий, возможности). Примерно параллельно `/design-deep-dive` собирает факты (`facts.yaml`), голос (`voice*.yaml`) и набросок дизайн-системы без этапа wireframes.
4. **Развилка маршрута по `surface.md`:**
   - **Кабинет** (`web-kind: app`; а также `admin`, `desktop`, `embed`): КРИ (`interface/<surface>/`, `/interface-deep-dive`) → экраны и тексты (`screens/<surface>/`, `/screen-deep-dive`) → компоненты ДС, локальный макет с листами «Было | Стало» и `ready.yaml` (`design/<surface>/`, `/design-deep-dive`) → **строго после принятого макета** FSD-карта (`fsd/<surface>/`, `/fsd-deep-dive`).
   - **Сайт и лендинг** (`web-kind: site | landing`): слой страницы (`site/<surface>/` — бриф, смысл, карта, планы секций, copy deck) → облик, ассеты, локальный макет и `ready.yaml` (`design/<surface>/`) через `/design-deep-dive` (без КРИ, `screens/` и `fsd/`).
   - **Бот и мобильное приложение** (`type: bot | mobile`): КРИ (`interface/<surface>/`) → диалоги `telegram-bot-flow/<surface>/` (`/telegram-bot-flow-deep-dive`) или карта приложения `mobile/<surface>/` (`/mobile-deep-dive`) + токены ДС и `voice*.yaml`.
5. **Сервисы, DDD-домены, ИТ-периметр и аудиты.** После макета и фронтовой карты проектируются паспорта сервисов и DDD-домены (`services/`, `/service-deep-dive`, `/domain-deep-dive`), общий ИТ-периметр (`docs/projects/infrastructure/`, `/infrastructure-deep-dive`), затем проходят узкие `/*-audit` и сквозной роевой `/cross-audit`.
6. **Реализация и выкатка через хаб.** `/init-project` в хабе `<org>/infra` читает `<org>/strategy` и поднимает карту сервисов; сквозные задачи планируются программами в `<org>/infra/.claude/plans/`, исполняются в код-репо с выпуском `/release` (`=== INFRA HANDOFF ===`) и выкатываются только через хаб (`make bump`, `make accept`). Продуктовые и контрактные изменения никогда не делаются хотфиксами в коде мимо стратегии: сначала правка в `<org>/strategy`, затем обновление кода.

## Передача артефактов соседям

В корне `~/git/<org>/` соседи читают этот репозиторий из соседней рабочей копии `../strategy` (или по `STRATEGY_REPO_PATH` из `.env.local`). Чтение **одностороннее и read-only** (для `<org>/site` — снимком с локом отпечатков и версии скилла). Полный контракт и ворота после сборки — в [`docs/README.md`](../README.md), раздел «Что docs отдаёт соседям».

| Потребитель | Что читает в `docs/projects/<slug>/` |
|---|---|
| `<org>/infra` | `vision.md`, `surface.md` (`web-kind` выбирает `<org>/site` или `<org>/frontend`); контекстом планирования — `services/`, `docs/projects/infrastructure/`, `design/<surface>/ready.yaml` |
| `<org>/backend` | `services/<svc>/domains/<ctx>/`, `services/_shared/`, паспорт сервиса `services/<svc>/README.md` |
| `<org>/frontend` | `fsd/<surface>/`, `screens/<surface>/`, пакет `design/` и `design/<surface>/` (`ready.yaml`, артборды, `REVIEW.md`); контекстом — `interface/<surface>/`, глоссарий и домены |
| `<org>/site` | `site/<surface>/`, `facts.yaml`, `voice*.yaml`, пакет `design/` и `design/<surface>/` (`ready.yaml`, ассеты, движение), `integration.md` и каталоги базы скилла — снимком с локом |
| `<org>/<bot>` | `telegram-bot-flow/<surface>/`, `interface/<surface>/`, домены, `voice*.yaml` |
| `<org>/mobile` | `mobile/<surface>/`, `interface/<surface>/`, домены, токены `…/design/system.tokens.json`, `voice*.yaml` |

Второй автор стратегии — приложение методов `stit-core-app`: оно пишет в форк только выгрузку слоёв четырёх методов и файлы общего контекста рядом с ними ([`.claude/rules/method-layers.md`](../../.claude/rules/method-layers.md) §4); все остальные артефакты ведут скиллы этого репозитория.
