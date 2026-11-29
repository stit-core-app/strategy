---
name: cross-audit
description: "Сквозной семантический аудит между слоями роем агентов: общие слои (бизнес, AJTBD, SWOT, Карта гипотез, Карта процесса-опыта) против каждого проекта, внутри проекта — продукт, interface, поверхности, страницы и облик, сервисы и домены, стыки проектов и ИТ-периметр. Ищет смысловые разрывы и тупики; только отчёт. Звать перед коммитом правок в нескольких слоях и после крупного обновления слоя; аргументы — проект, угол, `--quick`."
---

# cross-audit

Сквозной семантический аудит **между слоями** документации. Общие слои —
один экземпляр на бизнес; продуктовые — по проекту, каждый в своей папке
`docs/projects/<project-slug>/`:

- `docs/business/` — профиль бизнеса, реестр проблем `business-problem.md`
  (строка = проблема) и стейкхолдеры; общий.
- `docs/ajtbd/` — сегменты по работам и граф работ Advanced JTBD; общий.
- `docs/swot/` — Связанный SWOT-анализ: папка на анализ `<analysis>/swot.yaml`,
  рамка анализа ссылается на строки реестра проблем; общий.
- `docs/hypothesis-map/` — Карта гипотез: папка на карту `<map>/`, карта
  `map.yaml` (цели, метрики, субъекты с мотивами, гипотезы, задачи — по
  номерам автора: Ц-1, Г-2) и её связи `refs` со слоями; карт несколько —
  по контурам; к проблеме бизнеса привязана верхняя цель, остальное —
  по цепочке; общий, может отсутствовать.
- `docs/xpm/` — Карта процесса-опыта: папка на процесс `<map>/`, карта
  `map.yaml` (дорожки, точки, линии, каналы, барьеры) и её связи со слоями;
  общий, может отсутствовать.
- `docs/projects/project-map.md` — граф межпроектных стыков; общий.
- `docs/projects/infrastructure/` — ИТ-периметр бизнеса (server · runtime ·
  shared-platform · job · placement); один на бизнес, может отсутствовать,
  пока у бизнеса нет сервисов.
- `docs/projects/<slug>/` — продукт: `vision.md`, реестр-хребет
  `surface.md`, корневые kind `user` · `object` · `action` ·
  `integration` · `boundary` · `constraint` · `market`,
  `capability/<surface>.md` и файлы уровня продукта — факты `facts.yaml` и
  голос `voice*.yaml`.
- Внутри проекта, по поверхности: `interface/<surface>/` (Карта реализации
  историй `story-map.yaml` с её связями `refs` и навигация со сценариями
  `ia.yaml`) и композиция — `screens/<surface>/`, для `web` рода `landing`
  и `site` — слой страницы `site/<surface>/` (interface и экранов у него
  нет), для `type: bot` — `telegram-bot-flow/<surface>/`, для
  `type: mobile` — `mobile/<surface>/`. Любая из этих папок может
  отсутствовать.
- Облик продукта — `design/` (бренд, дизайн-система, бриф на вид кабинета)
  и `design/<surface>/` у поверхностей маршрута дизайна (`web`, `admin`,
  `desktop`, `embed`): арт-дирекция, холст, приёмка `REVIEW.md`, манифест
  готовности `ready.yaml`.
- Внутри проекта, если есть бэкенд: `services/` (реестры `service.md` ·
  `platform.md`, `architecture.md`, паспорта `services/<svc>/README.md`) и
  домены сервисов `services/<svc>/domains/<ctx>/` — по bounded-context,
  surface-агностичны.

`docs/projects/_template/` — канон формы, не данные проекта; в аудит не
входит.

**Поверхность (surface) — ось продукта.** Реестр `surface.md` объявляет
поверхности, их slug'и партиционируют `capability/<surface>.md`,
`interface/<surface>/`, композицию и `design/<surface>/`; род
веб-поверхности `web-kind` выбирает композицию — слой страницы у `landing`
и `site`, interface и экраны у `app`. Корневые kind продукта, файлы уровня
продукта, облик продукта и домены кросс-поверхностны. Поэтому угол
раскрывается в одну из четырёх единиц:

