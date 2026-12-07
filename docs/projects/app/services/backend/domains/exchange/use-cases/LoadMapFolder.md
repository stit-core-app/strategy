---
id: exchange.LoadMapFolder
kind: use-case
context: exchange
name: LoadMapFolder
status: stable
relations: [exchange.LoadPlan]
emits: []
consumes: [project.ProjectConnected]
---

# LoadMapFolder

> «Загрузить из файлов»: одну карту или все изменённые карты проекта вместе с новыми. Проверки слоя → показ → решение
> человека → запись в базу целиком или никак. На новом устройстве база собирается без подтверждения. Выпуск 0.1 —
> при старте и кнопкой, с подтверждением по сводке; экран разницы — 0.4.

## Actor

- **Role:** admin — человек в кабинете или агент; system — воркер `project-loader`
- **Channel:** HTTP API (`POST /api/projects/{id}/load` — показ и подтверждение); NATS subscriber
  (`project.events.project_connected`); scheduled job — старт приложения, у карт встроенных проектов — и таймер

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | no | адрес карты; пусто — все изменённые и новые |
| `Mode` | enum | yes | `показ` · `подтверждение` · `сборка` (карт нет в базе, без подтверждения) |
| `SeenFiles` | []FileFingerprint | no | отпечатки, по которым человек видел показ, — у `подтверждение` |
| `RemoveMissing` | bool | no | убрать из базы карту, файлов которой нет, — решение человека |

## Outputs

- **On success:** `LoadReportDTO` — по папке: случай плана, что изменится, первым — что пропадёт, что не войдёт в
  перенос, изменения внутри узнанных правок, место остановки; после записи — новая отметка загрузки
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `StrategyFork` | перечень карт, файлы, отпечатки, проверка слоя | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.list-maps`, `strategy-fork.read-map-folder`, `strategy-fork.fingerprint-map-folder`, `strategy-fork.check-layer`] `` |
| `MapFolderSync` | проект, папки, замок папки; запомнить загруженное или убрать карту | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека для отметки загрузки | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `MapCodec` | разобрать файлы карты, подготовки и учёта записей | адаптер поверх `xpm.Trusted` | `—` | `—` |
| `MapRestorer` | сохранить порядок списков, подготовку, учёт записей и сборку (`xpm.RestoreMap`) | адаптер поверх `xpm.Trusted` | `—` | `—` |
| `JournalRestorer` | журнал базы, восстановить журнал и отложить перенос (`journal.RestoreJournal`) | адаптер поверх `journal.Trusted` | `—` | `—` |
| `ContextRestorer` | заменить ветки, метки и находки карты записями файлов (`RestoreThreads`, `RestoreMarks`, `RestoreFindings`) | адаптеры поверх `comment.Trusted`, `mark.Trusted`, `finding.Trusted` | `—` | `—` |
| `Transactor` | одна транзакция на папку | `pgkit` | `—` | `—` |

## Steps

1. **Validate inputs:** у `подтверждение` есть `SeenFiles`; проект в архиве — `ErrProjectArchived`.
2. **List:** `StrategyFork.list-maps` и `MapFolderSync.List` → папки: изменённые, новые, без файлов; у `сборка` —
   только те, которых нет в базе.
3. **Read and check:** по папке — `StrategyFork.read-map-folder`, `StrategyFork.check-layer`, затем
   `StrategyFork.fingerprint-map-folder`: файлы те же, что прочитаны, иначе прочитать снова; версии форматов — те,
   с которыми работает приложение, иначе `ErrFormatVersionMismatch`. Ошибка проверки останавливает эту папку,
   предупреждения и подсказки — нет.
4. **Plan:** `MapCodec.Parse`, `JournalRestorer.Get` → `LoadPlan.Plan`, внутри — `LoadPlan.Transfer`.
5. **Show:** у `показ` — вернуть отчёт; запись не идёт.
6. **Sign:** загрузил человек — `SignatureReader.Get` → `ErrSignatureMissing`; агент или `сборка` — `агент`.
7. **Persist:** у `подтверждение` и `сборка`, только если план разрешает загрузку и что-то меняет, — `Transactor`,
   одна транзакция на папку: `MapFolderSync.Lock`, отпечатки диска — те же, что в показе, иначе
   `ErrFilesChangedSincePreview`; `JournalRestorer.Restore` (журнал файлов и отложенный перенос);
   `ContextRestorer.Replace`; `MapRestorer.Restore` — порядок списков, подготовка, учёт записей и сборка карты;
   `MapFolderSync.Record(загружено)` с новой отметкой. Случай `нет файлов` и `RemoveMissing` — те же порты убирают
   записи карты, последним — `MapFolderSync.Record(убрана)`.
8. **Return** отчёт.

## Called aggregate methods

- [`LoadPlan.Plan`](../LoadPlan.md)
- [`LoadPlan.Transfer`](../LoadPlan.md)

## Events emitted

- _нет_ — загрузка в журнал не пишет; перенос ляжет в журнал перед следующей записью

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrLayerCheckFailed` | проверка слоя дала ошибки — их строки утилиты в ответе | 422 |
| `ErrJournalDiverged` | журналы разошлись — нужно слияние | 409 |
| `ErrLoadNotAllowed` | план разрешает только перезапись: в файлах нет правок базы | 409 |
| `ErrPendingElementChanged` | мимо журнала изменён элемент неразобранной правки | 409 |
| `ErrPendingOrderChanged` | перенос двигает список с неразобранной перестановкой | 409 |
| `ErrFilesChangedSincePreview` | файлы изменились после показа — показать снова | 409 |
| `ErrWriteInProgress` | приложение пишет файлы этой карты — повторить загрузку | 409 |
| `ErrSignatureMissing` | у человека нет подписи — кабинет просит её | 409 |
| `ErrProjectArchived` | проект в архиве | 409 |
| `ErrFormatVersionMismatch` | версия формата карты или общего контекста в форке не та | 422 |
| `ErrStrategyUnavailable` | папка стратегии недоступна | 503 |

## Idempotency

- **Strategy:** natural — те же файлы дают план `без изменений`
- **Duplicate outcome:** ни база, ни журнал, ни отметка загрузки не меняются

## Side effects beyond the aggregate

- Пишет в журнал (`journal.Journal`), ветки (`comment.Thread`), метки (`mark.Mark`), находки (`finding.Finding`),
  карту и подготовку (`xpm.Map`, `xpm.Prep`) и папку (`project.MapFolder`) одной транзакцией на папку. Исключение из
  «одна транзакция — один агрегат» обосновано каноном обмена: папка загружается целиком или никак, иначе база
  разойдётся с файлами; при любой остановке ни база, ни файлы не меняются.
- Файлы стратегии загрузка не меняет.
