---
id: finding.SyncAuditFindings
kind: use-case
context: finding
name: SyncAuditFindings
status: stable
relations: [finding.Finding]
emits: []
consumes: []
---

# SyncAuditFindings

> Прогон смыслового аудита записывает свои находки у элементов карты правилами помощника общей проверки
> (`context.py merge`) — тем же путём, что у аудита без приложения: открытые обновляет, новые добавляет, исчезнувшие
> убирает; решённые «так задумано» и «ложная» не всплывают снова. Прогон трогает только свои границы — лучи и `refs`.
> Выпуск 0.3.

## Actor

- **Role:** admin — агент, который ведёт аудит (`/xpm-audit`, `/cross-audit`)
- **Channel:** HTTP API (`PUT /api/projects/{id}/maps/{map}/findings/{audit}`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Audit` | string | yes | скилл аудита |
| `Lenses` | []string | yes | лучи, которые прошёл прогон: ответившие и неприменимые |
| `Refs` | []ElementRef | no | прогон шёл только по этим элементам; нет — по всей карте |
| `Findings` | []FindingInput | yes | находки прогона; пусто — лучи чистые |
| `At` | timestamp | yes | время прогона |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |

## Outputs

- **On success:** `FindingsSyncDTO` — ключи `{code, ref, field}` по спискам помощника: `added`, `updated`, `removed`,
  `kept`, `lost`, `taken`, `neighbor`, `report`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `FindingRepository` | находки карты | postgres | `—` | `—` |
| `MapFolderGate` | ворота записи | адаптер поверх `project.Trusted` | `—` | `—` |
| `RunRepository` | прогоны аудита по лучам — только в базе | postgres | `—` | `—` |
| `LayerUtility` | слияние `context.py merge` и элементы карты по индексу утилиты слоя на снимке форка | адаптер поверх `exchange` | `—` | `—` |

## Steps

1. **Validate inputs:** у находок есть код, элемент, тяжесть и тексты.
2. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check` — под замком папки.
3. **Load:** `FindingRepository.ListByAudit(map, audit, lenses, refs)`.
4. **Apply:** `LayerUtility` сливает прогон с находками правилами помощника, в границах прогона — лучи и `refs`:
   - по ключу открытую и «править» — `Finding.Refresh`: тексты, тяжесть, время; состояние и решение не трогает;
   - новую — `Finding.NewFinding` в конец, `открыта`;
   - `принята` и `ложная`, которые прогон дал снова, не поднимает — список `kept`;
   - открытые и «править», которых прогон не дал, убирает; `принята` и `ложная` — когда их элемента нет (`lost`);
   - ключ занят находкой другого аудита, луча вне прогона или решением по машинной находке — находку не пишет
     (`taken`); элемент соседней карты — `neighbor`; элемента в карте нет — только в отчёт аудита (`report`).
5. **Persist:** `FindingRepository.ReplaceForAudit` и `RunRepository.Record(audit, lenses, at)` в одной транзакции.
6. **Write files:** изменил прогон что-то — после транзакции тот же шаг сразу пишет `map.findings.yaml`, как после
   правки.
7. **Return DTO.**

## Called aggregate methods

- [`Finding.NewFinding`](../Finding.md)
- [`Finding.Refresh`](../Finding.md)

## Events emitted

- _нет_ — `map.findings.yaml` пишет тот же шаг сразу после записи, без outbox

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidFinding` | находка не по форме | 422 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** natural — тот же прогон даёт те же находки по ключам
- **Duplicate outcome:** без изменений; счётчик записей папки не двигается

## Side effects beyond the aggregate

- Меняет несколько находок одной карты одной транзакцией: прогон аудита — одно действие над набором находок своего
  аудита, частичный прогон оставил бы в файле находки двух прогонов.
- Изменил прогон что-то — двигает счётчик записей папки (`project.MapFolder`) в той же транзакции; не записался файл
  сразу — его допишет воркер `map-files-writer` при старте или по расписанию.
