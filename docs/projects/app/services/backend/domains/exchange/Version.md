---
id: exchange.Version
kind: aggregate
context: exchange
name: Version
status: stable
relations: []
emits: []
consumes: []
---

# Version

> Версия карты в стратегии заказчика: какие файлы карты человек решил зафиксировать и каким коммитом они ушли в
> стратегию. Сервис проверяет файлы и отмечает версию к фиксации, а коммит выгрузки делает человек сам или его агент
> на компьютере человека; сообщает коммит сервису агент одной командой: git сервис и кабинет не зовут. По последней
> зафиксированной версии кабинет показывает правки после неё. Рубеж Б.

## Identity

- **ID type:** проект и адрес карты — одна запись на карту
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** optimistic-lock (version)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `Project` | ProjectID | yes | проект |
| `Map` | string | yes | адрес карты `xpm:map:<карта>` |
| `Fixed` | VersionMark | no | последняя зафиксированная версия — с коммитом |
| `Pending` | VersionMark | no | версия, которая ждёт коммита |
| `Version` | int | yes | версия записи для оптимистической блокировки |

### `Project`

- **Constraints:** проект есть в базе
- **Default:** —
- **Source:** input
- **Description:** чья карта

### `Map`

- **Constraints:** адрес карты по канону слоёв методов
- **Default:** —
- **Source:** input
- **Description:** какая карта

### `Fixed`

- **Constraints:** есть `Commit`; `N` не больше номера последней правки журнала карты
- **Default:** пусто — карту ещё не фиксировали
- **Source:** system — переносится из `Pending` при подтверждении коммита
- **Description:** от неё считаются правки после версии

### `Pending`

- **Constraints:** без `Commit`; `Files` отличаются от файлов `Fixed`; `N` не меньше `N` у `Fixed`
- **Default:** пусто
- **Source:** system — отметка `FixVersion`
- **Description:** что проверено и ждёт коммита агентом

### `Version`

- **Constraints:** растёт на 1 при каждой записи
- **Default:** 1
- **Source:** system
- **Description:** служебная версия записи

## Methods

| name | brief |
|---|---|
| `Request` | отметить версию к фиксации |
| `Confirm` | записать коммит, которым версия ушла в стратегию |

### `Request(n, files, by, at) error`

- **params:** номер последней правки журнала карты, отпечатки файлов карты, подпись или `агент`, время
- **returns:** `ErrNothingToFix` — файлы те же, что в зафиксированной версии
- **preconditions:** проверка слоя этих файлов прошла без ошибок — её делает use-case
- **postconditions:** `Pending = {n, files, by, at}`; прежняя отметка, если была, заменена; отметка с теми же
  файлами ничего не меняет
- **events emitted:** _нет_

### `Confirm(commit, files, by, at) error`

- **params:** идентификатор коммита в стратегии, отпечатки файлов карты сейчас, кто сообщил, время
- **returns:** `ErrNoPendingVersion` — нечего подтверждать; `ErrFilesChanged` — файлы после отметки менялись;
  `ErrInvalidCommit` — идентификатор пуст или с пробелами
- **preconditions:** есть `Pending`
- **postconditions:** `Fixed = Pending` с `Commit`, `Pending` пуст; повтор с тем же коммитом ничего не меняет
- **events emitted:** _нет_

## Invariants

1. **Коммита ждёт не больше одной версии карты.** Новая отметка заменяет прежнюю: в коммит уходит то, что проверено
   последним. Гарантируется `Request`.
2. **Зафиксированная версия — те самые файлы, что проверены.** Коммит записывается, только если файлы карты с отметки
   не менялись: иначе в стратегию ушло бы непроверенное. Гарантируется `Confirm`.
3. **Номер версии не убывает.** Отметка не уходит назад от зафиксированной версии. Гарантируется `Request`.
4. **С ошибками проверки слоя версию не фиксируют.** Предупреждения и подсказки фиксации не мешают. Гарантируется
   use-case'ом `FixVersion`: отметка ставится только после проверки.
5. **Коммит делает не сервис.** Сервис git не зовёт и коммит не проверяет: коммит делает человек сам или его агент
   на компьютере человека, а идентификатор коммита сообщает агент (решено).

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `Request` | ждёт коммита | проверка слоя без ошибок | — |
| ждёт коммита | `Request` | ждёт коммита | файлы другие | прежняя отметка заменена |
| ждёт коммита | `Confirm` | зафиксирована | файлы те же, что при отметке | — |
| зафиксирована | `Request` | зафиксирована, ждёт коммита | файлы отличаются от зафиксированных | — |

## Boundary

- **Внутри:** root entity `Version`, VO `VersionMark`
- **Снаружи (только по ID):** `project.Project`, папка карты `project.MapFolder`

## Contained Entities

- root: `Version` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `VersionMark`

- **Properties:** `N: int` — номер последней правки журнала; `Files: []FileFingerprint` — отпечатки файлов карты,
  которые войдут в коммит; `Commit: string` — только у зафиксированной; `By: string` — подпись или `агент`;
  `At: timestamp`
- **Invariants:** `Files` не пуст; `N` не меньше 1
- **Equality:** by value
- **Constructor:** `NewVersionMark(n int, files []FileFingerprint, by string, at time.Time) (VersionMark, error)`

## Events

### Emits

- _нет на старте_

### Consumes

- _нет_

## Relations

- _нет_

## Use Cases

- [`FixVersion`](use-cases/FixVersion.md)
- [`ConfirmVersion`](use-cases/ConfirmVersion.md)
