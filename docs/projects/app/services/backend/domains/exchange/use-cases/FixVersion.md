---
id: exchange.FixVersion
kind: use-case
context: exchange
name: FixVersion
status: stable
relations: [exchange.Version]
emits: []
consumes: []
---

# FixVersion

> «Зафиксировать версию» — после встречи и разбора: человек в кабинете или агент по его просьбе. Сервис проверяет, что
> файлы карты в стратегии догнали базу и не изменены мимо приложения, проверяет их утилитой слоя — с ошибками версию
> не фиксируют, предупреждения и подсказки не мешают — и отмечает версию к фиксации. Коммит выгрузки делает человек
> сам или его агент на компьютере человека, с его «да»; отмечает коммит агент одной командой (`ConfirmVersion`) —
> и тот, что человек сделал сам: сервис и кабинет git не зовут.
> Неразобранные правки агента уходят в версию допущениями — так они и лежат в файлах. Рубеж Б.

## Actor

- **Role:** admin — человек в кабинете или агент по его просьбе
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/version`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`), в теле запроса её нет |

## Outputs

- **On success:** `VersionDTO` — версия ждёт коммита: номер правки, файлы, которые войдут в коммит, черновик
  сообщения коммита с числом правок после прошлой версии, предупреждения и подсказки проверки
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | замок папки, сверка и отметка версии — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolderSync` | проект, папка карты под замком, счётчики записи и отпечатки последней записи | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `SignatureReader` | подпись человека | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `JournalReader` | номер последней правки карты и число правок после зафиксированной версии | адаптер поверх `journal.Trusted` | `—` | `—` |
| `VersionRepository` | версия карты: зафиксированная и ждущая коммита | postgres | `—` | `—` |
| `StrategyFork` | отпечатки файлов карты и проверка слоя утилитой из образа | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.fingerprint-map-folder`, `strategy-fork.check-layer`] `` |

## Steps

1. **Validate inputs:** проект в архиве — `ErrProjectArchived`; карты нет — `ErrNotFound`.
2. **Sign:** агент — `агент`; человек — `SignatureReader.Get` → `ErrSignatureMissing`.
3. **Lock:** `Transactor`; `MapFolderSync.Lock` — файлы карты не пишутся, пока их проверяют; `MapFolderSync.Get` —
   файлы отстают от базы → `ErrFilesBehind`: запись их допишет, фиксацию повторяют; `StrategyFork.fingerprint-map-folder`
   — отпечатки не те, что записало приложение, → `ErrFilesChanged` или `ErrFilesMissing`: сначала загрузить или
   перезаписать файлы, лист «Версия карты» показывает разницу.
4. **Check:** `StrategyFork.check-layer` → ошибки → `ErrLayerCheckFailed` со строками утилиты.
5. **Apply:** `VersionRepository.Get`, `JournalReader.Last` → `Version.Request(n, files, by, at)` →
   `ErrNothingToFix`, если файлы те же, что в зафиксированной версии.
6. **Persist:** `VersionRepository.Save`.
7. **Return DTO.**

## Called aggregate methods

- [`Version.Request`](../Version.md)

## Events emitted

- _нет_ — агент находит версии, которые ждут коммита, списком версий (`list-versions`)

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrLayerCheckFailed` | проверка слоя дала ошибки — их строки утилиты в ответе | 422 |
| `ErrFilesBehind` | файлы карты отстают от базы — запись их допишет, повторить | 409 |
| `ErrFilesChanged` · `ErrFilesMissing` | файлы карты изменены мимо приложения или пропали | 409 |
| `ErrNothingToFix` | после зафиксированной версии файлы не менялись | 409 |
| `ErrSignatureMissing` | у человека нет подписи | 409 |
| `ErrProjectArchived` | проект в архиве — его только читают | 409 |
| `ErrConcurrentUpdate` | версию отметили одновременно — повторить | 409 |
| `ErrNotFound` | нет проекта или карты | 404 |
| `ErrStrategyUnavailable` | папка проекта недоступна | 503 |

## Idempotency

- **Strategy:** natural — те же файлы дают ту же отметку
- **Duplicate outcome:** та же версия к фиксации, запись не меняется

## Side effects beyond the aggregate

- Файлов стратегии не меняет и git не зовёт: коммит выгрузки делает человек сам или его агент, отправку дальше —
  отдельным решением человека.
- Устойчивую карту фиксируют так же, а с выпуском шаблона стратегии, где задано место архива карт, — и карту в архиве:
  их файлы тоже входят в версию.
- На сервере папка проекта лежит в папке данных приложения: сверка и проверка идут по ней, а выгрузку
  `export-map-files` агент кладёт в клон стратегии на компьютере человека, где её коммитят человек или агент.
