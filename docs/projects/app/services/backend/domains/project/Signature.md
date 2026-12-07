---
id: project.Signature
kind: aggregate
context: project
name: Signature
status: stable
relations: []
emits: []
consumes: []
---

# Signature

> Подпись человека на этом устройстве — имя или роль, которой подписаны его правки, комментарии, метки,
> подтверждения и ответы. Учётной записи за подписью нет; у агента подпись всегда «агент».

## Identity

- **ID type:** одна запись на установку приложения
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** last-write-wins

## Properties

| name | type | required | brief |
|---|---|---|---|
| `Text` | string | yes | имя или роль: «аналитик студии» |
| `SetAt` | timestamp | yes | когда задана |

### `Text`

- **Constraints:** не пусто, без NUL и пробелов по краям; не «агент»
- **Default:** —
- **Source:** input
- **Description:** чем подписаны записи человека

### `SetAt`

- **Constraints:** время по часам приложения
- **Default:** —
- **Source:** system
- **Description:** когда подпись задана

## Methods

| name | brief |
|---|---|
| `NewSignature` | задать подпись впервые |
| `Change` | сменить подпись |

### `NewSignature(text, at) (*Signature, error)`

- **params:** текст, время
- **returns:** `*Signature` или `ErrInvalidSignature`
- **preconditions:** текст проходит ограничения
- **postconditions:** подпись задана
- **events emitted:** _нет_

### `Change(text, at) error`

- **params:** текст, время
- **returns:** `ErrInvalidSignature`
- **preconditions:** текст проходит ограничения
- **postconditions:** новый `Text`; прежние записи хранят свою подпись
- **events emitted:** _нет_

## Invariants

1. **Подпись человека не «агент».** Иначе правку человека прочли бы как правку агента. Гарантируется конструктором.
2. **Запись человека без подписи не проходит.** Кабинет просит подпись перед первой записью, где она нужна.
   Гарантируется пишущими use-case'ами: они берут подпись этим агрегатом и отказывают `ErrSignatureMissing`.
3. **Смена подписи не меняет записанное.** Подпись копируется в запись при записи.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewSignature` | exists | — | — |
| exists | `Change` | exists | — | — |

## Boundary

- **Внутри:** root entity `Signature`
- **Снаружи (только по ID):** _нет_

## Contained Entities

- root: `Signature` (этот файл)
- _нет child entities — aggregate-of-one_

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

- _нет: `Text` — строка с ограничениями конструктора_

## Events

### Emits

- _нет на старте_

### Consumes

- _нет_

## Relations

- _нет_

## Use Cases

- [`SetSignature`](use-cases/SetSignature.md)
