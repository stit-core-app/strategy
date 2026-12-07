---
id: xpm.ChangeMapStatus
kind: use-case
context: xpm
name: ChangeMapStatus
status: stable
relations: [xpm.Map]
emits: []
consumes: []
---

# ChangeMapStatus

> Человек делает карту устойчивой, когда она отвечает на свой вопрос, или возвращает устойчивую в работу, когда её
> дополняют. Выпуск 0.3.

## Actor

- **Role:** admin — только человек: карту делает устойчивой его решение
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/status`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Status` | enum | yes | `stable` · `draft` |
| `ExpectedVersion` | int | yes | версия карты |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |

## Outputs

- **On success:** `MapChangeDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота, проверки и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolderGate` | ворота записи | адаптер поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер поверх `project.Trusted` | `—` | `—` |
| `MapRepository` | порядок списков и сохранённая сборка | postgres | `—` | `—` |
| `MapJournal` | замок журнала, неразобранные правки, действующие правки и запись | адаптер поверх `journal.Trusted` | `—` | `—` |
| `OpenMarksReader` | открытые метки карты | адаптер поверх `mark.Trusted` | `—` | `—` |
| `CheckErrorsReader` | ошибки проверки слоя по последней записи файлов | адаптер поверх `finding.Trusted` | `—` | `—` |
| `LayerSchema` | схема слоя для проверки документа | адаптер `infra/schema`: схема из образа приложения — та же, по которой утилита слоя проверяет файлы | `—` | `—` |

## Steps

1. **Validate inputs:** автор — человек, иначе `ErrAgentCannotPromote`.
2. **Sign:** `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check`.
4. **Load:** `MapJournal.Lock`; `MapRepository.Get`, `MapJournal.Effective` на ожидаемую версию и `Map.Rebuild`; у
   `stable` — `OpenMarksReader.Count`, `CheckErrorsReader.Count`, `MapJournal.Pending`.
5. **Apply method:** `Map.PlanStatus(to, guards)`.
6. **Persist:** `MapJournal.Record(draft, expected)`; outbox — в той же транзакции.
7. **Check:** `Map.Rebuild` на новую версию, `Map.Validate(LayerSchema)`; `MapRepository.SaveBuild` — кэш.
8. **Return DTO.**

## Called aggregate methods

- [`Map.PlanStatus`](../Map.md)
- [`Map.Rebuild`](../Map.md)
- [`Map.Validate`](../Map.md)

## Events emitted

- _нет_ — `journal.ChangeRecorded` публикует журнал

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrOpenMarks` | есть открытые метки «перепроверить» | 409 |
| `ErrCheckErrors` | проверка слоя дала ошибки или ещё не прошла по последней записи | 409 |
| `ErrPendingChanges` | есть неразобранные правки | 409 |
| `ErrAgentCannotPromote` | статус меняет агент | 403 |
| `ErrInvalidMap` | карта со статусом невалидна по схеме слоя | 422 |
| `ErrSignatureMissing` | нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |
| `ErrNotFound` | нет проекта или карты | 404 |

## Idempotency

- **Strategy:** natural — тот же статус
- **Duplicate outcome:** правка не пишется, карта не меняется

## Side effects beyond the aggregate

- Мутирует журнал карты (`journal.Journal`) и счётчик записей папки (`project.MapFolder`) в одной транзакции: счётчик
  неотделим от записи.
