---
id: comment.PostComment
kind: use-case
context: comment
name: PostComment
status: draft
relations: [comment.Thread]
emits: [comment.ThreadChanged]
consumes: []
---

# PostComment

> Человек или агент начинает ветку у элемента карты или отвечает в ней. Выпуск 0.1.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/comments`, `POST …/comments/{n}/posts`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | карта |
| `ThreadID` | int | no | номер ветки — у ответа |
| `Element` | ElementRef | no | элемент и поле — у новой ветки |
| `Text` | string | yes | текст записи |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки, с которой видели карту |
| `RequestID` | UUID | yes | ключ запроса от клиента: повтор несёт тот же ключ |

## Outputs

- **On success:** `ThreadDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `ThreadRepository` | хранение веток | postgres | `—` | `—` |
| `MapFolderGate` | сверка файлов и ворота записи | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `Clock` | время записи | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Validate inputs:** у новой ветки есть элемент, у ответа — номер. `ThreadRepository.FindRequest(RequestID)`:
   запрос уже записан — вернуть ту же ветку.
2. **Sign:** автор `агент` — подпись `агент`; человек — `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check(project, map, seen, forWrite)` — под замком папки:
   архив, только чтение, вид устарел, файлы изменены.
4. **Load / Construct:** ответ — `ThreadRepository.Get` → `ErrNotFound`, `Thread.Reply`; новая ветка — номер
   `ThreadRepository.NextID(map)`, `Thread.NewThread`; время — `Clock`, но не раньше прошлой записи ветки.
5. **Persist:** `ThreadRepository.Upsert` с ключом запроса — в одной транзакции с outbox; ключ уже занят — вернуть
   записанную ветку.
6. **Emit:** `comment.ThreadChanged`.
7. **Return DTO.**

## Called aggregate methods

- [`Thread.NewThread`](../Thread.md)
- [`Thread.Reply`](../Thread.md)

## Events emitted

- [`comment.ThreadChanged`](../events/ThreadChanged.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidPost` | текст пустой | 422 |
| `ErrNotFound` | нет ветки, карты или проекта | 404 |
| `ErrSignatureMissing` | у человека нет подписи — кабинет просит её | 409 |
| `ErrProjectArchived` | проект в архиве | 409 |
| `ErrReadOnlyMap` | карта только для чтения | 409 |
| `ErrStaleView` | вид устарел | 409 |
| `ErrFilesChanged` · `ErrFilesMissing` | файлы карты изменены мимо приложения или их нет | 409 |
| `ErrFormatVersionMismatch` | форк обновили: версия формата не та | 409 |

## Idempotency

- **Strategy:** key-based — `RequestID`; ключ живёт только в базе
- **Duplicate outcome:** та же ветка, второй записи нет

## Side effects beyond the aggregate

- Двигает счётчик записей папки (`project.MapFolder`) в той же транзакции: он неотделим от записи, иначе отставание
  файлов не увидеть. Файлы карты пишет воркер `map-files-writer`.
