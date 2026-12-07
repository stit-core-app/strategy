---
id: exchange.LoadPlan
kind: aggregate
context: exchange
name: LoadPlan
status: stable
relations: [journal.Journal, project.MapFolder]
emits: []
consumes: []
---

# LoadPlan

> Что можно сделать с файлами карты, которые изменились мимо приложения: загрузить, перезаписать, то и другое или
> ничего, — и что при этом изменится, первым — что пропадёт. План считают заново при каждом показе; подтверждают тот,
> что видели.

## Identity

- **ID type:** отпечатки файлов папки, по которым план посчитан
- **Mutable:** no
- **Visibility:** published
- **Concurrency:** N/A

## Properties

| name | type | required | brief |
|---|---|---|---|
| `Map` | ElementRef (`_shared`) | yes | адрес карты |
| `Files` | []FileFingerprint (`project`) | yes | отпечатки файлов, по которым посчитан план |
| `Case` | enum | yes | `без изменений` · `новая карта` · `загрузить` · `перезаписать` · `загрузить или перезаписать` · `журналы разошлись` · `нет файлов` |
| `Stop` | LoadStop | no | почему загрузить нельзя, хотя журналы позволяют |
| `Journal` | []Change | no | журнал файлов — таким станет журнал базы |
| `ChangedInside` | []int | no | номера правок, которые на другом компьютере дописали или разобрали |
| `Transfer` | DeferredTransfer | no | перенос — чем файлы отличаются от итога журнала |
| `Losses` | []ElementRef | no | что пропадёт, даже внутри правки, — показывают первым |
| `Outside` | []string | no | что не войдёт в перенос: порядок вне смыслового, комментарии, метки, находки, учёт записей |
| `Divergence` | DivergenceReport | no | чем разошлись журналы |

### `Case`

- **Constraints:** одно из семи значений
- **Default:** —
- **Source:** computed
- **Description:** что можно сделать с папкой

### `ChangedInside`

- **Constraints:** только правки, которые есть и в базе, и в файлах
- **Default:** пусто
- **Source:** computed
- **Description:** загрузку не останавливают, но видны до подтверждения

## Methods

| name | brief |
|---|---|
| `Plan` | посчитать план по файлам и базе |
| `Transfer` | посчитать перенос наименьшим числом перестановок |
| `CanOverwrite` | можно ли перезаписать файлы |

### `Plan(files, base) (*LoadPlan, error)`

- **params:** разобранные файлы папки, журнал и карта базы
- **returns:** план
- **preconditions:** файлы прошли проверки слоя без ошибок; у случая `нет файлов` проверять нечего
- **postconditions:** случай назван; у остановки — место и оба значения
- **events emitted:** _нет_

### `Transfer(effective, files) DeferredTransfer`

- **params:** действующие правки журнала файлов, карта и подготовка из файлов
- **returns:** записи переноса: удаления, добавления в порядке файла, изменения полей, перестановки
- **preconditions:** —
- **postconditions:** на месте остаются элементы наибольшей общей подпоследовательности порядка по журналу и порядка
  файла, из равных — где меньше новых элементов, затем — где раньше стоят элементы файла; остальные переставлены
  сверху вниз по файлу, сосед слева — из файла; вложенный элемент со своим адресом считают отдельно от внешнего
- **events emitted:** _нет_

### `CanOverwrite(fileJournal, baseJournal []Change) bool`

- **params:** журнал из файла и журнал базы
- **returns:** `true`, когда все правки файла есть в базе; файлов нет — тоже `true`
- **preconditions:** журнал файла разобран; проверки слоя не нужны — файлы заменят
- **postconditions:** состояние не меняется
- **events emitted:** _нет_

## Invariants

1. **Повторная загрузка тех же файлов ничего не меняет.** Случай — `без изменений`. Гарантируется `Plan`.
2. **Загрузить можно, когда все правки базы есть в файлах в том же порядке.** Правку узнают по `at`, `by` и `action`,
   одинаковые — по порядку; переносы не сверяют. Гарантируется `Plan`.
3. **Перезаписать можно, когда все правки файлов есть в базе.** Иначе перезапись стёрла бы чужие правки. Можно и то и
   другое — выбирает человек. Гарантируется `Plan`.
4. **Журналы разошлись — ничего не меняется.** Отчёт называет первую правку базы, которой нет в файлах, и правки
   файлов после последней общей; дальше — слияние агентом. Гарантируется `Plan`.
5. **Карта в базе, а файлов нет — решает человек:** записать их снова или убрать карту из базы. Гарантируется `Plan`:
   случай `нет файлов` сам ничего не меняет.
6. **Мимо журнала изменён элемент неразобранной правки — загрузка останавливается и показывает оба значения.**
   Гарантируется `Plan`.
7. **В списке с неразобранной перестановкой перенос двигает не только новые элементы — загрузка останавливается.**
   Новый элемент не в конце загрузку не останавливает. Гарантируется `Plan`.
8. **Перенос на всех устройствах один и тот же.** Считается от действующих правок и файлов, прошлая база не нужна.
   Гарантируется `Transfer`.
9. **Подтверждают тот план, что видели.** Файлы изменились после показа — показ повторяется. Гарантируется
   `exchange.LoadMapFolder` и `exchange.OverwriteMapFiles` по `Files`.

## Lifecycle

- _Lifecycle: N/A (stateless aggregate — план считается заново при каждом показе)._

## Boundary

- **Внутри:** root entity `LoadPlan`, VO `LoadStop`, `DivergenceReport`
- **Снаружи (только по ID):** журнал и папка карты — по адресу

## Contained Entities

- root: `LoadPlan` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `LoadStop`

- **Properties:** `kind: по элементу | по списку`, `ref: ElementRef`, `journal: Value` — значение или порядок по
  журналу, `file: Value` — по файлу
- **Invariants:** место остановки названо
- **Equality:** structural
- **Constructor:** `NewLoadStop(kind string, ref ElementRef, journal, file Value) (LoadStop, error)`

### `DivergenceReport`

- **Properties:** `firstOwn: int` — первая правка базы, которой нет в файлах; `theirs: []int` — правки файлов после
  последней общей
- **Invariants:** `firstOwn` — номер в журнале базы, `theirs` — номера в журнале файлов
- **Equality:** structural
- **Constructor:** `NewDivergenceReport(firstOwn int, theirs []int) (DivergenceReport, error)`

## Events

### Emits

- _нет_

### Consumes

- _нет_

## Relations

| target | cardinality | type | description |
|---|---|---|---|
| `journal.Journal` | 1..1 | uses (через port) | журнал базы для сравнения |
| `project.MapFolder` | 1..1 | uses (через port) | отпечатки и отметка загрузки |

## Use Cases

- [`LoadMapFolder`](use-cases/LoadMapFolder.md)
- [`OverwriteMapFiles`](use-cases/OverwriteMapFiles.md)
