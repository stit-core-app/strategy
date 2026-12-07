---
id: comment.DeleteThread
kind: use-case
context: comment
name: DeleteThread
status: stable
relations: [comment.Thread]
emits: []
consumes: []
---

# DeleteThread

> Человек или агент удаляет ветку без подтверждения: она уходит из файла комментариев, номера соседей не меняются.
> Отмена возвращает её с тем же номером и записями. Операцию ведёт `exchange`: ворота — как у правки карты
> (`editMap`), `map.comments.yaml` — сразу после записи. Выпуск 0.1.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`DELETE /api/projects/{id}/maps/{map}/comments/{n}` — удалить,
  `POST /api/projects/{id}/maps/{map}/comments/{n}/restore` — вернуть) — ручки `exchange`

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | карта |
| `ThreadID` | int | yes | номер ветки |
| `Action` | enum | yes | `удалить` · `вернуть` — по ручке |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |

## Outputs

- **On success:** у `удалить` — void, у `вернуть` — `ThreadDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `ThreadRepository` | хранение веток, вместе с удалёнными | postgres | `—` | `—` |
| `MapFolderGate` | ворота записи, как у `editMap` | адаптер `exchange` поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер `exchange` поверх `project.Trusted` | `—` | `—` |
| `MapFilesWriter` | `map.comments.yaml` сразу после записи | `exchange.WriteMapFiles` | `—` | `—` |
| `Clock` | время | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Sign:** у человека — `SignatureReader.Get` → `ErrSignatureMissing`, у агента — `агент`.
2. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check` — под замком папки, как у `editMap`.
3. **Load:** `ThreadRepository.Get` → `ErrNotFound`; у `вернуть` — вместе с удалёнными; после удаления карту загрузили
   из файлов — `ErrRestoreUnavailable`.
4. **Apply:** `Thread.Delete` с временем `Clock` или `Thread.Restore`.
5. **Persist:** `ThreadRepository.Update` с проверкой версии.
6. **Write files:** после транзакции `MapFilesWriter` сразу пишет `map.comments.yaml`.
7. **Return.**

## Called aggregate methods

- [`Thread.Delete`](../Thread.md)
- [`Thread.Restore`](../Thread.md)

## Events emitted

- _нет_ — `map.comments.yaml` пишет `exchange` сразу после записи

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет ветки | 404 |
| `ErrRestoreUnavailable` | вернуть нельзя: после удаления карту загрузили из файлов | 409 |
| `ErrThreadDeleted` | ветка уже удалена | 409 |
| `ErrNotDeleted` | ветка не удалена — возвращать нечего | 409 |
| `ErrSignatureMissing` | нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** natural — то же состояние
- **Duplicate outcome:** `ErrThreadDeleted` или `ErrNotDeleted`, ветка не меняется

## Side effects beyond the aggregate

- Двигает счётчик записей папки (`project.MapFolder`) в той же транзакции: он неотделим от записи, иначе отставание
  файлов не увидеть. Не записался файл сразу — его допишет воркер `map-files-writer` при старте или по расписанию.
