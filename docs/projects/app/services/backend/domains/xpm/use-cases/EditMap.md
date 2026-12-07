---
id: xpm.EditMap
kind: use-case
context: xpm
name: EditMap
status: stable
relations: [xpm.Map]
emits: []
consumes: []
---

# EditMap

> Человек или агент делает одно действие над картой — добавить, изменить, удалить, соединить, перенести, связать или
> отменить, — и оно ложится одной правкой в журнал карты. Выпуск 0.1 — человек; агент допущением — 0.2.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/changes`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Action` | enum | yes | `add` · `edit` · `remove` · `connect` · `move` · `relate` · `undo` — slug словаря действий продукта |
| `Target` | ElementRef | no | адрес элемента и поле — у всех действий, кроме `add`, `connect` и `undo` |
| `Value` | json | no | сущность или значение поля по схеме слоя; пусто — очистить поле; у `undo` — номер своей правки |
| `ExpectedVersion` | int | yes | версия карты, на которой видели карту |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки, с которой видели карту |
| `RequestID` | UUID | yes | ключ запроса от клиента: повтор несёт тот же ключ |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |

## Outputs

- **On success:** `MapChangeDTO` — номер правки, статус (`допущение` у агента, `столкновение` при столкновении),
  новая версия карты, изменённые элементы
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота, журнал и проверка итога — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolderGate` | ворота записи: архив, только чтение, вид устарел, файлы изменены | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `MapRepository` | порядок списков и сохранённая сборка | postgres | `—` | `—` |
| `MapJournal` | замок журнала, действующие правки на версию, отложенный перенос и запись правки | адаптер в `module/adapters.go` поверх `journal.Trusted` | `—` | `—` |
| `LayerSchema` | схема слоя для проверки документа | адаптер `infra/schema`: схема из образа приложения — та же, по которой утилита слоя проверяет файлы | `—` | `—` |

## Steps

1. **Validate inputs:** действие из списка; у действия есть нужные `Target` и `Value`. До выпуска 0.2 автор `агент` →
   `ErrAgentEditsDisabled`: подтвердить его правку ещё негде. Затем `MapJournal.FindRequest(RequestID)`: запрос уже
   записан — вернуть ту же правку, даже если файлы с тех пор изменились.
2. **Sign:** агент — `агент`; человек — `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check(project, map, seen, forWrite)` — под замком папки.
4. **Load:** `MapJournal.Lock` — версия и отложенный перенос; `MapRepository.Get` — порядок; `MapJournal.Effective` на
   ожидаемую версию и `Map.Rebuild` — карта, какой её видел пишущий.
5. **Apply method:** на этой карте — `Map.PlanAdd` · `PlanEdit` · `PlanRemove` · `PlanConnect` · `PlanMove` ·
   `PlanRelate` · `PlanUndo` → черновик правки, в `before` — то, что видел пишущий. Удаляют элемент, на который
   ссылаются, — `ErrBrokenReference`: ответ называет, кто ссылается.
6. **Persist:** `MapJournal.Record(draft, expected, RequestID)` — под замком ещё раз по ключу, затем отложенный перенос,
   столкновение, занятый элемент или новая правка; outbox — в той же транзакции.
7. **Check:** `MapJournal.Effective` на новую версию и `Map.Rebuild`, `Map.Validate(LayerSchema)`. Итог невалиден —
   транзакция откатывается целиком. Столкновение карту не меняет, и проверка его проходит.
8. **Persist cache:** `MapRepository.SaveBuild` — сборка по новой версии.
9. **Return DTO.**

## Called aggregate methods

- [`Map.Rebuild`](../Map.md)
- [`Map.Validate`](../Map.md)
- [`Map.PlanAdd`](../Map.md)
- [`Map.PlanEdit`](../Map.md)
- [`Map.PlanRemove`](../Map.md)
- [`Map.PlanConnect`](../Map.md)
- [`Map.PlanMove`](../Map.md)
- [`Map.PlanRelate`](../Map.md)
- [`Map.PlanUndo`](../Map.md)

## Events emitted

- _нет_ — `journal.ChangeRecorded` публикует журнал на шаге Persist

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidAction` | действие или его поля не по форме | 422 |
| `ErrAgentEditsDisabled` | до выпуска 0.2 правку карты через API от агента не принимают | 403 |
| `ErrInvalidMap` | после правки документ невалиден по схеме слоя | 422 |
| `ErrBrokenReference` | правка рвёт ссылку внутри карты или удаляет элемент, на который ссылаются, — ответ называет, кто ссылается | 422 |
| `ErrIdTaken` | id нового элемента занят или был у удалённого | 409 |
| `ErrMapStable` | карта устойчивая — сначала вернуть в работу | 409 |
| `ErrElementLocked` | элемент неразобранной правки — разобрать её | 409 |
| `ErrElementChanged` | элементы отменяемой правки изменили после неё — из свежего вида и из устаревшего | 409 |
| `ErrUndoUnavailable` | отменяют не последнюю свою правку: её уже отменили или после неё правили | 409 |
| `ErrNothingChanged` | правка ничего не меняет: её значения уже на карте — кабинет закрывает её как записанную | 422 |
| `ErrVersionAhead` | ожидаемая версия больше версии карты | 409 |
| `ErrSignatureMissing` | у человека нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |
| `ErrNotFound` | нет проекта, карты, элемента или отменяемой правки | 404 |

## Idempotency

- **Strategy:** key-based — `RequestID`: без ключа повтор после таймаута столкнулся бы с собственной правкой и запер
  элемент до разбора
- **Duplicate outcome:** та же правка, версия и счётчик папки не растут

## Side effects beyond the aggregate

- Мутирует журнал карты (`journal.Journal`) и счётчик записей папки (`project.MapFolder`) в одной транзакции: счётчик
  неотделим от записи, иначе отставание файлов не увидеть. Сборка карты — кэш по версии журнала.
- Файлы карты пишет воркер `map-files-writer` по событию журнала — сразу после записи в базу, с короткой задержкой.
  Папка закрыта для записи — правка всё равно в базе, файлы отстают и догоняют, когда запись откроют; папки или файлов
  нет либо их изменили мимо кабинета — 409 `EXCHANGE_MAP_FILES_CHANGED`; форк не читается — 503
  `EXCHANGE_STRATEGY_UNAVAILABLE`.
