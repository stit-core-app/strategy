---
project: app
ran-on: all
files-read: 2 реестра + architecture + паспорт backend + 2 файла воркеров + клиент strategy-fork + структура domains (9 контекстов, 3 события, 45 use-case, 2 политики) + surface.md + integration.md + shared-platform.md + ветка state services (3 заметки)
records-checked: 155
totals: { error: 0, warning: 2, hint: 0 }
---

# Reasoning trace

Прогон по `references/rules.md` чтением и разбором таблиц слоя. Проверено: сервис — 1, ресурсы платформы — 3,
поверхности у сервиса — 2, контексты — 9, файлы событий — 3, файлы use-case — 45, функции `Exposes` — 49, рёбра
`Dependencies` — 3, ресурсы — 2, строки `Messaging` — 6, воркеры — 2, ссылки `Handles` — 3, узлы свода — 11, рёбра
свода — 16, файлы слоя — 84. Содержимое доменов не читалось, кроме поиска ссылок на события и use-case.

## Правила структуры (R-STRUCT-*)

- R-STRUCT-001 «дубли slug»: в `service.md` и `platform.md` дублей нет.
- R-STRUCT-002 «папки ↔ реестр»: папка `backend/` — строка `backend`; `_shared/` в прогон не входит.
- R-STRUCT-003 «контекст без владельца»: девять папок `domains/` — девять строк `Owned Contexts`; каталога `domains/` в
  корне папки продукта нет.
- R-STRUCT-004 «контекст в двух сервисах»: сервис один.
- R-STRUCT-005 «Dependencies в пустоту»: `platform:entry`, `platform:events-broker` — в `platform.md`;
  `integration:strategy-fork` — в `integration.md`.
- R-STRUCT-006 «audience вне реестров»: `surface:web`, `surface:agent-api` и колонка `surfaces` — в `surface.md`.
- R-STRUCT-007 «consumes без produces»: три пары `broker` + `topic` + `event` сходятся; продюсер владеет контекстами
  `journal`, `mark`, `project`.
- R-STRUCT-008 «produces без файла события»: `journal/events/ChangeRecorded.md`, `mark/events/MarkChanged.md`,
  `project/events/ProjectConnected.md` есть. Ссылок на события веток комментариев и находок в слое нет.
- R-STRUCT-009 «ресурс у двух сервисов»: сервис один.
- R-STRUCT-010 «domains у gateway, edge, bot»: сервис `api`.
- R-STRUCT-011 «узел свода вне реестров»: 11 узлов резолвятся; рёбра свода подтверждены `surfaces`, `Dependencies`,
  `Resources`, воркерами и `Messaging`; узел `cabinet` без рёбер — см. R-SEM-001.
- R-STRUCT-012 «enum»: типы, `provided-by`, `direction`, типы ресурсов и статусы — из списков.
- R-STRUCT-013 «shared в пустоту»: `provided-by` у всех трёх ресурсов — `own`.
- R-STRUCT-014 «пустой слот при stable»: записей `stable` нет.
- R-STRUCT-015 «topic-триггер без consumes»: три `topic:` воркеров — три строки `consumes`.
- R-STRUCT-016 «Handles в пустоту»: `exchange.WriteMapFiles`, `exchange.LoadMapFolder`,
  `project.EnsureBuiltinProjects` — файлы есть в доменах `backend`.
- R-STRUCT-017 «воркер: реестр ↔ файлы»: два файла `workers/` — две строки; `kind: worker`, пять секций, триггеры
  совпадают.
- R-STRUCT-018 «backed-by в пустоту»: 32 ссылки `use-case:` колонки `backed-by` — файлы есть; 17 функций с `—` —
  простые чтения.

## Правила семантики (R-SEM-*)

- **Предупреждение (R-SEM-001).** Ресурс платформы «Раздача кабинета» (`platform:cabinet`) не требует ни один паспорт.
  Правило сработало мимо своей нормы: раздачу требует поверхность `web`, а ребро «вход → раздача» форма слоя записать
  не даёт. Принято в заметке state `platform/cabinet.md`; пробел формы — бэклог шаблона `services-static-cabinet.md`.
- **Предупреждение (R-SEM-003).** В паспорте `backend`, раздел `Notes`, записан срок хранения: «Журнал входов и
  действий хранится месяц, служебная очередь событий (outbox) — всегда». Срок хранения — маркер операционки правила;
  в том же пункте сказано, что сроки — настройки сервиса. Значение срока ведут код и инфра; в паспорте достаточно
  «срок — настройка сервиса». Правит архитектор — `/service-deep-dive app backend`.
- R-SEM-002 «broker не брокер»: `events-broker` — `message-broker`.
- R-SEM-003, остальные маркеры: портов, реплик, версий, образов, переменных окружения, объёмов, адресов нет;
  `postgres`, `filesystem`, `nats`, `traefik`, `nginx` — технологии; коды ответа 409 и 503 в `Purpose` и `Notes` —
  контракт ошибок, не механика развёртывания.
- R-SEM-004 «stable с blocker»: записей `stable` нет; `**blocker**` в заметках state нет.
- R-SEM-005 «Fronts не по типу»: у `api` — `_N/A_`.
- R-SEM-006 «cron и числа в воркере»: расписание — словами, в `Semantics` чисел нет.
- R-SEM-007 «Fronts ↔ fronted-by»: у клиента `strategy-fork` — `fronted-by: —`, gateway нет.

## Правила coverage (R-COV-*)

- R-COV-001 «пустой сервис»: у `backend` контексты, функции и события есть.
- R-COV-002 «поверхность без сервиса»: `web` и `agent-api` — в `surfaces` сервиса `backend`.
- R-COV-003 «событие без публики»: три файла событий — три пары строк `Messaging`.

## Вне реестра правил

- Решение 4 свода (`architecture.md § Decisions`) говорит, что комментарий и находка ложатся в базу вместе с
  событием одной транзакцией. В `Messaging`, в файле воркера `map-files-writer` и в README контекстов `comment` и
  `finding` событий у веток и находок нет: их файлы пишет сама операция, воркер только дописывает отставшие. Решение
  стоит привести к паспорту: событие — у правки и метки — `/service-deep-dive app architecture`.
