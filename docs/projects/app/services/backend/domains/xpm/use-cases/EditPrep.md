---
id: xpm.EditPrep
kind: use-case
context: xpm
name: EditPrep
status: stable
relations: [xpm.Prep]
emits: []
consumes: []
---

# EditPrep

> Человек или агент правит подготовку к встрече по карте — рамку, людей, вопросы, план — или отмечает её готовой.
> Действие ложится одной правкой в журнал карты с адресом подготовки, как правка самой карты. Рубеж Б.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/prep/changes`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты подготовки |
| `Action` | enum | yes | `add` · `edit` · `remove` · `ready` · `undo` — slug словаря действий продукта |
| `Field` | string | no | поле подготовки первого уровня по ключу схемы — у всех действий, кроме `ready` и `undo` |
| `Value` | json | no | значение поля или запись списка по схеме подготовки; у `undo` — номер своей правки |
| `ExpectedVersion` | int | yes | версия карты, на которой видели подготовку |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки, с которой видели карту |
| `RequestID` | UUID | yes | ключ запроса от клиента: повтор несёт тот же ключ |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |

## Outputs

- **On success:** `MapChangeDTO` — номер правки, статус (`допущение` у агента, `столкновение` при столкновении),
  новая версия карты, изменённые поля подготовки
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота, журнал и проверка итога — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolderGate` | ворота записи: архив, только чтение, вид устарел, файлы изменены | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `MapJournal` | замок журнала карты, действующие правки на версию, запись правки | адаптер в `module/adapters.go` поверх `journal.Trusted` | `—` | `—` |
| `PrepRepository` | учёт записей встреч и сохранённая сборка подготовки | postgres | `—` | `—` |
| `LayerSchema` | схема подготовки слоя для проверки документа | адаптер `infra/schema`: схема из образа приложения | `—` | `—` |

## Steps

1. **Validate inputs:** действие из списка, у действия есть нужные `Field` и `Value`;
   `MapJournal.FindRequest(RequestID)` — запрос уже записан: вернуть ту же правку. До выпуска правок агента автор
   `агент` → `ErrAgentEditsDisabled`.
2. **Sign:** агент — `агент`; человек — `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Gate:** `Transactor`; `MapFolderGate.Check(project, map, seen, forWrite)` — под замком папки.
4. **Load:** `MapJournal.Lock`; `PrepRepository.Get` — учёт записей; `MapJournal.Effective` на ожидаемую версию и
   `Prep.Rebuild` — подготовка, какой её видел пишущий.
5. **Apply method:** `Prep.PlanEdit` или `Prep.PlanReady` → черновик правки с адресом подготовки `xpm:prep:<карта>`,
   в `before` — то, что видел пишущий.
6. **Persist:** `MapJournal.Record(draft, expected, RequestID)` — столкновение, занятое поле или новая правка; outbox —
   в той же транзакции.
7. **Check:** `MapJournal.Effective` на новую версию, `Prep.Rebuild` и `Prep.Validate(LayerSchema)` — итог невалиден:
   транзакция откатывается целиком.
8. **Persist cache:** `PrepRepository.SaveBuild`.
9. **Return DTO.**

## Called aggregate methods

- [`Prep.Rebuild`](../Prep.md)
- [`Prep.PlanEdit`](../Prep.md)
- [`Prep.PlanReady`](../Prep.md)
- [`Prep.Validate`](../Prep.md)

## Events emitted

- _нет_ — `journal.ChangeRecorded` публикует журнал на шаге Persist

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidAction` | действие или его поля не по форме | 422 |
| `ErrAgentEditsDisabled` | до выпуска правок агента правку подготовки от агента не принимают | 403 |
| `ErrInvalidPrep` | после правки подготовка невалидна по схеме слоя; у готовой нет участников или вопросов | 422 |
| `ErrElementLocked` | поле неразобранной правки — разобрать её | 409 |
| `ErrVersionAhead` | ожидаемая версия больше версии карты | 409 |
| `ErrSignatureMissing` | у человека нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` | ворота записи | 409 |
| `ErrNotFound` | нет проекта, карты или отменяемой правки | 404 |

## Idempotency

- **Strategy:** key-based — `RequestID`
- **Duplicate outcome:** та же правка, версия и счётчик папки не растут

## Side effects beyond the aggregate

- Мутирует журнал карты (`journal.Journal`) и счётчик записей папки (`project.MapFolder`) в одной транзакции — как
  `EditMap`; сборка подготовки — кэш по версии журнала.
- Файл подготовки пишет воркер `map-files-writer` по событию журнала вместе с файлами карты.