- **верхнеуровневый** — один агент на прогон (общие слои, граф стыков,
  периметр, M:N продуктов с проблемами и карт процесса с продуктами);
- **пара** `проект × lens` — цель угла корневая (`vision`, `user`,
  `integration`) или кросс-поверхностная (сервисы, факты продукта, обещания
  всех страниц);
- **тройка** `проект × поверхность × lens` — source или destination угла
  лежит в папке поверхности;
- **один агент на проект по всем поверхностям** — `dataitems-crosssurface`.

Проблемы бизнеса и продукты связаны M:N через `vision.addresses-problem`,
поэтому углы business-problem ↔ продукт скоупятся к проблемам, которые
закрывает конкретный проект.

Аудит не валидирует slug между слоями: связи семантические
(`docs/projects/_template/project/README.md`), и агент решает смыслом,
соответствует ли запись одного слоя записи другого. Адреса связей карт
методов (`refs` с `ref`, `rel`, `why` — `.claude/rules/method-layers.md`
§2) сверяют их утилиты — у Карты гипотез `hm.py check`, у SWOT
`swot.py check`, у interface — `sim.py check`; угол смотрит, о том ли
связь по смыслу, держит ли её пояснение `why` и есть ли обратная сторона.

## Точки входа

| вызов | поведение |
|---|---|
| `/cross-audit` | полный прогон: верхнеуровневые углы один раз + пары и тройки по каждому проекту + `dataitems-crosssurface` |
| `/cross-audit <slug>` | один проект (его пары и тройки по его поверхностям) + верхнеуровневые углы один раз |
| `/cross-audit <lens>` | один угол: пара — по всем проектам, тройка — по всем проектам × их поверхностям; сузить до проекта — `/cross-audit <slug> <lens>` |
| `/cross-audit --quick` | быстрый прогон: три foundation-угла продукт ↔ interface (`user-carrier`, `capability-story`, `surface-zone`) по каждому проекту × поверхности, `goal-vision` и `subject-user` по каждому проекту как быстрый upstream-чек, `addresses-problem-bizproblem` один раз |

## Углы и их скоуп

Карточка каждого угла (source, destination, «применим если», что искать,
промпт-добавка) и сводная карта углов — `references/angles.md`.

- **Верхнеуровневые** (20): `factor-business`, `currentmetric-metric`, `material-refs`,
  `addresses-problem-bizproblem` (M:N над всеми проектами),
  `segmentproblem-bizproblem`, `segment-subject`, `solution-business`,
  `business-segment`, `prospective-consistency`, `provenance-upstream`,
  `stakeholder-subject`, `stakeholder-factor`, `stakeholder-strategy`,
  `xpm-business`, `xpm-ajtbd`, `xpm-hypothesis`, `xpm-project` (M:N карт
  процесса с проектами), `projectmap-reciprocity`, `service-placement`,
  `platform-shared`.
- **Пары `проект × lens`** (9): `goal-vision`, `subject-user` (скоуп — к
  проблемам проекта), `segment-user`, `job-vision`, `segmentproblem-vision`,
  `integration-crossproject`, `service-capability`, `facts-business` (факты
  продукта против бизнеса), `promise-product` (обещания страниц сайта и
  лендинга против продукта).
- **Тройки `проект × поверхность × lens`** (24): `surface-capability`,
  `mechanic-capability`, `bet-capability`, `capability-hypothesis`,
  `capability-job`, `user-carrier`, `capability-story`, `story-job`,
  `story-task`, `surface-zone`, `surface-screen`,
  `surface-botflow`, `botflow-domain`, `botflow-service` (три последних —
  только `type: bot`), `surface-mobile`, `mobile-domain`, `mobile-service`,
  `mobile-web` (четыре последних — только `type: mobile`),
  `capability-domain`, `integration-domain`, `surface-service`,
  `constraint-surface`, `market-capability`, `surface-design` (только
  поверхности маршрута дизайна — `web`, `admin`, `desktop`, `embed`).
