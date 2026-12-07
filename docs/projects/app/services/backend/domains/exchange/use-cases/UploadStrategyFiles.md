---
id: exchange.UploadStrategyFiles
kind: use-case
context: exchange
name: UploadStrategyFiles
status: stable
relations: []
emits: []
consumes: []
---

# UploadStrategyFiles

> Выход на сервер: агент приносит на сервер файлы стратегии из клона на компьютере человека — файлы папки карты
> (карта, подготовка, учёт записей встреч, файлы общего контекста) или реестр материалов слоя бизнеса, — и сервис
> кладёт их в папку проекта на сервере. Дальше их загружает обычная загрузка из файлов (`load-map-folder`): показ,
> решение человека, запись в базу. На компьютере такой функции нет: там папка проекта — сам клон стратегии.

## Actor

- **Role:** admin — агент человека, с его компьютера
- **Channel:** HTTP API (`PUT /api/projects/{id}/files`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект на сервере |
| `Map` | string | no | адрес карты, файлы которой принесены; пусто — принесён реестр материалов |
| `Files` | archive | yes | файлы с путями внутри папки проекта по канону слоя |

## Outputs

- **On success:** `UploadDTO` — какие файлы легли и их отпечатки; дальше карту загружает `load-map-folder`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `MapFolderSync` | проект и папка карты под замком: приложение не пишет её файлы, пока кладут принесённые | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `StrategyFork` | положить файлы в папку проекта | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.write-map-folder`, `strategy-fork.write-materials`] `` |

## Steps

1. **Validate inputs:** проект заведён на сервере, иначе `ErrLocalProject`; архив читается, пути — только файлы папки
   этой карты по канону слоя или реестр материалов → `ErrInvalidUpload`.
2. **Lock:** у файлов карты — `MapFolderSync.Lock`; приложение пишет файлы этой карты → `ErrWriteInProgress`.
3. **Write:** `StrategyFork.write-map-folder` — файлы карты; `StrategyFork.write-materials` — реестр материалов.
4. **Return DTO.**

## Called aggregate methods

- _нет_ — файлы кладёт клиент, база не меняется

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrLocalProject` | проект на этом устройстве — его папка и есть клон стратегии | 409 |
| `ErrInvalidUpload` | архив не читается или в нём файлы вне папки карты и реестра материалов | 422 |
| `ErrWriteInProgress` | приложение пишет файлы этой карты — повторить | 409 |
| `ErrNotFound` | нет проекта | 404 |
| `ErrStrategyUnavailable` | папка проекта на сервере недоступна | 503 |

## Idempotency

- **Strategy:** natural — те же байты не переписываются
- **Duplicate outcome:** те же отпечатки, файлы не меняются

## Side effects beyond the aggregate

- Меняет файлы папки проекта на сервере так же, как человек меняет файлы клона мимо приложения: база не меняется, пока
  их не загрузят, а сверка показывает карту с изменёнными файлами.
