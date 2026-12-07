---
id: project.EnsureBuiltinProjects
kind: use-case
context: project
name: EnsureBuiltinProjects
status: stable
relations: [project.Project, project.MapFolder]
emits: []
consumes: []
---

# EnsureBuiltinProjects

> При старте приложения и по таймеру заводит два встроенных проекта: «stit-core» (`stit-core`) с картой «Как работать
> со stit-core» (`kak-rabotat`) и «Сеть клиник» (`clinic`) с одной большой картой «Визит к врачу» (`zapis-k-vrachu`).
> Файлы их карт приходят в образе приложения: картам описи, которых нет в базе, сервис кладёт их в папку данных
> приложения, у каждого проекта — своя папка; дальше это обычные проекты, все их карты правятся. Лежащие файлы карт он
> не трогает. Нетронутую карту, которой нет в описи или чьи файлы в образе другие, убирает
> `exchange.RetireBuiltinMaps`, а следующий вызов кладёт из образа снова файлы такой карты, если она есть в описи.

## Actor

- **Role:** system — старт приложения и таймер
- **Channel:** internal (воркер `project-loader`; порт `Builtin`, `Trusted` для `exchange.RetireBuiltinMaps`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| — | — | — | входов нет: ключи, имена, описания и места встроенных проектов задаёт приложение |

## Outputs

- **On success:** `ProjectDTO` каждого встроенного проекта по порядку описи; карты из файлов загружает следующий шаг
  воркера
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | найти и записать встроенные проекты | postgres | `—` | `—` |
| `MapFolderRepository` | какие карты встроенного проекта уже есть в базе | postgres | `—` | `—` |
| `BuiltinMaps` | положить файлы карт встроенного проекта из образа приложения в папку данных приложения: картам описи, которых нет в базе, — если на диске нет их файла слоя, лежащие файлы остаются как есть; опись — `manifest.json` в образе: у проекта — организация, имя и описание; у карты — `slug`, доступ `access` (`editable` · `read-only`) и карта по умолчанию `default`; у обоих проектов все карты `editable` | файлы образа и ресурс `app-data` сервиса | `—` | `—` |

## Steps

1. **Load:** `ProjectRepository.GetBuiltin` — какие встроенные проекты уже заведены; у заведённого —
   `MapFolderRepository.List`: какие его карты есть в базе.
2. **Place files:** `BuiltinMaps.Place` — по описи образа: файлы карт, которых нет в базе, копируются из образа в
   папку своего проекта, если на диске нет их файла слоя; лежащие файлы остаются как есть. Папка данных недоступна на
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

- **Strategy:** natural — постоянные ключи встроенных проектов; файлы кладутся только картам описи, которых нет в
  базе и чьего файла слоя нет на диске
- **Duplicate outcome:** проекты те же, файлы в папке данных не меняются

## Side effects beyond the aggregate

- Кладёт файлы карт встроенных проектов из образа в папку данных приложения (`app-data`) картам описи, которых нет в
  базе: при первом запуске и после того, как `exchange.RetireBuiltinMaps` убрал нетронутую карту, которую новый образ
  велит взять заново. Лежащие файлы карт не трогает.
