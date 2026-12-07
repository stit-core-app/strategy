---
id: xpm.RestoreMap
kind: use-case
context: xpm
name: RestoreMap
status: stable
relations: [xpm.Map, xpm.Prep]
emits: []
consumes: []
---

# RestoreMap

> Загрузка из файлов сохраняет то, чего нет в журнале, — порядок списков карты и учёт записей встреч — и собирает
> карту с подготовкой из восстановленного журнала. Выпуск 0.1; показ подготовки — 0.2+.

## Actor

- **Role:** system — `exchange`
- **Channel:** internal (порт `MapRestorer`, `Trusted`)

## Inputs

| field | type | required | description |
|---|---|---|---|
| `ProjectID` | string | yes | проект |
| `Map` | ElementRef | yes | адрес карты |
| `Document` | MapDocument | yes | разобранный `map.yaml` — из него порядок списков |
| `Transcripts` | TranscriptLog | no | учёт записей встреч; пусто — файла нет |
| `Remove` | bool | no | карту убирают из базы — решение человека или уход нетронутой карты встроенного проекта (`exchange.RetireBuiltinMaps`) |

## Outputs

- **On success:** `MapChangeDTO` — версия и статус карты
- **On failure:** см. Errors

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `MapJournal` | восстановленный журнал и отложенный перенос | адаптер в `module/adapters.go` поверх `journal.Trusted` | `—` | `—` |
| `MapRepository` | порядок списков и сохранённая сборка | postgres | `—` | `—` |
| `PrepRepository` | подготовка и учёт записей | postgres | `—` | `—` |
| `LayerSchema` | схема слоя для проверки документа | адаптер `infra/schema`: схема из образа приложения — та же, по которой утилита слоя проверяет файлы | `—` | `—` |

## Steps

1. **Remove:** у `Remove` — `MapRepository.Delete`, `PrepRepository.Delete` и выход.
2. **Load:** `MapJournal.Effective` на последнюю версию и отложенный перенос — в транзакции загрузки, после
   `journal.RestoreJournal`.
3. **Apply:** `Map.Rebuild` с порядком из `Document`, `Map.Validate(LayerSchema)`; собранная карта не совпала с
   `Document` → `ErrTransferMismatch`. `Prep.Rebuild` с `Transcripts`.
4. **Persist:** `MapRepository.SaveOrder`, `MapRepository.SaveBuild`, `PrepRepository.Save`.
5. **Return DTO.**

## Called aggregate methods

- [`Map.Rebuild`](../Map.md)
- [`Map.Validate`](../Map.md)
- [`Prep.Rebuild`](../Prep.md)

## Events emitted

- _нет_ — загрузка в журнал не пишет

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrInvalidMap` · `ErrBrokenReference` | собранная карта невалидна | 422 |
| `ErrTransferMismatch` | журнал с переносом не дал карту из файла — ошибка расчёта переноса, загрузка откатывается | 500 |
| `ErrInvalidPrep` | подготовка не по форме | 422 |

## Idempotency

- **Strategy:** natural — те же файлы и журнал дают ту же карту
- **Duplicate outcome:** без изменений

## Side effects beyond the aggregate

- Сохраняет карту (`xpm.Map`) и подготовку (`xpm.Prep`) в одной транзакции загрузки: папка загружается целиком или
  никак.
