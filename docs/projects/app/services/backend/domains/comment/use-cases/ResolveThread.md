---
id: comment.ResolveThread
kind: use-case
context: comment
name: ResolveThread
status: stable
relations: [comment.Thread]
emits: []
consumes: []
---

# ResolveThread

> Человек или агент решает ветку — поправка внесена или вопрос снят — или открывает решённую снова. Операцию ведёт
> `exchange`: ворота — как у правки карты (`editMap`), `map.comments.yaml` — сразу после записи. Выпуск 0.1.

## Actor

- **Role:** admin
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/comments/{n}/state`) — ручка `exchange`

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | карта |
| `ThreadID` | int | yes | номер ветки |
| `State` | enum | yes | `решён` · `открыт` |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |

## Outputs

- **On success:** `ThreadDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `ThreadRepository` | хранение веток | postgres | `—` | `—` |
| `MapFolderGate` | ворота записи, как у `editMap` | адаптер `exchange` поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер `exchange` поверх `project.Trusted` | `—` | `—` |
| `MapFilesWriter` | `map.comments.yaml` сразу после записи | `exchange.WriteMapFiles` | `—` | `—` |
| `Clock` | время | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Validate inputs.**
2. **Sign:** у человека — `SignatureReader.Get` → `ErrSignatureMissing`, у агента — `агент`; время — `Clock`.
3. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check` — под замком папки, как у `editMap`.
4. **Load:** `ThreadRepository.Get` → `ErrNotFound`.
5. **Apply:** `Thread.Resolve` или `Thread.Reopen`.
6. **Persist:** `ThreadRepository.Update` с проверкой версии.
7. **Write files:** после транзакции `MapFilesWriter` сразу пишет `map.comments.yaml`.
8. **Return DTO.**

## Called aggregate methods

- [`Thread.Resolve`](../Thread.md)
- [`Thread.Reopen`](../Thread.md)

## Events emitted

- _нет_ — `map.comments.yaml` пишет `exchange` сразу после записи

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет ветки | 404 |
| `ErrAlreadyResolved` | ветка уже решена | 409 |
| `ErrNotResolved` | ветка открыта — открывать нечего | 409 |
| `ErrSignatureMissing` | нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** natural — то же состояние
- **Duplicate outcome:** `ErrAlreadyResolved` или `ErrNotResolved`, ветка не меняется

## Side effects beyond the aggregate

- Двигает счётчик записей папки (`project.MapFolder`) в той же транзакции: он неотделим от записи, иначе отставание
  файлов не увидеть. Не записался файл сразу — его допишет воркер `map-files-writer` при старте или по расписанию.
