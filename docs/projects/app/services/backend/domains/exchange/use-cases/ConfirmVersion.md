---
id: exchange.ConfirmVersion
kind: use-case
context: exchange
name: ConfirmVersion
status: stable
relations: [exchange.Version]
emits: []
consumes: []
---

# ConfirmVersion

> Агент сообщает, что версия карты ушла в стратегию коммитом: коммит на компьютере человека сделал он сам, с «да»
> человека, или человек без него — тогда человек просит агента отметить коммит. Отмечает коммит только агент, одной
> командой; кабинет git не трогает. Сервис сверяет, что файлы карты — те самые, что проверены при отметке, и
> записывает коммит; с этого места кабинет считает правки после версии. Рубеж Б.

## Actor

- **Role:** admin — агент человека, с его компьютера
- **Channel:** HTTP API (`POST /api/projects/{id}/maps/{map}/version/confirm`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | string | yes | адрес карты |
| `Commit` | string | yes | идентификатор коммита в стратегии заказчика |
| `Author` | enum | yes | `человек` · `агент` — метка сессии (`auth.Session`) |

## Outputs

- **On success:** `VersionDTO` — версия зафиксирована: номер правки, коммит, кто отметил и кто сообщил о коммите
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Transactor` | замок папки, сверка и запись коммита — в одной транзакции | `pgkit` | `—` | `—` |
| `MapFolderSync` | папка карты под замком | адаптер в `module/adapters.go` поверх `project.Trusted` | `—` | `—` |
| `VersionRepository` | версия карты | postgres | `—` | `—` |
| `StrategyFork` | отпечатки файлов карты сейчас | клиент `_shared/integrations/strategy-fork/` | `` `strategy-fork` `` | `` [`strategy-fork.fingerprint-map-folder`] `` |

## Steps

1. **Validate inputs:** идентификатор коммита не пуст и без пробелов → `ErrInvalidCommit`.
2. **Lock:** `Transactor`; `MapFolderSync.Lock`.
3. **Load:** `VersionRepository.Get` → нет проекта или карты — `ErrNotFound`; версия уже зафиксирована тем же коммитом
   — вернуть её.
4. **Fingerprint:** `StrategyFork.fingerprint-map-folder`.
5. **Apply:** `Version.Confirm(commit, files, by, at)` → `ErrNoPendingVersion`; `ErrFilesChanged` — файлы после отметки
   менялись: версию отмечают заново.
6. **Persist:** `VersionRepository.Save`.
7. **Return DTO.**

## Called aggregate methods

- [`Version.Confirm`](../Version.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidCommit` | идентификатор коммита пуст или с пробелами | 422 |
| `ErrNoPendingVersion` | у карты нет версии, которая ждёт коммита | 409 |
| `ErrFilesChanged` | файлы карты менялись после отметки — отметить версию заново | 409 |
| `ErrConcurrentUpdate` | версию изменили одновременно — повторить | 409 |
| `ErrNotFound` | нет проекта или карты | 404 |
| `ErrStrategyUnavailable` | папка проекта недоступна | 503 |

## Idempotency

- **Strategy:** natural — идентификатор коммита
- **Duplicate outcome:** та же зафиксированная версия

## Side effects beyond the aggregate

- Сервис коммит не проверяет и git не зовёт: идентификатор — со слов агента, который сделал коммит или отмечает
  коммит человека.
