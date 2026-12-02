# comment — Bounded Context

> Комментарии — общая форма всех методов: ветка у элемента карты или подготовки, первая запись — вопрос, сомнение или
> поправка, дальше ответы. Пишут их человек и агент; в журнал правок комментарии не идут и версию не двигают.

## Purpose

- _что делаем_: заводим ветку у элемента, дописываем ответы, решаем ветку и открываем снова, удаляем ветку и
  возвращаем удалённую; номера веток в карте растут; ветка удалённого элемента живёт со своим адресом, пока её не решат.
- _чего не делаем_: правку карты комментарий не делает; есть ли элемент с адресом, решает контекст метода (находка
  проверки); файл комментариев пишет `exchange`.

## Capabilities

- `capability:comment-element` (web, agent-api) — выпуск 0.1.

## Aggregates

| aggregate | role |
|---|---|
| [`Thread`](Thread.md) | ветка комментариев у элемента |

## Use cases

| operation | actor | brief |
|---|---|---|
| [`PostComment`](use-cases/PostComment.md) | человек · агент | начать ветку или ответить в ней |
| [`ResolveThread`](use-cases/ResolveThread.md) | человек · агент | решить ветку или открыть снова |
| [`DeleteThread`](use-cases/DeleteThread.md) | человек · агент | удалить ветку или вернуть удалённую отменой |
| `ListThreads` | человек · агент | ветки карты: открытые и решённые, у элемента или все |
| [`RestoreThreads`](use-cases/RestoreThreads.md) | система (`exchange`) | заменить ветки карты ветками из файла комментариев при загрузке |

Use-case'ы чтения (`Get<Name>`, `List<Name>s`) получают файл, только когда несут бизнес-правила; тривиальная выборка — строкой без ссылки (канон слоя, абзац «Use-case'ы чтения» в § Обязательные секции по kind).

## Events

### Published (исходящие)

| event | trigger | consumers |
|---|---|---|
| [`ThreadChanged`](events/ThreadChanged.md) | после `PostComment`, `ResolveThread`, `DeleteThread` | `exchange` (воркер `map-files-writer`) |

### Subscribed (входящие)

| event | source | reaction |
|---|---|---|
| _нет_ | — | — |

## Cross-context dependencies

| direction | other context | nature |
|---|---|---|
| outbound | `project` | порт `MapFolderGate` — сверка файлов, архив проекта, карта только для чтения |
| outbound | `project` | порт `SignatureReader` — подпись человека |
| inbound | `exchange` | порт `ThreadsReader` — ветки карты для файла комментариев; `RestoreThreads` при загрузке |

## Ubiquitous Language

| Бизнес-термин | В коде | Синонимы | Не путать с |
|---|---|---|---|
| Комментарий, ветка | `comment.Thread` | замечание, заметка | находка проверки — её пишет аудит |
| Запись ветки | `Thread.Posts[]` | ответ | правка карты |
| Решить ветку | `Thread.Resolve` | закрыть | удалить ветку |

## Glossary notes

- Слово кабинета — «комментарий»; «ветка» — в каноне и коде.

## Architecture notes

- Комментарии к линии и барьеру пишут у их точки: своих адресов у линии и барьера нет (адреса карты в каноне слоя
  КПО).
