---
id: user.EnsureAdmin
kind: use-case
context: user
name: EnsureAdmin
status: stable
relations: [user.User]
emits: []
consumes: []
---

# EnsureAdmin

> Первый запуск установки создаёт единственного пользователя. Повторный с тем же адресом почты задаёт новый пароль и
> снимает блокировку — так восстанавливают вход, если пароль забыт или учётная запись заблокирована. С другим адресом
> почты команда отказывает и подсказывает, как сменить пароль. Выпуск 0.1.

## Actor

- **Role:** system — первый запуск установки
- **Channel:** internal (команда `cmd/seed-admin` из образа бэкенда; её зовёт первый запуск установки)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `Email` | string | yes | адрес почты — задаёт первый запуск |
| `Password` | string | yes | пароль — задаёт первый запуск |
| `Name` | string | yes | имя |

## Outputs

- **On success:** `UserDTO` — адрес почты и имя, без пароля
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Hasher` | хэш пароля Argon2id | `golibinfra/authnkit` | `—` | `—` |
| `UserRepository` | хранение пользователя | postgres | `—` | `—` |
| `SessionRevoker` | закрыть все сессии | `golibinfra/authnkit/session` | `—` | `—` |
| `Transactor` | пользователь и закрытие сессий — в одной транзакции | `pgkit` | `—` | `—` |
| `Audit` | запись о создании | `golibinfra/auditkit` | `—` | `—` |

## Steps

1. **Hash:** `Hasher.Hash(password)` → `ErrWeakPassword`, `ErrPasswordTooLong`, `ErrBusy`.
2. **Construct:** `User.NewUser(email, hash, name, admin)`.
3. **Persist:** `Transactor` — `UserRepository.GetByEmailForUpdate`. Есть — `User.Promote` и `UserRepository.Promote` с
   проверкой версии. Нет, но в установке есть другой пользователь (`UserRepository.Any`) — `ErrAnotherUserExists`.
   Пользователей нет — `UserRepository.Insert`. Затем `SessionRevoker.RevokeAll`.
4. **Audit:** `Audit.Record`.
5. **Return DTO.**

## Called aggregate methods

- [`User.NewUser`](../User.md)
- [`User.Promote`](../User.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidEmail` · `ErrInvalidName` | адрес почты или имя не по правилу шаблона | — |
| `ErrWeakPassword` · `ErrPasswordTooLong` | пароль слабый или слишком длинный | — |
| `ErrAnotherUserExists` | в установке уже есть пользователь с другим адресом почты | — |
| `ErrConcurrentUpdate` | запись изменили одновременно — запустить ещё раз | — |
| `ErrBusy` | очередь хэширования полна — запустить ещё раз | — |

## Idempotency

- **Strategy:** natural — адрес почты
- **Duplicate outcome:** тот же пользователь; пароль — из последнего запуска, все сессии закрыты

## Side effects beyond the aggregate

- Закрывает все сессии пользователя (`auth.Session`) китом в той же транзакции: после нового пароля прежний вход не
  действует. Запись аудита.
