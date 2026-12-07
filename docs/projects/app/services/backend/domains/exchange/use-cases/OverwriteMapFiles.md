---
id: exchange.OverwriteMapFiles
kind: use-case
context: exchange
name: OverwriteMapFiles
status: stable
relations: [exchange.LoadPlan]
emits: []
consumes: []
---

# OverwriteMapFiles

> «Перезаписать файлы»: файлы карты изменили мимо приложения или их нет, а человек решил оставить то, что в базе.
> Чужие изменения файлов пропадут и останутся только в истории стратегии. Выпуск 0.1 — операция API, только после
> подтверждения человека; кнопка и экран разницы — 0.4.

## Actor

- **Role:** admin — решает человек; запрос шлёт агент после его подтверждения, с выпуска 0.4 — и кабинет
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/overwrite` — показ и подтверждение)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Mode` | enum | yes | `показ` · `подтверждение` |
| `SeenFiles` | []FileFingerprint | no | отпечатки, по которым человек видел показ, — у `подтверждение` |

## Outputs

- **On success:** `OverwriteReportDTO` — какие файлы заменятся и что в них пропадёт; после записи — состояние папки
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `StrategyFork` | файлы карты и их отпечатки | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.read-map-folder`, `strategy-fork.fingerprint-map-folder`] `` |
| `MapFolderSync` | проект и папка под замком; принять решение перезаписать | адаптер поверх `project.Trusted` | `—` | `—` |
| `JournalReader` | журнал базы и разбор журнала из файла | адаптер поверх `journal.Trusted` | `—` | `—` |
| `MapProjection` | карта базы — чем отличается от файлов | адаптер поверх `xpm.Trusted` | `—` | `—` |
| `Transactor` | решение и сверка диска — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFilesWriter` | записать файлы карты | use-case `exchange.WriteMapFiles` | `—` | `—` |

## Steps

1. **Validate inputs:** у `подтверждение` есть `SeenFiles`; проект в архиве — `ErrProjectArchived`, карта только для
   чтения — `ErrReadOnlyMap`.
2. **Read:** `MapFolderSync.Get`, `StrategyFork.read-map-folder`, `JournalReader.Parse` — журнал файлов. Проверки слоя
   не нужны: файлы заменят; журнал файла не разобрался — `ErrJournalUnreadable`.
3. **Plan:** `JournalReader.Get` → `LoadPlan.CanOverwrite`; в файлах есть правки, которых нет в базе, —
   `ErrOverwriteNotAllowed`. Файлов нет — перезаписать можно.
4. **Show:** у `показ` — `MapProjection.Encode` и вернуть отчёт: первым — что пропадёт.
5. **Persist:** у `подтверждение` — `Transactor`, под замком папки (`MapFolderSync.Lock`):
   `StrategyFork.fingerprint-map-folder` — те же отпечатки, что в показе, иначе `ErrFilesChangedSincePreview`;
   `MapFolderSync.Record(перезаписать)`.
6. **Write:** `MapFilesWriter.Write` — тем же путём, что после правки.
7. **Return DTO.**

## Called aggregate methods

- [`LoadPlan.CanOverwrite`](../LoadPlan.md)

## Events emitted

- _нет_ — в журнал перезапись не пишет

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrOverwriteNotAllowed` | в файлах есть правки, которых нет в базе, — их стёрли бы | 409 |
| `ErrJournalUnreadable` | журнал в файле не разобрать — нельзя проверить, что не пропадут чужие правки | 422 |
| `ErrFilesChangedSincePreview` | файлы изменились после показа — показать снова | 409 |
| `ErrWriteInProgress` | приложение пишет файлы этой карты — повторить | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` | проект в архиве · карта только для чтения | 409 |
| `ErrNotFound` | нет проекта или карты | 404 |
| `ErrStrategyUnavailable` | папка стратегии недоступна | 503 |

## Idempotency

- **Strategy:** natural — файлы уже такие, как в базе
- **Duplicate outcome:** файлы без изменений

## Side effects beyond the aggregate

- Принимает решение перезаписать в папке (`project.MapFolder`) через порт `MapFolderSync`.
- Заменяет файлы карты в стратегии через `exchange.WriteMapFiles`; прежнее содержимое остаётся только в истории
  стратегии, если его успели закоммитить. У карт встроенных проектов git нет — оно пропадёт совсем.
