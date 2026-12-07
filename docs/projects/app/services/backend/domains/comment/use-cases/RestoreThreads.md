---
id: comment.RestoreThreads
kind: use-case
context: comment
name: RestoreThreads
status: stable
relations: [comment.Thread]
emits: []
consumes: []
---

# RestoreThreads

> Загрузка из файлов заменяет ветки карты ветками из файла комментариев, как есть. Удалённое раньше вернуть уже
> нельзя. Выпуск 0.1.

## Actor

- **Role:** system — `exchange`
- **Channel:** internal (порт `ContextRestorer`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `Threads` | []ThreadRecord | yes | ветки из `map.comments.yaml`; пусто — файла нет |
| `Remove` | bool | no | карту убирают из базы — решение человека или уход нетронутой карты встроенного проекта (`exchange.RetireBuiltinMaps`) |

## Outputs

- **On success:** void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `ThreadRepository` | ветки карты, вместе с удалёнными | postgres | `—` | `—` |

## Steps

1. **Validate inputs:** каждая ветка — `Thread.LoadThread`: записи по порядку и по времени, у решённой есть кто и когда.
2. **Persist:** `ThreadRepository.ReplaceForMap` в транзакции загрузки: номера — из файла, удалённые раньше ветки
   уходят; у `Remove` — удалить все ветки карты.
3. **Return.**

## Called aggregate methods

- [`Thread.LoadThread`](../Thread.md)

## Events emitted

- _нет_ — файлы уже такие, писать их заново незачем

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidThread` | ветка файла не по форме | 422 |

## Idempotency

- **Strategy:** natural — те же записи файлов дают те же записи базы
- **Duplicate outcome:** без изменений

## Side effects beyond the aggregate

- Меняет все записи карты этого вида одной транзакцией загрузки: папка загружается целиком или никак.
