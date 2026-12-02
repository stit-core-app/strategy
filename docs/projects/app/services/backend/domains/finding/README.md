# finding — Bounded Context

> Находки — общая форма всех методов: что проверка нашла у элемента карты — что нарушено, чем грозит, как исправить —
> и решение человека. Находки двух родов: машинные от утилиты слоя и смысловые от аудита. Выпуск 0.3.

## Purpose

- _что делаем_: принимаем находки прогона аудита и обновляем свои — открытые обновляем, новые добавляем, исчезнувшие
  убираем; храним итог проверки слоя по последней записи; принимаем ответ на находку — «нужна правка», «так задумано»,
  «находка ложная» — у двух последних с причиной; решённую находку не показываем снова, пока есть её элемент.
- _чего не делаем_: правила проверок не повторяем — их держат утилита слоя из образа бэкенда и аудит в стратегии;
  ошибку проверки слоя ответом не закрываем; в журнал правок находки не идут и версию не двигают; файл находок пишет
  `exchange`.

## Capabilities

- `capability:see-findings`, `capability:answer-finding` (web) — выпуск 0.3.
- `capability:get-findings`, `capability:add-findings`, `capability:answer-finding` (agent-api) — выпуск 0.3.

## Aggregates

| aggregate | role |
|---|---|
| [`Finding`](Finding.md) | находка аудита у элемента или решение человека по машинной находке |
| [`CheckResult`](CheckResult.md) | находки проверки слоя по последней записи карты — только в базе |

## Use cases

| operation | actor | brief |
|---|---|---|
| [`SyncAuditFindings`](use-cases/SyncAuditFindings.md) | агент (аудит) | записать находки прогона аудита |
| [`AnswerFinding`](use-cases/AnswerFinding.md) | человек · агент с его слов | ответить на находку |
| [`RecordCheckResult`](use-cases/RecordCheckResult.md) | система (`exchange`) | запомнить итог проверки слоя после записи |
| `ListFindings` | человек · агент | находки карты с ответами: открытые первыми |
| [`RestoreFindings`](use-cases/RestoreFindings.md) | система (`exchange`) | заменить находки карты находками из файла при загрузке |

Use-case'ы чтения (`Get<Name>`, `List<Name>s`) получают файл, только когда несут бизнес-правила; тривиальная выборка — строкой без ссылки (канон слоя, абзац «Use-case'ы чтения» в § Обязательные секции по kind).

## Events

### Published (исходящие)

| event | trigger | consumers |
|---|---|---|
| [`FindingsChanged`](events/FindingsChanged.md) | после `SyncAuditFindings`, `AnswerFinding` | `exchange` (воркер `map-files-writer`) |

### Subscribed (входящие)

| event | source | reaction |
|---|---|---|
| _нет_ | — | — |

## Cross-context dependencies

| direction | other context | nature |
|---|---|---|
| outbound | `project` | порты `MapFolderGate`, `SignatureReader` |
| inbound | `xpm` | порт `CheckErrorsReader` — ошибки проверки слоя не дают закрыть карту |
| inbound | `exchange` | порты `FindingsReader`, `CheckResultWriter` — файл находок, итог проверки после записи; `RestoreFindings` при загрузке |

## Ubiquitous Language

| Бизнес-термин | В коде | Синонимы | Не путать с |
|---|---|---|---|
| Находка аудита | `finding.Finding` | замечание, варнинг | комментарий; метка |
| Находка проверки карты | `CheckResult.Items[]` | машинная находка | находка аудита |
| Ответ на находку | `Finding.Answer` | решение | правка карты |
| Тяжесть | `severity` — `ошибка` · `предупреждение` · `подсказка` | — | «к сведению» — слово кабинета для подсказки |

## Glossary notes

- В кабинете третья тяжесть — «к сведению», в данных — `подсказка`.

## Architecture notes

- Машинные находки без решения — только в базе: утилита даёт их заново по каждой записи. Решение человека по
  предупреждению или подсказке утилиты — запись `Finding` с `audit: xpm.py`, `lens: check`.
