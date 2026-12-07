---
id: user.SetPassword
kind: use-case
context: user
name: SetPassword
status: stable
relations: [user.User]
emits: []
consumes: []
---

# SetPassword

> `auth` проверил старый пароль и просит записать новый: пароль меняется вместе с закрытием всех сессий. Выпуск 0.1.

## Actor

- **Role:** system — `auth` от имени вошедшего
- **Channel:** internal (порт `PasswordSet`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `UserID` | string | yes | пользователь |
| `NewPassword` | string | yes | новый пароль |
| `Version` | int | yes | версия записи, с которой `auth` проверил старый пароль |

## Outputs

- **On success:** void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Hasher` | правила пароля и хэш Argon2id | `golibinfra/authnkit` | `—` | `—` |
| `UserRepository` | хранение пользователя | postgres | `—` | `—` |
| `SessionRevoker` | закрыть все сессии | `golibinfra/authnkit/session` | `—` | `—` |
| `Transactor` | пароль и закрытие сессий — в одной транзакции | `pgkit` | `—` | `—` |

## Steps

1. **Hash:** `Hasher.Hash(password)` → `ErrWeakPassword`, `ErrPasswordTooLong`, `ErrBusy`.
2. **Apply and persist:** `Transactor` — `User.SetPassword` и `UserRepository.UpdatePassword` с проверкой версии →
   `ErrConcurrentUpdate`; `SessionRevoker.RevokeAll`.
3. **Return.**

## Called aggregate methods

- [`User.SetPassword`](../User.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrWeakPassword` · `ErrPasswordTooLong` | новый пароль слабый или слишком длинный | 422 |
| `ErrConcurrentUpdate` | запись изменили после проверки старого пароля | 409 |
| `ErrBusy` | очередь хэширования полна | 503 |

## Idempotency

- **Strategy:** natural — версия записи: второй раз с той же версией не пройдёт
- **Duplicate outcome:** `ErrConcurrentUpdate`, пароль не меняется

## Side effects beyond the aggregate

- Закрывает все сессии пользователя (`auth.Session`) китом в той же транзакции.
