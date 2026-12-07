---
id: project.MapFolder
kind: aggregate
context: project
name: MapFolder
status: stable
relations: [project.Project]
emits: []
consumes: []
---

# MapFolder

> Папка одной карты в стратегии: её доступ, какие файлы приложение записало или загрузило последними и отстают ли они
> от базы. По ней перед любой записью видно, не изменились ли файлы мимо приложения и не устарел ли вид у пишущего.

## Identity

- **ID type:** composite — `ProjectID` + адрес карты (`xpm:map:<карта>`)
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** pessimistic-lock — запись в карту, загрузка и отметки записи файлов идут под замком строки папки
  (`FOR UPDATE`)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Map` | ElementRef (`_shared`) | yes | адрес карты целиком, вид `map` |
| `Paths` | FolderPaths | yes | где файлы карты в папке проекта: папка слоя и место подготовки |
| `Access` | enum | yes | `правится` · `только чтение` |
| `ReadOnlyReason` | string | no | почему только чтение — словами для человека |
| `Files` | []FileFingerprint | yes | отпечатки файлов, записанных или загруженных последними; отсутствие файла — тоже отпечаток |
| `Writing` | []FileFingerprint | no | отпечатки файлов, запись которых начата и ещё не отмечена |
| `Revision` | int | yes | счётчик записей в карту в базе: правки, комментарии, метки, находки |
| `WrittenRevision` | int | yes | при каком `Revision` файлы собраны для последней записи или загружены |
| `LoadStamp` | LoadStamp | no | отметка последней загрузки, которая что-то изменила: кто и когда |
| `WrittenAt` | timestamp | no | когда приложение последний раз записало файлы |
| `Sync` | enum | yes | `в порядке` · `файлы отстают` · `файлы изменены` · `нет файлов` |

### `Paths`

- **Constraints:** пути внутри папки проекта: форка, а у встроенного проекта — его папки в папке данных приложения.
  Папка слоя — `docs/xpm/<карта>/`; подготовка и учёт записей встреч — в ветке
  state `.claude/skills/entrypoint/state/xpm/<карта>/`, у встроенного проекта — рядом с картой
- **Default:** —
- **Source:** derived — из метода, адреса карты и происхождения проекта
- **Description:** какие файлы входят в карту: файл слоя, файлы общего контекста, подготовка и учёт записей встреч

### `Access`

- **Constraints:** одно из двух значений; `только чтение` — у карты, которую опись встроенного проекта отдаёт только
  для чтения. Опись — `manifest.json` в образе: `slug`, доступ `access` (`editable` · `read-only`) и карта по
  умолчанию `default`; у «stit-core» и «Сеть клиник» все карты — `editable`
- **Default:** `правится`
- **Source:** system — задаётся один раз, при заведении папки (`NewMapFolder`: `правится` или `только чтение` из
  описи), и не меняется. Архив — отдельная причина ворот записи (проект в архиве — `ErrProjectArchived`), доступ папки
  он не трогает. Проверка записи доступ тоже не меняет: папка, закрытая для записи, — отставание файлов, а не «только
  чтение»
- **Description:** карту «только чтение» не правят: запись получает 409 `EXCHANGE_MAP_READ_ONLY`

### `ReadOnlyReason`

- **Constraints:** есть ровно при `Access = только чтение`
- **Default:** —
- **Source:** system
- **Description:** причина словами, которую видит человек; агенту её отдаёт поле `read_only_reason`

### `Files`

- **Constraints:** по записи на каждый файл карты, кроме читаемого `.md`
- **Default:** пусто
- **Source:** system
- **Description:** с чем сверять диск перед записью

### `Writing`

- **Constraints:** есть только от начала записи файлов до её отметки
- **Default:** пусто
- **Source:** system
- **Description:** пока запись не отмечена, файл совпадает и с прежним отпечатком, и с новым: сбой между записью и
  отметкой не выглядит чужим изменением

### `Revision`

- **Constraints:** растёт на 1 с каждой записью в карту, в одной транзакции с ней
- **Default:** 0
- **Source:** system
- **Description:** по нему видно, что файлы отстают, даже после сбоя; версия карты — другое: комментарии её не двигают

### `WrittenRevision`

- **Constraints:** не больше `Revision`
- **Default:** 0
- **Source:** system
- **Description:** меньше `Revision` — в базе есть записи, которых нет в файлах

### `LoadStamp`

- **Constraints:** меняется только загрузкой, которая что-то изменила
- **Default:** —
- **Source:** system
- **Description:** вид карты, открытый до этой загрузки, устарел

### `WrittenAt`

- **Constraints:** время по часам приложения
- **Default:** —
- **Source:** system
- **Description:** когда файлы карты в последний раз записаны

### `Sync`

- **Constraints:** одно из четырёх значений
- **Default:** `в порядке`
- **Source:** computed — по сверке диска и счётчикам
- **Description:** состояние файлов карты для кабинета и агента

## Methods

| name | brief |
|---|---|
| `NewMapFolder` | завести папку карты при первой загрузке или для новой карты |
| `Compare` | сверить отпечатки диска с записанными |
| `NoteDisk` | отметить итог сверки |
| `GateWrite` | решить, можно ли записать в карту, и двинуть счётчик |
| `BeginWrite` | отметить начало записи файлов |
| `RecordWritten` | отметить конец записи файлов |
| `RecordLoaded` | запомнить загруженные файлы |
| `AllowOverwrite` | принять решение человека перезаписать файлы |
| `SetPlace` | отметить папку карты в архиве или вернуть — по месту архива из шаблона стратегии |
| `Pristine` | нетронута ли карта после загрузки — по нему новый образ встроенного проекта берёт карту заново или убирает лишнюю |

### `NewMapFolder(project, map, paths, access, reason) (*MapFolder, error)`

- **params:** проект, адрес карты, пути, доступ и причина
- **returns:** `*MapFolder` или `ErrInvalidMapFolder`
- **preconditions:** адрес — вид `map`; причина есть ровно при `только чтение`
- **postconditions:** `Sync = в порядке`, `Files` пусто, счётчики — 0
- **events emitted:** _нет_

### `Compare(actual []FileFingerprint) CompareResult`

- **params:** отпечатки файлов на диске сейчас
- **returns:** `совпадают` · `изменены` (какие файлы) · `нет файлов`
- **preconditions:** —
- **postconditions:** состояние не меняется; файл совпадает с отпечатком из `Files` или, пока идёт запись, из `Writing`
- **events emitted:** _нет_

### `NoteDisk(result CompareResult) error`

- **params:** итог сверки
- **returns:** —
- **preconditions:** —
- **postconditions:** `изменены` — `Sync = файлы изменены`; `нет файлов` — `Sync = нет файлов`; `совпадают` — `файлы
  отстают`, если `WrittenRevision < Revision`, иначе `в порядке`
- **events emitted:** _нет_

### `GateWrite(projectWritable bool, seen LoadStamp, actual []FileFingerprint) error`

- **params:** можно ли писать в проект, отметка загрузки, с которой человек или агент видел карту, отпечатки диска;
  форк не читается — до ворот запись не доходит (`ErrStrategyUnavailable` у `CheckMapFolder`)
- **returns:** `ErrProjectArchived` · `ErrReadOnlyMap` · `ErrStaleView` · `ErrFilesChanged` · `ErrFilesMissing` или `nil`
- **preconditions:** строка папки под замком
- **postconditions:** без ошибки — `Revision` больше на 1; с ошибкой ничего не изменилось
- **events emitted:** _нет_

### `BeginWrite(files []FileFingerprint, revision int) error`

- **params:** отпечатки файлов, которые будут записаны, и `Revision`, по которому их собрали
- **returns:** `ErrFilesChanged`, если диск не совпал
- **preconditions:** диск совпадает с `Files` или с прежней начатой записью; `revision` не меньше `WrittenRevision`
- **postconditions:** `Writing` новые; после сбоя повтор начинает запись заново
- **events emitted:** _нет_

### `RecordWritten(revision int, at time) error`

- **params:** `Revision` начатой записи, время
- **returns:** —
- **preconditions:** запись начата с этим `revision`
- **postconditions:** `Files = Writing`, `Writing` пусто, `WrittenRevision = revision`, `WrittenAt = at`; `Sync` — по
  счётчикам: записи, сделанные за это время, ждут следующей
- **events emitted:** _нет_

### `RecordLoaded(files, stamp) error`

- **params:** отпечатки загруженных файлов, отметка загрузки
- **returns:** `ErrWriteInProgress`, если запись файлов начата и не отмечена
- **preconditions:** загрузка что-то изменила; иначе метод не зовут
- **postconditions:** `Files` и `LoadStamp` новые, `WrittenRevision = Revision`, `Sync = в порядке`
- **events emitted:** _нет_

### `AllowOverwrite(files []FileFingerprint) error`

- **params:** отпечатки файлов на диске, которые человек видел и согласился потерять
- **returns:** `ErrWriteInProgress`
- **preconditions:** план загрузки разрешает перезапись или файлов нет; диск совпадает с виденным
- **postconditions:** `Files` — виденные; `Revision` больше на 1, чтобы файлы записались снова; `Sync = файлы отстают`
- **events emitted:** _нет_

### `SetPlace(paths FolderPaths, archived bool) error`

- **params:** пути папки карты — новые, если место архива из шаблона стратегии уносит папку, иначе те же; в архиве
  ли она
- **returns:** `ErrWriteInProgress`, `ErrBuiltInProject` у карты встроенного проекта
- **preconditions:** файлы догнали базу: `WrittenRevision = Revision`, записи не идёт
- **postconditions:** `Paths` — переданные, `Files` — отпечатки файлов на этом месте; доступ папки не меняется
- **events emitted:** _нет_

### `Pristine(loader string, disk []FileFingerprint) bool`

- **params:** `loader` — чья загрузка оставляет карту нетронутой: у карт встроенных проектов — `приложение`, загрузчик
  встроенных при старте и по таймеру; `disk` — отпечатки файлов карты на диске
- **returns:** `true` — карту не трогали после загрузки: последняя загрузка — этого загрузчика, записей в карту не было
  (`Revision = 0`), приложение в файлы папки не писало, файл слоя на месте, а файлы на диске — те, что загружены
- **preconditions:** —
- **postconditions:** папка не меняется
- **events emitted:** _нет_

## Invariants

1. **Запись в карту — только когда диск совпадает с записанным или загруженным последним.** Иначе запись ждёт, а
   введённое не теряется. Папки или файлов карты нет либо их изменили мимо приложения — 409
   `EXCHANGE_MAP_FILES_CHANGED` (`нет файлов` или `файлы изменены`), пока человек не загрузит файлы или не
   перезапишет их. Форк не читается — 503 `EXCHANGE_STRATEGY_UNAVAILABLE`: введённое остаётся у человека, запись он
   повторяет. Папка закрыта для записи — форк читается, а писать нельзя: правка ложится в базу, запись файлов не
   проходит, файлы отстают и догоняют по расписанию, когда запись откроют; версию в это время не зафиксировать. Это не
   «только чтение». Гарантируется `GateWrite` и `BeginWrite`.
2. **Запись с устаревшего вида не проходит.** Отметка загрузки у пишущего другая — `ErrStaleView`, пока вид не
   обновят. Гарантируется `GateWrite` под замком папки: загрузка между сверкой и записью не встанет.
3. **Карта «только чтение» не принимает ни правок, ни комментариев, ни меток, ни ответов.** Гарантируется `GateWrite`.
4. **Повторная загрузка тех же файлов ничего не меняет, даже отметку загрузки.** Гарантируется `RecordLoaded`:
   его не зовут, если загрузка ничего не изменила.
5. **Чужое изменение файлов не перетирается.** Гарантируется `BeginWrite`: запись начинается, только когда диск
   совпал; намеренная перезапись проходит через `AllowOverwrite`.
6. **Отставание файлов не теряется.** Счётчик растёт в одной транзакции с записью в карту. Гарантируется `GateWrite`.
7. **Читаемый `.md` не сверяют.** Его собирает утилита слоя. Гарантируется составом `Files`.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewMapFolder` | `в порядке` · `файлы отстают` | первая загрузка карты · новая карта (`xpm.CreateMap`) | — |
| `в порядке` | `SetPlace` (`xpm.ArchiveMap`) | `в порядке` | файлы догнали базу | папка карты в архиве или снова среди карт |
| `в порядке` · `файлы отстают` | `GateWrite` | `файлы отстают` | диск совпал, вид свежий, карта правится | `Revision` + 1; файлы пишет воркер |
| `файлы отстают` | `RecordWritten` | `в порядке` · `файлы отстают` | за время записи в карту не писали · писали | — |
| `в порядке` · `файлы отстают` · `нет файлов` | `NoteDisk` (`изменены`) | `файлы изменены` | диск разошёлся с записанным | запись ждёт |
| `в порядке` · `файлы отстают` · `файлы изменены` | `NoteDisk` (`нет файлов`) | `нет файлов` | файлов карты нет на диске | решает человек |
| `файлы изменены` · `нет файлов` | `NoteDisk` (`совпадают`) | `в порядке` · `файлы отстают` | файлы вернули как были; второе — если отстают | — |
| `файлы изменены` | `RecordLoaded` | `в порядке` | загружено | новая отметка загрузки |
| `файлы изменены` · `нет файлов` | `AllowOverwrite` | `файлы отстают` | решение человека перезаписать | файлы пишутся снова |
| `нет файлов` | `exchange.LoadMapFolder` — убрать карту из базы | ∅ | решение человека | записи карты уходят из базы |
| `в порядке` | `RetireBuiltinMap` (`exchange.RetireBuiltinMaps`) — уход нетронутой карты встроенного проекта | ∅ | `Pristine`, а карты нет в описи образа или её файлы в образе другие; проверено снова под замком папки | записи карты уходят из базы, файлы — с диска; карта описи ложится из образа заново |

