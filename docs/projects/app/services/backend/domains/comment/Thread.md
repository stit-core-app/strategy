---
id: comment.Thread
kind: aggregate
context: comment
name: Thread
status: stable
relations: []
emits: []
consumes: []
---

# Thread

> Ветка комментариев у элемента карты или подготовки: вопрос, сомнение или поправка и ответы на неё. Открытая ветка
> закрытию карты не мешает.

## Identity

- **ID type:** composite — `ProjectID` + адрес карты + номер ветки в карте
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** optimistic-lock (version)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Map` | ElementRef (`_shared`) | yes | карта, в работе над которой ветка начата |
| `ID` | int | yes | номер ветки в карте, по порядку с 1 |
| `Element` | ElementRef (`_shared`) | yes | элемент и, когда ветка об одном поле, поле |
| `State` | enum | yes | `открыт` · `решён` |
| `Posts` | []Post | yes | записи по порядку |
| `Resolved` | Stamp | no | кто и когда решил — у решённой |
| `Deleted` | Stamp | no | кто и когда удалил — у удалённой; только в базе, чтобы вернуть ветку отменой |
| `Version` | int | yes | версия записи |

### `ID`

- **Constraints:** больше наибольшего номера в карте, считая удалённые ветки; пропуски бывают
- **Default:** —
- **Source:** system — номер выдаёт база
- **Description:** номер ветки в карте

### `Element`

- **Constraints:** адрес элемента той же карты, карты целиком или её подготовки. У новой ветки элемент есть в карте
  или он под неразобранным удалением агента; поле — только поле первого уровня схемы этого вида
- **Default:** —
- **Source:** input
- **Description:** к чему комментарий

### `State`

- **Constraints:** одно из двух значений
- **Default:** `открыт`
- **Source:** input
- **Description:** открыт или решён

### `Posts`

- **Constraints:** не меньше одной; запись — `{by, at, text}`, текст не пустой; верхнего предела у слоя нет
- **Default:** —
- **Source:** input
- **Description:** первая — вопрос, сомнение или поправка, дальше ответы

### `Resolved`

- **Constraints:** есть ровно у решённой
- **Default:** —
- **Source:** system
- **Description:** кто и когда решил

### `Deleted`

- **Constraints:** есть ровно у удалённой; в файл ветка с ним не попадает
- **Default:** —
- **Source:** system
- **Description:** по нему удалённую ветку возвращают с тем же номером и записями

### `Version`

- **Constraints:** растёт на 1 при каждой записи
- **Default:** 1
- **Source:** system
- **Description:** служебная версия

## Methods

| name | brief |
|---|---|
| `NewThread` | начать ветку |
| `Reply` | ответить |
| `Resolve` | решить |
| `Reopen` | открыть снова |
| `Delete` | удалить |
| `Restore` | вернуть удалённую |
| `LoadThread` | собрать ветку из записи файла |

### `NewThread(id, element, post) (*Thread, error)`

- **params:** номер, элемент, первая запись
- **returns:** `*Thread` или `ErrInvalidPost`
- **preconditions:** текст по ограничениям
- **postconditions:** `State = открыт`, одна запись
- **events emitted:** _нет_

### `Reply(post) error`

- **params:** запись
- **returns:** `ErrInvalidPost`
- **preconditions:** текст по ограничениям
- **postconditions:** запись в конце; её время не раньше прошлой: часы отстали — берётся время прошлой записи
- **events emitted:** _нет_

### `Resolve(by, at) error`

- **params:** подпись, время
- **returns:** `ErrAlreadyResolved`
- **preconditions:** `State = открыт`
- **postconditions:** `State = решён`, `Resolved = {by, at}`
- **events emitted:** _нет_

### `Reopen() error`

- **params:** —
- **returns:** `ErrNotResolved`
- **preconditions:** `State = решён`
- **postconditions:** `State = открыт`, `Resolved` пусто
- **events emitted:** _нет_

### `Delete(by, at) error`

- **params:** подпись, время
- **returns:** `ErrThreadDeleted`
- **preconditions:** ветка не удалена
- **postconditions:** `Deleted = {by, at}`, остальное не меняется; ветка уходит из файла
- **events emitted:** _нет_

### `Restore() error`

- **params:** —
- **returns:** `ErrNotDeleted`
- **preconditions:** ветка удалена
- **postconditions:** `Deleted` пусто; номер, состояние и записи — прежние
- **events emitted:** _нет_

### `LoadThread(record) (*Thread, error)`

- **params:** запись файла комментариев
- **returns:** `*Thread` или `ErrInvalidThread`
- **preconditions:** записи по времени; у решённой есть кто и когда
- **postconditions:** ветка — как в файле
- **events emitted:** _нет_

## Invariants

1. **Номер ветки уникален в карте и растёт.** Номер удалённой ветки в этой базе не занимают снова. Гарантируется базой:
   уникальность пары карта — номер.
2. **У решённой ветки есть кто и когда решил, у открытой — нет.** Гарантируется `Resolve` и `Reopen`.
3. **Записи ветки идут по времени и не меняются.** Гарантируется `Reply`: запись только дописывается, её время не
   раньше прошлой.
4. **Ветка удалённого элемента остаётся со своим адресом, пока её не решат.** Гарантируется отсутствием каскада.
5. **Комментарий в журнал правок не идёт и версию карты не двигает.** Гарантируется границей контекста.
6. **Новую ветку начинают только у того, что есть в карте.** Элемент карты, карта целиком или подготовка; элемент,
   которого в карте нет, — только под неразобранным удалением агента. Гарантируется `exchange`: до `NewThread` он
   сверяет адрес с картой.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewThread` | `открыт` | запись в карту разрешена; элемент есть в карте | ветка в файле |
| `открыт` | `Reply` | `открыт` | — | файл переписан |
| `решён` | `Reply` | `решён` | — | файл переписан |
| `открыт` | `Resolve` | `решён` | — | файл переписан |
| `решён` | `Reopen` | `открыт` | — | файл переписан |
| `открыт` · `решён` | `Delete` | удалена | запись в карту разрешена | ветка уходит из файла |
| удалена | `Restore` | прежнее состояние | загрузки этой карты после удаления не было | ветка снова в файле |
| удалена | загрузка карты из файлов | ∅ | в файлах её нет | — |

## Boundary

- **Внутри:** root entity `Thread`, VO `Post`, `Stamp`
- **Снаружи (только по ID):** карта и элемент — по адресу

## Contained Entities

- root: `Thread` (этот файл)
- _нет child entities — aggregate-of-one_; записи — VO `Post`

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `Post`

- **Properties:** `by: string` (подпись или `агент`), `at: timestamp` (RFC 3339), `text: string`
- **Invariants:** текст не пустой, без NUL
- **Equality:** by value
- **Constructor:** `NewPost(by string, at time.Time, text string) (Post, error)`

### `Stamp`

- **Properties:** `by: string`, `at: timestamp`
- **Invariants:** `by` — подпись или `агент`
- **Equality:** by value
- **Constructor:** `NewStamp(by string, at time.Time) (Stamp, error)`

## Events

### Emits

- _нет_ — файл комментариев `map.comments.yaml` пишет `exchange` сразу после каждой записи ветки

### Consumes

- _нет_

## Relations

- _нет_ — карта и элемент — по адресу

## Use Cases

- [`PostComment`](use-cases/PostComment.md)
- [`ResolveThread`](use-cases/ResolveThread.md)
- [`DeleteThread`](use-cases/DeleteThread.md)
- [`RestoreThreads`](use-cases/RestoreThreads.md)
