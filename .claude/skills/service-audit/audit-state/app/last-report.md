---
project: app
ran-on: all
files-read: 2 реестра + architecture + паспорт backend + 2 файла воркеров + клиент strategy-fork + структура domains (9 контекстов, 3 события, 47 use-case, 2 политики) + surface.md + integration.md + ветка state services (3 заметки) + изменённые файлы контекстов project и exchange и заметки state + код-эталон бэкенда
records-checked: 158
totals: { error: 0, warning: 2, hint: 0 }
---

# Reasoning trace

Прогон полный: скилл сужается до сервиса, а не до контекста, а сервис в проекте один — `backend`, так что прогон по
сервису совпадает с полным. Правила — по `references/rules.md`, таблицы слоя разобраны скриптом и чтением. Проверено:
сервис — 1, ресурсы платформы — 3, поверхности у сервиса — 2, контексты — 9, файлы событий — 3, файлы use-case — 47,
функции `Exposes` — 49, рёбра `Dependencies` — 3, ресурсы — 2, строки `Messaging` — 6, воркеры — 2, ссылки `Handles` —
4, узлы свода — 11, рёбра свода — 16. Содержимое доменов правила не читают; по заданию оркестратора отдельно сверены
изменённые файлы контекстов `project` и `exchange`, слоя сервисов и заметок state с кодом-эталоном бэкенда — раздел
ниже.

## Правила структуры (R-STRUCT-*)

- R-STRUCT-001 «дубли slug»: в `service.md` и `platform.md` дублей нет.
- R-STRUCT-002 «папки ↔ реестр»: папка `backend/` — строка `backend`, паспорт есть; `_shared/` в прогон не входит.
- R-STRUCT-003 «контекст без владельца»: девять папок `domains/` — девять строк `Owned Contexts`; каталога `domains/` в
  корне папки продукта нет.
- R-STRUCT-004 «контекст в двух сервисах»: сервис один.
- R-STRUCT-005 «Dependencies в пустоту»: `platform:entry`, `platform:events-broker` — в `platform.md`;
  `integration:strategy-fork` — в `integration.md`.
- R-STRUCT-006 «audience вне реестров»: `surface:web`, `surface:agent-api` и колонка `surfaces` — в `surface.md`.
- R-STRUCT-007 «consumes без produces»: три пары `broker` + `topic` + `event` сходятся; продюсер владеет контекстами
  `journal`, `mark`, `project`.
- R-STRUCT-008 «produces без файла события»: `journal/events/ChangeRecorded.md`, `mark/events/MarkChanged.md`,
  `project/events/ProjectConnected.md` есть.
- R-STRUCT-009 «ресурс у двух сервисов»: сервис один.
- R-STRUCT-010 «domains у gateway, edge, bot»: сервис `api`.
- R-STRUCT-011 «узел свода вне реестров»: 11 узлов резолвятся; рёбра свода подтверждены `surfaces`, `Dependencies`,
  `Resources`, воркерами и `Messaging`; в `Flows` изменён поток «Старт приложения и таймер» — его узлы `project-loader`,
  `app-db`, `app-data`, `map-files-writer`, `strategy-fork` есть на своде; узел `cabinet` без рёбер — см. R-SEM-001.
- R-STRUCT-012 «enum»: типы, `provided-by`, `direction`, типы ресурсов и статусы — из списков.
- R-STRUCT-013 «shared в пустоту»: `provided-by` у всех трёх ресурсов — `own`, сверять с `shared-platform.md` нечего.
- R-STRUCT-014 «пустой слот при stable»: записей `stable` нет.
- R-STRUCT-015 «topic-триггер без consumes»: три `topic:` воркеров — три строки `consumes`.
- R-STRUCT-016 «Handles в пустоту»: `exchange.WriteMapFiles`, `exchange.LoadMapFolder`,
  `project.EnsureBuiltinProjects`, `exchange.RetireBuiltinMaps` — файлы есть в доменах `backend`.
- R-STRUCT-017 «воркер: реестр ↔ файлы»: два файла `workers/` — две строки; `kind: worker`, пять секций; триггеры
  строки реестра и файла совпадают, у `project-loader` — «при старте приложения и по таймеру» в обоих.
- R-STRUCT-018 «backed-by в пустоту»: 32 ссылки `use-case:` колонки `backed-by` — файлы есть; 17 функций с `—` —
  простые чтения.

## Правила семантики (R-SEM-*)

- **Предупреждение (R-SEM-001).** Ресурс платформы «Раздача кабинета» (`platform:cabinet`) не требует ни один паспорт.
  Правило сработало мимо своей нормы: раздачу требует поверхность `web`, а ребро «вход → раздача» форма слоя записать
  не даёт. Принято в заметке state `platform/cabinet.md`; пробел формы — бэклог шаблона `services-static-cabinet.md`.
