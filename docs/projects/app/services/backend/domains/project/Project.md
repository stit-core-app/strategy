---
id: project.Project
kind: aggregate
context: project
name: Project
status: stable
relations: [project.MapFolder]
emits: [project.ProjectConnected]
consumes: []
---

# Project

> Проект заказчика — его стратегия целиком, подключённая на этом устройстве: по ней приложение находит карты методов.
> Два встроенных проекта приносит приложение: «stit-core» с картой «Как работать со stit-core» и «Сеть клиник» с одной
> большой картой «Визит к врачу». Старт приложения кладёт их карты в папку данных приложения, дальше они загружаются
> и пишутся как обычные. Новый образ берёт заново только нетронутые карты, карты с правками остаются. На сервере у
> проекта своя папка в папке данных приложения: файлы карт в неё приносит агент из клона стратегии.

## Identity

- **ID type:** natural key — организация форка (`<org>`); у встроенных проектов — постоянные ключи приложения
  `stit-core` и `clinic`
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** optimistic-lock (version)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ID` | ProjectID | yes | организация форка — по ней проект узнают на любом устройстве |
| `Name` | string | yes | имя заказчика |
| `Description` | string | no | описание одной строкой для списка проектов |
| `Strategy` | StrategyPath | yes | путь на этом устройстве: к форку; у встроенного проекта и на сервере — к его папке в папке данных приложения |
| `State` | enum | yes | `в работе` · `в архиве` |
| `Origin` | enum | yes | `подключён` · `встроенный` · `на сервере` |
| `Version` | int | yes | версия записи для оптимистической блокировки |

### `ID`

- **Constraints:** kebab-case
- **Default:** —
- **Source:** input — называет тот, кто подключает; у встроенного проекта — system
- **Description:** организация форка, ключ проекта на любом устройстве

### `Name`

- **Constraints:** не пусто, без NUL
- **Default:** —
- **Source:** input; у встроенного проекта — system
- **Description:** имя заказчика, как его видит аналитик; у встроенных проектов — «stit-core» и «Сеть клиник»

### `Description`

- **Constraints:** без NUL; нет — пусто
- **Default:** пусто
- **Source:** input — то, что агент передал при подключении; у встроенного проекта — system, из описи образа
- **Description:** что за проект — строка под именем в списке проектов; пусто — строки нет

### `Strategy`

- **Constraints:** абсолютный путь на этом устройстве; по нему лежит форк стратегии, у встроенного проекта — папка
  его карт, на сервере — папка проекта; обе — в папке данных приложения
- **Default:** —
- **Source:** input; у встроенного проекта и на сервере — system
- **Description:** где на этом устройстве лежат файлы проекта. Папки встроенных проектов не в git: пропала папка —
  пропали и правки

### `State`

- **Constraints:** одно из двух значений
- **Default:** `в работе`
- **Source:** input
- **Description:** архивный проект только читают

### `Origin`

- **Constraints:** одно из трёх значений
- **Default:** `подключён`
- **Source:** system
- **Description:** подключён человеком или агентом по пути к форку, принесён приложением или заведён на сервере, где
  папки стратегии нет

### `Version`

- **Constraints:** растёт на 1 при каждой записи
- **Default:** 1
- **Source:** system
- **Description:** служебная версия записи

## Methods

| name | brief |
|---|---|
| `NewProject` | подключить проект |
| `Repath` | подключить тот же проект по новому пути |
| `Archive` | убрать в архив |
| `Unarchive` | вернуть из архива |
| `Disconnect` | отключить проект на этом устройстве |
| `CanWrite` | можно ли писать в карты проекта |

### `NewProject(id, name, description, strategy, origin) (*Project, error)`

- **params:** `id`, `name`, `description` (может быть пустым), `strategy`, `origin`
- **returns:** `*Project` или `ErrInvalidProject`
- **preconditions:** поля проходят ограничения
- **postconditions:** `State = в работе`, `Version = 1`
- **events emitted:** `project.ProjectConnected` (публикует use-case)

### `Repath(strategy) error`

- **params:** новый путь
- **returns:** `ErrInvalidProject`, если путь не абсолютный
- **preconditions:** `Origin = подключён`
- **postconditions:** `Strategy` новый, остальное без изменений
- **events emitted:** `project.ProjectConnected`

### `Archive() error`

- **params:** —
- **returns:** `ErrBuiltInProject` у встроенного проекта
- **preconditions:** `Origin = подключён`
- **postconditions:** `State = в архиве`
- **events emitted:** _нет_

### `Unarchive() error`

- **params:** —
- **returns:** —
- **preconditions:** `State = в архиве`
- **postconditions:** `State = в работе`
- **events emitted:** _нет_

### `Disconnect() error`

- **params:** —
- **returns:** `ErrBuiltInProject` у встроенного проекта
- **preconditions:** `Origin = подключён`; файлы всех карт догнали базу — проверяет use-case по папкам карт
- **postconditions:** проект готов к удалению из базы; файлы стратегии не меняются
- **events emitted:** _нет_

### `CanWrite() bool`

- **params:** —
- **returns:** `true`, когда `State = в работе`
- **preconditions:** —
- **postconditions:** —
- **events emitted:** _нет_

## Invariants

1. **Один проект на организацию на устройстве.** Гарантируется уникальностью `ID` в базе.
2. **Один форк — один проект.** Два проекта не держат один путь. Гарантируется уникальностью `Strategy` в базе.
3. **Архивный проект только читают.** Ни правок, ни комментариев, ни меток, ни ответов на находки. Гарантируется
   `CanWrite` в сверке `project.CheckMapFolder`.
4. **Встроенный проект в архив не уходит, путь не меняет и не отключается.** Гарантируется `Archive`, `Repath` и
   `Disconnect`.
5. **Проект не выгружается.** Он и есть форк; на другом устройстве его заводят подключением.
6. **Проект на сервере держит свою папку в папке данных приложения.** Файлы карт и реестр материалов в неё приносит
   агент из клона стратегии (`exchange.UploadStrategyFiles`), выгрузку забирает он же; главная версия карт — в базе
   (решено). Гарантируется `ConnectProject`: на сервере путь задаёт приложение, а не запрос.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewProject` | `в работе` | форк найден по пути; на сервере — папка проекта заведена | `ProjectConnected` |
