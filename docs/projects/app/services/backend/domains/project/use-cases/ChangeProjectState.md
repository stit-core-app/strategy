---
id: project.ChangeProjectState
kind: use-case
context: project
name: ChangeProjectState
status: draft
relations: [project.Project]
emits: []
consumes: []
---

# ChangeProjectState

> Человек или агент по его просьбе убирает проект в архив на этом устройстве или возвращает в работу. Выпуск 0.4.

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
| `ErrNotFound` | проекта нет на устройстве | 404 |
| `ErrBuiltInProject` | встроенный проект в архив не уходит | 409 |
| `ErrVersionConflict` | запись изменилась параллельно | 409 |

## Idempotency

- **Strategy:** natural — то же состояние
- **Duplicate outcome:** тот же `ProjectDTO`

## Side effects beyond the aggregate

- _нет_
