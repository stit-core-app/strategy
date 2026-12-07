# stit-core-app/strategy

Design-time источник истины единого веб-приложения [`stit-core-app`](https://github.com/stit-core-app) для просмотра, редактирования и фасилитации карт четырёх авторских методов — Карты процесса-опыта (КПО), Карты реализации историй (КРИ), Карты гипотез (КГ) и LinkedSWOT. Репозиторий построен как форк с историей от [`business-strategy-template`](https://github.com/stit-core/business-strategy-template) (`v2.7.0`) в стандарте [`stit-core`](https://github.com/stit-core). ИИ-агенты (**Claude Code, Codex, Antigravity**) работают здесь через обвязку скиллов и правил (`.claude/` и `.agents/`), детерминированные утилиты схем, дотошную межслойную верификацию и строгую `forward-only` гигиену без продуктового кода в репозитории.

[![Шаблон](https://img.shields.io/badge/template-business--strategy--template_2.7.0-0f172a)](https://github.com/stit-core/business-strategy-template)
[![License](https://img.shields.io/badge/license-Apache--2.0-2563eb)](LICENSE)
[![Приложение](https://img.shields.io/badge/app-stit--core--app-0ea5e9)](https://github.com/stit-core-app)
[![Стандарт](https://img.shields.io/badge/stit--core-открытые_шаблоны-6366f1)](https://github.com/stit-core)

> Разработка ведётся в приватном Gitea (`git.stit.tech/stit-core-app/strategy`), публичное зеркало — [github.com/stit-core-app/strategy](https://github.com/stit-core-app/strategy). Обзор приложения и инструкция быстрого запуска — в [профиле stit-core-app](https://github.com/stit-core-app).

---

## Место в проекте и связка репозиториев

Весь проект `stit-core-app` живёт в единой корневой папке `~/git/stit-core-app/` — рабочей копии репозитория [stit-core-app/harness](https://github.com/stit-core-app/harness) из [harness-template](https://github.com/stit-core/harness-template). Этот репозиторий занимает вложенную папку `~/git/stit-core-app/strategy`, проектирует продукт до кода и отдаёт `stable`-артефакты и манифест готовности `ready.yaml` соседним рабочим копиям односторонне и read-only:

| Репозиторий | Основа в [stit-core](https://github.com/stit-core) | Роль и что читает из `../strategy` |
|---|---|---|
| [stit-core-app/harness](https://github.com/stit-core-app/harness) | [harness-template](https://github.com/stit-core/harness-template) | корень проекта (`~/git/stit-core-app/`): единая карта `CLAUDE.md` (`AGENTS.md`), скиллы корня (`/init-root`, `/root-status`, `/plan-fact`) и локальная папка `~/git/stit-core-app/local/` вне Git |
| **stit-core-app/strategy** | [business-strategy-template](https://github.com/stit-core/business-strategy-template) (`v2.7.0`) | **этот репозиторий**: продуктовое ядро `docs/projects/app/`, дизайн-система, КРИ, экраны, макет, FSD-карта, DDD-домены, ИТ-периметр и встроенные карты-примеры `docs/xpm/` |
| [stit-core-app/frontend](https://github.com/stit-core-app/frontend) | [spa-frontend-template](https://github.com/stit-core/spa-frontend-template) | десктопный кабинет (React SPA): читает `docs/projects/app/{fsd,screens,design,interface}/` и [`docs/projects/app/design/web/ready.yaml`](docs/projects/app/design/web/ready.yaml) |
| [stit-core-app/backend](https://github.com/stit-core-app/backend) | [go-backend-template](https://github.com/stit-core/go-backend-template) и [golibinfra](https://github.com/stit-core/golibinfra) | Go-бэкенд: читает [`docs/projects/app/services/`](docs/projects/app/services/service.md), DDD-домены `docs/projects/app/services/backend/domains/`, встроенные карты [`docs/xpm/`](docs/xpm/README.md) и утилиты слоёв методов |
| [stit-core-app/infra](https://github.com/stit-core-app/infra) | [project-infra-template-compose](https://github.com/stit-core/project-infra-template-compose) | хаб Compose и установка: читает [`docs/projects/app/vision.md`](docs/projects/app/vision.md), [`docs/projects/app/surface.md`](docs/projects/app/surface.md), `services/` и [`docs/projects/infrastructure/`](docs/projects/infrastructure/README.md); ведёт программы сквозных задач, запуск из GHCR (`make up`), подключение стратегий (`connect-strategies`), вход агента (`make api`) и выкатку (`make bump`) |

---

## Устройство проекта `docs/projects/app/` и карт

Все четыре метода сведены в единую модель продукта [`docs/projects/app/`](docs/projects/app/vision.md):

- **Две поверхности в [`surface.md`](docs/projects/app/surface.md):** десктопный кабинет `web` (`type: web`, `web-kind: app`, ширины `1280`–`2560` без мобильной версии) и программный вход `agent-api` (`type: api` — обычный REST API для внешнего агента без встроенного ИИ в кабинете и без MCP-прослоек).
- **Единая тёмная оболочка и неприкосновенные авторские карты ([`docs/projects/app/design/`](docs/projects/app/design/DESIGN.md)):** проекты заказчиков, шапка с переключателем методов, выдвижная правая панель поверх края полотна, файлы карты, журнал правок с разрешением столкновений, ветки комментариев, метки «перепроверить», находки аудита и База знаний (`?` — «Помощь») общие для всех методов. Светлый рендер применяется только при экспорте PDF и снимков под печать; авторская нотация каждого метода не перекрашивается и не искажается оболочкой.
- **Пять карт реализации историй (КРИ) в `docs/projects/app/interface/web/`:** опираются на общий файл навигации и сценариев [`ia.yaml`](docs/projects/app/interface/web/ia.yaml) и непересекающиеся диапазоны номеров историй — общая оболочка и КПО (`< 200`, [`story-map.yaml`](docs/projects/app/interface/web/story-map.yaml)), Карта гипотез (`+200`), Карта реализации историй (`+400`) и LinkedSWOT (`+600`).
- **Единый сервис `backend` и DDD-домены ([`docs/projects/app/services/`](docs/projects/app/services/architecture.md)):** поверх общих контекстов (`project`, `journal`, `comment`, `mark`, `finding`, `exchange`, `auth`, `user`) работает контекст метода [`xpm`](docs/projects/app/services/backend/domains/xpm/README.md), рядом с которым по тому же контракту подключаются контексты `hm`, `sim` и `swot`. Загрузка карт из смонтированных стратегий заказчика в Postgres и атомарная обратная выгрузка выполняются кодом бэкенда за секунды без расхода токенов LLM. Физическое размещение описано в [`docs/projects/infrastructure/`](docs/projects/infrastructure/README.md).
- **Встроенные карты-примеры в [`docs/xpm/`](docs/xpm/README.md):** тренировочная карта процесса работы со стандартом [`docs/xpm/kak-rabotat/`](docs/xpm/kak-rabotat/map.md) («Как работать со stit-core») и большая показательная карта клиники [`docs/xpm/zapis-k-vrachu/`](docs/xpm/zapis-k-vrachu/map.md) («Визит к врачу»).
- **Ветки `import/<метод>` для трёх методов в очереди:** проектные наработки Карты гипотез, Карты реализации историй и LinkedSWOT сохранены в удалённых ветках `import/<метод>` этого репозитория для последовательного переноса в `docs/projects/app/` по образцу выпущенного ядра КПО.

---

## Мультиагентная работа и принципы

- **Единая обвязка для `Claude Code, Codex, Antigravity`:** системный канон загружается через [`CLAUDE.md`](CLAUDE.md) и симлинк [`AGENTS.md`](AGENTS.md), правила — через `.claude/rules/` и `.agents/rules/`, 33 скилла — через `.claude/skills/` и `.agents/skills/`. Сессия ведётся из корня `~/git/stit-core-app/` (командами в подоболочке `(cd strategy && …)`) или напрямую из папки репозитория через оркестраторы `/entrypoint` и `/entrypoint-for-business`.
- **Дотошность и архитектурная гигиена:**
  - *Сначала стратегия, затем код:* любое изменение продуктового поведения, экранов, текстов, FSD-карты или доменных контрактов сначала фиксируется и проверяется здесь (`../strategy`), и только после этого переносится в `../frontend`, `../backend` и `../infra` (ручные правки кода и инфраструктуры в обход стратегии запрещены).
  - *Верификация живыми утилитами сквозь слои:* после правок карт, схем, экранов или производных дизайн-системы обязательно прогоняются реальные проверочные скрипты и узкие аудиты (`/*-audit`, `/cross-audit`) с проверкой граничных состояний, сходимости ролей, адресов `refs` и отсутствия тихих ошибок.
  - *Чистота `forward-only`:* в репозитории хранится только актуальное устройство без хроник прошлого и мёртвых секций; устаревшие артефакты удаляются тем же коммитом, а рабочие черновики и временные выгрузки живут во внешнем `~/git/stit-core-app/local/` корня проекта.
- **Синхронизация с шаблоном `business-strategy-template`:** у `remote template` закрыт push (`git remote set-url --push template no_push`), собственные вехи стратегии помечаются тегами `app-vX.Y.Z`, а новые версии шаблона `vX.Y.Z` вливаются штатным `git merge vX.Y.Z`.

---

## Команды и проверки

Окружения утилит методов и скилла `design-deep-dive` разворачиваются один раз в `~/.cache/` и переиспользуются всеми проверками:

```bash
# Установка изолированных окружений проверок:
.claude/skills/xpm-deep-dive/scripts/install.sh
.claude/skills/design-deep-dive/scripts/install.sh

# Проверка и пересборка карт слоёв методов:
python3 -I .claude/skills/xpm-deep-dive/scripts/xpm.py check
python3 -I .claude/skills/xpm-deep-dive/scripts/xpm.py build
python3 -I .claude/skills/interface-deep-dive/scripts/sim.py check app/web
python3 -I .claude/skills/interface-deep-dive/scripts/sim.py build app/web
python3 -I .claude/skills/hypothesis-map-deep-dive/scripts/hm.py check
python3 -I .claude/skills/swot-deep-dive/scripts/swot.py check
python3 -I .claude/skills/method-context/scripts/context.py selftest

# Проверка продуктовых слоёв app и ссылок:
~/.cache/design-deep-dive/venv/bin/python .claude/skills/design-deep-dive/scripts/project/screen_map.py check app web
~/.cache/design-deep-dive/venv/bin/python .claude/skills/design-deep-dive/scripts/project/fsd.py check app web
~/.cache/design-deep-dive/venv/bin/python .claude/skills/design-deep-dive/scripts/project/ds_build.py check app
python3 -I .claude/skills/design-deep-dive/scripts/maint/refcheck.py --strict README.md CLAUDE.md

# Полный проверочный контур (гейт репозитория):
./scripts/check.sh         # или: make check
```

---

## Документация и статус

| Документ | Содержание |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) / [`AGENTS.md`](AGENTS.md) | системный канон репозитория: роутер слоёв, священность экспертизы, зоны правок, дотошность и гигиена |
| [`docs/projects/app/vision.md`](docs/projects/app/vision.md) | продуктовое видение `stit-core-app`, роли, принципы опыта, системные сценарии, ограничения и границы |
| [`docs/projects/app/surface.md`](docs/projects/app/surface.md) | реестр поверхностей приложения (`web` и `agent-api`) |
| [`docs/projects/app/interface/web/`](docs/projects/app/interface/web/story-map.md) | Карта реализации историй (`story-map.yaml`) и навигация со сценариями (`ia.yaml`) |
| [`docs/projects/app/design/DESIGN.md`](docs/projects/app/design/DESIGN.md) | дизайн-система тёмной оболочки и компонентов карт, токены и приёмка макета |
| [`docs/projects/app/services/architecture.md`](docs/projects/app/services/architecture.md) | топология сервиса `backend`, архитектурные решения, [паспорт сервиса](docs/projects/app/services/backend/README.md) и DDD-домены |
| [`docs/projects/infrastructure/README.md`](docs/projects/infrastructure/README.md) | ИТ-периметр: локальная установка аналитика, сервер приложения и резервные копии |
| [`docs/xpm/`](docs/xpm/README.md) | встроенные карты-примеры КПО ([`kak-rabotat`](docs/xpm/kak-rabotat/map.md) и [`zapis-k-vrachu`](docs/xpm/zapis-k-vrachu/map.md)) |
| [`.claude/rules/method-layers.md`](.claude/rules/method-layers.md) | единый канон четырёх слоёв методов (`xpm`, `sim`, `hm`, `swot`), связей `refs` и обмена файлами с приложением |

**Статус:** обвязка синхронизирована с `business-strategy-template v2.7.0`. Базовые паспорта продукта, общая десктопная оболочка, дизайн-система, экраны, FSD-карта, DDD-домены и встроенные карты **Карты процесса-опыта (КПО)** стабильны и работают в выпущенном приложении [`stit-core-app`](https://github.com/stit-core-app). Следующие этапы развития стратегии — перенос из веток `import/<метод>` в `docs/projects/app/` **Карты гипотез**, а затем параллельно **Карты реализации историй** и **LinkedSWOT** со сквозной сверкой связей между всеми четырьмя методами.

**Лицензия:** [Apache-2.0](LICENSE).
