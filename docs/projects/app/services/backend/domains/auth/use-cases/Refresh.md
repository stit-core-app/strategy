---
id: auth.Refresh
kind: use-case
context: auth
name: Refresh
status: stable
relations: [auth.Session]
emits: []
consumes: []
---

# Refresh

> Кабинет или команда установки меняет токен обновления на новый и получает новый пропуск с той же меткой. Выпуск 0.1.

## Actor

- **Role:** anonymous — держатель токена обновления: пропуска может уже не быть
- **Channel:** HTTP API (`POST /api/auth/refresh`, без действующего пропуска)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `RefreshToken` | string | yes | токен обновления — из cookie |

## Outputs

- **On success:** новые cookie с `Secure`; `SessionDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Sessions` | ротация токена обновления и метка сессии | `golibinfra/authnkit/session` и таблица меток | `—` | `—` |
| `Users` | может ли пользователь войти | адаптер в `module/adapters.go` поверх `user.Trusted` | `—` | `—` |
| `Tokens` | новый пропуск | `golibinfra/authnkit` | `—` | `—` |
| `Audit` | запись о повторе использованного токена | `golibinfra/auditkit` | `—` | `—` |

## Steps

1. **Rotate:** `Sessions.Rotate(token)` — вне транзакции. Повтор использованного токена позже 30 секунд — сессия
   закрыта, `Audit.Record`, `ErrRefreshReused`.
2. **Load:** `Users.GetByID`; пользователь не может войти → `ErrRefreshInvalid`.
3. **Token:** `Tokens.IssueAccess(user, agent)` — метка агента той же сессии.
4. **Return DTO** — новый пропуск и новый токен обновления.

## Called aggregate methods

- [`Session.Rotate`](../Session.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrRefreshInvalid` | токен неизвестен, сессия закрыта или пользователь не может войти | 401 |
| `ErrRefreshExpired` | срок токена или сессии вышел | 401 |
| `ErrRefreshReused` | использованный токен повторён позже 30 секунд — сессия закрыта | 401 |

## Idempotency

- **Strategy:** natural в течение 30 секунд — повтор того же токена даёт новый токен той же сессии
- **Duplicate outcome:** позже — `ErrRefreshReused`, нужно войти заново

## Side effects beyond the aggregate

- Запись аудита при повторе использованного токена.
