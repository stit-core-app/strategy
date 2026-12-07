---
id: auth.ChangePassword
kind: use-case
context: auth
name: ChangePassword
status: stable
relations: [auth.Session]
emits: []
consumes: []
---

# ChangePassword

> Человек меняет пароль по старому: закрываются все сессии, и кабинета, и агента. Выданные пропуски ещё действуют до
> 16 минут. Выпуск 0.1 — ручка шаблона; экрана для неё в макете может не быть.

## Actor

- **Role:** admin — тот, кто вошёл
- **Channel:** HTTP API (`POST /api/auth/change-password`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `OldPassword` | string | yes | текущий пароль |
| `NewPassword` | string | yes | новый пароль |

## Outputs

- **On success:** void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Users` | пользователь из сессии | адаптер в `module/adapters.go` поверх `user.Trusted` | `—` | `—` |
| `Guard` | защита от перебора — и здесь | `golibinfra/bruteforcekit` | `—` | `—` |
| `Hasher` | проверка старого пароля | `golibinfra/authnkit` | `—` | `—` |
| `PasswordSet` | записать новый пароль и закрыть все сессии одной транзакцией (`user.SetPassword`) | адаптер в `module/adapters.go` поверх `user.Trusted` | `—` | `—` |
| `Audit` | запись о смене пароля | `golibinfra/auditkit` | `—` | `—` |

## Steps

1. **Load:** `Users.GetByID` — пользователь из сессии → `ErrUserNotFound`.
2. **Guard:** `Guard.Attempt` → `ErrAccountLocked`; сбой защиты смену не пропускает.
3. **Verify:** `Hasher.Verify` старого пароля → `ErrWrongOldPassword`; очередь полна → `ErrBusy`. Верный —
   `Guard.RecordSuccess`.
4. **Persist:** `PasswordSet.SetPassword(id, newPassword, version)` → `ErrWeakPassword`, `ErrPasswordTooLong`,
   `ErrConcurrentUpdate`; все сессии закрываются в той же транзакции.
5. **Audit:** `Audit.Record`.
6. **Return.**

## Called aggregate methods

- [`Session.CloseAll`](../Session.md) — внутри `user.SetPassword`, китом

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrWrongOldPassword` | текущий пароль неверный | 422 |
| `ErrWeakPassword` | новый пароль слабый | 422 |
| `ErrPasswordTooLong` | новый пароль слишком длинный | 422 |
| `ErrConcurrentUpdate` | учётную запись изменили одновременно | 409 |
| `ErrAccountLocked` | слишком много неудач — в `Retry-After` срок до снятия | 429 |
| `ErrBusy` | очередь проверки паролей полна — в `Retry-After` срок повтора | 503 |
| `ErrUserNotFound` | учётной записи нет | 404 |

## Idempotency

- **Strategy:** not-idempotent — повтор проверяет уже новый пароль
- **Duplicate outcome:** `ErrWrongOldPassword`, пароль не меняется

## Side effects beyond the aggregate

- Меняет пароль (`user.User`) и закрывает все сессии (`auth.Session`) одной транзакцией: пароль, после которого
  прежние сессии живут, не защищает. Запись аудита и счётчики защиты от перебора.
