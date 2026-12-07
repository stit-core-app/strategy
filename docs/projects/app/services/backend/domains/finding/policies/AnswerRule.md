---
id: finding.AnswerRule
kind: policy
context: finding
name: AnswerRule
status: stable
relations: []
emits: []
consumes: []
---

# AnswerRule

> Решает, можно ли ответить на находку решением, и требует причину там, где её требует канон.

## Kind of decision

- **Type:** validation
- **Pure:** yes (без БД/сети/времени)

## Inputs

| field | type | description |
|---|---|---|
| `Finding` | Finding | находка: аудит, код, тяжесть |
| `Answer` | enum | `править` · `принята` · `ложная` · `открыта` |
| `Why` | string | причина |
| `ClosedByActionCodes` | []string | коды правил, которые закрывает действие, — их утилита передаёт общей проверке |

## Rules

1. Ошибку проверки слоя ответом не закрывают — её исправляют.
2. Находку с кодом из `ClosedByActionCodes` решением не закрывают: условие выполняют или отмечают в самой записи.
3. У `принята` и `ложная` причина обязательна.
4. Ответ `открыта` — «Отменить» — возвращает находку из любого ответа: решение снимается, у машинной находки уходит
   запись или метка.

## Outcomes

| outcome | when | error |
|---|---|---|
| `allow` | правила 1–3 держатся | — |
| `deny` | ошибка утилиты или код из `ClosedByActionCodes` | `ErrAnswerNotAllowed` |
| `deny` | нет причины у `принята` или `ложная` | `ErrWhyRequired` |

## Composition

- _самостоятельна_

## Used by

- [`finding.AnswerFinding`](../use-cases/AnswerFinding.md) — на шаге Validate
