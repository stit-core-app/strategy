---
id: finding.RecordCheckResult
kind: use-case
context: finding
name: RecordCheckResult
status: draft
relations: [finding.CheckResult]
emits: []
consumes: []
---

# RecordCheckResult

> После записи файлов карты обмен с файлами запоминает итог проверки слоя. Выпуск 0.3; в 0.1 проверка слоя только
> останавливает загрузку с ошибками.

## Actor

- **Role:** system — `exchange`
- **Channel:** internal (порт `CheckResultWriter`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | карта |
| `Revision` | int | yes | счётчик записей, по которому собраны проверенные файлы |
| `Items` | []CheckItem | yes | находки утилиты |

## Outputs

- **On success:** `CheckResultDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `CheckResultRepository` | итог проверки карты | postgres | `—` | `—` |
| `Clock` | время | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Load:** `CheckResultRepository.Get`.
2. **Apply:** `CheckResult.Replace(revision, items, Clock.Now())`.
3. **Persist:** `CheckResultRepository.Upsert`.
4. **Return DTO.**

## Called aggregate methods

- [`CheckResult.Replace`](../CheckResult.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidCheckItem` | код или тяжесть не из реестра утилиты | 422 |

## Idempotency

- **Strategy:** natural — те же файлы дают тот же итог
- **Duplicate outcome:** без изменений

## Side effects beyond the aggregate

- _нет_
