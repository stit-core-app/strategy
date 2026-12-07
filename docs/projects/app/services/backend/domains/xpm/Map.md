---
id: xpm.Map
kind: aggregate
context: xpm
name: Map
status: stable
relations: [journal.Journal, project.MapFolder]
emits: []
consumes: []
---

# Map

> Карта процесса-опыта: схема одного процесса в одной модальности — паспорт, дорожки участников, узлы, линии,
> подробности под точками, этапы, каналы, зоны, коридоры и легенда. В базе карта — итог правок её журнала.

## Identity

- **ID type:** composite — `ProjectID` + адрес карты `xpm:map:<карта>` (`<карта>` — папка в `docs/xpm/`)
- **Mutable:** yes — только через правки журнала, загрузку и перенос в архив
- **Visibility:** published
- **Concurrency:** single-writer — карту пересобирают под замком её журнала (`journal.Journal`)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Ref` | ElementRef (`_shared`) | yes | адрес карты, вид `map` |
| `Document` | MapDocument | yes | содержимое файла `map.yaml` по схеме слоя, `xpm: 4` |
| `Version` | int | yes | версия журнала, по которой собран документ |
| `Order` | ListOrder | yes | порядок списков без смыслового порядка — из файла последней загрузки |
| `Status` | enum | yes | `draft` · `stable` — статус карты из паспорта |
| `PendingDeletions` | []ElementRef | no | удалено агентом и ждёт подтверждения — элемент ещё в документе |
| `Archived` | bool | yes | карта в архиве проекта — по отметке архива в файлах карты; место отметки задаёт шаблон стратегии |

### `Document`

- **Constraints:** валиден по `map.schema.json` слоя; ссылки внутри карты целы (см. Invariants)
- **Default:** —
- **Source:** computed — сборка действующих правок журнала с отложенным переносом и `Order`
- **Description:** то, что лежит в `map.yaml`; координат и цветов в нём нет. Сохранённая сборка — кэш по версии

### `Version`

- **Constraints:** равна версии журнала карты на момент сборки
- **Default:** 0
- **Source:** derived
- **Description:** с ней приходит запись, по ней видно, что сборка устарела

### `Order`

- **Constraints:** id элементов каждого списка, кроме дорожек: их порядок смысловой и живёт в журнале
- **Default:** пусто
- **Source:** input — файл при загрузке; других способов изменить его нет
- **Description:** журнал этот порядок не хранит. Новые элементы встают в конец списка в порядке журнала — поэтому файл
  после записи и новая загрузка дают тот же порядок

### `Status`

- **Constraints:** поле `status` карты — слой держит его в паспорте
- **Default:** `draft`
- **Source:** derived
- **Description:** у устойчивой карты знаки и паспорт не правят

### `Archived`

- **Constraints:** совпадает с отметкой архива в файлах карты. Места архива в формате слоя КПО нет — его задаёт
  шаблон стратегии, например статусом «в архиве» в файле карты; до выпуска шаблона поле всегда `false`
- **Default:** `false`
- **Source:** input — меняют `Archive` и `Unarchive`; при загрузке — из файлов карты по формату слоя
- **Description:** карту в архиве не правят и не показывают в списке карт проекта; вернуть её можно

### `PendingDeletions`

- **Constraints:** адреса элементов из неразобранных правок агента с операцией `удаление`
- **Default:** пусто
- **Source:** derived — из неразобранных правок журнала
- **Description:** на карте видны удалёнными, в файле остаются

## Methods

| name | brief |
|---|---|
| `NewMap` | завести новую карту по паспорту и первому участнику |
| `Rebuild` | собрать карту из правок журнала, переноса и порядка |
| `Validate` | проверить документ по схеме и ссылкам |
| `PlanAdd` | добавить дорожку, этап, канал, узел, зону или коридор |
| `PlanEdit` | изменить поле элемента или карты — в том числе линии и легенду |
| `PlanRemove` | удалить элемент, узел — вместе с его линиями |
| `PlanConnect` | соединить два узла линией |
| `PlanMove` | перенести узел на другую дорожку или в другой столбец, переставить дорожку |
| `PlanRelate` | добавить, изменить или снять связь с методом |
| `PlanUndo` | отменить свою правку |
| `PlanStatus` | сделать устойчивой или вернуть в работу |
| `Archive` | убрать карту в архив проекта |
| `Unarchive` | вернуть карту из архива |

### `NewMap(address, passport, actor) (*Map, ChangeDraft, error)`

- **params:** адрес карты, паспорт по схеме слоя, первый участник процесса
- **returns:** карта и черновик первой правки `add` — карта целиком в `after` — или `ErrInvalidMap`
- **preconditions:** адрес свободен в базе и в файлах проекта — проверяет use-case; паспорт по схеме слоя
- **postconditions:** документ валиден по схеме слоя: паспорт со статусом `draft`, одна дорожка; `Version = 0` до
  записи правки
- **events emitted:** _нет_ — правку публикует журнал

### `Rebuild(changes []Change, deferred DeferredTransfer, order ListOrder) (*Map, error)`

- **params:** действующие правки журнала по порядку на нужную версию, отложенный перенос, порядок из файла
- **returns:** собранная карта или `ErrInvalidMap`
- **preconditions:** правки — журнала этой карты
- **postconditions:** документ — итог; дорожки — в порядке перестановок, остальные списки — по `Order`, новое в конце;
  `Version` — версия, на которую собирали
- **events emitted:** _нет_

### `Validate(schema LayerSchema) error`

- **params:** схема слоя из образа приложения — та же, по которой утилита проверяет файлы
- **returns:** `ErrInvalidMap` или `ErrBrokenReference` — с адресами, кто ссылается
- **preconditions:** —
- **postconditions:** состояние не меняется
- **events emitted:** _нет_

### `PlanAdd(kind, value) (ChangeDraft, error)`

- **params:** вид элемента с адресом — `lane` · `stage` · `channel` · `point` · `trigger` · `event` · `zone` ·
  `corridor` — и сущность по схеме
- **returns:** правка `add` с операцией `добавление` или sentinel
- **preconditions:** карта не устойчивая; id нового элемента не занят и не был у удалённого в журнале
- **postconditions:** элемент в конце своего списка
- **events emitted:** _нет_ — правку пишет журнал

### `PlanEdit(ref, field, value) (ChangeDraft, error)`

- **params:** адрес, поле первого уровня по ключу схемы, новое значение или пусто
- **returns:** правка `edit` или sentinel
- **preconditions:** карта не устойчивая; поле не `id` и не `type` узла: от вида узла зависит адрес
- **postconditions:** `before` — значение в карте, которую видел пишущий, `after` — новое; поле было пустым —
  `добавление`, очистили — `удаление`, иначе `изменение`. Линии — поле `links` карты целиком, легенда — поле `legend`
- **events emitted:** _нет_

### `PlanRemove(ref) (ChangeDraft, error)`

- **params:** адрес элемента
- **returns:** правка `remove`, `ErrBrokenReference` — с адресами, кто ссылается — или другой sentinel
- **preconditions:** карта не устойчивая; на элемент не ссылаются этап, зона, коридор, ветка триггера, веха, знак,
  прикреплённый к узлу, дорожка или ряд с узлами, канал узла, линии или ряда
- **postconditions:** `удаление` элемента; у узла с линиями ещё правка поля `links` карты — список без его линий
- **events emitted:** _нет_

### `PlanConnect(from, to, link) (ChangeDraft, error)`

- **params:** узлы и линия по схеме
- **returns:** правка `connect` поля `links` карты или sentinel
- **preconditions:** карта не устойчивая; узлы существуют и разные; между парой узлов линии ещё нет
- **postconditions:** линия в конце списка; `before` и `after` — список линий целиком: своего адреса у линии нет
- **events emitted:** _нет_

### `PlanMove(ref, target) (ChangeDraft, error)`

- **params:** узел и дорожка, ряд или столбец; либо дорожка и сосед слева
- **returns:** правка `move` — поля `lane`, `row`, `at` узла или `перестановка` дорожки — или sentinel
- **preconditions:** карта не устойчивая; дорожка и ряд существуют
- **postconditions:** линии идут за узлом; порядок дорожек меняет только перестановка, порядок рядов — поле `rows`
- **events emitted:** _нет_

### `PlanRelate(ref, refs) (ChangeDraft, error)`

- **params:** карта, дорожка, канал, узел или участник совместной точки; новый список связей
- **returns:** правка `relate` поля `refs` или sentinel
- **preconditions:** карта не устойчивая; род связи — из закрытого списка канона; адрес — по форме канона
- **postconditions:** у связи агента пояснение — `допущение`; пояснения может не быть: на встрече связь ставят сразу,
  пояснение дописывают после
- **events emitted:** _нет_

### `PlanUndo(change Change) (ChangeDraft, error)`

- **params:** своя правка человека или свой разбор (`confirm`, `reject`)
- **returns:** правка `undo` с обратными элементами или sentinel: `ErrElementChanged` — элементы изменены позже,
  `ErrUndoUnavailable` — правка не последняя своя
- **preconditions:** карта не устойчивая; правка человека или его разбор, не перенос, последняя его правка на карте; её
  элементы не изменены позже — по всему журналу до текущей версии, а не до вида пишущего: отмена из устаревшего вида
  столкновением не ложится
- **postconditions:** элементы вернулись к `before` отменённой правки; удалённый элемент — с прежним id. Отменённый
  разбор — `отклонено`, разобранная правка снова неразобранная: прежний статус, `decided` уходит (экран `spisok-pravok`,
  «Отменить последний ответ»)
- **events emitted:** _нет_

### `PlanStatus(to, guards) (ChangeDraft, error)`

- **params:** `stable` или `draft`; число открытых меток, ошибок проверки слоя и неразобранных правок
- **returns:** правка `promote` или `reopen` поля `status` карты или `ErrOpenMarks` · `ErrCheckErrors` ·
  `ErrPendingChanges`
- **preconditions:** статус другой
- **postconditions:** у `stable` всех трёх чисел — ноль; `before` и `after` — прежний и новый статус
- **events emitted:** _нет_

### `Archive() error`

- **params:** —
- **returns:** `ErrNothingToChange`, если карта уже в архиве
- **preconditions:** файлы карты догнали базу — проверяет use-case
- **postconditions:** `Archived = true`; документ и журнал не меняются
- **events emitted:** _нет_

### `Unarchive() error`

- **params:** —
- **returns:** `ErrNothingToChange`, если карта не в архиве
- **preconditions:** `Archived = true`
- **postconditions:** `Archived = false`
- **events emitted:** _нет_

## Invariants

1. **Документ валиден по схеме слоя после каждой правки.** Правка, после которой карта невалидна, не
   сохраняется. Схема — из образа приложения, та же, по которой утилита проверяет файлы; новые правила приходят только
   с новым образом. Гарантируется `Validate` в транзакции записи.
2. **Ссылки внутри карты целы.** Узел — на дорожку и её ряд; линия, этап, зона, коридор, ветка триггера, веха и
   прикреплённый знак — на существующие узлы, коридор — на события; канал узла, линии и ряда — на канал карты. Битая
   ссылка — ошибка утилиты слоя, и такую карту не загрузить на другом компьютере. Элемент, на который ссылаются, не
   удаляют: ответ называет, кто ссылается. Гарантируется `PlanRemove` и `Validate`.
3. **Id части не меняется и не переиспользуется, вид узла не меняется.** Адрес части — её вид и id. Номер точки
   постоянный; новая точка — новый номер, вставка между соседями — номер вида `2.1`. Гарантируется `PlanAdd`,
   `PlanEdit`.
4. **Между парой узлов — одна линия; удалённый узел уходит вместе со своими линиями.** Гарантируется `PlanConnect` и
   `PlanRemove`.
5. **Порядок дорожек меняет только перестановка.** Порядок рядов — часть значения `rows`, порядок остальных списков —
   `Order`. Гарантируется `PlanMove` и `Rebuild`.
6. **У устойчивой карты знаки и паспорт не правят** — только возврат в работу; комментарии, ответы на находки и
   метки остаются. Гарантируется методами `Plan…`.
7. **Карта — итог журнала.** Не действуют столкновение, отклонённая правка и неподтверждённое удаление агента: карта
   такая, будто отклонённой правки не было. Гарантируется `Rebuild`.
8. **Удаление агента видно на карте, но элемент остаётся в документе и в файле до подтверждения.** Гарантируется
   `Rebuild` и `PendingDeletions`.
9. **Координат и цветов в документе нет.** Раскладку строит кабинет, ручная поправка — поле `at` узла. Гарантируется
   схемой слоя.
10. **Карту в архиве не правят.** Правки, комментарии, метки и ответы на находки идут только в карту в работе; её
    возвращают из архива. Гарантируется воротами записи `project.CheckMapFolder`: архив — их отдельная причина,
    доступ папки карты он не трогает.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `Rebuild` после загрузки | `draft` · `stable` | файлы прошли проверки слоя | — |
| ∅ | `NewMap` (`CreateMap`) | `draft` | адрес свободен | первая правка `add` в журнал |
| `draft` | `PlanStatus(stable)` | `stable` | нет открытых меток, ошибок проверки слоя и неразобранных правок | правка `promote` в журнал |
| `stable` | `PlanStatus(draft)` | `draft` | — | правка `reopen` в журнал |

Терминальных состояний нет: устойчивую карту возвращают в работу, когда её дополняют. Архив — отдельная отметка
карты (`Archived`): `Archive` и `Unarchive` статус работы с картой не меняют, а как отметка лежит в файлах, задаёт
шаблон стратегии.

## Boundary

- **Внутри:** root entity `Map`, VO `MapDocument` и его части, `ListOrder`
- **Снаружи (только по ID):** `journal.Journal` — по адресу карты; `project.MapFolder` — доступ и файлы

## Contained Entities

- root: `Map` (этот файл)
- части документа — значения `MapDocument`; своих репозиториев и идентичности вне карты у них нет: адрес части — адрес
  карты, вид и id части

## Spanning Invariants

- Ссылки частей друг на друга (Invariants 2, 4) держит весь документ: проверка идёт по документу целиком после правки.

## Value Objects

### `MapDocument`

- **Properties:** `xpm: 4`, `map` (паспорт), `lanes`, `stages`, `channels`, `nodes`, `links`, `zones`, `corridors`,
  `legend` — ключи и значения по `map.schema.json` слоя
- **Invariants:** валиден по схеме слоя; значения закрытых списков — словами автора метода
- **Equality:** structural
- **Constructor:** `ParseMapDocument(data) (MapDocument, error)` — из данных файла; `Encode(order ListOrder)` — байты
  файла в постоянном порядке по схеме

### `ListOrder`

- **Properties:** список → id его элементов по порядку: `stages`, `channels`, `nodes`, `zones`, `corridors`
- **Invariants:** id в списке не повторяются; id удалённого элемента порядок соседей не меняет
- **Equality:** structural
- **Constructor:** `NewListOrder(doc MapDocument) ListOrder`

### `PartAddress`

- **Properties:** вид — `map` · `lane` · `stage` · `point` · `trigger` · `event` · `channel` · `zone` · `corridor` ·
  `prep`; id части
- **Invariants:** у линий и легенды своего адреса нет: они поля `links` и `legend` карты, как и паспорт; находка о
  линии лежит у узла, из которого линия выходит
- **Equality:** by value
- **Constructor:** `NewPartAddress(map, kind, id string) (ElementRef, error)`

## Events

### Emits

- _нет на старте_ — правки публикует журнал

### Consumes

- _нет_

## Relations

| target | cardinality | type | description |
|---|---|---|---|
| `journal.Journal` | 1..1 | uses (через port) | журнал карты — источник её состояния |
| `project.MapFolder` | 1..1 | reference (by ID) | папка карты: доступ и файлы |

## Use Cases

- [`GetMap`](use-cases/GetMap.md)
- [`CreateMap`](use-cases/CreateMap.md)
- [`EditMap`](use-cases/EditMap.md)
- [`ArchiveMap`](use-cases/ArchiveMap.md)
- [`ResolveMapChange`](use-cases/ResolveMapChange.md)
- [`ChangeMapStatus`](use-cases/ChangeMapStatus.md)
- [`RestoreMap`](use-cases/RestoreMap.md)
