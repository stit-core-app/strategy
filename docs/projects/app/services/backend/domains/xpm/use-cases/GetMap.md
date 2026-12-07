---
id: xpm.GetMap
kind: use-case
context: xpm
name: GetMap
status: stable
relations: [xpm.Map]
emits: []
consumes: []
---

# GetMap

> Кабинет или агент получает карту в форме схемы слоя — с версией и отметкой загрузки, с которыми потом пишут,
> доступом и состоянием файлов. Выпуск 0.1, вместе со столкновениями и элементами, которые они заняли; правки агента,
> которые ждут разбора, — 0.2.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`GET /api/projects/{id}/maps/{map}`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |

## Outputs

- **On success:** `MapDTO` — документ по схеме слоя, `version`, `loadStamp`, статус карты, доступ и причина
  «только чтение», состояние файлов, столкновения — с пришедшим значением, действующее стоит в документе — и занятые
  элементы; с выпуска 0.2 — правки агента, которые ждут разбора, и удалённое агентом
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `MapRepository` | сохранённая сборка карты по версии | postgres | `—` | `—` |
| `MapJournal` | действующие и неразобранные правки, версия | адаптер в `module/adapters.go` поверх `journal.Trusted` | `—` | `—` |
| `MapFolderReader` | доступ, отметка загрузки, состояние файлов | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |

## Steps

1. **Load:** `MapFolderReader.Get` → `ErrNotFound`; `MapJournal.Head` — версия и отложенный перенос.
2. **Load:** `MapRepository.Get` — порядок списков и сборка; сборка отстала — `MapJournal.Effective` и `Map.Rebuild`,
   затем `MapRepository.SaveBuild` как кэш.
3. **Return DTO:** документ и версия; удалённое агентом помечено, в документе остаётся.

## Called aggregate methods

- [`Map.Rebuild`](../Map.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет проекта или карты | 404 |
| `ErrInvalidMap` | журнал не собирается в валидную карту | 500 |

## Idempotency

- _N/A (read-only)_

## Side effects beyond the aggregate

- Сохранённая сборка карты обновляется как кэш по версии журнала; её потеря ничего не меняет.
