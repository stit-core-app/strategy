---
id: exchange.Export
kind: aggregate
context: exchange
name: Export
status: stable
relations: []
emits: []
consumes: []
---

# Export

> Выгрузка для людей без кабинета: PDF или картинка карты, PDF подготовки ведущему или участникам. Собирает её кабинет
> в браузере, а сервис хранит последнюю выгрузку каждого вида у карты в папке данных приложения и отдаёт её по
> ссылке — строка «Последняя выгрузка» видна и после перезагрузки, а на сервере — и с другого устройства. В git
> выгрузки не идут: их собирают заново. Рубеж Б.

## Identity

- **ID type:** проект, адрес карты и вид выгрузки — одна запись на вид
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** last-write-wins

## Properties

| name | type | required | brief |
|---|---|---|---|
| `Project` | ProjectID | yes | проект |
| `Map` | string | yes | адрес карты `xpm:map:<карта>` |
| `Kind` | enum | yes | `карта PDF` · `карта картинкой` · `подготовка ведущему` · `подготовка участникам` |
| `File` | ExportFile | yes | имя, вид файла, размер и контрольная сумма |
| `MapVersion` | int | yes | версия карты, с которой собрана выгрузка |
| `By` | string | yes | подпись человека |
| `At` | timestamp | yes | когда собрана |

### `Project`

- **Constraints:** проект есть в базе
- **Default:** —
- **Source:** input
- **Description:** чья карта

### `Map`

- **Constraints:** адрес карты по канону слоёв методов
- **Default:** —
- **Source:** input
- **Description:** какая карта

### `Kind`

- **Constraints:** одно из четырёх значений
- **Default:** —
- **Source:** input
- **Description:** что выгружено: карта для участника, заказчика и проектировщика или подготовка к встрече —
  ведущему с его заметками, участникам без них

### `File`

- **Constraints:** вид файла соответствует `Kind`; размер — в пределах настройки сервиса
- **Default:** —
- **Source:** input — файл собрал кабинет
- **Description:** что отдаёт ссылка

### `MapVersion`

- **Constraints:** не больше версии карты
- **Default:** —
- **Source:** input
- **Description:** с какой версии карты собрано: по ней видно, что выгрузка отстала от карты

### `By`

- **Constraints:** подпись человека
- **Default:** —
- **Source:** system — из `project.Signature`
- **Description:** кто собрал

### `At`

- **Constraints:** время по часам приложения
- **Default:** —
- **Source:** system
- **Description:** когда собрана

## Methods

| name | brief |
|---|---|
| `NewExport` | первая выгрузка этого вида у карты |
| `Replace` | новая выгрузка того же вида вместо прежней |

### `NewExport(project, map, kind, file, mapVersion, by, at) (*Export, error)`

- **params:** проект, карта, вид, файл, версия карты, подпись, время
- **returns:** `*Export` или `ErrInvalidExport` — вид не из списка или вид файла ему не соответствует;
  `ErrExportTooLarge` — файл больше предела
- **preconditions:** у видов подготовки у карты есть подготовка — проверяет use-case
- **postconditions:** запись создана
- **events emitted:** _нет_

### `Replace(file, mapVersion, by, at) error`

- **params:** файл, версия карты, подпись, время
- **returns:** `ErrInvalidExport` · `ErrExportTooLarge`
- **preconditions:** как у `NewExport`
- **postconditions:** запись указывает на новый файл; тот же файл — запись не меняется
- **events emitted:** _нет_

## Invariants

1. **У карты одна выгрузка каждого вида — последняя.** Новая заменяет прежнюю вместе с файлом. Гарантируется ключом
   записи и use-case'ом `SaveExport`.
2. **Вид файла соответствует виду выгрузки.** PDF — у `карта PDF` и у подготовок, картинка (PNG или SVG) — у
   `карта картинкой`. Гарантируется `NewExport` и `Replace`.
3. **Выгрузка подготовки — только у карты с подготовкой.** Гарантируется use-case'ом `SaveExport`.
4. **Выгрузка не меняет карту.** Версия, журнал и файлы стратегии остаются как были; в журнал правок выгрузка не
   идёт.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewExport` | exists | вид и файл проходят ограничения | файл лёг в папку данных приложения |
| exists | `Replace` | exists | — | прежний файл удалён |

## Boundary

- **Внутри:** root entity `Export`, VO `ExportFile`
- **Снаружи (только по ID):** `project.Project`, карта `xpm.Map`

## Contained Entities

- root: `Export` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

### `ExportFile`

- **Properties:** `Name: string`, `MediaType: string`, `Size: int`, `Checksum: string`
- **Invariants:** имя — без каталогов; вид файла — PDF, PNG или SVG; контрольная сумма считается по байтам файла
- **Equality:** by value — по контрольной сумме
- **Constructor:** `NewExportFile(name, mediaType string, data []byte) (ExportFile, error)`

## Events

### Emits

- _нет на старте_

### Consumes

- _нет_

## Relations

- _нет_

## Use Cases

- [`SaveExport`](use-cases/SaveExport.md)
