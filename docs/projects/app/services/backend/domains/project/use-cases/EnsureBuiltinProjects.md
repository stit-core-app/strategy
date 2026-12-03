---
id: project.EnsureBuiltinProjects
kind: use-case
context: project
name: EnsureBuiltinProjects
status: draft
relations: [project.Project]
emits: []
consumes: []
---

# EnsureBuiltinProjects

> При старте приложения заводит два встроенных проекта: «stit-core» (`stit-core`) с картой «Как работать со stit-core»
> (`kak-rabotat`) и «Сеть клиник» (`clinic`) с одной большой картой «Визит к врачу» (`zapis-k-vrachu`). Первый запуск
> кладёт файлы их карт из образа приложения в папку данных приложения, у каждого проекта — своя папка, дальше это
> обычные проекты: все их карты правятся. Файлы, которые уже лежат в папке, не трогает: в них правки человека.

## Actor

- **Role:** system — старт приложения
- **Channel:** internal (воркер `project-loader`, при старте приложения)

## Inputs

| field | type | required | description |
|---|---|---|---|
| — | — | — | входов нет: ключи, имена, описания и места встроенных проектов задаёт приложение |

## Outputs

- **On success:** `ProjectDTO` каждого встроенного проекта; карты из файлов загружает следующий шаг воркера
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | найти и записать встроенные проекты | postgres | `—` | `—` |
| `BuiltinMaps` | положить файлы карт встроенных проектов из образа приложения в папку данных приложения, если их там нет; опись — `manifest.json` в образе: у проекта — организация, имя и описание; у карты — `slug`, доступ `access` (`editable` · `read-only`) и карта по умолчанию `default`; у обоих проектов все карты `editable` | файлы образа и ресурс `app-data` сервиса | `—` | `—` |

## Steps

1. **Load:** `ProjectRepository.GetBuiltin` — какие встроенные проекты уже заведены.
2. **Place files:** `BuiltinMaps.Place` — папки карт встроенных проектов, которых нет в папке данных приложения,
   копируются из образа в папку своего проекта; лежащие уже папки остаются как есть. Папка данных недоступна на
   запись → `ErrAppDataUnavailable`.
3. **Construct:** для каждого встроенного проекта, которого нет, — `Project.NewProject` с происхождением `встроенный`,
   описанием из описи и путём к его папке в папке данных.
4. **Persist:** `ProjectRepository.Insert` для каждого нового проекта.
5. **Return DTO.**

## Called aggregate methods

- [`Project.NewProject`](../Project.md)

## Events emitted

- _нет_ — карты встроенных проектов загружает тот же воркер сразу после этого шага

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrAppDataUnavailable` | папка данных приложения недоступна на запись — карт встроенных проектов нет, остальное работает | — |

## Idempotency

- **Strategy:** natural — постоянные ключи встроенных проектов и папки карт, которые уже лежат
- **Duplicate outcome:** проекты те же, файлы в папке данных не меняются

## Side effects beyond the aggregate

- Кладёт файлы карт встроенных проектов в папку данных приложения (`app-data`) только при первом запуске или когда их
  папки пропали. Как обновлять карту «Как работать» с новой версией приложения, не перетирая правки, решает продукт.
