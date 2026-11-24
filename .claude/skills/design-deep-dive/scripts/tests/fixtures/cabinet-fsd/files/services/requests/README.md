# requests — паспорт сервиса

> Иллюстрация: паспорт сервиса демо-кабинета фикстуры `cabinet-fsd` — для самопроверок утилит скилла, не данные
> проекта. Форма — `docs/projects/_template/services/_templates/service-readme.md`.

## Purpose

- _что делаем_: заявки на замер — приём, назначение замера и его отметка
- _чего не делаем_: план замеров — его ведёт учётная система студии, в стратегии она не описана

## Exposes

| slug | name | description | audience | backed-by | status |
|---|---|---|---|---|---|
| `list-requests` | Список заявок | Заявки с поиском по клиенту и адресу и фильтром по статусу | `` [`surface:office`] `` | `—` | `draft` |
| `get-request` | Заявка | Одна заявка целиком | `` [`surface:office`] `` | `—` | `draft` |
| `create-request` | Завести заявку | Новая заявка со статусом «новая» | `` [`surface:office`] `` | `` `use-case:intake.CreateRequest` `` | `draft` |
| `schedule-visit` | Назначить замер | Дата замера и замерщик у заявки | `` [`surface:office`] `` | `` `use-case:intake.ScheduleVisit` `` | `draft` |
| `mark-measured` | Отметить замер | Заявка в статусе «замер проведён» | `` [`surface:office`] `` | `` `use-case:intake.MarkMeasured` `` | `draft` |

## Owned Contexts

| context | покрывает | brief |
|---|---|---|
| [`intake`](domains/intake/README.md) | заявки на замер | приём заявки, назначение и отметка замера |

## Dependencies

- _нет_

## Resources

| resource | type | technology | purpose | status |
|---|---|---|---|---|
| `requests-db` | `database` | `postgres` | заявки и их статусы | `draft` |

## Messaging

_N/A_

## Workers

_нет_

## Fronts

_N/A_

## Notes

- _нет_
