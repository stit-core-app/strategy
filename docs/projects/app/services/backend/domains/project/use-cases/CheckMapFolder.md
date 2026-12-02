---
id: project.CheckMapFolder
kind: use-case
context: project
name: CheckMapFolder
status: draft
relations: [project.MapFolder, project.Project]
emits: []
consumes: []
---

# CheckMapFolder

> Перед любой записью в карту — правкой, комментарием, меткой, ответом на находку — приложение сверяет файлы карты с
> тем, что само записало или загрузило последним. Кабинет зовёт ту же сверку, чтобы показать «файлы изменены».
> Выпуск 0.1.

## Actor

- **Role:** system — шаг пишущих use-case'ов; admin — кабинет и агент для показа
- **Channel:** internal (порт `MapFolderGate`, `Trusted`); HTTP API (`GET /api/projects/{id}/maps/{map}/files-state`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `SeenLoadStamp` | LoadStamp | no | отметка загрузки, с которой видели карту; у показа и у карты без загрузок — пусто |
| `ForWrite` | bool | yes | сверка перед записью или для показа |

## Outputs

- **On success:** `MapFolderStateDTO` — доступ, состояние файлов, изменённые файлы, отметка загрузки
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | проект и его состояние | postgres | `—` | `—` |
| `MapFolderRepository` | папка карты | postgres | `—` | `—` |
| `StrategyFork` | отпечатки файлов на диске и версии форматов форка | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.fingerprint-map-folder`] `` |

## Steps

1. **Load:** `ProjectRepository.GetByID` → `ErrNotFound`; `MapFolderRepository.Get`, при `ForWrite` —
   `MapFolderRepository.GetForUpdate` в транзакции вызывающего.
2. **Read disk:** `StrategyFork.fingerprint-map-folder(paths)`; форк обновили, и версия формата уже не та, —
   `ErrFormatVersionMismatch` у записи, отметка в ответе у показа. Смотреть карту можно. Папка недоступна: у записи
   сверки сейчас нет — запись в базу проходит, а диск сверит `exchange.WriteMapFiles` перед записью файлов;
   у показа — `ErrStrategyUnavailable`.
3. **Apply:** при `ForWrite` — `MapFolder.GateWrite(project.CanWrite(), seen, actual)`; для показа — `MapFolder.Compare`
   и `MapFolder.NoteDisk`.
4. **Persist:** `MapFolderRepository.Update`, если запись изменилась; при отказе ворот менять нечего.
5. **Return DTO** или ошибку ворот записи.

## Called aggregate methods

- [`MapFolder.Compare`](../MapFolder.md)
- [`MapFolder.NoteDisk`](../MapFolder.md)
- [`MapFolder.GateWrite`](../MapFolder.md)
- [`Project.CanWrite`](../Project.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | нет проекта или карты | 404 |
| `ErrProjectArchived` | проект в архиве — только чтение | 409 |
| `ErrReadOnlyMap` | карта только для чтения — причина словами | 409 |
| `ErrStaleView` | вид устарел — карту загрузили после того, как её открыли | 409 |
| `ErrFilesChanged` | файлы карты изменены мимо приложения — загрузить или перезаписать | 409 |
| `ErrFilesMissing` | файлов карты нет на диске | 409 |
| `ErrFormatVersionMismatch` | форк обновили: версия формата карты или общего контекста не та | 409 |
| `ErrStrategyUnavailable` | папка недоступна — только у показа, записи она не мешает | 503 |

## Idempotency

- **Strategy:** natural — для показа сверка повторяема; перед записью счётчик живёт и откатывается вместе с транзакцией
  вызывающего
- **Duplicate outcome:** то же состояние

## Side effects beyond the aggregate

- _нет_
