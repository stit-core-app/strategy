---
id: project.EnsureBuiltinProject
kind: use-case
context: project
name: EnsureBuiltinProject
status: draft
relations: [project.Project]
emits: []
consumes: []
---

# EnsureBuiltinProject

> При старте приложения заводит встроенный проект с учебными картами и картой «Как работать со stit-core»: первый
> запуск кладёт их файлы из образа приложения в папку данных приложения, дальше это обычный проект. Файлы, которые
> уже лежат в папке, не трогает: в них правки человека.

## Actor

- **Role:** system — старт приложения
- **Channel:** internal (воркер `project-loader`, при старте приложения)

## Inputs

| field | type | required | description |
|---|---|---|---|
| — | — | — | входов нет: ключ, имя и место встроенного проекта задаёт приложение |

## Outputs

- **On success:** `ProjectDTO` встроенного проекта; карты из файлов загружает следующий шаг воркера
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | найти и записать встроенный проект | postgres | `—` | `—` |
| `BuiltinMaps` | положить файлы учебных карт из образа приложения в папку данных приложения, если их там нет | файлы образа и ресурс `app-data` сервиса | `—` | `—` |

## Steps

1. **Load:** `ProjectRepository.GetBuiltin` — встроенный проект уже заведён.
2. **Place files:** `BuiltinMaps.Place` — папки учебных карт, которых нет в папке данных приложения, копируются из
   образа; лежащие уже папки остаются как есть. Папка данных недоступна на запись → `ErrAppDataUnavailable`.
3. **Construct:** проекта нет — `Project.NewProject` с происхождением `встроенный` и путём к папке данных.
4. **Persist:** `ProjectRepository.Insert`, если проект новый.
5. **Return DTO.**

## Called aggregate methods

- [`Project.NewProject`](../Project.md)

## Events emitted

- _нет_ — карты встроенного проекта загружает тот же воркер сразу после этого шага

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrAppDataUnavailable` | папка данных приложения недоступна на запись — учебных карт нет, остальное работает | — |

## Idempotency

- **Strategy:** natural — постоянный ключ встроенного проекта и папки карт, которые уже лежат
- **Duplicate outcome:** проект тот же, файлы в папке данных не меняются

## Side effects beyond the aggregate

- Кладёт файлы учебных карт в папку данных приложения (`app-data`) только при первом запуске или когда их папки
  пропали. Как обновлять карту «Как работать» с новой версией приложения, не перетирая правки, решает продукт.
