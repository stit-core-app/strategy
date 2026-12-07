---
id: mark.PlaceMark
kind: use-case
context: mark
name: PlaceMark
status: stable
relations: [mark.Mark]
emits: [mark.MarkChanged]
consumes: []
---

# PlaceMark

> Человек или агент ставит метку «перепроверить» у элемента с пояснением, что изменилось и что проверить. Выпуск 0.3.

## Actor

- **Role:** admin — человек или агент
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/marks`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Element` | ElementRef | yes | элемент и поле |
| `Why` | string | yes | что изменилось и что проверить |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |

## Outputs

- **On success:** `MarkDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `MarkRepository` | хранение меток | postgres | `—` | `—` |
| `MapFolderGate` | ворота записи | адаптер поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер поверх `project.Trusted` | `—` | `—` |
| `Clock` | время | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Validate inputs.**
2. **Sign:** у человека — `SignatureReader.Get` → `ErrSignatureMissing`, у агента — `агент`; время — `Clock`.
3. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check` — под замком папки; у устойчивой карты метки
   ставят.
4. **Load:** `MarkRepository.Get(element, kind)`.
5. **Construct / Apply:** `Mark.NewMark` или `Mark.Refresh`.
6. **Persist:** `MarkRepository.Upsert`, outbox.
7. **Emit:** `mark.MarkChanged`.
8. **Return DTO.**

## Called aggregate methods

- [`Mark.NewMark`](../Mark.md)
- [`Mark.Refresh`](../Mark.md)

## Events emitted

- [`mark.MarkChanged`](../events/MarkChanged.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidMark` | нет пояснения | 422 |
| `ErrSignatureMissing` | нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** natural — одна метка вида на элементе
- **Duplicate outcome:** та же метка с последним пояснением

## Side effects beyond the aggregate

- Двигает счётчик записей папки (`project.MapFolder`) в той же транзакции: он неотделим от записи, иначе отставание
  файлов не увидеть. Файлы карты пишет воркер `map-files-writer`.