| `в работе` | `Repath` | `в работе` | `Origin = подключён` | `ProjectConnected` |
| `в работе` | `Archive` | `в архиве` | `Origin = подключён` | — |
| `в архиве` | `Unarchive` | `в работе` | — | — |
| `в работе` · `в архиве` | `Disconnect` (`DisconnectProject`) | ∅ | `Origin = подключён`, файлы всех карт записаны | записи проекта уходят из базы, файлы стратегии не меняются |

## Boundary

- **Внутри:** root entity `Project`, VO `ProjectID`, `StrategyPath`
- **Снаружи (только по ID):** `project.MapFolder`

## Contained Entities

- root: `Project` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `ProjectID`

- **Properties:** `value: string`
- **Invariants:** kebab-case
- **Equality:** by value
- **Constructor:** `NewProjectID(s string) (ProjectID, error)`

### `StrategyPath`

- **Properties:** `value: string`
- **Invariants:** абсолютный путь, без NUL, без `..`
- **Equality:** by value
- **Constructor:** `NewStrategyPath(s string) (StrategyPath, error)`

## Events

### Emits

- [`project.ProjectConnected`](events/ProjectConnected.md) — после подключения и после подключения по новому пути

### Consumes

- _нет_

## Relations

| target | cardinality | type | description |
|---|---|---|---|
| `project.MapFolder` | 0..N | reference (by ID) | папки карт проекта |

## Use Cases

- [`ConnectProject`](use-cases/ConnectProject.md)
- [`ChangeProjectState`](use-cases/ChangeProjectState.md)
- [`DisconnectProject`](use-cases/DisconnectProject.md)
- [`EnsureBuiltinProjects`](use-cases/EnsureBuiltinProjects.md)
- [`RetireBuiltinMap`](use-cases/RetireBuiltinMap.md)
- [`CheckMapFolder`](use-cases/CheckMapFolder.md)
- [`ListMaterials`](use-cases/ListMaterials.md)
- [`ReadLayerRecord`](use-cases/ReadLayerRecord.md)
