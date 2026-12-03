---
id: xpm.ArchiveMap
kind: use-case
context: xpm
name: ArchiveMap
status: draft
relations: [xpm.Map]
emits: []
consumes: []
---

# ArchiveMap

> «Убрать карту в архив»: карта с подготовкой уходит из списка карт проекта, а из архива её можно вернуть. Архив
> живёт в файлах стратегии — карта в `docs/xpm/_archive/<карта>/`, подготовка в `state/xpm/_archive/<карта>/`, —
> поэтому на другом устройстве карта тоже в архиве. Место архива задаёт шаблон; до выпуска — архива карт нет:
> use-case в API нет ни у кабинета, ни у агента, у карточек карт нет меню «⋯». С выпуском шаблона он встаёт по шагам
> ниже.

## Actor

- **Role:** admin — человек в кабинете или агент по его просьбе
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/archive` — в архив и обратно), с выпуском шаблона

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Archived` | bool | yes | `true` — в архив, `false` — вернуть из архива |
| `SeenLoadStamp` | LoadStamp | yes | отметка загрузки, с которой видели карту |

## Outputs

- **On success:** `MapDTO` — карта в архиве или снова в списке карт проекта
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | ворота записи и отметка папки — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolderGate` | ворота записи: архив проекта, только чтение, вид устарел, файлы изменены или отстают | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `MapRepository` | карта и её место — в работе или в архиве | postgres | `—` | `—` |
| `MapFolders` | место папки карты; доступ папки архив не трогает | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `StrategyFork` | отметить карту в архиве в файлах стратегии и вернуть — по месту архива из шаблона | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.move-map-folder`] `` |

## Steps

1. **Validate inputs.**
2. **Gate:** `Transactor`; `MapFolderGate.Check(project, map, seen, forArchive)` — под замком папки; карта встроенного
   проекта → `ErrBuiltInProject`; карта только для чтения → `ErrReadOnlyMap`;
   файлы должны догнать базу: отставание → `ErrFilesBehind`, иначе в архив уйдут не все правки.
3. **Apply:** `Map.Archive` или `Map.Unarchive` → `ErrNothingToChange`, если карта уже там.
4. **Move:** `StrategyFork.move-map-folder` — карта с подготовкой и файлами общего контекста уходит в архив или
   обратно по месту архива из шаблона стратегии; папка недоступна → `ErrStrategyUnavailable`, транзакция
   откатывается.
5. **Persist:** `MapRepository.SetArchived` и `MapFolders.SetPlace` — новое место папки; её доступ не меняется.
6. **Return DTO.**

## Called aggregate methods

- [`Map.Archive`](../Map.md)
- [`Map.Unarchive`](../Map.md)

## Events emitted

- _нет_ — содержимое карты не меняется, журнал не растёт

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrReadOnlyMap` | карта только для чтения | 409 |
| `ErrBuiltInProject` | карта встроенного проекта — «stit-core» или «Сеть клиник» — в архив не уходит; код `PROJECT_BUILTIN` | 409 |
| `ErrFilesBehind` | файлы карты отстают от базы — дождаться записи | 409 |
| `ErrNothingToChange` | карта уже в архиве или уже в работе | 409 |
| `ErrProjectArchived` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` | ворота записи | 409 |
| `ErrStrategyUnavailable` | папка стратегии недоступна | 503 |

## Idempotency

- **Strategy:** natural — место карты задаёт `Archived`
- **Duplicate outcome:** повтор получает `ErrNothingToChange`: карта уже там

## Side effects beyond the aggregate

- Меняет место папки карты (`project.MapFolder`) в той же транзакции. Исключение из «одна транзакция — один агрегат»
  обосновано тем, что место карты и место её папки — одно решение. Карту в архиве ворота записи не пускают своей
  причиной — архивом; доступ папки он не трогает.
- Убирает карту в архив в стратегии заказчика и возвращает её. Где архив карт в слое и как его видят утилита и скилл
  слоя, задаёт шаблон стратегии; до его выпуска «Убрать карту в архив» нет ни в кабинете, ни у агента.
