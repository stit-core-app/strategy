---
id: project.ConnectProject
kind: use-case
context: project
name: ConnectProject
status: stable
relations: [project.Project]
emits: [project.ProjectConnected]
consumes: []
---

# ConnectProject

> Агент или человек называет путь к стратегии заказчика на этом устройстве — приложение подключает её проектом.
> Выпуск 0.1: агент через API. Встроенные проекты «stit-core» и «Сеть клиник» заводит старт приложения: он кладёт их
> карты в папку данных приложения. На сервере папки стратегии нет: агент называет организацию и имя, а приложение
> заводит проекту папку в папке данных приложения — файлы карт в неё приносит агент (`exchange.UploadStrategyFiles`).

## Actor

- **Role:** admin — единственный пользователь; запрос шлёт агент или кабинет
- **Channel:** HTTP API (`POST /api/projects`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `Strategy` | string | no | путь к форку стратегии на этом устройстве — внутри папки проектов, которую установка отдала приложению; на компьютере обязателен, на сервере его нет |
| `ID` | string | yes | организация форка (`<org>`) |
| `Name` | string | yes | имя заказчика |
| `Description` | string | no | описание проекта одной строкой — его показывает список проектов |

## Outputs

- **On success:** `ProjectDTO` — организация, имя, описание, путь, состояние, происхождение
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | хранение проектов | postgres | `—` | `—` |
| `StrategyFork` | проверить, что по пути форк стратегии, и сверить версии форматов | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.inspect-fork`] `` |

## Steps

1. **Validate inputs:** организация, имя и путь по ограничениям → `ErrInvalidOrg`, `ErrInvalidName`,
   `ErrInvalidStrategy`; путь с переходами по ссылкам ведёт вне папки проектов или в неё саму → `ErrOutsideProjects`.
   На сервере путь не принимается → `ErrInvalidStrategy`: его задаёт приложение — папка проекта в папке данных
   приложения, `Origin = на сервере`.
2. **Inspect:** на компьютере — `StrategyFork.inspect-fork(path)` → нет форка — `ErrStrategyNotFound`; версия формата
   карты или общего контекста не та — `ErrFormatVersionMismatch`. На сервере папка проекта пуста до первых файлов
   агента: форматы сверяет загрузка.
3. **Load:** `ProjectRepository.GetByID(id)`; организация встроенного проекта — `stit-core` или `clinic` — →
   `ErrBuiltInProject`: её форк не подключить.
4. **Construct / Apply:** нет проекта — `Project.NewProject`; есть, путь другой — `Project.Repath`; тот же путь — вернуть
   как есть.
5. **Persist:** `ProjectRepository.Upsert` в одной транзакции с outbox.
6. **Emit:** `project.ProjectConnected`, если проект новый или путь новый.
7. **Return DTO.**

## Called aggregate methods

- [`Project.NewProject`](../Project.md)
- [`Project.Repath`](../Project.md)

## Events emitted

- [`project.ProjectConnected`](../events/ProjectConnected.md)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidOrg` · `ErrInvalidName` · `ErrInvalidStrategy` | организация, имя или путь вне ограничений | 422 |
| `ErrOutsideProjects` | путь вне папки проектов или сама она | 422 |
| `ErrStrategyNotFound` | по пути нет папки или в ней нет схем слоя — это не форк стратегии | 422 |
| `ErrFormatVersionMismatch` | схемы слоя в форке другого номера формата или правлены: правила слоя в стратегии новее утилиты образа или другие — нужен новый образ приложения | 422 |
| `ErrStrategyTaken` | путь уже держит проект другой организации | 409 |
| `ErrBuiltInProject` | организация встроенного проекта — `stit-core` или `clinic`: её форк не подключить; код `PROJECT_BUILTIN` | 409 |
| `ErrConcurrentUpdate` | проект изменили одновременно — повторить | 409 |
| `ErrStrategyUnavailable` | папка проектов не задана или форк не читается; на сервере — папка данных приложения недоступна | 503 |

## Idempotency

- **Strategy:** natural — организация форка и путь
- **Duplicate outcome:** тот же `ProjectDTO`, событие не повторяется

## Side effects beyond the aggregate

- _нет_ — карты проекта загружает воркер `project-loader` по событию
