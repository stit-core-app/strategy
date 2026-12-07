---
id: finding.CheckResult
kind: aggregate
context: finding
name: CheckResult
status: stable
relations: []
emits: []
consumes: []
---

# CheckResult

> Итог проверки слоя по последним записанным файлам карты: ошибки, предупреждения и подсказки утилиты с кодами
> правил. Только в базе — его считают при первом запросе списка находок после записи файлов, а не на каждой записи.

## Identity

- **ID type:** composite — `ProjectID` + адрес карты
- **Mutable:** yes — заменяется целиком
- **Visibility:** published
- **Concurrency:** last-write-wins — новее та, что по большему счётчику записей

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Map` | ElementRef (`_shared`) | yes | карта |
| `Revision` | int | yes | счётчик записей папки (`project.MapFolder`), по которому собраны проверенные файлы |
| `Items` | []CheckItem | yes | находки утилиты; пусто — проверка чистая |
| `CheckedAt` | timestamp | yes | когда проверено |

### `Items`

- **Constraints:** код правила, тяжесть, элемент, текст строки утилиты целиком
- **Default:** пусто
- **Source:** input — вывод утилиты
- **Description:** решённые человеком предупреждения и подсказки не показываются и не считаются

## Methods

| name | brief |
|---|---|
| `Replace` | заменить итог новым, если он не старше |
| `ErrorsCount` | сколько ошибок |

### `Replace(revision, items, at) error`

- **params:** счётчик записей, находки, время
- **returns:** `nil`; счётчик меньше — итог не меняется
- **preconditions:** —
- **postconditions:** итог по последним проверенным файлам
- **events emitted:** _нет_

### `ErrorsCount() int`

- **params:** —
- **returns:** число ошибок
- **preconditions:** —
- **postconditions:** —
- **events emitted:** _нет_

## Invariants

1. **Итог — по последним проверенным файлам.** Версия карты не подходит: комментарии и метки её не двигают.
   Гарантируется `Replace`.
2. **Машинные находки без решения в файлы не идут.** Гарантируется границей: файл находок держит `Finding`.

## Lifecycle

- _Lifecycle: N/A (stateless aggregate — итог заменяется целиком)._

## Boundary

- **Внутри:** root entity `CheckResult`, VO `CheckItem`
- **Снаружи (только по ID):** карта — по адресу

## Contained Entities

- root: `CheckResult` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `CheckItem`

- **Properties:** `code: string`, `severity: ошибка | предупреждение | подсказка`, `element: ElementRef`, `line: string`
- **Invariants:** код и тяжесть — из реестра правил утилиты
- **Equality:** by value
- **Constructor:** `NewCheckItem(code, severity string, element ElementRef, line string) (CheckItem, error)`

## Events

### Emits

- _нет на старте_

### Consumes

- _нет_

## Relations

- _нет_ — по адресу

## Use Cases

- [`RecordCheckResult`](use-cases/RecordCheckResult.md)
