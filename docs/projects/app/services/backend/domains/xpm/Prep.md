---
id: xpm.Prep
kind: aggregate
context: xpm
name: Prep
status: stable
relations: [xpm.Map]
emits: []
consumes: []
---

# Prep

> Подготовка к встрече по карте — рамка, люди, вопросы и план ближайшей встречи, одна на карту, — и учёт записей
> встреч. Её правят человек в кабинете и агент — правками журнала карты, — и скилл слоя файлами; приложение загружает
> её вместе с картой.

## Identity

- **ID type:** composite — `ProjectID` + адрес подготовки `xpm:prep:<карта>`
- **Mutable:** yes — правками журнала карты и загрузкой
- **Visibility:** published
- **Concurrency:** single-writer — пересобирают под замком журнала карты

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Ref` | ElementRef (`_shared`) | yes | адрес подготовки, вид `prep` |
| `Map` | ElementRef (`_shared`) | yes | карта подготовки |
| `Document` | PrepDocument | yes | содержимое `prep.yaml` по `prep.schema.json` слоя |
| `Status` | enum | yes | `собирается` · `готова` · `проведена` |
| `Transcripts` | TranscriptLog | no | учёт записей встреч — `transcripts.yaml` рядом |

### `Document`

- **Constraints:** валиден по схеме подготовки слоя
- **Default:** —
- **Source:** computed — правки журнала карты с адресом подготовки и отложенный перенос
- **Description:** рамка, участники, вопросы, план, факты о бизнесе. Своей версии у подготовки нет: её правки идут в
  журнал карты

### `Status`

- **Constraints:** поле `status.state` подготовки; нет поля — `собирается`; у `готова` и `проведена` есть время
- **Default:** `собирается`
- **Source:** derived
- **Description:** готовой подготовкой можно идти на встречу

### `Transcripts`

- **Constraints:** по схеме учёта записей встреч
- **Default:** —
- **Source:** input — загрузка файла
- **Description:** какие записи встреч разобраны и откуда пришли правки

## Methods

| name | brief |
|---|---|
| `Rebuild` | собрать подготовку из журнала и переноса, учёт записей — из файла |
| `PlanEdit` | добавить, изменить или убрать поле или запись подготовки |
| `PlanReady` | отметить подготовку готовой |
| `Validate` | проверить подготовку по схеме слоя |

### `Rebuild(changes []Change, deferred DeferredTransfer, transcripts TranscriptLog) (*Prep, error)`

- **params:** действующие правки журнала карты, отложенный перенос, учёт записей из файла последней загрузки
- **returns:** `*Prep`, пусто — подготовки нет, или `ErrInvalidPrep`
- **preconditions:** правки — журнала этой карты
- **postconditions:** подготовка валидна по схеме слоя; у `готова` и `проведена` есть участники и вопросы
- **events emitted:** _нет_

### `PlanEdit(action, field, value) (ChangeDraft, error)`

- **params:** `add` · `edit` · `remove` · `undo`; поле первого уровня по ключу схемы подготовки; значение по схеме
- **returns:** черновик правки с адресом `xpm:prep:<карта>` и полем или `ErrInvalidAction`
- **preconditions:** поле есть в схеме подготовки; у `undo` — своя правка человека, её поля не изменены позже
- **postconditions:** в `before` — значение, какое видел пишущий; подготовки не было — первая правка её заводит;
  после правки к следующей встрече подготовка снова `собирается`
- **events emitted:** _нет_ — правку публикует журнал

### `PlanReady() (ChangeDraft, error)`

- **params:** —
- **returns:** правка `ready` поля `status` подготовки или `ErrInvalidPrep`
- **preconditions:** в подготовке есть участники и вопросы; статус `собирается`
- **postconditions:** `status` — `готова` с временем
- **events emitted:** _нет_

### `Validate(schema LayerSchema) error`

- **params:** схема подготовки слоя из образа приложения
- **returns:** `ErrInvalidPrep`
- **preconditions:** —
- **postconditions:** подготовка валидна по схеме слоя
- **events emitted:** _нет_

## Invariants

1. **Подготовку правят только правками журнала карты.** У подготовки нет своего журнала и своей версии: её правки
   двигают версию карты, а столкновения и правки агента разбирают так же, как у карты. Гарантируется `PlanEdit`,
   `PlanReady` и `Validate` в транзакции записи.
2. **Подготовка грузится вместе с картой.** Гарантируется `exchange.LoadMapFolder`: папка карты — целиком или никак.
3. **Учёт записей — не элемент.** Адреса у него нет, в журнал правок он не идёт и версию не двигает.
4. **Одна подготовка на карту — к ближайшей встрече.** Подготовки на каждую встречу и удаления подготовки нет:
   прошлые подготовки — в истории git стратегии, перенос и отмена встречи — правкой подготовки. Гарантируется адресом
   `xpm:prep:<карта>` — он один у карты, как `prep.yaml` в ветке state карты у слоя КПО.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `Rebuild` | `собирается` · `готова` · `проведена` | файл подготовки есть | — |
| `собирается` | `Rebuild` | `готова` | в файле `status: готова` с временем | — |
| `собирается` | `PlanReady` (`EditPrep`) | `готова` | есть участники и вопросы | правка `ready` в журнал |
| `готова` | `PlanEdit` (`EditPrep`) | `собирается` | подготовку правят к следующей встрече | правка в журнал |
| `готова` | `Rebuild` | `проведена` | в файле `status: проведена` с временем | — |
| `готова` · `проведена` | `Rebuild` | `собирается` | подготовку правят к следующей встрече | — |
| любой | `Rebuild` — подготовки нет | ∅ | файла подготовки нет | — |

## Boundary

- **Внутри:** root entity `Prep`, VO `PrepDocument`, `TranscriptLog`
- **Снаружи (только по ID):** `xpm.Map`

## Contained Entities

- root: `Prep` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `PrepDocument`

- **Properties:** ключи и значения по `prep.schema.json` слоя
- **Invariants:** валиден по схеме слоя
- **Equality:** structural
- **Constructor:** `ParsePrepDocument(data) (PrepDocument, error)`

### `TranscriptLog`

- **Properties:** `xpm-transcripts: 1`, `map`, `transcripts[]` — `{source, state, places}`
- **Invariants:** по схеме учёта записей; место — номер правки или адрес элемента
- **Equality:** structural
- **Constructor:** `ParseTranscriptLog(data) (TranscriptLog, error)`

## Events

### Emits

- _нет_

### Consumes

- _нет_

## Relations

| target | cardinality | type | description |
|---|---|---|---|
| `xpm.Map` | 0..1 | reference (by ID) | карта подготовки |

## Use Cases

- [`EditPrep`](use-cases/EditPrep.md)
- [`RestoreMap`](use-cases/RestoreMap.md)
- `GetPrep` — чтение без бизнес-правил, строка в README контекста
