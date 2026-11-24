---
# иллюстрация: агрегат демо-кабинета фикстуры cabinet-fsd — для самопроверок утилит скилла, не данные проекта
id: intake.Request
kind: aggregate
context: intake
name: Request
status: draft
relations: []
emits: []
consumes: []
---

# Request

> Заявка на замер: клиент просит приехать и снять размеры квартиры до сметы.

## Identity

- **ID type:** UUID v7
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** optimistic-lock (version)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ID` | RequestID (UUID v7) | yes | стабильный идентификатор |
| `Number` | string | yes | номер заявки для клиента и офиса |
| `Client` | string | yes | имя или фамилия клиента |
| `Address` | string | yes | адрес объекта |
| `Phone` | Phone (VO) | yes | телефон клиента |
| `VisitDate` | datetime | no | дата и время замера |
| `Status` | RequestStatus (VO) | yes | `new` · `scheduled` · `measured` · `declined` |
| `Surveyor` | string | no | замерщик, который выезжает на объект |

## Invariants

1. **У назначенного замера есть дата и замерщик.** Гарантируется методом `ScheduleVisit`.
2. **Замер отмечается только у назначенной заявки.** Гарантируется методом `MarkMeasured`.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewRequest` | `new` | — | создана заявка |
| `new` | `ScheduleVisit` | `scheduled` | есть дата и замерщик | — |
| `scheduled` | `MarkMeasured` | `measured` | — | — |
| `new` | `Decline` | `declined` | — | — |

## Value Objects

### `Phone`

- **Properties:** `value: string` — десять цифр после +7
- **Invariants:** номер начинается с +7
- **Equality:** by value

### `RequestStatus`

- **Properties:** `value: string` — `new`, `scheduled`, `measured`, `declined`
- **Invariants:** значение из перечня; терминальные — `measured` и `declined`
- **Equality:** by value
