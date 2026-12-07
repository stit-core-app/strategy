---
id: project.ChangeProjectState
kind: use-case
context: project
name: ChangeProjectState
status: stable
relations: [project.Project]
emits: []
consumes: []
---

# ChangeProjectState

> Человек или агент по его просьбе убирает проект в архив на этом устройстве или возвращает в работу. Архив — только
> на этом устройстве: в файлы стратегии он не пишется, на другом устройстве проект подключается в работе. Выпуск 0.4.

## Actor

- **Role:** admin
- **Channel:** HTTP API (`POST /api/projects/{id}/state`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | организация форка |
| `State` | enum | yes | `в работе` · `в архиве` |

## Outputs

- **On success:** `ProjectDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | хранение проектов | postgres | `—` | `—` |

## Steps

1. **Validate inputs.**
2. **Load:** `ProjectRepository.GetByID` → `ErrNotFound`.
3. **Apply:** `Project.Archive` или `Project.Unarchive`.
4. **Persist:** `ProjectRepository.Update` с проверкой версии.
5. **Return DTO.**

## Called aggregate methods

- [`Project.Archive`](../Project.md)
- [`Project.Unarchive`](../Project.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | проекта нет на устройстве; код `PROJECT_NOT_FOUND` | 404 |
| `ErrBuiltInProject` | встроенный проект — «stit-core» или «Сеть клиник» — в архив не уходит; код `PROJECT_BUILTIN` | 409 |
| `ErrVersionConflict` | запись изменилась параллельно; код `PROJECT_CONCURRENT_UPDATE` | 409 |

## Idempotency

- **Strategy:** natural — то же состояние
- **Duplicate outcome:** тот же `ProjectDTO`

## Side effects beyond the aggregate

- Архивный проект только читают: ворота записи отвечают на запись в его карты 409 `EXCHANGE_PROJECT_ARCHIVED` —
  правка, разбор, перезапись и загрузка файлов, новая карта, архив карты, находки, комментарии. Чтение работает.
