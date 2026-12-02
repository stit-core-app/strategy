---
id: comment.ThreadChanged
kind: event
context: comment
name: ThreadChanged
status: draft
relations: [comment.Thread]
emits: []
consumes: []
---

# ThreadChanged

> Ветка комментариев карты записана, решена, открыта снова, удалена или возвращена.

## Trigger

- **Source aggregate:** [`comment.Thread`](../Thread.md)
- **Triggering use-case:** [`comment.PostComment`](../use-cases/PostComment.md), [`comment.ResolveThread`](../use-cases/ResolveThread.md), [`comment.DeleteThread`](../use-cases/DeleteThread.md)
- **When:** после успешного коммита транзакции

## Payload

| field | type | description |
|---|---|---|
| `EventID` | UUID v7 | ключ идемпотентности |
| `OccurredAt` | timestamp | когда |
| `ProjectID` | string | проект |
| `Map` | string | адрес карты |
| `ThreadID` | int | номер ветки |

## Consumers

| consumer | bounded context | reaction |
|---|---|---|
| `map-files-writer` | `exchange` | записать файл комментариев карты |

## Delivery semantics

- **Delivery:** at-least-once
- **Ordering:** none — потребитель пишет последнее состояние
- **Idempotency key:** `EventID`
- **Retention:** outbox держит до подтверждения всеми консьюмерами
- **Evolution:** additive-only — новые поля опциональны; переименование/удаление поля или смена семантики = **новое событие**

## Notes

- Текст записей в событие не идёт.