- **Один агент на проект**: `dataitems-crosssurface` — только при ≥2
  поверхностях с картой `interface/<surface>/story-map.yaml`.

## Что делать при запуске

1. Освежить каноны формы: форму связей слоёв методов
   `.claude/rules/method-layers.md`, `docs/business/README.md`, `docs/ajtbd/README.md`,
   `docs/swot/README.md`, `docs/hypothesis-map/README.md`, `docs/xpm/README.md`,
   `docs/projects/README.md`, `docs/projects/_template/project/README.md`,
   `docs/projects/_template/project/{surface,capability,integration}.md`,
   `docs/projects/project-map.md`, `docs/projects/_template/interface/README.md`,
   каноны слоя страницы и слоя дизайна `docs/projects/_template/site/README.md`
   и `docs/projects/_template/design/README.md`
   и те из `docs/projects/_template/{services,screens,telegram-bot-flow,mobile}/README.md`
   и `docs/projects/infrastructure/README.md`, что существуют.
2. Прочитать `references/angles.md` — карточки углов.
3. **Перечислить проекты:** подкаталоги `docs/projects/`, кроме
   `_template` (канон формы) и `infrastructure/` (периметр бизнеса);
   `project-map.md` — файл, не проект. С аргументом `<slug>` — один проект.
4. **Перечислить поверхности** каждого проекта по строкам `surface.md`
   (slug, `type` и род `web-kind`).
5. **Проверить, какие слои есть:** `services/` с доменами,
   `screens/<surface>/`, `site/<surface>/`, `telegram-bot-flow/<surface>/`,
   `mobile/<surface>/`, файлы уровня продукта (`facts.yaml`), `design/` и
   `design/<surface>/`, `docs/projects/infrastructure/`, карты
   `docs/xpm/*/map.yaml` и `docs/hypothesis-map/*/map.yaml` — каждый может
   отсутствовать независимо.
6. **Раскрыть углы** по скоупу (по аргументам или полным прогоном):
   верхнеуровневый — один агент; пара — агент на `(проект × lens)`; тройка —
   агент на `(проект × поверхность × lens)` для каждой поверхности проекта;
   `dataitems-crosssurface` — агент на проект. Единица, для которой нет
   нужного слоя или папки поверхности либо угол не подходит к `type`
   поверхности (условие «Применим если» в карточке), пропускается с
   пометкой в отчёте, почему именно; у других проектов и поверхностей тот же
   угол отрабатывает.
7. **Спавнить агентов** — все в одном сообщении, параллельно (см. «Рой
   агентов»). Рой = верхнеуровневые + Σ по проектам (пары + поверхности ×
   тройки + `dataitems-crosssurface`).
8. Собрать ответы: у каждого агента — массив findings по схеме
   `references/findings-format.md` с проектом и, для троек, поверхностью.
9. Сгруппировать findings по `(проект, поверхность, угол)`, внутри —
   по severity; верхнеуровневые — отдельной группой «общие слои».
10. Пройти с аналитиком top-K findings через `AskUserQuestion` (см.
    «Решения аналитика»).
11. Перезаписать `audit-state/last-report.md` reasoning-trace'ом и решениями.

Формат чат-отчёта, шаблоны `audit-state/last-report.md` и
`audit-state/suppressions.md` — `references/output-formats.md`; прочитай его
перед шагами 9–11.

Отчёт в чат идёт словами: итог и ходы — первыми, находка — «что нарушено →
чем грозит → как исправить», имя угла и уровень — в скобках в конце; дефект
самой проверки — строкой отчёта, а не вопросом
(`references/output-formats.md § Отчёт в чат`, `.claude/rules/guiding.md`
§4, §5).

## Рой агентов

Спавн — через `Agent`, `subagent_type: general-purpose`: агенту нужны
`Read` для файлов слоёв, `Grep` для быстрых проверок упоминаний и, если
угол требует внешнего контекста, `WebSearch` (например, проверить, что
constraint типа `regulation` действительно применим к нише).

Каждый агент получает:

- проект (`<project-slug>`) — для пар и троек; для верхнеуровневых —
  пометку «общие слои»;
