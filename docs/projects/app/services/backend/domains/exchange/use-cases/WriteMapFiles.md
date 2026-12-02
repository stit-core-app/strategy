---
id: exchange.WriteMapFiles
kind: use-case
context: exchange
name: WriteMapFiles
status: draft
relations: []
emits: []
consumes: [journal.ChangeRecorded, comment.ThreadChanged, mark.MarkChanged, finding.FindingsChanged]
---

# WriteMapFiles

> После каждой записи в карту — правки, комментария, метки, находки — приложение пишет файлы карты в стратегию: файл
> слоя и рядом файлы общего контекста, байт в байт по канону, и читаемый вид утилитой слоя. Это отдельный шаг сразу
> после записи в базу, с короткой задержкой: папка недоступна — запись в базе сохранена, а файлы допишут следующая
> запись, старт приложения или проверка по расписанию. Выпуск 0.1; итог проверки слоя после записи — 0.3.

## Actor

- **Role:** system — воркер `map-files-writer`; шаг `OverwriteMapFiles`
- **Channel:** NATS subscriber (`journal.events.change_recorded`, `comment.events.thread_changed`,
  `mark.events.mark_changed`, `finding.events.findings_changed`); scheduled job — при старте приложения и по
  расписанию, папки с отставшими файлами; internal (порт `MapFilesWriter`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |

## Outputs

- **On success:** void — файлы записаны, отпечатки и счётчик запомнены
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `FolderLock` | файлы одной карты пишет один прогон за раз | advisory lock Postgres | `—` | `—` |
| `Transactor` | чтение карты, начало и конец записи файлов — каждое в своей транзакции | `pgkit` | `—` | `—` |
| `MapFolderSync` | папка, счётчики, отметки начала и конца записи, изменение мимо приложения | адаптер поверх `project.Trusted` | `—` | `—` |
| `MapProjection` | карта по последней версии журнала, байты `map.yaml` | адаптер поверх `xpm.Trusted` | `—` | `—` |
| `JournalReader` | журнал для `map.changes.yaml` | адаптер поверх `journal.Trusted` | `—` | `—` |
| `ContextReader` | ветки, метки, находки для их файлов | адаптеры поверх `comment.Trusted`, `mark.Trusted`, `finding.Trusted` | `—` | `—` |
| `CheckResultWriter` | итог проверки слоя (выпуск 0.3) | адаптер поверх `finding.Trusted` | `—` | `—` |
| `StrategyFork` | отпечатки диска, запись файлов, читаемый вид, проверка слоя | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.fingerprint-map-folder`, `strategy-fork.write-map-folder`, `strategy-fork.build-readable`, `strategy-fork.check-layer`] `` |

## Steps

1. **Lock:** `FolderLock.Acquire(project, map)` — до конца прогона.
2. **Load:** `MapFolderSync.Get` — карта «только чтение» или файлы не отстают (`WrittenRevision = Revision`) — выход.
3. **Begin:** `Transactor`, под замком строки папки (`MapFolderSync.Lock`): `StrategyFork.fingerprint-map-folder`;
   версия формата форка не та — `ErrFormatVersionMismatch`, файлы не трогаем; диск не совпал или файлов нет —
   `MapFolderSync.Record(изменены)` с итогом сверки и выход: чужое не перетираем, решает человек. Совпал —
   `MapProjection.Encode`, `JournalReader.Encode`, `ContextReader.Encode` собирают байты по канону: `context: 1`, адрес
   карты, записи по порядку; файла нет, пока ему нечего держать. Затем `MapFolderSync.Record(начата запись)` с
   отпечатками этих байтов и `Revision`.
4. **Write:** `StrategyFork.write-map-folder` — одинаковые файлы не переписываются.
5. **Record:** `Transactor`: `MapFolderSync.Record(записано)`. Сбой до этого шага — повтор с шага 1: файл совпадает с
   прежним или новым отпечатком, и чужим изменением это не выглядит.
6. **Readable:** `StrategyFork.build-readable`.
7. **Check:** `StrategyFork.check-layer` → `CheckResultWriter.Record` (выпуск 0.3).

## Called aggregate methods

- _нет_ — отметки папки ставит `project.RecordMapFolderSync` через порт `MapFolderSync`

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrStrategyUnavailable` | папка недоступна — повтор, затем DLQ; файлы остаются отставшими | — |
| `ErrFormatVersionMismatch` | форк обновили, версия формата не та — файлы остаются отставшими, сигнал в лог | — |
| `ErrLayerUtilityFailed` | утилита слоя не собрала читаемый вид — файлы слоя записаны, сигнал в лог | — |

## Idempotency

- **Strategy:** natural — пишется текущее состояние карты; те же байты не переписываются
- **Duplicate outcome:** файлы без изменений

## Side effects beyond the aggregate

- Пишет файлы карты в стратегию заказчика: `map.yaml`, `map.comments.yaml`, `map.changes.yaml`, `map.marks.yaml`,
  `map.findings.yaml`, `map.md` через утилиту и файл подготовки, когда подготовку правили; учёт записей встреч не
  трогает — его приложение не правит.
