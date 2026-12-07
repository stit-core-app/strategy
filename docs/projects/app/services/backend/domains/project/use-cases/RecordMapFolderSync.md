---
id: project.RecordMapFolderSync
kind: use-case
context: project
name: RecordMapFolderSync
status: stable
relations: [project.MapFolder]
emits: []
consumes: []
---

# RecordMapFolderSync

> Обмен с файлами отмечает, что делает с папкой карты: завёл её, начал и закончил запись, загрузил, нашёл чужие
> изменения, перезаписывает по решению человека или убирает карту из базы. Выпуск 0.1.

## Actor

- **Role:** system
- **Channel:** internal (порт `MapFolderSync`, `Trusted` для `exchange`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `Outcome` | enum | yes | `новая папка` · `начата запись` · `записано` · `загружено` · `изменены` · `перезаписать` · `убрана` |
| `Files` | []FileFingerprint | no | отпечатки: у начатой записи, загрузки и решения перезаписать |
| `Revision` | int | no | счётчик, по которому собраны файлы, — у `начата запись` и `записано` |
| `Stamp` | LoadStamp | no | отметка загрузки — у `загружено` |
| `Access` | enum | no | доступ и причина — у `новая папка` |

## Outputs

- **On success:** `MapFolderStateDTO`; у `убрана` — void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `MapFolderRepository` | папка карты | postgres | `—` | `—` |
| `Clock` | время записи | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Load:** `MapFolderRepository.GetForUpdate`; у `новая папка` записи нет.
2. **Construct / Apply:** по исходу — `MapFolder.NewMapFolder`, `BeginWrite`, `RecordWritten` с временем `Clock`,
   `RecordLoaded`, `NoteDisk` или `AllowOverwrite`.
3. **Persist:** `MapFolderRepository.Upsert`, у `убрана` — `MapFolderRepository.Delete`; в транзакции вызывающего,
   когда она есть.
4. **Return DTO.**

## Called aggregate methods

- [`MapFolder.NewMapFolder`](../MapFolder.md)
- [`MapFolder.BeginWrite`](../MapFolder.md)
- [`MapFolder.RecordWritten`](../MapFolder.md)
- [`MapFolder.RecordLoaded`](../MapFolder.md)
- [`MapFolder.NoteDisk`](../MapFolder.md)
- [`MapFolder.AllowOverwrite`](../MapFolder.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет папки карты, а исход не `новая папка` | 404 |
| `ErrInvalidMapFolder` | неверный адрес или доступ | 422 |
| `ErrFilesChanged` | диск не совпал с записанным — запись файлов не начата | 409 |
| `ErrWriteInProgress` | запись файлов начата и не отмечена — загрузка и перезапись ждут её | 409 |

## Idempotency

- **Strategy:** natural — те же отпечатки, счётчик и отметка дают ту же запись
- **Duplicate outcome:** без изменений

## Side effects beyond the aggregate

- _нет_
