---
id: exchange.SaveExport
kind: use-case
context: exchange
name: SaveExport
status: stable
relations: [exchange.Export]
emits: []
consumes: []
---

# SaveExport

> Кабинет собрал в браузере PDF или картинку карты либо PDF подготовки — ведущему или участникам — и отдаёт файл
> сервису: тот кладёт его в папку данных приложения вместо прежней выгрузки того же вида и даёт постоянную ссылку для
> строки «Последняя выгрузка». Рубеж Б.

## Actor

- **Role:** admin — человек в кабинете
- **Channel:** HTTP API (`PUT /api/projects/{id}/maps/{map}/exports/{kind}`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Kind` | enum | yes | `карта PDF` · `карта картинкой` · `подготовка ведущему` · `подготовка участникам` |
| `File` | bytes | yes | файл выгрузки, собранный кабинетом |
| `MediaType` | string | yes | вид файла: PDF, PNG или SVG |
| `MapVersion` | int | yes | версия карты, с которой кабинет собрал выгрузку |

## Outputs

- **On success:** `ExportDTO` — вид, имя файла, размер, версия карты, кто и когда собрал, ссылка на файл
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | запись о выгрузке — после того, как файл лёг | `pgkit` | `—` | `—` |
| `MapReader` | карта есть; у видов подготовки есть подготовка | адаптер поверх `xpm.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `ExportRepository` | записи выгрузок карты | postgres | `—` | `—` |
| `ExportFiles` | файлы выгрузок в папке данных приложения: новый — через временный файл и переименование, прежний удалить | файловая система, ресурс `app-data` | `—` | `—` |

## Steps

1. **Validate inputs:** вид из списка, вид файла ему соответствует, размер в пределах — через `Export.NewExport` или
   `Export.Replace` → `ErrInvalidExport`, `ErrExportTooLarge`.
2. **Sign:** `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Load:** `MapReader.Get` → `ErrMapNotFound`; вид подготовки, а подготовки нет → `ErrNoPrep`;
   `ExportRepository.Get`.
4. **Apply:** нет записи — `Export.NewExport`; есть — `Export.Replace`.
5. **Persist:** `ExportFiles.Put` — новый файл рядом с прежним; папка данных недоступна → `ErrAppDataUnavailable`,
   запись не меняется; `Transactor` — `ExportRepository.Save`; после фиксации транзакции `ExportFiles.Remove`
   удаляет прежний файл.
6. **Return DTO.**

## Called aggregate methods

- [`Export.NewExport`](../Export.md)
- [`Export.Replace`](../Export.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidExport` | вид не из списка или файл не того вида | 422 |
| `ErrExportTooLarge` | файл больше предела настройки сервиса | 413 |
| `ErrMapNotFound` | карты нет в проекте | 404 |
| `ErrNoPrep` | у карты нет подготовки | 409 |
| `ErrSignatureMissing` | у человека нет подписи | 409 |
| `ErrAppDataUnavailable` | папка данных приложения недоступна на запись | 503 |

## Idempotency

- **Strategy:** natural — контрольная сумма файла того же вида
- **Duplicate outcome:** та же запись и тот же файл

## Side effects beyond the aggregate

- Пишет файл в папку данных приложения (`app-data`). Карту, журнал и файлы стратегии не меняет; в git выгрузки не идут.
- Выгружать можно и карту проекта в архиве: выгрузка карту не меняет.
