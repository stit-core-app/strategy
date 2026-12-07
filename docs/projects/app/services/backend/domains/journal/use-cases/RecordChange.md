---
id: journal.RecordChange
kind: use-case
context: journal
name: RecordChange
status: stable
relations: [journal.Journal]
emits: [journal.ChangeRecorded]
consumes: []
---

# RecordChange

> Контекст метода записывает в журнал карты правку: действие и элементы с тем, что было и стало. Выпуск 0.1 — правка
> человека и столкновение; правка агента допущением — 0.2.

## Actor

- **Role:** system — контекст метода (`xpm`) от имени человека или агента
- **Channel:** internal (порт `MapJournal`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `Draft` | ChangeDraft | yes | действие, автор и элементы; `before` — значения, которые видел пишущий |
| `Expected` | int | yes | версия, на которой видели карту |
| `RequestID` | UUID | yes | ключ запроса: один запрос — одна запись |

## Outputs

- **On success:** `ChangeDTO` — номер, статус, версия карты; у агента, дописанного в неразобранную, — её номер
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `JournalRepository` | хранение журнала карты | postgres | `—` | `—` |
| `Clock` | время правки | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Validate inputs:** элементов не меньше одного, автор — подпись или `агент`.
2. **Load:** `JournalRepository.GetForUpdate(project, map)` — в транзакции вызывающего, строка уже под замком; журнала
   нет — пустой.
3. **Apply:** правка с этим ключом уже есть — вернуть её. Иначе `Journal.Record(draft, expected, Clock.Now())` —
   перенос первым, затем правило `ElementCollision`, занятые элементы, новая правка.
4. **Persist:** `JournalRepository.Append` вместе с outbox в транзакции вызывающего.
5. **Emit:** `journal.ChangeRecorded`.
6. **Return DTO.**

## Called aggregate methods

- [`Journal.Record`](../Journal.md)

## Events emitted

- [`journal.ChangeRecorded`](../events/ChangeRecorded.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidChange` | нет элементов или неверный автор | 422 |
| `ErrElementLocked` | человек правит элемент неразобранной правки | 409 |
| `ErrVersionAhead` | ожидаемая версия больше версии карты | 409 |

## Idempotency

- **Strategy:** key-based — `RequestID`; ключ живёт только в базе, в файл правок не идёт
- **Duplicate outcome:** та же правка, версия не растёт

## Side effects beyond the aggregate

- _нет_
