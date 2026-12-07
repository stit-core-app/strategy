---
id: journal.ChangeRecorded
kind: event
context: journal
name: ChangeRecorded
status: stable
relations: [journal.Journal]
emits: []
consumes: []
---

# ChangeRecorded

> В журнал карты легла правка — правка человека или агента, дописанная неразобранная, столкновение, разбор или
> перенос из файлов.

## Trigger

- **Source aggregate:** [`journal.Journal`](../Journal.md)
- **Triggering use-case:** [`journal.RecordChange`](../use-cases/RecordChange.md), [`journal.DecideChange`](../use-cases/DecideChange.md)
- **When:** после успешного коммита транзакции, в которой журнал дописан

## Payload

| field | type | description |
|---|---|---|
| `EventID` | UUID v7 | ключ идемпотентности |
| `OccurredAt` | timestamp | когда правка записана |
| `ProjectID` | string | проект |
| `Map` | string | адрес карты целиком |
| `N` | int | номер последней правки — версия карты |

## Consumers

| consumer | bounded context | reaction |
|---|---|---|
| `map-files-writer` | `exchange` | записать файлы карты по текущему состоянию базы |

## Delivery semantics

- **Delivery:** at-least-once
- **Ordering:** none — потребитель пишет последнее состояние карты
- **Idempotency key:** `EventID`; запись тех же байтов файлы не меняет
- **Retention:** outbox держит до подтверждения всеми консьюмерами
- **Evolution:** additive-only — новые поля опциональны; переименование/удаление поля или смена семантики = **новое событие**

## Notes

- Содержимое правки в событие не идёт: потребитель берёт состояние по адресу карты.
