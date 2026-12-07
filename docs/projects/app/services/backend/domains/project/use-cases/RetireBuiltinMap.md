---
id: project.RetireBuiltinMap
kind: use-case
context: project
name: RetireBuiltinMap
status: stable
relations: [project.MapFolder, project.Project]
emits: []
consumes: []
---

# RetireBuiltinMap

> Карта встроенного проекта, которую приложение берёт из образа заново: после загрузки приложением её не трогали
> (`MapFolder.Pristine`), а в описи образа её нет или её файлы в образе другие. Сервис находит такие карты, под замком
> папки проверяет снова и убирает папку карты из базы, а её файлы — с диска. Журнал, карту и ветки комментариев той же
> транзакцией убирает `exchange` (`exchange.RetireBuiltinMaps`). Файлы карты не прочесть — карту не трогают.

## Actor

- **Role:** system — `exchange`
- **Channel:** internal (порт `Builtin`, `Trusted` для `exchange`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | встроенный проект |
| `Step` | enum | yes | `найти` · `проверить под замком` · `убрать` |
| `Map` | ElementRef | no | адрес карты — у `проверить под замком` и `убрать`; у `найти` смотрят все карты проекта |
| `Loader` | string | no | чья загрузка оставляет карту нетронутой — у `найти` и `проверить под замком`: `приложение` |

## Outputs

- **On success:** у `найти` — адреса карт, которые пора взять из образа заново, пусто — таких нет или проект не
  встроенный; у `проверить под замком` — пора ли ещё; у `убрать` — void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ProjectRepository` | встроенный проект и путь к его папке | postgres | `—` | `—` |
| `MapFolderRepository` | папки карт проекта, папка под замком, уход папки | postgres | `—` | `—` |
| `BuiltinMaps` | файлы карты в образе приложения по путям в папке проекта; карты нет в описи — пусто | файлы образа | `—` | `—` |
| `StrategyFork` | файлы папки карты на диске: отпечатки, чтение, уход файлов | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.fingerprint-map-folder`, `strategy-fork.read-map-folder`, `strategy-fork.write-map-folder`] `` |

## Steps

1. **Load:** `ProjectRepository.GetByID`; у `проверить под замком` и `убрать` проект не встроенный → `ErrNotFound`.
2. **Select** (`найти`): у встроенного проекта — `MapFolderRepository.List` и по каждой папке правило «пора взять
   заново» (ниже); у проекта не встроенного — пусто.
3. **Lock** (`проверить под замком`): `MapFolderRepository.GetForUpdate` — папка под замком до конца транзакции
   вызывающего, папки нет → `ErrNotFound`; правило «пора взять заново» — снова: пока шла проверка, карту могли тронуть.
4. **Retire** (`убрать`, после `проверить под замком` в той же транзакции): `StrategyFork.read-map-folder` — файлы
   папки карты; `MapFolderRepository.Delete`; последним — `StrategyFork.write-map-folder`: все прочитанные файлы
   убрать со сверкой отпечатков. Файл, сохранённый мимо приложения после чтения, → `ErrFilesChanged` до того, как
   убран хоть один файл, — транзакция откатывается.
5. **Return.**

Правило «пора взять заново»: `StrategyFork.fingerprint-map-folder` — отпечатки файлов карты на диске, их не прочесть —
не пора; `MapFolder.Pristine(loader, диск)` — карту трогали, не пора; `BuiltinMaps` — карты нет в описи, пора; иначе
`MapFolder.Compare` с файлами образа по путям в папке проекта — файлы образа другие, пора, те же — не пора.

## Called aggregate methods

- [`MapFolder.Pristine`](../MapFolder.md)
- [`MapFolder.Compare`](../MapFolder.md)

## Events emitted

- _нет_ — карту описи снова кладёт `EnsureBuiltinProjects`, загружает `exchange.LoadMapFolder`

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrNotFound` | проект не встроенный или папки карты нет — у `проверить под замком` и `убрать` | — |
| `ErrFilesChanged` | файл папки сохранён мимо приложения после чтения — ничего не убрано | — |
| `ErrUnreadableMapFile` | файл папки карты не прочесть — ничего не убрано | — |
| `ErrStrategyUnavailable` | папка проекта в папке данных приложения недоступна | — |

## Idempotency

- **Strategy:** natural — убранную карту `найти` не находит, неубранную находит снова
- **Duplicate outcome:** повтор после отказа убирает ту же карту; убранная остаётся убранной

## Side effects beyond the aggregate

- Убирает файлы папки карты встроенного проекта с диска — из его папки в папке данных приложения (`app-data`) —
  последними в транзакции вызывающего, со сверкой отпечатков до первого убранного файла: файл не убрать — транзакция
  откатывается, не убрано ничего.