- поверхность (`<surface>`) — только для троек;
- пути к двум сверяемым слоям с уже подставленными `<project-slug>` и
  `<surface>` (например, `docs/projects/<slug>/capability/<surface>.md` и
  `docs/projects/<slug>/interface/<surface>/story-map.yaml`);
- свой угол и промпт-добавку из его карточки в `references/angles.md`;
- схему findings из `references/findings-format.md`;
- для углов business-problem ↔ продукт — список проблем, которые закрывает
  проект (`vision.addresses-problem`), чтобы сопоставление шло по ним, а не
  по всему реестру; элементы Карты гипотез относятся к проблеме по цепочке
  от верхней цели (`.claude/skills/hypothesis-map-audit/SKILL.md § Раскладка
  по проблемам бизнеса`);
- релевантные его единице suppressions (см. «Suppressions»).

### Промпт-каркас для агента

```
Lens: <name>
Project: <project-slug>   (для верхнеуровневых углов — «общие слои»)
Surface: <surface>        (только для троек; иначе «—»)
Source layer: <path-1>    (<project-slug> и <surface> уже подставлены)
Destination layer: <path-2>
Проблемы проекта (для углов swot/hypothesis-map ↔ продукт): [<business-problem-slug>, ...]

Задача: семантически сопоставить записи source и destination и найти
тупики, противоречия и потери покрытия. Это не slug-валидация: соответствует
ли запись X записи Y, решаешь по смыслу. Держись границ проекта
<project-slug>; для троек — поверхности <surface>, для углов
business-problem ↔ продукт — перечисленных проблем. Запись чужой поверхности
проверяет агент той поверхности, поэтому её отсутствие здесь — не дыра.

Прочитай:
- <файлы source>
- <файлы destination>
- ветку state этих слоёв в дереве `../entrypoint/state/`, если она есть:
  для пар — `projects/<project-slug>/project/`, для троек —
  `projects/<project-slug>/{interface,screens,telegram-bot-flow,mobile}/<surface>/`;
  у углов слоя страницы и дизайна — `projects/<project-slug>/site/` и
  `projects/<project-slug>/design/` (заметки пропусков `_phase-jump.md`
  говорят, что пропущено намеренно и записано долгом); у углов карты
  процесса — заметки карт `xpm/<map>/<map>.md`, у углов Карты гипотез —
  `hypothesis-map/<map>/<map>.md` (решения и открытые вопросы карты).

Что искать:
<промпт-добавка угла из angles.md>

<suppressions для этой единицы — блок из findings-format.md, если есть>

Работаешь только на чтение: артефакты не правишь. Ответ — JSON-массив
findings по приложенной схеме, без текста вокруг: ответы всех агентов
сводятся в один отчёт. Пустой массив [] — нормальный результат, если слои
согласованы; находки ради количества не нужны.
```

## Уровни тяжести

| severity | смысл | пример |
|---|---|---|
| `error` | Семантический тупик, ломает целостность | пользователь поверхности, к которому не сводится ни один носитель её карты `interface/<surface>/story-map.yaml`; поверхность реестра без возможностей (пустой `capability/<surface>.md`); поверхность без зон; интеграция к соседнему проекту без ребра в `project-map.md`; `integration.sibling-project` на несуществующий проект; `vision.addresses-problem` на несуществующую проблему; страница обещает то, что продукт намеренно не делает; закрытая композиция поверхности без единого принятого макета |
| `warning` | Подозрительная несостыковка | возможность поверхности «впритык» по историям её карты; связь истории с возможностью или задачей Карты гипотез, которую пояснение по смыслу не держит; возможность в `capability/<surface>.md`, чьи `user` не входят в `surface.user`; ребро `project-map` без опорной integration; constraint не привязан ни к поверхности, ни к её интеграции; факт страницы старше текущего числа бизнеса о той же величине; лендинг без бэкенда без записанного решения |
| `hint` | Гипотеза / возможная новая capability | market показывает gap — у поверхности нет возможности на эту территорию; история поверхности без связи с возможностью; один бизнес-объект на разных поверхностях сведён к разным объектам глоссария; проблема в `business-problem`, которую не закрывает ни один проект; награда или сертификат бизнеса, которых нет в фактах страницы |

