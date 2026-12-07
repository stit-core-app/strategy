---
id: mark.RemoveMark
kind: use-case
context: mark
name: RemoveMark
status: stable
relations: [mark.Mark]
emits: [mark.MarkChanged]
consumes: []
---

# RemoveMark

> Человек или агент проверил элемент и снимает метку: она уходит из файла меток. Выпуск 0.3.

## Actor

- **Role:** admin — человек или агент
- **Channel:** HTTP API (`DELETE /api/projects/{id}/maps/{map}/marks`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Element` | ElementRef | yes | элемент и поле |
| `Kind` | enum | yes | `перепроверить` |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |

## Outputs

- **On success:** void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `MarkRepository` | хранение меток | postgres | `—` | `—` |
| `MapFolderGate` | ворота записи | адаптер поверх `project.Trusted` | `—` | `—` |

## Steps

1. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check` — под замком папки.
2. **Load:** `MarkRepository.Get` → `ErrNotFound`.
3. **Persist:** `MarkRepository.Delete`, outbox.
4. **Emit:** `mark.MarkChanged`.
5. **Return.**

## Called aggregate methods

- _нет_ (снятие выполняется репозиторием напрямую)

## Events emitted

- [`mark.MarkChanged`](../events/MarkChanged.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | метки нет | 404 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** natural
- **Duplicate outcome:** `ErrNotFound`

## Side effects beyond the aggregate

- Двигает счётчик записей папки (`project.MapFolder`) в той же транзакции: он неотделим от записи, иначе отставание
  файлов не увидеть. Файлы карты пишет воркер `map-files-writer`.
