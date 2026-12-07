---
id: _shared.Claim
kind: vo
context: _shared
name: Claim
status: stable
relations: []
emits: []
consumes: []
---

# Claim

> Статус формулировки: допущение — предложено, владелец не подтвердил; подтверждено — кем и когда. Текст поля рядом
> остаётся чистым.

## Properties

| name | type | required | brief |
|---|---|---|---|
| `State` | enum | yes | `допущение` · `подтверждено` |
| `By` | string | yes | кто предложил допущение или кто подтвердил: подпись человека или `агент` |
| `At` | date | yes | когда: дата `ГГГГ-ММ-ДД` — так в файле слоя КПО |
| `Origin` | enum | yes | `слова` · `материал` · `эксперт` · `агент` |

### `State`

- **Constraints:** одно из двух значений
- **Default:** —
- **Source:** input

### `By`

- **Constraints:** непустая строка
- **Default:** —
- **Source:** input

### `At`

- **Constraints:** дата по часам приложения в часовом поясе устройства
- **Default:** —
- **Source:** system

### `Origin`

- **Constraints:** одно из четырёх значений
- **Default:** —
- **Source:** input

## Invariants

1. **Правка агента приходит допущением.** У новой формулировки агента — `State: допущение`, а `Origin` — откуда она:
   `агент` у своего предложения, `слова`, `материал` или `эксперт` у взятого из источника. Гарантируется методом,
   который собирает черновик правки.
2. **Подтверждает человек.** `подтверждено` ставит только правка человека `confirm` или правка `claim` человеком;
   `By` и `At` — его подпись и дата, `Origin` остаётся прежним.

## Constructor

```go
NewClaim(state, by string, at Date, origin string) (Claim, error)
```

- **params:** `state`, `by`, `at`, `origin`
- **returns:** `Claim` или `ErrInvalidClaim`
- **preconditions:** см. Properties
- **postconditions:** значение валидно; equality — by value; `Confirm(by, at)` даёт подтверждённую копию

## Consumed by

- [`journal.Journal`](../backend/domains/journal/Journal.md) — подтверждение ставит формулировкам `подтверждено`
- [`xpm.Map`](../backend/domains/xpm/Map.md) — статус пояснения связи (`refs[].claim`)

## Errors

| sentinel | when |
|---|---|
| `ErrInvalidClaim` | значение вне списка или пустая подпись |

Где в коде живёт sentinel-ошибка, решает `<org>/backend` (его `docs/reference/domain-mapping.md`).

## Notes

- Схема слоя вправе требовать сверх `State` поля `By`, `At` и `Origin`; у КПО обязательны все четыре.