## Boundary

- **Внутри:** root entity `MapFolder`, VO `FolderPaths`, `FileFingerprint`, `LoadStamp`
- **Снаружи (только по ID):** `project.Project`

## Contained Entities

- root: `MapFolder` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `FolderPaths`

- **Properties:** `layer: string` (папка слоя), `prep: string` (где подготовка и учёт записей)
- **Invariants:** пути внутри папки проекта, без `..`
- **Equality:** by value
- **Constructor:** `NewFolderPaths(method, map string, origin string) (FolderPaths, error)`

### `FileFingerprint`

- **Properties:** `name: string`, `sha256: string` или `absent`
- **Invariants:** имя — файл карты по канону выгрузки
- **Equality:** by value
- **Constructor:** `NewFileFingerprint(name, digest string) (FileFingerprint, error)`

### `LoadStamp`

- **Properties:** `by: string`, `at: timestamp`
- **Invariants:** `by` — подпись, `агент` или `приложение` — загрузчик карт встроенных проектов
- **Equality:** by value
- **Constructor:** `NewLoadStamp(by string, at time.Time) (LoadStamp, error)`

## Events

### Emits

- _нет на старте_ — состояние папки читают кабинет и агент

### Consumes

- _нет_

## Relations

| target | cardinality | type | description |
|---|---|---|---|
| `project.Project` | N..1 | reference (by ID) | проект, которому принадлежит папка |

## Use Cases

- [`CheckMapFolder`](use-cases/CheckMapFolder.md)
- [`RecordMapFolderSync`](use-cases/RecordMapFolderSync.md)
- [`EnsureBuiltinProjects`](use-cases/EnsureBuiltinProjects.md)
- [`RetireBuiltinMap`](use-cases/RetireBuiltinMap.md)
- `xpm.CreateMap` и `xpm.ArchiveMap` — через порт `MapFolders` контекста `project`
