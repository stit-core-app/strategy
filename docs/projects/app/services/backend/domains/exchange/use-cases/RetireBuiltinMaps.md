---
id: exchange.RetireBuiltinMaps
kind: use-case
context: exchange
name: RetireBuiltinMaps
status: stable
relations: []
emits: []
consumes: []
---

# RetireBuiltinMaps

> Новый образ приложения и карты встроенных проектов. Карту, которую после загрузки приложением не трогали, а в описи
> образа её нет или её файлы в образе другие, сервис убирает — каждую одной транзакцией: журнал, карту и ветки
> комментариев из базы, папку из базы и её файлы с диска. Карта описи потом ложится из образа заново и загружается, а
> лишняя уходит совсем. Карту с правками человека или агента сервис оставляет как есть, есть она в описи или нет;
> файлы карты не прочесть — карту не трогает. Прогон — при старте приложения и по таймеру.

## Actor

- **Role:** system — воркер `project-loader`
- **Channel:** scheduled job — при старте приложения и по таймеру, после `project.EnsureBuiltinProjects`

## Inputs

| field | type | required | description |
|---|---|---|---|
| `Projects` | []ProjectID | yes | встроенные проекты, которые завёл `project.EnsureBuiltinProjects`; пусто — встроенных проектов на этом устройстве нет, прогону делать нечего |

## Outputs

- **On success:** убрана ли хоть одна карта; файлы убранных карт описи уже снова в папках проектов, загружает их
  следующий шаг воркера — `LoadMapFolder` в режиме `сборка`
- **On failure:** см. Errors; отказ одной карты — в лог, остальные карты идут

## Dependencies

| port | purpose | adapter | integration | functions |
|---|---|---|---|---|
| `Builtin` | карты встроенного проекта, которые пора взять из образа заново, папка карты под замком с проверкой снова, уход папки из базы и её файлов с диска (`project.RetireBuiltinMap`); файлы карт описи снова в папки проектов (`project.EnsureBuiltinProjects`) | адаптер в `module/adapters_builtin.go` поверх `project.Trusted` | `—` | `—` |
| `JournalRestorer` | убрать журнал карты с правками (`journal.RestoreJournal`, `Remove`) | адаптер поверх `journal.Trusted` | `—` | `—` |
| `MapRestorer` | убрать карту (`xpm.RestoreMap`, `Remove`) | адаптер поверх `xpm.Trusted` | `—` | `—` |
| `ContextRestorer` | убрать ветки комментариев карты (`comment.RestoreThreads`, `Remove`) | адаптер поверх `comment.Trusted` | `—` | `—` |
| `Transactor` | одна транзакция на карту | `pgkit` | `—` | `—` |

## Steps

1. **Select:** по каждому проекту — `Builtin.Stale` (`project.RetireBuiltinMap`, шаг `найти`, загрузчик
   `приложение`) — карты, которые пора взять из образа заново.
2. **Retire:** по каждой такой карте — `Transactor`, своя транзакция: `Builtin.BeginRetire` — папка под замком,
   проверка снова, уже не пора (карту тронули, пока шла проверка) — выход без изменений; `JournalRestorer.Remove`;
   `MapRestorer.Remove`; `ContextRestorer.Remove`; последним — `Builtin.Retire`: папка из базы, файлы с диска.
   Отказ любого шага — транзакция откатывается, у карты не убрано ничего; отказ — в лог, следующие карты идут, а
   следующий прогон находит карту снова.
3. **Place again:** убрана хоть одна карта — `Builtin.Ensure` (`project.EnsureBuiltinProjects`): файлы карт описи,
   папки которых ушли из базы, ложатся из образа заново.
4. **Return.**

## Called aggregate methods

- _нет_ — нетронута ли карта и пора ли её брать заново, решает `project.RetireBuiltinMap` через порт `Builtin`
  (`MapFolder.Pristine`)

## Events emitted

- _нет_ — карты из папок загружает тот же воркер следующим шагом

## Errors

| sentinel | when | HTTP status |
|---|---|---|
| `ErrMapNotFound` | встроенного проекта или папки карты нет: на выборе карт прогон стоит до следующего, у карты — отказ в лог | — |
| `ErrFilesChanged` | файл папки карты сохранён мимо приложения после проверки — карта не убрана, отказ в лог | — |
| `ErrInvalidMapFiles` | файл папки карты не прочесть — карта не убрана, отказ в лог | — |
| `ErrStrategyUnavailable` | папка проекта в папке данных приложения недоступна — карта не убрана, отказ в лог | — |

## Idempotency

- **Strategy:** natural — убранную карту следующий прогон не находит, неубранную находит снова
- **Duplicate outcome:** при том же образе и тех же файлах ничего не меняется

## Side effects beyond the aggregate

- Убирает одной транзакцией на карту журнал с правками (`journal.Journal`), карту (`xpm.Map`), ветки комментариев
  (`comment.Thread`) и папку (`project.MapFolder`), а файлы папки — с диска последними. Исключение из «одна
  транзакция — один агрегат» обосновано каноном обмена, как у `LoadMapFolder`: карта уходит целиком или никак, иначе
  база разойдётся с файлами; при любой остановке ни база, ни файлы карты не меняются.
- Кладёт файлы убранных карт описи из образа в папки встроенных проектов (`project.EnsureBuiltinProjects`).