## Решения аналитика

После отчёта — `AskUserQuestion` по каждому top-K finding, до 4 в раунде:

- «Принять как корректное» — finding записывается в last-report как
  принятый; его можно подавить на следующих прогонах (см. «Suppressions»).
- «Действительно нужно править» — finding идёт в next-actions: скилл
  называет, что запустить (`/project-deep-dive`, `/interface-deep-dive` и
  т. п.), а запускает аналитик.
- «Находка ложная» (false positive) — записывается в suppressions, и на
  следующих прогонах эта находка не всплывает.
- «Обсудить позже» — остаётся в last-report без решения.

## `audit-state/`

Отчёт один на прогон (проекты внутри него), поэтому лежит рядом со
скиллом: `.claude/skills/cross-audit/audit-state/last-report.md`. Каждый
прогон перезаписывает его reasoning-trace'ом и решениями аналитика.

## Suppressions

Findings с решением «false positive» сохраняются в
`.claude/skills/cross-audit/audit-state/suppressions.md` (формат записи —
`references/output-formats.md`). Запись несёт `project` (для
верхнеуровневых углов — `—`) и `surface` (для пар и верхнеуровневых — `—`),
чтобы подавление в одной поверхности или проекте не глушило тот же паттерн
в другой. На следующем прогоне агент получает suppressions своей единицы
`(проект, поверхность, lens)` и не генерирует подпадающие под них
findings — решает по смыслу, не строковым совпадением. Удалённая вручную
запись снова даёт находке всплыть.

## Границы

- **Территория — кросс-слойные рёбра.** Структуру внутри слоя держат узкие
  аудиты: `/project-audit` (в т.ч. файл `capability/<surface>.md` без
  поверхности в реестре и поверхность без файла возможностей),
  `/interface-audit` (папка поверхности вне реестра; машинная проверка
  `sim.py check` — ссылки внутри папки, циклы зон, форма адреса и род
  связей), `/screen-audit` (папка поверхности вне реестра, битые
  внутрислойные slug), `/fsd-audit` (карта слайсов фронтовой
  поверхности), `/design-audit` (слой страницы и слой дизайна:
  схемы, покрытие слотов текстами, фактами и ассетами, структура фактов,
  свежесть входа холста, копий, приёмки и манифеста),
  `/telegram-bot-flow-audit`,
  `/mobile-audit`, `/service-audit` (дубли, папки вне реестра, парность
  produces/consumes), `/infrastructure-audit` (битые рефы placement).
  Методологию внутри слоя держат `/swot-audit` (в пределах анализа),
  `/hypothesis-map-audit` (машинная проверка `hm.py check` — в том числе
  адреса связей — и лучи в пределах карты, находки — по проблемам),
  `/ajtbd-audit` (в пределах сегмента) и `/xpm-audit` (в пределах карты).
  Cross-audit смотрит семантику между слоями: для кого
  поверхность, что чем покрыто, сходятся ли стороны стыка, принят ли дизайн
  у закрытой композиции, не спорят ли факты страницы с бизнесом и не
  обещает ли страница того, чего продукт не делает.
- **Поверхностная изоляция.** Агент тройки сопоставляет только в пределах
  своей `<surface>`; кросс-поверхностные вопросы ведут отдельные углы
  (`dataitems-crosssurface`, `mobile-web` и обратные стороны
  `mechanic-`/`bet-`/`capability-*` с пометкой «может нести другая
  поверхность»).
- **Только отчёт.** Аудит не правит артефакты и не вызывает другие скиллы:
  в next-actions — текст, что запустить. Пустой ответ агента — «0 findings»
  по этому углу, а не повод искать ещё.
- **Один рой за сессию.** Если findings много — проходить их постепенно;
  повторный прогон — в следующей сессии или явным вызовом `/cross-audit`.
- **Инструмент аналитика.** В клиент-режиме (`entrypoint-for-business`)
  `/cross-audit` клиенту не предлагается.
