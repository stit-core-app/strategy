---
id: journal.RestoreJournal
kind: use-case
context: journal
name: RestoreJournal
status: stable
relations: [journal.Journal]
emits: []
consumes: []
---

# RestoreJournal

> Загрузка из файлов восстанавливает журнал карты из файла правок и откладывает перенос — то, чем файлы отличаются
> от итога журнала. Выпуск 0.1.

## Actor

- **Role:** system — `exchange`
- **Channel:** internal (порт `JournalRestorer`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `Changes` | []Change | yes | журнал из `map.changes.yaml`, пустой — файла нет |
| `Deferred` | DeferredTransfer | no | перенос, посчитанный загрузкой |
| `Remove` | bool | no | карту убирают из базы — решение человека или уход нетронутой карты встроенного проекта (`exchange.RetireBuiltinMaps`) |

## Outputs

- **On success:** `JournalStateDTO` — версия, есть ли отложенный перенос
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `JournalRepository` | хранение журнала | postgres | `—` | `—` |

## Steps

1. **Load:** `JournalRepository.GetForUpdate`; журнала нет — пустой.
2. **Apply:** `Journal.Restore(changes, deferred)` → `ErrJournalDiverged`, если журналы разошлись.
3. **Persist:** `JournalRepository.Replace` — в транзакции загрузки; у `Remove` — `JournalRepository.Delete`.
4. **Return DTO.**

## Called aggregate methods

- [`Journal.Restore`](../Journal.md)

## Events emitted

- _нет_ — загрузка в журнал не пишет

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrJournalDiverged` | в файлах нет правки базы или порядок другой — нужно слияние | 409 |
| `ErrInvalidChange` | правка файла не по форме | 422 |

## Idempotency

- **Strategy:** natural — те же файлы дают тот же журнал и тот же перенос
- **Duplicate outcome:** без изменений

## Side effects beyond the aggregate

- _нет_
