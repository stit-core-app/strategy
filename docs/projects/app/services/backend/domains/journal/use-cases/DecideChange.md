---
id: journal.DecideChange
kind: use-case
context: journal
name: DecideChange
status: stable
relations: [journal.Journal]
emits: [journal.ChangeRecorded]
consumes: []
---

# DecideChange

> Человек разбирает правку агента или столкновение — подтверждает или отклоняет. Контекст метода проверяет итог по
> схеме слоя и записывает разбор сюда. Выпуск 0.1 — столкновения, 0.2 — правки агента.

## Actor

- **Role:** system — контекст метода от имени человека
- **Channel:** internal (порт `MapJournal`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `N` | int | yes | номер разбираемой правки |
| `Decision` | enum | yes | `confirm` · `reject` |
| `By` | string | yes | подпись человека |

## Outputs

- **On success:** `ChangeDTO` правки разбора и разобранной
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `JournalRepository` | хранение журнала | postgres | `—` | `—` |
| `Clock` | время разбора | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Validate inputs:** `By` — подпись человека, не `агент`.
2. **Load:** `JournalRepository.GetForUpdate` в транзакции вызывающего → `ErrNotFound`, если правки `N` нет.
3. **Apply:** `Journal.Decide(n, decision, by, Clock.Now())` — отложенный перенос первым, если он есть.
4. **Persist:** `JournalRepository.Append` и статус разобранной правки вместе с outbox в транзакции вызывающего.
5. **Emit:** `journal.ChangeRecorded`.
6. **Return DTO.**

## Called aggregate methods

- [`Journal.Decide`](../Journal.md)

## Events emitted

- [`journal.ChangeRecorded`](../events/ChangeRecorded.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет правки с таким номером | 404 |
| `ErrAlreadyDecided` | правка уже разобрана | 409 |
| `ErrNotPending` | правка человека — разбирать нечего | 409 |
| `ErrAgentCannotDecide` | разбирает агент | 403 |

## Idempotency

- **Strategy:** natural — разобранную правку второй раз не разбирают
- **Duplicate outcome:** `ErrAlreadyDecided`, карта не меняется

## Side effects beyond the aggregate

- _нет_
