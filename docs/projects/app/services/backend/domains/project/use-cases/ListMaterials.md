---
id: project.ListMaterials
kind: use-case
context: project
name: ListMaterials
status: stable
relations: [project.Project]
emits: []
consumes: []
---

# ListMaterials

> Материалы заказчика — регламент, схема процесса, снимок экрана или формы, запись встречи, — на которых держатся
> факты карты и подготовки. Их реестр ведёт слой бизнеса стратегии, в кабинете их только читают: сервис читает реестр
> из папки проекта при каждом запросе и ничего о нём не хранит. На материал ссылаются адресом
> `business:material:<slug>` узлы карты и факты подготовки. Рубеж Б.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`GET /api/projects/{id}/materials`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Ref` | string | no | адрес одного материала `business:material:<slug>` |

## Outputs

- **On success:** `[]MaterialDTO` — адрес; что это и о чём; вид — `интервью` · `запись звонка` · `документ` ·
  `веб-страница` · `скриншот`; чей; когда создан; как называют место внутри — `страница` · `таймкод` · `цитата`;
  где лежит — ссылка или путь; статус записи. Реестра нет — пустой список; строки, которые не прочесть, названы
  предупреждениями
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | проект и путь к его папке | postgres | `—` | `—` |
| `StrategyFork` | реестр материалов слоя бизнеса из папки проекта | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.read-materials`] `` |

## Steps

1. **Validate inputs:** адрес материала — по канону слоёв → `ErrInvalidRef`.
2. **Load:** `ProjectRepository.GetByID` → `ErrNotFound`.
3. **Read:** `StrategyFork.read-materials` → строки реестра; строка, которую не прочесть, не отдаётся, а называется
   предупреждением; материала по адресу нет → `ErrNotFound`.
4. **Return DTO.**

## Called aggregate methods

- _нет_ — путь берётся из записи проекта, реестр читает клиент

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidRef` | адрес материала не по канону | 422 |
| `ErrNotFound` | нет проекта или материала по адресу | 404 |
| `ErrStrategyUnavailable` | папка проекта недоступна | 503 |

## Idempotency

- _N/A (read-only)_

## Side effects beyond the aggregate

- _нет_ — реестр пишет слой бизнеса стратегии своими скиллами, приложение его не меняет. У встроенного проекта
  материалов нет, на сервере реестр приносит агент (`exchange.UploadStrategyFiles`).
