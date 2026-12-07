---
id: auth.Login
kind: use-case
context: auth
name: Login
status: stable
relations: [auth.Session]
emits: []
consumes: []
---

# Login

> Вход адресом почты и паролем. Человек входит в кабинете. Вход агента открывает команда
> установки: пароль один раз вводит человек, и сессия помечена `агент`. Выпуск 0.1.

## Actor

- **Role:** anonymous — человек в кабинете или команда установки, которая открывает вход агента
- **Channel:** HTTP API (`POST /api/auth/login`, без сессии)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `Email` | string | yes | адрес почты |
| `Password` | string | yes | пароль |
| `Agent` | bool | no | метка входа агента: её ставит команда установки; без неё — вход человека |

## Outputs

- **On success:** пропуск и токен обновления — в cookie с `Secure` и `SameSite=Strict`; `SessionDTO` — пользователь и
  метка
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Guard` | защита от перебора по адресу почты и адресу клиента | `golibinfra/bruteforcekit` | `—` | `—` |
| `Users` | найти пользователя, перепроверить его под замком | адаптер в `module/adapters.go` поверх `user.Trusted` | `—` | `—` |
| `Hasher` | проверка пароля Argon2id, холостая проверка для неизвестного адреса почты | `golibinfra/authnkit` | `—` | `—` |
| `Tokens` | пропуск с пользователем, ролью и меткой | `golibinfra/authnkit` | `—` | `—` |
| `Sessions` | сессия с меткой и токеном обновления | `golibinfra/authnkit/session` и таблица меток | `—` | `—` |
| `Transactor` | перепроверка и сессия — в одной транзакции | `pgkit` | `—` | `—` |
| `Audit` | запись о входе и неудаче | `golibinfra/auditkit` | `—` | `—` |

## Steps

1. **Validate inputs:** адрес почты и пароль непусты → `ErrInvalidCredentials`.
2. **Guard:** `Guard.Attempt(email, ip)` — блокировка → `ErrAccountLocked`; сбой защиты вход не пропускает.
3. **Load:** `Users.GetByEmail`; адреса нет или пользователь не может войти — `Hasher.VerifyDummy` и
   `ErrInvalidCredentials`: ни ответ, ни время не выдают, что адрес есть.
4. **Verify:** `Hasher.Verify` → `ErrInvalidCredentials`; очередь проверки полна → `ErrBusy`. Пароль верный —
   `Guard.RecordSuccess`.
5. **Token:** `Tokens.IssueAccess(user, agent)` — пропуск несёт метку агента.
6. **Persist:** `Transactor` — `Users.LockByID` и перепроверка: пользователь может войти, пароль тот же, — иначе
   `ErrInvalidCredentials`; `Sessions.Open(user, agent)` — метка агента пишется вместе с сессией.
7. **Audit:** `Audit.Record`.
8. **Return DTO** — пропуск, токен обновления, пользователь и метка.

## Called aggregate methods

- [`Session.Open`](../Session.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidCredentials` | адрес или пароль неверны, пользователь не может войти | 401 |
| `ErrAccountLocked` | слишком много неудач — в `Retry-After` срок до снятия | 429 |
| `ErrBusy` | очередь проверки паролей полна — в `Retry-After` срок повтора | 503 |

## Idempotency

- **Strategy:** not-idempotent — каждый вход открывает новую сессию
- **Duplicate outcome:** ещё одна сессия, прежние остаются

## Side effects beyond the aggregate

- Счётчики защиты от перебора и запись аудита.
