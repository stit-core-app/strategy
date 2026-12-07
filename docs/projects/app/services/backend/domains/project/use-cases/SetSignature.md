---
id: project.SetSignature
kind: use-case
context: project
name: SetSignature
status: stable
relations: [project.Signature]
emits: []
consumes: []
---

# SetSignature

> Человек задаёт подпись, которой подписаны его записи. Выпуск 0.1.

## Actor

- **Role:** admin
- **Channel:** HTTP API (`PUT /api/signature`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `Text` | string | yes | имя или роль |

## Outputs

- **On success:** `SignatureDTO`
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `SignatureRepository` | хранение подписи | postgres | `—` | `—` |
| `Clock` | время | `golibinfra/clockkit` | `—` | `—` |

## Steps

1. **Validate inputs.**
2. **Load:** `SignatureRepository.Get` — подписи может не быть.
3. **Construct / Apply:** `Signature.NewSignature` или `Signature.Change` с временем `Clock`.
4. **Persist:** `SignatureRepository.Upsert`.
5. **Return DTO.**

## Called aggregate methods

- [`Signature.NewSignature`](../Signature.md)
- [`Signature.Change`](../Signature.md)

## Events emitted

- _нет_

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidSignature` | пусто или «агент» | 422 |

## Idempotency

- **Strategy:** natural
- **Duplicate outcome:** та же подпись

## Side effects beyond the aggregate

- _нет_
