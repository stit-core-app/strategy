---
id: xpm.ResolveMapChange
kind: use-case
context: xpm
name: ResolveMapChange
status: stable
relations: [xpm.Map]
emits: []
consumes: []
---

# ResolveMapChange

> Человек разбирает столкновение или правку агента. При столкновении он видит оба значения и «Подтверждает» одно:
> пришедшее — `confirm`, действующее — пришедшая правка уходит `reject`. Правку агента подтверждает, отклоняет или
> подтверждает и потом правит. Выпуск 0.1 — столкновения, 0.2 — правки агента.

## Actor

- **Role:** admin — только человек
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/changes/{n}/decision`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `N` | int | yes | номер неразобранной правки |
| `Decision` | enum | yes | `confirm` · `reject` |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |
| `RequestID` | UUID | yes | ключ запроса от клиента: повтор несёт тот же ключ и получает тот же разбор |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |

## Outputs

- **On success:** `MapChangeDTO` — правка разбора, разобранная правка, новая версия
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота, разбор и проверка итога — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolderGate` | ворота записи | адаптер поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер поверх `project.Trusted` | `—` | `—` |
| `MapRepository` | порядок списков и сохранённая сборка | postgres | `—` | `—` |
| `MapJournal` | замок журнала, запись разбора и действующие правки | адаптер поверх `journal.Trusted` | `—` | `—` |
| `LayerSchema` | схема слоя для проверки документа | адаптер `infra/schema`: схема из образа приложения — та же, по которой утилита слоя проверяет файлы | `—` | `—` |

## Steps

1. **Validate inputs:** автор — человек, иначе `ErrAgentCannotDecide`. Затем `MapJournal.FindRequest(RequestID)`: разбор
   уже записан — вернуть его.
2. **Sign:** `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check`.
4. **Load:** `MapJournal.Lock`, `MapRepository.Get` — порядок.
5. **Persist:** `MapJournal.Decide(n, decision, by)` — отложенный перенос первым; outbox — в той же транзакции.
6. **Check:** `MapJournal.Effective` на новую версию и `Map.Rebuild`, `Map.Validate(LayerSchema)`. Итог невалиден —
   транзакция откатывается, ответ называет, что мешает: правка остаётся неразобранной.
7. **Persist cache:** `MapRepository.SaveBuild`.
8. **Return DTO.**

## Called aggregate methods

- [`Map.Rebuild`](../Map.md)
- [`Map.Validate`](../Map.md)

## Events emitted

- _нет_ — `journal.ChangeRecorded` публикует журнал

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет правки с таким номером | 404 |
| `ErrAlreadyDecided` | правка уже разобрана | 409 |
| `ErrNotPending` | правка человека без столкновения — разбирать нечего | 409 |
| `ErrAgentCannotDecide` | разбирает агент | 403 |
| `ErrInvalidMap` · `ErrBrokenReference` | разбор оставит карту невалидной — ответ называет, что мешает | 422 |
| `ErrSignatureMissing` | нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** key-based — `RequestID`: повтор после таймаута получает тот же разбор, а не отказ
- **Duplicate outcome:** тот же ключ — та же правка разбора, версия и счётчик папки не растут; другой ключ —
  `ErrAlreadyDecided`

## Side effects beyond the aggregate

- Мутирует журнал карты (`journal.Journal`) и счётчик записей папки (`project.MapFolder`) в одной транзакции: счётчик
  неотделим от записи. Сборка карты — кэш.
