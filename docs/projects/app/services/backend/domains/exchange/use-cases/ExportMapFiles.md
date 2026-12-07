---
id: exchange.ExportMapFiles
kind: use-case
context: exchange
name: ExportMapFiles
status: stable
relations: []
emits: []
consumes: []
---

# ExportMapFiles

> Выгрузка карты с сервера: приложение на сервере собирает файлы карты из базы — файл слоя, файлы общего контекста,
> подготовку и читаемый вид — и отдаёт их одним архивом. Агент на компьютере человека кладёт их в клон стратегии и
> отправляет в репозиторий, когда человек сказал «да»: ключа на запись в репозиторий у сервера нет. Выход на сервер.

## Actor

- **Role:** admin — агент человека, с его компьютера
- **Channel:** HTTP API (`GET /api/projects/{id}/maps/{map}/files`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |

## Outputs

- **On success:** архив файлов карты — те же байты, что `WriteMapFiles` записал бы в папку карты, — и версия карты,
  по которой он собран
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | карта, журнал и записи общего контекста — по одной версии, в одной транзакции чтения | `pgkit` | `—` | `—` |
| `MapProjection` | карта по последней версии журнала, байты `map.yaml` и подготовки | адаптер поверх `xpm.Trusted` | `—` | `—` |
| `JournalReader` | журнал для `map.changes.yaml` | адаптер поверх `journal.Trusted` | `—` | `—` |
| `ContextReader` | ветки, метки, находки для их файлов | адаптеры поверх `comment.Trusted`, `mark.Trusted`, `finding.Trusted` | `—` | `—` |
| `StrategyFork` | собрать читаемый вид утилитой слоя из образа на снимке файлов во временной папке | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.build-readable`] `` |

## Steps

1. **Validate inputs.**
2. **Load:** `Transactor` — транзакция только на чтение: `MapProjection.Encode`, `JournalReader.Encode`,
   `ContextReader.Encode` собирают байты по канону на одну версию карты; карты нет — `ErrMapNotFound`.
3. **Readable:** `StrategyFork.build-readable` на снимке этих байтов во временной папке — `map.md`.
4. **Return** архив и версию.

## Called aggregate methods

- _нет_ — байты собирают порты контекстов, сама выгрузка ничего не меняет

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrMapNotFound` | карты нет в базе проекта | 404 |
| `ErrLayerUtilityFailed` | утилита слоя не собрала читаемый вид — архив без `map.md` не отдаётся | 502 |

## Idempotency

- _N/A (read-only)_

## Side effects beyond the aggregate

- _нет_ — файлы в стратегию кладёт агент на компьютере человека; коммит и отправку делает он же с «да» человека
