---
id: finding.RestoreFindings
kind: use-case
context: finding
name: RestoreFindings
status: stable
relations: [finding.Finding]
emits: []
consumes: []
---

# RestoreFindings

> Загрузка из файлов заменяет находки карты находками из файла находок, как есть, вместе с решениями. Выпуск 0.1 —
> хранить как есть, чтобы запись файлов их не потеряла; работа с находками — 0.3.

## Actor

- **Role:** system — `exchange`
- **Channel:** internal (порт `ContextRestorer`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `Findings` | []FindingRecord | yes | находки из `map.findings.yaml`; пусто — файла нет |
| `Remove` | bool | no | карту убирают из базы — решение человека |

## Outputs

- **On success:** void
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `FindingRepository` | находки карты | postgres | `—` | `—` |

## Steps

1. **Validate inputs:** каждая находка — `Finding.LoadFinding`: поля, состояние и решение — по форме.
2. **Persist:** `FindingRepository.ReplaceForMap` в транзакции загрузки; у `Remove` — удалить все находки карты.
3. **Return.**

## Called aggregate methods

- [`Finding.LoadFinding`](../Finding.md)

## Events emitted

- _нет_ — файлы уже такие, писать их заново незачем

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidFinding` | находка файла не по форме | 422 |

## Idempotency

- **Strategy:** natural — те же записи файлов дают те же записи базы
- **Duplicate outcome:** без изменений

## Side effects beyond the aggregate

- Меняет все записи карты этого вида одной транзакцией загрузки: папка загружается целиком или никак.
