---
id: finding.AnswerFinding
kind: use-case
context: finding
name: AnswerFinding
status: stable
relations: [finding.Finding]
emits: []
consumes: []
---

# AnswerFinding

> Человек отвечает на находку — «нужна правка», «так задумано» или «находка ложная», у двух последних с причиной;
> «Отменить» снимает любой ответ. Агент записывает ответ с его слов. Выпуск 0.3.

## Actor

- **Role:** admin — человек или агент с его слов
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/findings/answer`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Key` | FindingKey | yes | код, элемент и поле |
| `Answer` | enum | yes | `править` · `принята` · `ложная` · `открыта` — «Отменить»: снять любой ответ |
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
5. **Apply:** `Finding.Answer`. У машинной находки `править` — метка только в базе (`InFile` нет), `принята` и
   `ложная` — запись в файле; `открыта` убирает запись или метку.
6. **Persist:** `FindingRepository.Upsert` в той же транзакции.
7. **Write files:** после транзакции тот же шаг сразу пишет `map.findings.yaml`, как после правки; у метки «Нужна
   правка» писать нечего.
8. **Return DTO.**

## Called aggregate methods

- [`Finding.NewFinding`](../Finding.md)
- [`Finding.Answer`](../Finding.md)

## Events emitted

- _нет_ — `map.findings.yaml` пишет тот же шаг сразу после записи, без outbox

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
  файлов не увидеть. Не записался файл сразу — его допишет воркер `map-files-writer` при старте или по расписанию.
- Метка «Нужна правка» у машинной находки файлов не меняет: счётчик записей папки она не двигает.
