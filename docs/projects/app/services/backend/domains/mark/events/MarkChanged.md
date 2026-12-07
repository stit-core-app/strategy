---
id: mark.MarkChanged
kind: event
context: mark
name: MarkChanged
status: stable
relations: [mark.Mark]
emits: []
consumes: []
---

# MarkChanged

> Метка карты поставлена, обновлена или снята.

## Trigger

- **Source aggregate:** [`mark.Mark`](../Mark.md)
- **Triggering use-case:** [`mark.PlaceMark`](../use-cases/PlaceMark.md), [`mark.RemoveMark`](../use-cases/RemoveMark.md)
- **When:** после успешного коммита транзакции

## Payload

| field | type | description |
|---|---|---|
| `EventID` | UUID v7 | ключ идемпотентности |
| `OccurredAt` | timestamp | когда |
| `ProjectID` | string | проект |
| `Map` | string | адрес карты |

## Consumers

| consumer | bounded context | reaction |
|---|---|---|
| `map-files-writer` | `exchange` | записать файл меток карты |

## Delivery semantics

- **Delivery:** at-least-once
- **Ordering:** none
- **Idempotency key:** `EventID`
- **Retention:** outbox держит до подтверждения всеми консьюмерами
- **Evolution:** additive-only — новые поля опциональны; переименование/удаление поля или смена семантики = **новое событие**

## Notes

- _нет_
