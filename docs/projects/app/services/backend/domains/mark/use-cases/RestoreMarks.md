---
id: mark.RestoreMarks
kind: use-case
context: mark
name: RestoreMarks
status: stable
relations: [mark.Mark]
emits: []
consumes: []
---

# RestoreMarks

> Загрузка из файлов заменяет метки карты метками из файла меток, как есть. Выпуск 0.1 — хранить как есть, чтобы запись
> файлов их не потеряла; работа с метками — 0.3.

## Actor

- **Role:** system — `exchange`
- **Channel:** internal (порт `ContextRestorer`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `Marks` | []MarkRecord | yes | метки из `map.marks.yaml`; пусто — файла нет |
| `Remove` | bool | no | карту убирают из базы — решение человека |

## Outputs

- **On success:** void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `MarkRepository` | метки карты | postgres | `—` | `—` |

## Steps

1. **Validate inputs:** каждая метка — `Mark.LoadMark`: вид из списка, пояснение есть.
2. **Persist:** `MarkRepository.ReplaceForMap` в транзакции загрузки; у `Remove` — удалить все метки карты.
3. **Return.**

## Called aggregate methods

- [`Mark.LoadMark`](../Mark.md)

## Events emitted

- _нет_ — файлы уже такие, писать их заново незачем

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidMark` | метка файла не по форме | 422 |

## Idempotency

- **Strategy:** natural — те же записи файлов дают те же записи базы
- **Duplicate outcome:** без изменений

## Side effects beyond the aggregate

- Меняет все записи карты этого вида одной транзакцией загрузки: папка загружается целиком или никак.
