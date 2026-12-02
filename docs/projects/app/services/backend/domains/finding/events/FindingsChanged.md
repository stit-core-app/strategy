---
id: finding.FindingsChanged
kind: event
context: finding
name: FindingsChanged
status: draft
relations: [finding.Finding]
emits: []
consumes: []
---

# FindingsChanged

> Находки карты записаны прогоном аудита или на находку ответили.

## Trigger

- **Source aggregate:** [`finding.Finding`](../Finding.md)
- **Triggering use-case:** [`finding.SyncAuditFindings`](../use-cases/SyncAuditFindings.md), [`finding.AnswerFinding`](../use-cases/AnswerFinding.md)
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
| `map-files-writer` | `exchange` | записать файл находок карты |

## Delivery semantics

- **Delivery:** at-least-once
- **Ordering:** none
- **Idempotency key:** `EventID`
- **Retention:** outbox держит до подтверждения всеми консьюмерами
- **Evolution:** additive-only — новые поля опциональны; переименование/удаление поля или смена семантики = **новое событие**

## Notes

- _нет_
