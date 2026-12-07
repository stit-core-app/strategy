---
id: auth.Logout
kind: use-case
context: auth
name: Logout
status: stable
relations: [auth.Session]
emits: []
consumes: []
---

# Logout

> Человек в кабинете или команда установки закрывает свою сессию. Выданный пропуск ещё действует до 16 минут
>. Выпуск 0.1.

## Actor

- **Role:** anonymous — держатель токена обновления: пропуска может уже не быть
- **Channel:** HTTP API (`POST /api/auth/logout`, пропуск не нужен)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `RefreshToken` | string | no | токен обновления — из cookie; нет — закрывать нечего |

## Outputs

- **On success:** void — cookie входа стёрты
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Sessions` | закрыть сессию по токену обновления | `golibinfra/authnkit/session` | `—` | `—` |
| `Audit` | запись о выходе | `golibinfra/auditkit` | `—` | `—` |

## Steps

1. **Close:** `Sessions.Close(token)` — токена нет или сессия уже закрыта — без изменений.
2. **Audit:** `Audit.Record`, если сессия закрыта сейчас.
3. **Return.**

## Called aggregate methods

- [`Session.Close`](../Session.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| _нет_ | выход не отказывает: нет сессии — закрывать нечего | — |

## Idempotency

- **Strategy:** natural — закрытая сессия остаётся закрытой
- **Duplicate outcome:** тот же ответ

## Side effects beyond the aggregate

- Запись аудита.
