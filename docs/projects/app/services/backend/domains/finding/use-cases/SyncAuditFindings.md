---
id: finding.SyncAuditFindings
kind: use-case
context: finding
name: SyncAuditFindings
status: draft
relations: [finding.Finding]
emits: [finding.FindingsChanged]
consumes: []
---

# SyncAuditFindings

> Прогон смыслового аудита записывает свои находки у элементов карты: открытые обновляет, новые добавляет, исчезнувшие
> убирает; решённые «так задумано» и «ложная» не всплывают снова. Выпуск 0.3.

## Actor

- **Role:** admin — агент, который ведёт аудит (`/xpm-audit`, `/cross-audit`)
- **Channel:** HTTP API (`PUT /api/projects/{id}/maps/{map}/findings/{audit}`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Audit` | string | yes | скилл аудита |
| `Lenses` | []string | yes | лучи, которые прошёл прогон |
| `Findings` | []FindingInput | yes | находки прогона; пусто — лучи чистые |
| `At` | timestamp | yes | время прогона |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |

## Outputs

- **On success:** `FindingsSyncDTO` — добавлено, обновлено, убрано, скрыто решением
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `FindingRepository` | находки карты | postgres | `—` | `—` |
| `MapFolderGate` | ворота записи | адаптер поверх `project.Trusted` | `—` | `—` |

## Steps

1. **Validate inputs:** у находок есть код, элемент, тяжесть и тексты.
2. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check` — под замком папки.
3. **Load:** `FindingRepository.ListByAudit(map, audit, lenses)`.
4. **Apply:** по ключу — `Finding.Refresh` у открытых и «править», `Finding.NewFinding` у новых, решённые
   `принята` и `ложная` не трогаются; находки лучей прогона, которых в нём нет, убираются.
5. **Persist:** `FindingRepository.ReplaceForAudit` в одной транзакции с outbox.
6. **Emit:** `finding.FindingsChanged`.
7. **Return DTO.**

## Called aggregate methods

- [`Finding.NewFinding`](../Finding.md)
- [`Finding.Refresh`](../Finding.md)

## Events emitted

- [`finding.FindingsChanged`](../events/FindingsChanged.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidFinding` | находка не по форме | 422 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** natural — тот же прогон даёт те же находки по ключам
- **Duplicate outcome:** без изменений, кроме времени прогона

## Side effects beyond the aggregate

- Меняет несколько находок одной карты одной транзакцией: прогон аудита — одно действие над набором находок своего
  аудита, частичный прогон оставил бы в файле находки двух прогонов.
- Двигает счётчик записей папки (`project.MapFolder`) в той же транзакции; файлы пишет воркер `map-files-writer`.
