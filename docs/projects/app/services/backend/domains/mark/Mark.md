---
id: mark.Mark
kind: aggregate
context: mark
name: Mark
status: stable
relations: []
emits: [mark.MarkChanged]
consumes: []
---

# Mark

> Метка у элемента карты: то, на что элемент опирается, изменилось — проверить, держится ли он. В файле каждая метка
> открытая: снятая уходит.

## Identity

- **ID type:** composite — `ProjectID` + адрес карты + элемент (`ref`, `field`) + вид
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** optimistic-lock (version)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Map` | ElementRef (`_shared`) | yes | карта |
| `Element` | ElementRef (`_shared`) | yes | элемент и поле |
| `Kind` | enum | yes | `перепроверить`; новый вид добавляет только канон |
| `Why` | string | yes | что изменилось и что проверить |
| `From` | int | no | номер правки, которая поставила метку; у ручной — пусто |
| `By` | string | yes | подпись или `агент`; у каскада — автор правки |
| `At` | timestamp | yes | когда поставлена |
| `Version` | int | yes | версия записи |

### `Why`

- **Constraints:** не пусто, без NUL; верхнего предела у слоя нет
- **Default:** —
- **Source:** input
- **Description:** пояснение обязательно

### `From`

- **Constraints:** номер правки журнала этой карты
- **Default:** —
- **Source:** system
- **Description:** правка, которая поставила метку каскадом

## Methods

| name | brief |
|---|---|
| `NewMark` | поставить метку |
| `Refresh` | обновить метку тем же видом — повторный каскад или ручная постановка |
| `LoadMark` | собрать метку из записи файла |

### `NewMark(element, kind, why, from, by, at) (*Mark, error)`

- **params:** элемент, вид, пояснение, правка, подпись, время
- **returns:** `*Mark` или `ErrInvalidMark`
- **preconditions:** пояснение есть
- **postconditions:** метка открыта
- **events emitted:** `mark.MarkChanged`

### `Refresh(why, from, by, at) error`

- **params:** новое пояснение, правка, подпись, время
- **returns:** `ErrInvalidMark`
- **preconditions:** пояснение есть
- **postconditions:** одна метка вида на элементе с новым пояснением
- **events emitted:** `mark.MarkChanged`

### `LoadMark(record) (*Mark, error)`

- **params:** запись файла меток
- **returns:** `*Mark` или `ErrInvalidMark`
- **preconditions:** вид из списка, пояснение есть
- **postconditions:** метка — как в файле
- **events emitted:** _нет_

## Invariants

1. **На элементе одна метка вида.** Повторная постановка её обновляет. Гарантируется уникальностью ключа и `Refresh`.
2. **Пояснение обязательно.** Гарантируется конструктором.
3. **Открытая метка не даёт закрыть карту.** Гарантируется `xpm.ChangeMapStatus` через `OpenMarksReader`.
4. **Метки в журнал правок не идут и версию не двигают.** Гарантируется границей контекста.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewMark` | открыта | запись в карту разрешена | `MarkChanged` |
| открыта | `Refresh` | открыта | — | `MarkChanged` |
| открыта | `RemoveMark` (use-case) | ∅ | — | `MarkChanged`; метка уходит из файла |

## Boundary

- **Внутри:** root entity `Mark`
- **Снаружи (только по ID):** карта, элемент и правка — по адресу и номеру

## Contained Entities

- root: `Mark` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

- _нет: элемент — `ElementRef` из `_shared`_

## Events

### Emits

- [`mark.MarkChanged`](events/MarkChanged.md) — после постановки, обновления и снятия

### Consumes

- _нет_

## Relations

- _нет_ — по адресу

## Use Cases

- [`PlaceMark`](use-cases/PlaceMark.md)
- [`RemoveMark`](use-cases/RemoveMark.md)
- [`RestoreMarks`](use-cases/RestoreMarks.md)
