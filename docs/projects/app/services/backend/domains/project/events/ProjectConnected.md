---
id: project.ProjectConnected
kind: event
context: project
name: ProjectConnected
status: stable
relations: [project.Project]
emits: []
consumes: []
---

# ProjectConnected

> Стратегия заказчика подключена на этом устройстве — по новому пути или впервые.

## Trigger

- **Source aggregate:** [`project.Project`](../Project.md)
- **Triggering use-case:** [`project.ConnectProject`](../use-cases/ConnectProject.md)
- **When:** после успешного коммита транзакции, в которой проект подключён

## Payload

| field | type | description |
|---|---|---|
| `EventID` | UUID v7 | ключ идемпотентности |
| `OccurredAt` | timestamp | когда подключён |
| `ProjectID` | string | организация форка |

## Consumers

| consumer | bounded context | reaction |
|---|---|---|
| `project-loader` | `exchange` | собрать базу из файлов карт проекта, которых в базе ещё нет |

## Delivery semantics

- **Delivery:** at-least-once
- **Ordering:** none
- **Idempotency key:** `EventID`; сама загрузка тех же файлов ничего не меняет
- **Retention:** outbox держит до подтверждения всеми консьюмерами
- **Evolution:** additive-only — новые поля опциональны; переименование/удаление поля или смена семантики = **новое событие**

## Notes

- Путь к стратегии в событие не идёт: потребитель берёт его из проекта по `ProjectID`.
