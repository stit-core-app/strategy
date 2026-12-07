---
id: project.ReadLayerRecord
kind: use-case
context: project
name: ReadLayerRecord
status: stable
relations: [project.Project]
emits: []
consumes: []
---

# ReadLayerRecord

> Имя записи соседнего слоя по адресу связи: у связи элемента карты с сущностью другого метода или записью слоя
> стратегии кабинет показывает, что за запись на том конце. Сервис читает файлы соседнего слоя той же стратегии при
> каждом запросе, ничего о них не хранит и не пишет; нет файла или записи — «Запись не найдена». Обратная сторона связи
> и переход к карте соседнего метода приходят с переносом второго метода. Рубеж Б.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`GET /api/projects/{id}/layer-records`, адрес связи — параметром `ref`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Ref` | string | yes | адрес связи по канону слоёв: сущность метода `<код>:<вид>:<карта>/<id>` или запись слоя стратегии `<слой>:<вид>:<slug>` |

## Outputs

- **On success:** `LayerRecordDTO` — адрес, слой, вид записи и её имя из файла слоя
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | проект и путь к его папке | postgres | `—` | `—` |
| `StrategyFork` | запись соседнего слоя из файлов стратегии, только чтение | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.read-layer-record`] `` |

## Steps

1. **Validate inputs:** адрес — по канону слоёв → `ErrInvalidRef`; адрес Карты процесса-опыта не идёт сюда — свои
   карты кабинет берёт из базы (`xpm.GetMap`).
2. **Load:** `ProjectRepository.GetByID` → `ErrNotFound`.
3. **Read:** `StrategyFork.read-layer-record` — файл слоя по адресу и запись в нём; нет файла или записи →
   `ErrRecordNotFound`.
4. **Return DTO.**

## Called aggregate methods

- _нет_ — путь берётся из записи проекта, файл слоя читает клиент

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidRef` | адрес не по канону слоёв | 422 |
| `ErrNotFound` | нет проекта | 404 |
| `ErrRecordNotFound` | нет файла слоя или записи по адресу — кабинет пишет «Запись не найдена» | 404 |
| `ErrStrategyUnavailable` | папка проекта недоступна | 503 |

## Idempotency

- _N/A (read-only)_

## Side effects beyond the aggregate

- _нет_ — соседние слои пишут их скиллы и приложения, этот сервис их не меняет. У встроенного проекта соседних слоёв
  нет; на сервере в папке проекта лежит только то, что принёс агент, поэтому запись соседнего слоя там чаще не
  найдена.