- **Предупреждение (R-SEM-003).** В паспорте `backend`, раздел `Notes`, записан срок хранения: «Журнал входов и
  действий хранится месяц». Значение срока ведут код и инфра; в паспорте достаточно «срок — настройка сервиса». Правит
  архитектор — `/service-deep-dive app backend`; в этом прогоне не трогалось.
- R-SEM-002 «broker не брокер»: `events-broker` — `message-broker`.
- R-SEM-003, остальные маркеры: портов, реплик, версий, имён образов, переменных окружения, объёмов, адресов нет, в
  изменённых файлах тоже; «образ приложения» — понятие поставки, `manifest.json` — файл описи в образе,
  `module/adapters_builtin.go` — место адаптера в коде, как `module/adapters.go` у соседних use-case'ов; период таймера
  числом не записан.
- R-SEM-004 «stable с blocker»: записей `stable` нет; `**blocker**` и `**жду аналитика**` в заметках state нет.
- R-SEM-005 «Fronts не по типу»: у `api` — `_N/A_`.
- R-SEM-006 «cron и числа в воркере»: расписание — словами («при старте приложения и по таймеру»), в `Semantics` чисел
  нет.
- R-SEM-007 «Fronts ↔ fronted-by»: у клиента `strategy-fork` — `fronted-by: —`, gateway нет.

## Правила coverage (R-COV-*)

- R-COV-001 «пустой сервис»: у `backend` контексты, функции и события есть.
- R-COV-002 «поверхность без сервиса»: `web` и `agent-api` — в `surfaces` сервиса `backend`.
- R-COV-003 «событие без публики»: три файла событий — три пары строк `Messaging`.

## Сверка изменённых файлов с кодом-эталоном (по заданию, вне реестра правил)

Счёт: 0 ошибок, 0 предупреждений, 0 подсказок. Эталон — `MapFolder.Pristine`, `Trusted.StaleBuiltinMaps`,
`BeginRetireBuiltinMap`, `RetireBuiltinMap`, функция `stale`, `exchange.LoadBuiltinProject` с `retireBuiltinMaps` и
`retireBuiltin`, джоб `exchange.builtin_project` (при старте и по таймеру).

- Раскладка и уход разведены, как в коде: `project.EnsureBuiltinProjects` — заведение проектов и файлы карт описи,
  которых нет в базе (`BuiltinMaps.Place`), без зависимостей на `xpm` и `journal`; уход — `exchange.RetireBuiltinMaps`:
  своя транзакция на карту с портами `Builtin`, `JournalRestorer`, `MapRestorer`, `ContextRestorer`, исключение из
  «одна транзакция — один агрегат» обосновано в `Side effects`, как у `LoadMapFolder`; повторная раскладка —
  `Builtin.Ensure`, загрузка — `LoadMapFolder` в режиме `сборка` следующим шагом воркера. Выбор карт, проверка под
  замком и уход папки с файлами — `project.RetireBuiltinMap` (`MapFolder.Pristine`, `MapFolder.Compare`). Граф
  контекстов ацикличен: `exchange` зовёт `project`, `journal`, `xpm`, `comment`.
- Ветки комментариев уходящей карты убирает та же транзакция (`PrepareComments(nil)` в `retireBuiltin`), как в коде
  и в описании его коммита.
- `MapFolder`: сигнатура `Pristine(loader string, disk []FileFingerprint)`, загрузчик `приложение` у `loader` и в
  инварианте `LoadStamp.by`, переход в ∅ в `Lifecycle`, `Use Cases` — `EnsureBuiltinProjects` и `RetireBuiltinMap`.
- Каскад: `workers/project-loader.md` (триггер, `Handles`, `Semantics`, `Notes`), строки `app-data` и `project-loader`
  паспорта, поток свода, `Architecture notes` контекстов `project` и `exchange`, вход `ConnectProject`, колонка
  `consumed-by` клиента `strategy-fork`, поле `Remove` у `RestoreJournal`, `RestoreMap`, `RestoreThreads`.
- Заметки state — политика допущением КПО по коду бэкенда, подтвердит владелец на показе: `EnsureBuiltinProjects`,
  `screens/web/map/web.md`, `services/service/backend.md` (открытый вопрос закрыт политикой).
- Модель против кода: в коде старт и таймер зовут один метод `exchange.LoadBuiltinProject` (заведение, уход, повторная
  раскладка, загрузка), в документе их по очереди зовёт воркер `project-loader`; поведение то же.
- Forward-only: в изменённых строках «было/стало», «теперь», «больше не» и отсылок к прежним решениям нет.
