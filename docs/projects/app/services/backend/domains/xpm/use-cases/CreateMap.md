---
id: xpm.CreateMap
kind: use-case
context: xpm
name: CreateMap
status: stable
relations: [xpm.Map]
emits: []
consumes: []
---

# CreateMap

> «Добавить карту»: человек или агент заводит карту одного процесса в одной модальности — называет процесс,
> модальность, первого участника, цель картирования и границу. Так же заводят вторую модальность процесса и подробную
> карту точки. Карта ложится в журнал первой правкой, файлы пишет тот же шаг, что после любой правки. Подробную карту
> точки связывают второй записью: после `CreateMap` кабинет правит карту точки — поле `map` у точки той карты
> (`EditMap`, у той карты свои ворота). Окно предлагает только точки карт, которые можно править: черновик в работе,
> открытый для записи. Рубеж Б.

## Actor

- **Role:** admin — человек в кабинете или агент
- **Channel:** HTTP API (`POST /api/projects/{id}/maps`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Name` | string | yes | название процесса — из него приложение выводит адрес карты |
| `Modality` | enum | yes | `как есть` · `как будет` · `гибрид` — по схеме слоя |
| `Actor` | string | no | первый участник процесса — первая дорожка карты; нет — «Потребитель», как у `xpm.py new` |
| `Passport` | json | no | остальные поля паспорта по схеме слоя: цель, граница, парная карта другой модальности |
| `RequestID` | UUID | yes | ключ запроса от клиента: повтор несёт тот же ключ |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |

## Outputs

- **On success:** `MapDTO` — адрес новой карты, версия `1`, состояние файлов «файлы отстают» до записи
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | папка карты, первая правка журнала и проверка итога — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolders` | проект в работе; адреса карт проекта в базе; завести папку новой карты | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `StrategyFork` | адреса карт, которые уже есть в файлах форка, — новый адрес с ними не совпадает | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.list-maps`] `` |
| `SignatureReader` | подпись человека | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `MapJournal` | завести журнал карты и записать первую правку | адаптер в `module/adapters.go` поверх `journal.Trusted` | `—` | `—` |
| `LayerSchema` | схема слоя для проверки документа | адаптер `infra/schema`: схема из образа приложения | `—` | `—` |
| `MapRepository` | сохранить сборку новой карты | postgres | `—` | `—` |

## Steps

1. **Validate inputs:** поля паспорта по схеме слоя → `ErrInvalidMap`; `MapJournal.FindRequest(RequestID)` — запрос уже
   записан: вернуть ту же карту. До выпуска правок агента автор `агент` → `ErrAgentEditsDisabled`.
2. **Sign:** агент — `агент`; человек — `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Address:** `StrategyFork.list-maps` и `MapFolders.ListMaps` — занятые адреса; адрес выводится из названия
   транслитом в kebab-case, при совпадении — с суффиксом `-2`, `-3`.
4. **Construct:** `Map.NewMap(address, passport, actor)` → документ по схеме слоя и черновик первой правки `add` —
   карта целиком в `after`.
5. **Persist:** `Transactor`: `MapFolders.Create` — проект в работе, иначе `ErrProjectArchived`; папка с доступом
   «правится»; `MapJournal.Record` — правка `1`; outbox — в той же транзакции.
6. **Check:** `Map.Validate(LayerSchema)` — итог невалиден: транзакция откатывается целиком.
7. **Persist cache:** `MapRepository.SaveBuild`.
8. **Return DTO.**

## Called aggregate methods

- [`Map.NewMap`](../Map.md)
- [`Map.Validate`](../Map.md)

## Events emitted

- _нет_ — `journal.ChangeRecorded` публикует журнал на шаге Persist, по нему воркер `map-files-writer` пишет файлы
  карты

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidMap` | паспорт не по схеме слоя или из названия не выходит адрес | 422 |
| `ErrAgentEditsDisabled` | до выпуска правок агента карту через API от агента не заводят | 403 |
| `ErrSignatureMissing` | у человека нет подписи | 409 |
| `ErrProjectArchived` | проект в архиве; код `EXCHANGE_PROJECT_ARCHIVED` | 409 |
| `ErrStrategyUnavailable` | папка стратегии недоступна — занятые адреса не проверить | 503 |

## Idempotency

- **Strategy:** key-based — `RequestID`
- **Duplicate outcome:** та же карта и тот же адрес, вторая карта не заводится

## Side effects beyond the aggregate

- Заводит папку карты (`project.MapFolder`) и журнал карты (`journal.Journal`) с первой правкой в одной транзакции:
  карта без папки и журнала не живёт, а запись файлов узнаёт отставание по счётчику папки. Исключение из «одна
  транзакция — один агрегат» обосновано так же, как у `EditMap`.
- Файлы новой карты в стратегии пишет воркер `map-files-writer` — тем же путём, что после правки.
- Связь с точкой другой карты — отдельная запись в её журнал. Не прошла она — новая карта остаётся записанной, а кабинет
  на её холсте предлагает повторить связь.
