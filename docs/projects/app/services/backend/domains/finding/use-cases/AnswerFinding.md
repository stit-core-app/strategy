---
id: finding.AnswerFinding
kind: use-case
context: finding
name: AnswerFinding
status: draft
relations: [finding.Finding]
emits: [finding.FindingsChanged]
consumes: []
---

# AnswerFinding

> Человек отвечает на находку — «нужна правка», «так задумано» или «находка ложная», у двух последних с причиной; агент
> записывает ответ с его слов. Выпуск 0.3.

## Actor

- **Role:** admin — человек или агент с его слов
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/findings/answer`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Key` | FindingKey | yes | код, элемент и поле |
| `Answer` | enum | yes | `править` · `принята` · `ложная` · `открыта` |
| `Why` | string | no | причина — обязательна у `принята` и `ложная` |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки |

## Outputs

- **On success:** `FindingDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота и запись — в одной транзакции | `pgkit` | `—` | `—` |
| `FindingRepository` | находки карты | postgres | `—` | `—` |
| `CheckResultRepository` | машинная находка — для решения по предупреждению утилиты | postgres | `—` | `—` |
| `MapFolderGate` | ворота записи | адаптер поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер поверх `project.Trusted` | `—` | `—` |
| `Clock` | время | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Sign:** у человека — `SignatureReader.Get` → `ErrSignatureMissing`, у агента — `агент`; время — `Clock`.
2. **Gate:** `Transactor` начинает транзакцию; `MapFolderGate.Check` — под замком папки; у устойчивой карты на находки
   отвечают.
3. **Load:** `FindingRepository.Get(key)`; у машинной находки без записи — `CheckResultRepository.Get` и
   `Finding.NewFinding` с `audit: xpm.py`, `lens: check`.
4. **Validate:** правило `AnswerRule`.
5. **Apply:** `Finding.Answer`.
6. **Persist:** `FindingRepository.Upsert`, outbox.
7. **Emit:** `finding.FindingsChanged`.
8. **Return DTO.**

## Called aggregate methods

- [`Finding.NewFinding`](../Finding.md)
- [`Finding.Answer`](../Finding.md)

## Events emitted

- [`finding.FindingsChanged`](../events/FindingsChanged.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет находки | 404 |
| `ErrAnswerNotAllowed` | ошибку проверки или находку, которую закрывает действие, ответом не закрыть | 409 |
| `ErrWhyRequired` | нет причины у «так задумано» или «ложная» | 422 |
| `ErrSignatureMissing` | нет подписи | 409 |
| `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` · `ErrFormatVersionMismatch` | ворота записи | 409 |

## Idempotency

- **Strategy:** natural — тот же ответ
- **Duplicate outcome:** тот же `FindingDTO`

## Side effects beyond the aggregate

- Двигает счётчик записей папки (`project.MapFolder`) в той же транзакции: он неотделим от записи, иначе отставание
  файлов не увидеть. Файлы карты пишет воркер `map-files-writer`.
