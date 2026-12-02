---
id: finding.Finding
kind: aggregate
context: finding
name: Finding
status: draft
relations: []
emits: [finding.FindingsChanged]
consumes: []
---

# Finding

> Находка смыслового аудита у элемента карты — или решение человека по предупреждению и подсказке проверки слоя. Её
> узнают следующие прогоны по коду правила и элементу.

## Identity

- **ID type:** composite — `ProjectID` + адрес карты + `code` + элемент (`ref`, `field`)
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** optimistic-lock (version)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Map` | ElementRef (`_shared`) | yes | карта, в файлах которой лежит находка |
| `Element` | ElementRef (`_shared`) | yes | элемент и поле |
| `Audit` | string | yes | скилл аудита (`xpm-audit`, `cross-audit`) или утилита слоя (`xpm.py`) |
| `Lens` | string | yes | луч аудита; у утилиты — `check` |
| `Code` | string | yes | код правила; у угла без кодов — имя угла |
| `Severity` | enum | yes | `ошибка` · `предупреждение` · `подсказка` |
| `Title` · `Risk` · `Suggestion` · `Evidence` | string | yes | что нарушено, чем грозит, как исправить, на чём основано |
| `At` | timestamp | yes | прогон, который дал находку |
| `State` | enum | yes | `открыта` · `править` · `принята` · `ложная` |
| `Decided` | Decision | no | кто, когда и почему решил |
| `Version` | int | yes | версия записи |

### `State`

- **Constraints:** у машинной находки — только решения `править`, `принята`, `ложная`
- **Default:** `открыта`
- **Source:** input
- **Description:** ответ на находку

### `Decided`

- **Constraints:** есть у `править`, `принята`, `ложная`; у `принята` и `ложная` — с причиной
- **Default:** —
- **Source:** input
- **Description:** кто, когда и почему

## Methods

| name | brief |
|---|---|
| `NewFinding` | находка прогона |
| `Refresh` | прогон нашёл её снова — обновить текст и время |
| `Answer` | ответ человека |
| `LoadFinding` | собрать находку из записи файла |

### `NewFinding(...) (*Finding, error)`

- **params:** поля находки
- **returns:** `*Finding` или `ErrInvalidFinding`
- **preconditions:** поля заполнены
- **postconditions:** `State = открыта`
- **events emitted:** `finding.FindingsChanged`

### `Refresh(title, risk, suggestion, evidence, at) error`

- **params:** новые тексты и прогон
- **returns:** —
- **preconditions:** `State = открыта` или `править`
- **postconditions:** тексты и время прогона новые
- **events emitted:** `finding.FindingsChanged`

### `Answer(state, by, at, why) error`

- **params:** ответ, подпись, время, причина
- **returns:** `ErrAnswerNotAllowed`, `ErrWhyRequired`
- **preconditions:** правило `AnswerRule` разрешает ответ
- **postconditions:** `State` и `Decided` новые
- **events emitted:** `finding.FindingsChanged`

### `LoadFinding(record) (*Finding, error)`

- **params:** запись файла находок
- **returns:** `*Finding` или `ErrInvalidFinding`
- **preconditions:** поля по форме; у `принята` и `ложная` есть причина
- **postconditions:** находка — как в файле, вместе с решением
- **events emitted:** _нет_

## Invariants

1. **По `code`, `ref` и `field` следующий прогон узнаёт ту же находку.** Гарантируется ключом.
2. **Прогон трогает только находки своего аудита и своих лучей.** Гарантируется `SyncAuditFindings`.
3. **`принята` и `ложная` не всплывают снова, пока есть их элемент.** Решение и есть подавление. Гарантируется
   `SyncAuditFindings`.
4. **Ошибку проверки слоя ответом не закрывают; находку, которую закрывает действие, — тоже.** Гарантируется
   `AnswerRule`.
5. **У `принята` и `ложная` есть причина.** Гарантируется `Answer`.
6. **Находки в журнал правок не идут и версию не двигают.** Гарантируется границей контекста.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewFinding` | `открыта` | прогон аудита | `FindingsChanged` |
| `открыта` · `править` | `Refresh` | без изменений | прогон нашёл снова | `FindingsChanged` |
| `открыта` | `Answer` | `править` · `принята` · `ложная` | `AnswerRule` | `FindingsChanged` |
| `править` | `Answer` | `принята` · `ложная` · `открыта` | `AnswerRule` | `FindingsChanged` |
| `открыта` · `править` | `SyncAuditFindings` — прогон её не нашёл | ∅ | — | `FindingsChanged` |
| `принята` · `ложная` | элемент удалён | ∅ | `SyncAuditFindings` | `FindingsChanged` |

## Boundary

- **Внутри:** root entity `Finding`, VO `Decision`
- **Снаружи (только по ID):** карта и элемент — по адресу

## Contained Entities

- root: `Finding` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `Decision`

- **Properties:** `by: string`, `at: timestamp`, `why: string`
- **Invariants:** у `принята` и `ложная` причина обязательна
- **Equality:** by value
- **Constructor:** `NewDecision(by string, at time.Time, why string) (Decision, error)`

## Events

### Emits

- [`finding.FindingsChanged`](events/FindingsChanged.md) — после прогона и ответа

### Consumes

- _нет_

## Relations

- _нет_ — по адресу

## Use Cases

- [`SyncAuditFindings`](use-cases/SyncAuditFindings.md)
- [`AnswerFinding`](use-cases/AnswerFinding.md)
- [`RestoreFindings`](use-cases/RestoreFindings.md)
