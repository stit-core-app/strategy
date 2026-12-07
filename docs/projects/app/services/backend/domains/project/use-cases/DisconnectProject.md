---
id: project.DisconnectProject
kind: use-case
context: project
name: DisconnectProject
status: stable
relations: [project.Project]
emits: []
consumes: []
---

# DisconnectProject

> Агент по просьбе человека отключает стратегию заказчика от приложения на этом устройстве: записи проекта уходят из
> базы, файлы стратегии остаются как есть. Отключить можно, только когда файлы всех карт догнали базу — иначе пропадут
> правки, которых нет в файлах.

## Actor

- **Role:** admin — запрос шлёт агент по просьбе человека
- **Channel:** HTTP API (`DELETE /api/projects/{id}`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | организация форка |

## Outputs

- **On success:** void — проекта на устройстве нет; на другом устройстве и здесь же его заводят снова подключением
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | найти проект и удалить его записи | postgres | `—` | `—` |
| `MapFolderRepository` | папки карт проекта: догнали ли файлы базу | postgres | `—` | `—` |
| `Transactor` | проверка папок и удаление — в одной транзакции под замком проекта | `pgkit` | `—` | `—` |

## Steps

1. **Validate inputs.**
2. **Load:** `Transactor` начинает транзакцию; `ProjectRepository.GetByIDForUpdate` → `ErrNotFound`.
3. **Apply:** `Project.Disconnect` → `ErrBuiltInProject` у встроенного проекта.
4. **Check:** `MapFolderRepository.ListByProject` — у каждой папки файлы собраны для последней записи в карту и нет
   начатой записи; иначе `ErrFilesBehind` — ответ называет карты, файлы которых отстают.
5. **Persist:** `ProjectRepository.Delete` — записи проекта уходят из базы вместе с картами, журналами, ветками,
   метками, находками и папками.
6. **Return.**

## Called aggregate methods

- [`Project.Disconnect`](../Project.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | проекта нет на устройстве | 404 |
| `ErrBuiltInProject` | встроенный проект — «stit-core» или «Сеть клиник» — не отключают; код `PROJECT_BUILTIN` | 409 |
| `ErrFilesBehind` | файлы карт отстают от базы или их запись идёт — дописать файлы и повторить | 409 |

## Idempotency

- **Strategy:** natural — проекта уже нет
- **Duplicate outcome:** повтор после таймаута получает `ErrNotFound`: проект уже отключён

## Side effects beyond the aggregate

- Удаляет записи всех контекстов проекта — карты, журналы, ветки, метки, находки, папки — в одной транзакции с
  проектом. Исключение из «одна транзакция — один агрегат» обосновано: записи проекта без проекта не живут, а всё, что в
  них было, уже лежит в файлах стратегии — это проверено шагом Check.
- Файлы стратегии не меняются.
