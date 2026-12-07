# Углы проверки cross-audit

Каталог углов: сводная карта и карточка на каждый угол. Один угол — один
агент на свою единицу раскрытия: верхнеуровневый угол — один агент на
прогон, пара — на `проект × lens`, тройка — на `проект × поверхность × lens`,
`dataitems-crosssurface` — на проект (единицы и порядок раскрытия — SKILL.md).

`<slug>` = `<project-slug>`, `<surface>` = slug поверхности из реестра
`docs/projects/<slug>/surface.md`; оба подставляются на спавне. Пути с
`<surface>` ведут в папку поверхности (`capability/<surface>.md`,
`interface/<surface>/…`, `screens/<surface>/…`, `site/<surface>/…`,
`telegram-bot-flow/<surface>/…`, `mobile/<surface>/…`,
`design/<surface>/…`). Корневые kind
продукта (`vision`, `user`, `object`, `action`, `integration`, `boundary`,
`constraint`, `market`), файлы уровня продукта (факты `facts.yaml`, голос
`voice*.yaml`), облик продукта `design/` и домены
`services/<svc>/domains/<ctx>/` (по bounded-context,
внутри сервиса-владельца из `services/service.md`) кросс-поверхностны.

Род веб-поверхности (колонка `web-kind` реестра) выбирает её композицию: у
`web` рода `landing` и `site` — слой страницы `site/<surface>/` (папок
`interface/`, `screens/`, `fsd/` у неё нет), у `web` рода `app` и у
`admin`, `desktop`, `embed` — interface и экраны. Углы `surface-*` читают
тип и род вместе.

Interface поверхности — Карта реализации историй `story-map.yaml` (и другие
её карты `story-map.<имя>.yaml`, если они есть; ряд историй
`РИ-<N>` у карт общий) и навигация со сценариями `ia.yaml` (канон —
`docs/projects/_template/interface/README.md`). Где карточка называет
`story-map.yaml`, угол читает все карты поверхности.

Карточка угла:

- **Source / Destination** — какие слои читать;
- **Охват** — `один раз` (верхнеуровневый), `по проекту` (пара) или
  `по проекту × поверхность` (тройка);
- **Применим если** — какие слои и папки должны существовать; иначе
  единица пропускается с пометкой в отчёте;
- **Что искать** — семантические паттерны с severity;
- **Промпт-добавка** — вставляется в промпт-каркас агента из SKILL.md.

## Карта углов

Строки идут в порядке групп отчёта; спавнятся все агенты параллельно.
Охват: `★` — один раз; `проект` — пара; `проект×поверхность` — тройка.

| lens | source | destination | охват | основной вопрос |
|---|---|---|---|---|
| `factor-business` | `docs/swot/<analysis>/swot.yaml` (факторы, их `basis` и `refs`) | `docs/business/` (profile, competitor, current-metric, material, stakeholder) | ★ | каждый фактор анализа опирается на картину бизнеса — ссылкой или основанием? |
| `currentmetric-metric` | `docs/business/current-metric.md` (паспорт: `value`, `unit`, `as-of`, `source`, `calc`) | `docs/hypothesis-map/<map>/map.yaml` (`metrics`: база `base`, `unit`, `passport.calc`, `refs` → `business:current-metric:<slug>`) | ★ | база метрики карты снята с текущего показателя бизнеса тем же расчётом — число, единица, дата, источник и расчёт паспорта строки? |
| `addresses-problem-bizproblem` | `docs/projects/<slug>/vision.md` (`addresses-problem`) | `docs/business/business-problem.md` | ★ | каждый ref проекта попадает в реальную проблему? есть ли проблема, в которую не бьёт ни один проект? (M:N, обе стороны) |
| `segmentproblem-bizproblem` | `docs/ajtbd/segment-problem.md` | `docs/business/business-problem.md` | ★ | трение клиента доказывает проблему бизнеса? есть ли проблема бизнеса без единого трения-доказательства? |
| `segment-subject` | `docs/ajtbd/` (segment, job, segment-problem) | `docs/hypothesis-map/<map>/map.yaml` (`subjects`: `refs` → `ajtbd:segment:<slug>`, мотивы → `ajtbd:job:` · `ajtbd:segment-problem:`) | ★ | сегменты и трения дошли до субъектов и мотивов карт? субъект-клиент вне сегментов — пропущенная связь или новый сегмент? |
| `solution-business` | `docs/ajtbd/solution.md` | `docs/business/` (competitor, offering) | ★ | нанятое решение (`maps-to`) сходится с игроком рынка / собственным офером? |
| `business-segment` | `docs/business/offering.md` (`for-segment`), `channel.md` (`serves-segment`) | `docs/ajtbd/segment.md` | ★ | межслойные ссылки оферов/каналов попадают в реальные сегменты и осмысленны? |
| `prospective-consistency` | `docs/projects/<slug>/vision.md` (`market-maturity`, `addresses-problem`) | `docs/ajtbd/segment.md`, `docs/business/business-problem.md` (`served`) | ★ | market-maturity продукта согласован с `served` адресуемых проблем и сегментов? проспективная сущность без адресующего проекта? |
| `provenance-upstream` | `docs/business/{offering,current-metric,business-problem}.md`, `docs/ajtbd/segment.md` (`from-project`, `served`) | `docs/projects/<slug>/vision.md` (`lifecycle`, `market-maturity`, `addresses-problem`) | ★ | `from-project` ведёт в существующий проект? контур market-maturity ↔ served ↔ from-project согласован и замкнут у stable-продуктов? |
| `stakeholder-subject` | `docs/business/stakeholder.md` (`deal-role`, `attitude`, `motivation`) | `docs/hypothesis-map/<map>/map.yaml` (`subjects`: `refs` → `business:stakeholder:<slug>`) | ★ | субъект и стейкхолдер, на которого он ссылается, — один портрет мотивов и одна роль в решении? негативный субъект — только с умыслом? |
| `stakeholder-factor` | `docs/business/stakeholder.md` (`attitude`, `power`) | `docs/swot/<analysis>/swot.yaml` (факторы) | ★ | властный чемпион/противник отражён SWOT-фактором (человек-как-фактор)? |
| `stakeholder-strategy` | `docs/business/stakeholder.md` (`strategic-stance`) | `docs/swot/<analysis>/swot.yaml` (ставки, `filter`), цели карт `docs/hypothesis-map/<карта>/map.yaml` (`goals`) | ★ | ставка/цель не противоречит стойке властного лица? |
| `material-refs` | связи `refs` → `business:material:<slug>`: факторы `docs/swot/<analysis>/swot.yaml`, элементы `docs/hypothesis-map/<map>/map.yaml`, истории и формы реализации `docs/projects/*/interface/*/story-map.yaml` | `docs/business/material.md` (`kind`, `source`, `date`, `pointer`, `uri`) | ★ | основание находится: строка реестра есть, а место в `why` — по правилу указателя строки (страница, таймкод, цитата до ~10 слов)? |
| `xpm-business` | `docs/xpm/<map>/map.yaml` (`refs` карты, дорожек, участников, каналов и узлов — `business:*`; барьеры) | `docs/business/` (business-problem, offering, stakeholder, channel, material) | ★ | карта служит реальной проблеме и раскрывает услугу бизнеса, за ролями дорожек — кресла людей бизнеса, каналы актора — каналы бизнеса, основания узлов находятся в материалах? барьер — кандидат в проблему? |
| `xpm-ajtbd` | `docs/xpm/<map>/map.yaml` (`refs` дорожки актора и её ключевых точек — `ajtbd:*`; барьеры) | `docs/ajtbd/` (segment, job, segment-problem) | ★ | актор карты — сегмент по работам, его точки раскрывают работы, барьер — трение пары «решение + работа»? |
| `xpm-hypothesis` | `docs/xpm/<map>/map.yaml` (`map.purpose`, `refs` карты и узлов — `hm:goal` · `hm:hypothesis`; идеи точек) | Карты гипотез `docs/hypothesis-map/<карта>/map.yaml` (цели, гипотезы и их `refs`) | ★ | карта служит своей цели, гипотезы стоят у точек, где сработают, вопросы обратно дошли? идея с замером эффекта — кандидат в гипотезу? |
| `xpm-project` | продукт: связи `xpm:*` в `docs/projects/<slug>/` (возможности, interface поверхностей, домены) | карты `docs/xpm/<map>/map.yaml` (точки, этапы, дорожки, события, средства «строим») | ★ | связи продукта с картой резолвятся и по смыслу о том же? средство, которое предстоит построить, — возможность продукта? |
| `projectmap-reciprocity` | `docs/projects/project-map.md` | каталоги `docs/projects/` + `integration.md` проектов | ★ | рёбра графа стыков осмысленны (оба проекта есть, нет самоссылки, нет дубля вместо duplex, via резолвится)? |
| `service-placement` | `docs/projects/*/services/service.md` + `platform.md` (`provided-by: own`) | `docs/projects/infrastructure/{placement,runtime,server}.md` | ★ | каждый сервис/own-ресурс размещён хотя бы в prod-рантайм? размещение осмысленно (назначение/ёмкость сервера vs роль юнита)? |
| `platform-shared` | `docs/projects/*/services/platform.md` (`provided-by: shared:<slug>`) | `docs/projects/infrastructure/shared-platform.md` + `placement.md` | ★ | каждая shared-потребность резолвится в общий ресурс? общий ресурс реально общий (≥1 потребитель) и размещён? технологии не противоречат (проект ждёт kafka — shared даёт nats)? |
| `goal-vision` | цели и метрики карт `docs/hypothesis-map/<map>/map.yaml` (по проблемам проекта) | `docs/projects/<slug>/vision.md` (успех → `hm:metric:…` · `hm:goal:…`), `capability/<surface>.md` (`refs` на ветки карты) | проект | успех продукта целит в цель и метрику его проблем (ориентир, не гарантия)? есть ли за продуктом гипотезы карты? |
| `subject-user` | субъекты карт `docs/hypothesis-map/<map>/map.yaml` (по проблемам проекта) | `docs/projects/<slug>/user.md` (ссылки `hm:subject:…`) | проект | пользователь, который ссылается на субъекта, — та же роль с тем же портретом мотивов? субъект, чьё поведение меняет продукт, без пользователя? |
| `segment-user` | `docs/ajtbd/segment.md` | `docs/projects/<slug>/user.md` (`## Связи`: `refs` → `ajtbd:segment:<slug>` «соответствует») | проект | ссылка пользователя на сегмент ведёт в живой сегмент и по смыслу о том же? сегмент без пользователя / пользователь без сегмента? |
| `job-vision` | `docs/ajtbd/job.md` (`big`/`core`) | `docs/projects/<slug>/vision.md` (Success) | проект | успех продукта целит в Big/Core Job сегмента? |
| `segmentproblem-vision` | `docs/ajtbd/segment-problem.md` | `docs/projects/<slug>/vision.md` (Problem) | проект | трение клиента отражено в vision.Problem продукта? |
| `integration-crossproject` | `docs/projects/<slug>/integration.md` (`target: sibling-project` + `## Функции`) | `docs/projects/project-map.md` + `<sibling>/` (integration + обслуживающие use-case) + наш клиент `_shared/` + use-case `functions` | проект | стык согласован в обе стороны (integration ↔ project-map ↔ клиент+функции ↔ обслуживающий use-case соседа); наш `out` имеет callee у соседа? |
| `service-capability` | `docs/projects/<slug>/services/service.md` + паспорта | `docs/projects/<slug>/capability/*.md` (все поверхности) | проект | каждый бизнес-сервис (`api`/`worker`) несёт хотя бы одну capability через свои контексты? сервис без продуктового якоря (для технических `gateway` — пометка, не finding)? |
| `facts-business` | `docs/projects/<slug>/facts.yaml` | `docs/business/` (profile, offering, current-metric, competitor, material) + `docs/projects/<slug>/market.md` | проект | факты страницы не спорят с тем, что бизнес записал о себе: числа, условия оффера, источники? |
| `promise-product` | `docs/projects/<slug>/site/<surface>/` поверхностей `web` рода `landing`, `site` (смысл, бриф, утверждённые тексты) | `docs/projects/<slug>/`: `vision.md`, `capability/<surface>.md` всех поверхностей, `boundary.md`, `user.md`, `market.md` | проект | страница обещает то, что продукт делает, и не подаёт цель гарантией? |
| `surface-capability` | `docs/projects/<slug>/surface.md` (строка `<surface>`) | `docs/projects/<slug>/capability/<surface>.md` | проект×поверхность | у поверхности есть возможности? возможности — тем user, кого поверхность обслуживает? |
| `mechanic-capability` | `docs/ajtbd/job-graph.md` (`value-mechanics`) | `docs/projects/<slug>/capability/<surface>.md` | проект×поверхность | механика ценности из графа реализована capability поверхности? механика без capability? |
| `bet-capability` | `docs/swot/<analysis>/swot.yaml` (ставки), цели карт `docs/hypothesis-map/<карта>/map.yaml` (по проблемам проекта) | `docs/projects/<slug>/capability/<surface>.md` | проект×поверхность | ставка/цель реализуется хотя бы одной capability поверхности? |
| `capability-hypothesis` | `docs/projects/<slug>/capability/<surface>.md` (`## Связи`: `refs` → `hm:hypothesis:…` «источник» · `hm:task:…` «воплощает»; `metric` паспорта → `hm:metric:…`) | `docs/hypothesis-map/<map>/map.yaml` (гипотезы, задачи, метрики по проблемам проекта) | проект×поверхность | возможность опирается на живую ветку карты и целит в метрику её цели? задача воплощения без возможности? |
| `capability-job` | `docs/projects/<slug>/capability/<surface>.md` (`## Связи`: `refs` → `ajtbd:job:<slug>` «служит») | `docs/ajtbd/job.md` | проект×поверхность | ссылка возможности на работу ведёт в живую работу обслуживаемого сегмента? Big/Core Job без возможности, которая ей служит? |
| `user-carrier` | `docs/projects/<slug>/user.md` | `docs/projects/<slug>/interface/<surface>/story-map.yaml` (`carriers`, связь «соответствует» с пользователем) | проект×поверхность | носитель-человек поверхности сводится к пользователю продукта? пользователь поверхности несёт хотя бы одного носителя? |
| `surface-zone` | `docs/projects/<slug>/surface.md` (строка `<surface>`) | `docs/projects/<slug>/interface/<surface>/ia.yaml` (`zones`) | проект×поверхность | зоны поверхности образуют целостный UX для её user? |
| `capability-story` | `docs/projects/<slug>/capability/<surface>.md` | `docs/projects/<slug>/interface/<surface>/story-map.yaml` (связь «воплощает» историй и форм реализации) + `ia.yaml` (`scenarios`) | проект×поверхность | у stable-возможности поверхности есть история, которая её воплощает, у `hub` и `critical` — сценарий? история без связи с возможностью? |
| `story-job` | `docs/projects/<slug>/interface/<surface>/story-map.yaml` (связь истории «служит» с работой) | `docs/ajtbd/job.md` | проект×поверхность | история служит той работе сегмента, которую называет связь, и её критерию успеха? |
| `story-task` | `docs/projects/<slug>/interface/<surface>/story-map.yaml` (связи `hm:` по канону interface: история или форма «воплощает» задачу Карты гипотез, история «служит» цели) | `docs/hypothesis-map/<карта>/map.yaml` (задачи, гипотезы, цели — по проблемам проекта) | проект×поверхность | история или форма несёт из гипотезы то, что воплощает её задача, и связь ведёт в живой элемент карты? задача без воплощения на карте? |
| `market-capability` | `docs/projects/<slug>/market.md` | `docs/projects/<slug>/capability/<surface>.md` | проект×поверхность | конкуренты покрывают возможности поверхности? gap, где конкурент умеет, а мы нет (signal к новой capability)? |
| `constraint-surface` | `docs/projects/<slug>/constraint.md` | `docs/projects/<slug>/surface.md` (строка `<surface>`), `integration.md` (поверхности) | проект×поверхность | constraint поверхности привязан к ней или её интеграции? |
| `surface-service` | `docs/projects/<slug>/surface.md` (строка `<surface>`) | `docs/projects/<slug>/services/service.md` (колонка `surfaces`) + паспорта (`Exposes`) | проект×поверхность | поверхность обслуживается ≥1 сервисом? bot-поверхность — ровно одним `type: bot`? сервис обслуживает поверхность, которой по смыслу не своя? |
| `capability-domain` | `docs/projects/<slug>/capability/<surface>.md` | `docs/projects/<slug>/services/*/domains/` (если есть) | проект×поверхность | у каждой capability поверхности есть бизнес-код в domain? |
| `integration-domain` | `docs/projects/<slug>/integration.md` (`## Провайдеры` ∋ `<surface>` + `## Функции`) | `docs/projects/<slug>/services/` (клиент `_shared/integrations/` + use-case `functions` + `fronted-by` gateway) | проект×поверхность | цепочка функции цела: бизнес-каталог ↔ клиент `_shared/` ↔ потребление в use-case? при `fronted-by` остальные ходят через `Exposes` gateway'я? |
| `surface-screen` | `docs/projects/<slug>/surface.md` + `interface/<surface>/` | `docs/projects/<slug>/screens/<surface>/` (если есть) | проект×поверхность | UX поверхности доведён до композиции экранов той же поверхности? |
| `surface-botflow` | `docs/projects/<slug>/surface.md` (строка `<surface>`, `type: bot`) + `interface/<surface>/` | `docs/projects/<slug>/telegram-bot-flow/<surface>/` (если есть) | проект×поверхность | UX bot-поверхности доведён до диалогов? блоки окна сходятся с его группой блоков? есть `/start`? |
| `botflow-domain` | `docs/projects/<slug>/telegram-bot-flow/<surface>/features/*/use-case.md` (`### Dependencies` — рефы `use-case:<ctx>.<Operation>`) + `notification.md` (`trigger`/`content`) | `docs/projects/<slug>/services/*/domains/` (use-cases, events + Payload; если есть) | проект×поверхность | зависимости bot use-case опираются на доменные use-case? триггеры уведомлений — на события, payload покрывает плейсхолдеры? доменное решение не утекло в `when`/`Steps`? |
| `botflow-service` | `docs/projects/<slug>/telegram-bot-flow/<surface>/features/*/use-case.md` (рефы `use-case:<ctx>.<Operation>`) + `notification.md` (`trigger: event:<ctx>.<Event>`) | `docs/projects/<slug>/services/service.md` + паспорта сервисов-владельцев контекстов (`Exposes`, `Messaging`) | проект×поверхность | каждый контекст-зависимость бота имеет сервис-владелец и тот достижим боту? событие-триггер уведомления публикуется продюсером в `Messaging` (иначе бот его не получит)? бот заведён сервисом `type: bot`? |
| `surface-mobile` | `docs/projects/<slug>/surface.md` (строка `<surface>`, `type: mobile`) + `interface/<surface>/` + `capability/<surface>.md` | `docs/projects/<slug>/mobile/<surface>/` (если есть) | проект×поверхность | UX мобильной поверхности доведён до карты приложения (экраны, фичи, входы, системные действия, виджеты, фон)? слой стоит на месте `screens/` и `fsd/`? ценность «вне приложения» из capability получила воплощение? |
| `mobile-domain` | `docs/projects/<slug>/mobile/<surface>/` (`entities.source`/`domain-ref`/поля, `event:<ctx>.<Event>` в `entry-points.trigger` · `widgets.refresh` · `background-tasks.when`, описания фич) | `docs/projects/<slug>/services/*/domains/` (агрегаты, events + Payload; если есть) | проект×поверхность | сущности карты опираются на агрегаты и не расходятся с ними по полям? события-триггеры существуют? бизнес-правило не утекло в приложение? события для людей дошли до push/виджета? |
| `mobile-service` | `docs/projects/<slug>/mobile/<surface>/shared-api.md` (ресурсы, владелец, операции) + push-входы с `trigger: event:<ctx>.<Event>` | `docs/projects/<slug>/services/service.md` (колонка `surfaces`) + паспорта сервисов-владельцев (`Exposes`, `Messaging`, `Workers`) + `integration.md` проекта | проект×поверхность | владелец каждого ресурса существует и обслуживает поверхность? событие-триггер push публикуется в `Messaging`, и есть кому отправить уведомление (воркер + провайдер доставки в `integration`)? |
| `mobile-web` | `docs/projects/<slug>/mobile/<surface>/entry-points.md` (`kind: deep-link`, `pattern`, `target`) | web-поверхности того же проекта: `fsd/<web-surface>/pages.md` (`path`) и/или `screens/<web-surface>/` (`screen.route`); у рода `site` — `site/<web-surface>/site-map.yaml` (`pages[].url`, `collections[].url_pattern`) | проект×поверхность | пути ссылок в приложение совпадают с путями web-поверхности (одна ссылка открывается и в вебе, и в приложении)? целевые экран и страница — об одном? |
| `surface-design` | `docs/projects/<slug>/surface.md` (строка `<surface>`) + композиция `site/<surface>/` или `screens/<surface>/` | `docs/projects/<slug>/design/` (статус ДС) + `design/<surface>/` (приёмка `REVIEW.md`, `ready.yaml`) | проект×поверхность | у закрытой композиции есть принятый макет с совпавшим отпечатком? облик не спорит с назначением поверхности? |
| `dataitems-crosssurface` | `docs/projects/<slug>/interface/*/story-map.yaml` (`data-items`, все поверхности) | (тот же набор) | проект (все поверхности) | один бизнес-объект на разных поверхностях сводится к одному объекту глоссария и не расходится по смыслу? (консистентность словаря) |

## factor-business

**Source:** `docs/swot/<analysis>/swot.yaml` — факторы четырёх областей с
основаниями (`basis`) и ссылками (`refs`).
**Destination:** `docs/business/` (`profile.md`, `competitor.md`,
`current-metric.md`, `material.md`, `stakeholder.md`).
**Охват:** один раз (общие слои, без проекта).
**Применим если:** оба слоя существуют.

**Что искать:**
- `warning`: фактор анализа, не опирающийся на картину бизнеса: нет ни
  основания, ни ссылки на запись слоя бизнеса или трение AJTBD (сила или
  слабость без подтверждения в profile и материалах; тренд или угроза без
  следа в competitor и на рынке).
- `hint`: заметный факт бизнеса (сильный конкурент, проседающий KPI), не
  отражённый ни в одном факторе.

**Промпт-добавка:**
```
Фактор анализа SWOT (docs/swot/<analysis>/swot.yaml) должен опираться на
реальную картину бизнеса: основание в `basis` и ссылка в `refs` родом
`источник` — business:material, business:competitor, business:current-metric,
business:stakeholder или ajtbd:segment-problem. Для каждого фактора:
подтверждается ли он картиной бизнеса? Для заметных фактов бизнеса: есть ли
соответствующий фактор хоть в одном анализе? Сила и слабость — про
устройство объекта анализа; тренд и угроза — про внешнюю среду (ищи в
competitor и на рынке).
```

## currentmetric-metric

**Source:** `docs/business/current-metric.md` — паспорт факта: значение
`value`, единица `unit`, дата `as-of` (у числа за период — последний день
периода), срез `slice`, источник `source`, расчёт `calc`.
**Destination:** карты `docs/hypothesis-map/<map>/map.yaml` — метрики
(`metrics`): база `base` (значение, дата, источник), единица `unit`, расчёт
в паспорте измерения (`passport.calc`) и связь с текущим показателем — её
хранит метрика: `refs` → `business:current-metric:<slug>`, род «источник».
**Охват:** один раз (общие слои, без проекта).
**Применим если:** есть текущие метрики бизнеса и хотя бы одна карта.

**Что искать:**
- `warning`: база основной метрики, которая ссылается на текущий
  показатель, расходится с паспортом строки: другое число за тот же период
  (`base.value` и `value`, когда `base.at` и `as-of` — один период), другая
  единица (`unit`), другой источник (`base.source` и `source`) или другой
  расчёт (`passport.calc` и `calc`: числитель, знаменатель, период, что
  исключено): расчёт другой — это другая метрика или блокер на её базе.
  Строка с датой позже базы ушла вперёд — число не сверяется, единица,
  источник и расчёт сверяются.
- `warning`: основная метрика без связи с текущим показателем, хотя в
  `current-metric.md` есть показатель той же величины, — у двух слоёв два
  числа об одном.
- `hint`: база метрики, которой нет среди текущих показателей бизнеса, —
  кандидат в `current-metric` (`/business-deep-dive`).
- `hint`: текущий показатель бизнеса, который не стал базой ни одной
  метрики карт, — возможный кандидат в метрику (`/hypothesis-map-deep-dive`).

**Не повторяет:** адрес в пустоту — `hm.py check` (HM-S04); пояснение
связи — луч `links` `/hypothesis-map-audit`.

**Промпт-добавка:**
```
База метрики Карты гипотез (metrics[].base: value, at, source) — «сейчас»
на момент постановки желаемого; единица — unit, расчёт — passport.calc.
Когда база взята из текущего показателя бизнеса (current-metric), метрика
ссылается на его строку сама: refs → business:current-metric:<slug>, род
«источник». Строка current-metric несёт паспорт факта: value, unit, as-of
(у числа за период — последний день периода), slice, source, calc.

Для каждой основной метрики со ссылкой сверь базу с паспортом строки:
unit — с unit, base.source — с source, passport.calc — с calc (числитель,
знаменатель, период, что исключено), а base.value — с value, когда base.at
и as-of — один период; строка с датой позже базы ушла вперёд, её число с
базой не сверяй. Расходятся — warning (другой расчёт — другая метрика или
блокер на её базе). Основная метрика без ссылки, когда в
current-metric есть показатель той же величины, — warning. База, которой
нет в current-metric, — hint (кандидат в текущие метрики). Текущий
показатель, не ставший базой ни одной метрики, — hint. Сопоставляй по
смыслу величины, не по slug; адрес в пустоту не ищи — его ловит hm.py
check. В destination-refs — путь карты и номер метрики (М-1).
```

## addresses-problem-bizproblem

**Source:** `docs/projects/<slug>/vision.md` (поле `addresses-problem` каждого
проекта, кроме `_template` и `infrastructure`).
**Destination:** `docs/business/business-problem.md` (таблица проблем).
**Охват:** один раз, **над всеми проектами** (M:N, обе стороны).
**Применим если:** есть хотя бы один проект и непустой `business/business-problem.md`.

**Что искать:**
- `error`: проект объявляет `addresses-problem` ref, который **не
  резолвится** ни в одну строку `business-problem` (проект бьёт в несуществующую
  проблему — опечатка slug или проблема не заведена).
- `hint`: строка `business-problem` (проблема), которую **не закрывает ни один
  проект** (висящая проблема — нужен проект, или она вне scope).
- `warning`: проект с **пустым** `addresses-problem` при наполненном
  vision (продукт без явной привязки к проблеме бизнеса); пропуск верхних
  слоёв записан в заметке пропусков проекта
  (`.claude/skills/entrypoint/state/projects/<slug>/project/_phase-jump.md`)
  — `hint`: связь — долг, реестр появился, и её пора завести.

**Промпт-добавка:**
```
Это единственный M:N-угол через много проектов. Прочитай
addresses-problem у каждого docs/projects/<slug>/vision.md (исключи
_template) и строки docs/business/business-problem.md.

Связь slug-явная по форме, но проверяй смыслом, а не строкой: ref
проекта должен указывать на реально существующую проблему business-problem.

Прямая сторона: для каждого ref каждого проекта — есть ли такая строка
business-problem? Нет — error (укажи проект и нерезолвящийся ref).

Обратная сторона: для каждой строки business-problem — закрывает ли её хоть один
проект? Ни один — hint (проблема висит).

Проект с непустым vision, но пустым addresses-problem — warning; если
в заметке пропусков проекта
.claude/skills/entrypoint/state/projects/<slug>/project/_phase-jump.md
записан пропуск верхних слоёв — hint: связь с проблемой — долг.

Поле project в каждом finding ставь = slug проекта-источника (для
hint про висящую проблему — project: null).
```

## segmentproblem-bizproblem

**Source:** `docs/ajtbd/segment-problem.md`.
**Destination:** `docs/business/business-problem.md` (таблица проблем).
**Охват:** один раз (общие слои ajtbd ↔ business-problem, без проекта).
**Применим если:** оба слоя наполнены.

**Что искать:**
- `warning`: строка `business-problem` (проблема бизнеса), которую не доказывает ни
  одно трение клиента (`segment-problem`) — проблема бизнеса без единого
  трения-доказательства (по ядру AJTBD проблема бизнеса опирается на
  трение клиента).
- `hint`: сильное трение клиента (`strength` высок, низкая
  удовлетворённость нанятого решения), не работающее ни на одну проблему
  бизнеса (`feeds-problem: —` и нет семантической пары) — кандидат в
  новую проблему `business-problem`.
- `error`: `segment-problem.feeds-problem` указывает на строку `business-problem`,
  которой нет (трение бьёт в несуществующую проблему бизнеса — опечатка
  slug или проблема не заведена).

**Промпт-добавка:**
```
segment-problem — трение клиента с нанятым решением (слой ajtbd); business-problem —
проблема бизнеса заказчика (business-problem). Это разные сущности:
первое доказывает и питает второе (сильное трение при низкой
удовлетворённости → проблема бизнеса).

Прямая сторона: `feeds-problem` (если задан) должен указывать на реально
существующую строку business-problem — иначе error. Без `feeds-problem` сопоставляй
по смыслу: какая проблема бизнеса опирается на это трение.

Обратная сторона: для каждой строки business-problem — доказывает ли её хоть одно
трение клиента? Ни одного — warning (проблема бизнеса без трения-
доказательства).

Сильное трение, не питающее ни одну проблему бизнеса — hint (кандидат в
новую проблему). Слои не смешивай: segment-problem не подаётся как проблема
бизнеса напрямую, он её питает.
```

## segment-subject

**Source:** `docs/ajtbd/` — сегменты (`segment.md`), работы (`job.md`),
трения (`segment-problem.md`).
**Destination:** карты `docs/hypothesis-map/<map>/map.yaml` — субъекты
(`subjects`) и их мотивы. Связь хранит карта: у субъекта `refs` →
`ajtbd:segment:<slug>`, у мотива — `ajtbd:job:<slug>` или
`ajtbd:segment-problem:<slug>`, род «источник».
**Охват:** один раз (общие слои, без проекта).
**Применим если:** есть сегменты и хотя бы одна карта.

Сегмент — кандидат в субъекты, а не обязательный источник: субъект сужает
его до роли в ситуации решения, один сегмент даёт несколько субъектов, а
сотрудник, партнёр, регулятор и негативный субъект сегментом рынка не
бывают.

**Что искать:**
- `hint`: сегмент с заметным Score, на который не ссылается ни один
  субъект ни одной карты, — кандидат на роль, чьё поведение двигает
  метрику.
- `hint`: субъект — клиент рынка (не сотрудник, партнёр, регулятор и не
  негативный) — без ссылки на сегмент: подходящий сегмент есть —
  пропущенная связь; нет — кандидат в новый сегмент (`/segment-deep-dive`).
- `hint`: мотив субъекта с сегментом без опоры в работах и трениях этого
  сегмента — повод для `/job-graph-deep-dive` или `/jtbd-interview`;
  сильное подтверждённое трение сегмента, на которое не опирается ни одна
  боль его субъектов, — кандидат в мотив.

**Не повторяет:** адрес в пустоту — `hm.py check` (HM-S04); источник, не
подтверждённый в своём слое или о другой роли и ситуации, и пояснение
связи — луч `links` `/hypothesis-map-audit`.

**Промпт-добавка:**
```
segment — группа клиентов по бандлу работ (слой ajtbd); субъект карты
гипотез — роль, которая сама решает и меняет поведение, двигающее метрику.
Субъект ссылается на сегмент сам (refs → ajtbd:segment:<slug>, источник),
мотив — на подтверждённую работу или трение (ajtbd:job:<slug>,
ajtbd:segment-problem:<slug>, источник). Сегмент не обязателен: сотрудник,
партнёр, регулятор, негативный субъект (negative: true) сегмента не
требуют, не флагуй их.

Смотри обратную сторону. Сегмент с заметным Score, на который не
ссылается ни один субъект, — hint. Субъект-клиент без ссылки на сегмент —
hint: есть подходящий сегмент — пропущенная связь, нет — кандидат в
новый сегмент. Мотив субъекта с сегментом без опоры в его работах и
трениях — hint; сильное подтверждённое трение сегмента без боли у его
субъектов — hint. Сопоставляй по работам и контексту решения, не по slug.
В destination-refs — путь карты и номер (С-1, Б-2).
```

## solution-business

**Source:** `docs/ajtbd/solution.md`.
**Destination:** `docs/business/` (`competitor.md`, `offering.md`).
**Охват:** один раз (общие слои ajtbd ↔ business, без проекта).
**Применим если:** оба слоя наполнены.

**Что искать:**
- `warning`: `solution.maps-to` указывает на `competitor`/`offering`,
  которого нет в `docs/business/` (нанятое решение бьёт в несуществующего
  игрока рынка / офер — опечатка slug или сущность не заведена).
- `hint`: игрок рынка (`competitor`) или собственный офер (`offering`)
  бизнеса, не нанятый сегментом ни на одну работу (нет `solution` с
  `maps-to` на него) — возможно, разведка решений неполна.
- `hint`: нанятое решение типа `product`/`service` с `maps-to: —`,
  которое по смыслу совпадает с известным конкурентом / офером бизнеса
  (связь не проставлена).

**Промпт-добавка:**
```
solution — то, что сегмент нанимает сейчас на работу (слой ajtbd);
competitor/offering — игроки рынка и собственный офер бизнеса (business).
Нанятое решение часто и есть конкурент или офер бизнеса (`maps-to`).

Прямая сторона: каждый `maps-to` должен резолвиться в реальный
competitor или offering — иначе warning.

Обратная сторона: каждый competitor / offering — нанят ли он сегментом
(есть ли solution с maps-to на него)? Нет — hint (разведка решений
неполна).

DIY / субститут / бездействие закономерно идут с `maps-to: —` — это
норма, не finding. Но product/service с пустым maps-to, совпадающий по
смыслу с известным игроком, — hint (проставить связь).
```

## business-segment

**Source:** `docs/business/offering.md` (`for-segment`), `channel.md`
(`serves-segment`).
**Destination:** `docs/ajtbd/segment.md`.
**Охват:** один раз (общие слои business ↔ ajtbd, без проекта).
**Применим если:** оба слоя наполнены.

**Что искать:**
- `error`: `offering.for-segment` или `channel.serves-segment` указывает
  на сегмент, которого нет в `docs/ajtbd/segment.md` (межслойная ссылка
  не резолвится — опечатка slug или сегмент не заведён).
- `warning`: офер, чей `for-segment` по смыслу не соответствует бандлу
  работ названного сегмента (офер продаётся «не тому» сегменту —
  подозрение на ошибочную привязку).
- `hint`: сегмент в ajtbd с `served=served`, который не обслуживает ни
  один офер (`for-segment`) и ни один канал (`serves-segment`) — бизнес
  знает о сегменте по разведке, но ничего ему не продаёт/не достаёт.
  **Проспективный сегмент** (`served=prospective`) без оферов/каналов —
  **норма**, не finding (разведка рынка, который бизнес ещё не обслуживает).

**Промпт-добавка:**
```
offering.for-segment и channel.serves-segment — межслойные ссылки из
business в ajtbd/segment. Проверь, что каждая ссылка резолвится в
реальный сегмент (иначе error) и осмысленна (офер/канал по смыслу
подходит бандлу работ и критериям успеха сегмента — иначе warning).

Обратно: сегмент с served=served, который не обслуживает ни офер, ни
канал — hint (бизнес видит сегмент, но не работает с ним). Сегмент с
served=prospective без оферов/каналов — не finding (разведка рынка).
Связь по форме slug-явная, но проверяй смыслом, а не строкой.
```

## goal-vision

**Source:** цели и метрики карт `docs/hypothesis-map/<map>/map.yaml`,
относящиеся к проблемам, которые закрывает проект: верхняя цель
ссылается на проблему из `vision.addresses-problem` (`refs` →
`business:business-problem:<slug>`), нижние цели и метрики — по цепочке.
**Destination:** `docs/projects/<slug>/vision.md` (Problem, Success; строка
успеха служит карте сама: метрика — адрес `hm:metric:<карта>/М-n`, цель
карты, которую строка раскрывает, — `hm:goal:<карта>/Ц-n` в скобках после
слов цели) и `docs/projects/<slug>/capability/*.md` (раздел `## Связи` —
ссылки возможностей на гипотезы и задачи карт).
**Охват:** по проекту.
**Применим если:** оба слоя существуют; у проекта непустой
`addresses-problem`.

**Что искать:**
- `error`: успех продукта не целит ни в одну метрику или цель проблем,
  которые проект закрывает (продукт не целит в свою задачу бизнеса).
- `error`: метрика или потенциал гипотезы поданы в vision как
  **гарантия** — нарушение юр-рамки: метрика — ориентир, не гарантия.
- `error`: адрес `hm:` в vision ведёт в пустоту — нет карты или номера
  (номер удалён или не выдавался).
- `warning`: успех обещает двигать балансирующую метрику (`БМ`) — её
  удерживают, а не двигают; или целит в метрику цели чужой проблемы.
- `warning`: за продуктом нет гипотез — ни одна возможность ни одной
  поверхности не ссылается на гипотезу или задачу карт: неясно, зачем
  продукт строят.
- `warning`: верхняя цель закрываемой проблемы без отражения в
  vision.Problem/Success.

**Промпт-добавка:**
```
vision проекта <slug> должен решать проблемы, которые он закрывает
(см. список проблем проекта). Сузь цели и метрики карт до этих
проблем: верхняя цель ссылается на проблему (refs →
business:business-problem:<slug>), нижние цели (parent) и метрики (goal) —
по цепочке; не тащи цели чужих проблем.

Строка успеха в vision служит карте: метрика — hm:metric:<карта>/М-n, цель
карты — hm:goal:<карта>/Ц-n в скобках после слов цели. Целит ли успех в
метрики и цели его
проблем? Нет — error. Метрика — ориентир, не гарантия: обещание результата
в vision — error. Адрес hm: в пустоту — error. Балансирующая метрика (БМ)
подана как двигаемая — warning. Каждая верхняя цель закрываемой проблемы
должна просматриваться в vision — иначе warning.

Продукт без гипотез: ни одна возможность (capability/*.md, раздел
## Связи) не ссылается на гипотезу или задачу карт (hm:hypothesis,
hm:task) — warning. В destination-refs — путь карты и номер (Ц-1, М-2).
```

## subject-user

**Source:** субъекты карт `docs/hypothesis-map/<map>/map.yaml`, относящиеся к
проблемам, которые закрывает проект, — по цепочке: `targets` субъекта →
цель или метрика → верхняя цель с проблемой.
**Destination:** `docs/projects/<slug>/user.md` — связь хранит
пользователь: раздел `## Связи`, подраздел `### <slug>`, `refs` → адрес
субъекта `hm:subject:<карта>/С-n`, род «соответствует».
**Охват:** по проекту.
**Применим если:** оба слоя существуют; у проекта непустой
`addresses-problem`.

**Что искать:**
- `error`: пользователь ссылается на субъекта, которого нет (нет карты
  или номера).
- `warning`: пользователь и субъект, на которого он ссылается, — по смыслу
  разные роли, или мотивы субъекта (боли и желания) спорят с jobs/pains
  пользователя: один портрет — два текста.
- `hint`: субъект проблемы проекта, чьё поведение по смыслу меняет
  продукт — на его гипотезу опирается возможность продукта, — без
  пользователя, который на него ссылается. Субъект карты не обязан стать
  пользователем: партнёр, регулятор и негативный субъект — обычно нет.

**Промпт-добавка:**
```
Субъект карты гипотез — роль, которая сама решает и меняет поведение,
двигающее метрику; user — адресат продукта <slug>. Пользователь ссылается
на субъекта сам, когда роль одна и та же: раздел ## Связи user.md, refs →
hm:subject:<карта>/С-n, род «соответствует». Сузь субъекты до проблем
этого проекта по цепочке
targets → цель или метрика → верхняя цель с refs на проблему.

Прямая сторона: ссылка пользователя на несуществующего субъекта — error;
пользователь и его субъект — разные роли или спорящие портреты мотивов
(боли и желания против jobs/pains) — warning. Обратная: субъект, на
гипотезу которого опирается возможность продукта, без пользователя —
hint. Негативный субъект (negative: true) пользователя не требует; субъект
карты не обязан стать пользователем — не флагуй агрессивно. В
source-refs — путь карты и номер субъекта (С-1).
```

## segment-user

**Source:** `docs/ajtbd/segment.md`.
**Destination:** `docs/projects/<slug>/user.md` — связь хранит
пользователь: раздел `## Связи`, подраздел `### <slug>`, `refs` →
`ajtbd:segment:<slug>`, род «соответствует».
**Охват:** по проекту.
**Применим если:** оба слоя существуют.

**Что искать:**
- `error`: пользователь ссылается на сегмент, которого нет в
  `docs/ajtbd/segment.md`.
- `warning`: пользователь ссылается на сегмент, а по смыслу к нему не
  сводится — другие работы, контекст или критерии успеха.
- `hint`: сегмент рынка (`ajtbd/segment`) без пользователя этого проекта,
  который на него ссылается (продукт не обслуживает этот сегмент —
  намеренно или пропуск? — «сегмент без пользователя»).
- `hint`: пользователь проекта без связи с сегментом и субъектом Карты
  гипотез (откуда он? — «пользователь без сегмента»).

**Промпт-добавка:**
```
segment — группа клиентов рынка по бандлу работ (слой ajtbd); user —
пользователь продукта <slug>. Это разные сущности, но связанные: продукт
часто делается для части сегментов рынка. Связь хранит пользователь:
раздел ## Связи user.md, refs → ajtbd:segment:<slug>, род «соответствует».

Прямая сторона: ссылка на несуществующий сегмент — error; сегмент, к
которому пользователь по смыслу не сводится (бандл работ / who-context /
критерии успеха сегмента против jobs / pains / context пользователя), —
warning.

Сегмент без пользователя в этом проекте («сегмент без пользователя») и
пользователь без связи с сегментом и субъектом («пользователь без
сегмента») — hint, не error (один проект может намеренно сужать охват
сегментов; их закрывает другой проект).
```

## job-vision

**Source:** `docs/ajtbd/job.md` (работы уровня `big` / `core`).
**Destination:** `docs/projects/<slug>/vision.md` (раздел `Success`).
**Охват:** по проекту.
**Применим если:** оба слоя существуют.

**Что искать:**
- `warning`: `vision.Success` не целит ни в одну Big/Core Job сегментов,
  которые продукт обслуживает (успех продукта оторван от верхней работы
  клиента).
- `hint`: Core Job сегмента, обслуживаемого продуктом, не отражённая в
  `vision.Success` (возможный пробел — продукт не помогает с этой
  работой).

**Промпт-добавка:**
```
job уровня big/core — верхняя мотивация и то, за что сегмент платит
(слой ajtbd); vision.Success — каким продукт <slug> видит успех. Успех
продукта должен целить в Big/Core Job сегмента, который он обслуживает.

Сузь работы до сегментов, которые продукт обслуживает (через пользователей
проекта ↔ сегменты). Низкоуровневые работы (`low`) — UX-шаги, не цель;
их в Success не ждём.

Для vision.Success: видна ли за ней Big/Core Job? Не видна — warning.
Для Core Job обслуживаемого сегмента без отражения в Success — hint.
```

## segmentproblem-vision

**Source:** `docs/ajtbd/segment-problem.md`.
**Destination:** `docs/projects/<slug>/vision.md` (раздел `Problem`).
**Охват:** по проекту.
**Применим если:** оба слоя существуют.

**Что искать:**
- `warning`: `vision.Problem` не опирается ни на одно трение клиента
  (`segment-problem`) сегментов, которые продукт обслуживает (проблема
  продукта выдумана, а не выведена из разведанного трения).
- `hint`: сильное трение клиента обслуживаемого сегмента, не отражённое
  в `vision.Problem` (продукт мог бы его закрыть).

**Промпт-добавка:**
```
segment-problem — трение клиента с нанятым решением (слой ajtbd);
vision.Problem — какую проблему решает продукт <slug>. Проблема продукта
выводится из разведанного трения клиента.

Сузь трения до сегментов, которые продукт обслуживает (через пользователей
проекта ↔ сегменты).

Для vision.Problem: опирается ли она на конкретное трение клиента? Не
опирается — warning. Сильное трение обслуживаемого сегмента без
отражения в Problem — hint. Здесь сверяется проблема продукта, не проблема
бизнеса (business-problem).
```

## mechanic-capability

**Source:** `docs/ajtbd/job-graph.md` (поле `value-mechanics`).
**Destination:** `docs/projects/<slug>/capability/<surface>.md`.
**Охват:** по проекту × поверхность.
**Применим если:** оба слоя существуют; у проекта есть поверхность
`<surface>` в реестре с файлом возможностей.

**Что искать:**
- `warning`: механика ценности (`value-mechanics`) графа сегмента,
  обслуживаемого продуктом, не реализованная ни одной capability
  этой поверхности («механика без capability» — выведенный из графа
  кандидат ценности не дошёл до поверхности).
- `hint`: capability поверхности, не выводимая ни из одной механики
  ценности (продукт умеет то, что не подсказано разведкой — проверить
  обоснованность).

**Промпт-добавка:**
```
value-mechanics — какие из 11 механик создания ценности граф работ
открывает (кандидаты ценности, слой ajtbd); capability/<surface>.md — что
поверхность <surface> продукта <slug> умеет. Механика ценности — это
кандидат в capability.

Сузь механики до сегментов, которые продукт обслуживает (через пользователей
проекта ↔ сегменты графа). Сопоставляй только с возможностями этой
поверхности; та же механика может быть реализована на другой поверхности —
её ловит агент той поверхности.

Для каждой механики: реализована ли она хотя бы одной capability этой
поверхности? Не реализована ни на одной поверхности — warning («механика
без capability»; не флагай, если механика очевидно относится к другой
поверхности). Capability без механики-якоря — hint (возможно, обоснована
иначе; не error).
```

## bet-capability

**Source:** ставки `docs/swot/<analysis>/swot.yaml`, цели карт
`docs/hypothesis-map/<карта>/map.yaml` (только ставки/цели проблем, которые
закрывает проект: ставки — анализов, рамка которых ссылается на эти
проблемы; к возможности цель ведёт через гипотезы и задачи, на которые
ссылаются `refs` возможностей в разделе `## Связи`).
**Destination:** `docs/projects/<slug>/capability/<surface>.md`.
**Охват:** по проекту × поверхность.
**Применим если:** оба слоя существуют; у проекта непустой
`addresses-problem` и есть поверхность `<surface>` с файлом возможностей.

**Что искать:**
- `warning`: ставка с решением «перенести» или цель проблемы, которую
  закрывает проект, не реализуемая ни одной capability ни на одной
  поверхности этого продукта (стратегия без продуктового воплощения).
- `hint`: capability поверхности без связи с какой-либо ставкой/целью
  проблем проекта (продукт умеет то, что не служит закрываемой проблеме).

**Промпт-добавка:**
```
bet/goal — стратегический шаг; capability/<surface>.md — что поверхность
<surface> продукта <slug> умеет. Сузь ставки/цели до проблем этого
проекта (ставки — по рамке анализа, `analysis.refs`; цели карты гипотез —
по цепочке от верхней цели с refs → business:business-problem:<slug>).
Воплощение цели карты ищи через её гипотезы и задачи, на которые ссылаются
refs возможностей (hm:hypothesis — источник, hm:task — воплощает).

Ставку/цель проблемы могут реализовывать разные проекты и разные
поверхности одного проекта — воплощение в capability ищи на этой
поверхности; отсутствие здесь не error, а warning (возможно, её несёт
другая поверхность того же проекта или соседний проект, закрывающий ту же
проблему — не флагай, если очевидно покрыто другой поверхностью). Для
каждой capability этой поверхности: какой ставке/цели его проблем она
служит? Не служит ни одной — hint.
```

## user-carrier

**Source:** `docs/projects/<slug>/user.md` (корневой, кросс-поверхностный).
**Destination:** `docs/projects/<slug>/interface/<surface>/story-map.yaml`:
носители (`carriers`) со связью `refs` → `project:user:<slug>/<user>` рода
«соответствует», карточки Н историй (`stories[].carrier`).
**Охват:** по проекту × поверхность.
**Применим если:** оба слоя существуют; у проекта есть поверхность
`<surface>` с картой `interface/<surface>/story-map.yaml`.

**Что искать:**

- `error`: носитель-человек **этой поверхности** — роль, позиция или
  группа, — который не сводится **ни к одному** пользователю проекта: ни
  связью «соответствует», ни по смыслу. Носитель-машина пользователя не
  требует: это часть системы, которой отдана операция.
- `error`: пользователь, названный в `surface.user` поверхности
  `<surface>`, к которому не сводится ни один носитель её карты
  (поверхность объявлена для него, а шагов его деятельности на карте нет).
- `warning`: связь носителя «соответствует» ведёт в пользователя, с которым
  роль по смыслу не совпадает — другой интерес, другая работа, — и
  пояснение `why` этого не держит.
- `warning`: пользователь, который по jobs/context явно работает через эту
  поверхность, но не назван в `surface.user`, и ни один носитель к нему не
  сводится. Пользователь другой поверхности — норма, не флагать.
- `warning`: пользователь, чьи jobs-to-be-done на этой поверхности
  истории его носителей покрывают только **частью**: у пользователя на
  поверхности три работы, а истории — об одной; намёк, что нужны ещё
  истории или роли.

**Промпт-добавка:**

```
Сопоставь user (корневой файл проекта <slug>, кросс-поверхностный) и
носителей карты поверхности <surface>
(docs/projects/<slug>/interface/<surface>/story-map.yaml → carriers)
семантически. User — "кто адресат боли продукта" (один на весь проект).
Носитель — роль, позиция в разделении труда или группа, которой отдан шаг
деятельности на этой поверхности, либо машина — часть системы. Один user
может развернуться в нескольких носителей (user "медсестра партнёрской
клиники" → носители «медсестра приёма» и «старшая медсестра») и на
нескольких поверхностях. Связь носителя с user — refs:
{ref: project:user:<slug>/<user>, rel: соответствует, why}; форму адреса и
существование user сверяет sim.py check, здесь — смысл: та ли роль и
держит ли её пояснение why.

User обслуживается этой поверхностью, если он назван в surface.user
поверхности <surface> или по jobs/context работает через неё. Назван в
surface.user, а ни один носитель к нему не сводится — error; работает
через поверхность, но не назван и без носителя — warning. User, работающий
только через другую поверхность, — не флаг: его несёт носитель той
поверхности (свой агент).

Для каждого носителя-человека этой поверхности: к какому user он сводится
связью или по смыслу? Ни к одному — error. Связь есть, но роль по смыслу о
другом user — warning. Носитель-машина (kind: машина) user не требует, не
флагуй его.

Используй user.jobs / pains / context, имя и вид носителя, его связи и
карточки историй, где он действует (цель, ситуация, способ). В finding
указывай project и surface.
```

## capability-story

**Source:** `docs/projects/<slug>/capability/<surface>.md`.
**Destination:** `docs/projects/<slug>/interface/<surface>/story-map.yaml` —
связи историй и форм реализации `refs` →
`project:capability:<slug>/<surface>/<capability>` рода «воплощает», — и
`interface/<surface>/ia.yaml` (сценарии `scenarios`, поле `capability`).
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть поверхность `<surface>` с файлом
возможностей и картой `interface/<surface>/story-map.yaml`.

**Что искать:**

- `error`: capability `stable` этой поверхности, которую **не воплощает ни
  одна история** карты — ни связью «воплощает» у истории или её формы
  реализации, ни по смыслу. Capability — «что продукт умеет», история —
  шаг деятельности носителя, в котором это умение работает, **на той же
  поверхности**.
- `warning`: связь «воплощает» ведёт в capability, которую история по
  смыслу не воплощает — её цель, способ и объекты о другом умении, — и
  пояснение `why` этого не держит.
- `warning`: capability воплощают одна-две истории, а по смыслу её ценность
  требует больше шагов (capability сложная: «согласовать слот» — обычно
  три-пять историй).
- `warning`: сценарий capability `hub` или `critical` (`ia.yaml`,
  `capability`) по цели и шагам не ведёт к её ценности: цель сценария —
  о другом, шаги-истории не доходят до результата capability.
- `hint`: история, у которой нет связи ни с одной capability поверхности и
  ясного якоря по смыслу: возможно, нужна capability, либо история не
  нужна. Шаг, который делают не в этом инструменте (история стоит на карте,
  чтобы был понятен ход), якоря не требует.

**Промпт-добавка:**

```
Оба слоя — поверхности <surface> проекта <slug>: capability/<surface>.md и
карта interface/<surface>/story-map.yaml с архитектурой ia.yaml.
Capability — устойчивое умение продукта на этой поверхности в языке user.
Рабочая история — шаг деятельности: носитель в ситуации действует
способом, превращая объекты оперирования, ради цели; под чертой — формы
реализации. История или форма воплощает capability связью refs:
{ref: project:capability:<slug>/<surface>/<capability>, rel: воплощает,
why}; сценарий ia.yaml ведёт задачу одной capability (поле capability).
Форму адреса и существование capability сверяет sim.py check, здесь —
смысл. Поверхности изолированы: сопоставляй только в пределах <surface>.

Для каждой capability этой поверхности: какие истории её воплощают — по
связям и по смыслу цели, способа и объектов? stable-capability без единой
истории — error. Связь есть, а история по смыслу о другом умении —
warning. У hub и critical сценарий есть, но его цель и шаги не ведут к
ценности capability — warning (сценария нет вовсе — структурная находка
/project-audit, не дублируй её).

Для каждой истории: к какой capability той же поверхности она относится?
Ни к одной — hint (либо новая capability, либо история не нужна); шаг вне
этого инструмента якоря не требует. В finding указывай project и surface.
```

## capability-domain

**Source:** `docs/projects/<slug>/capability/<surface>.md`.
**Destination:** `docs/projects/<slug>/services/*/domains/` (если есть;
surface-агностичны); для поверхности без своего сервиса —
`services/service.md` (колонка `surfaces`) и
`services/architecture.md § Decisions`.
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть `services/` с доменами; у проекта
есть поверхность `<surface>` с файлом возможностей.

**Что искать:**

- `error`: capability `stable` этой поверхности, под которую в доменах сервисов
  проекта нет бизнес-домена / агрегата. Capability не существует в коде.
  Исключение — поверхность `web` рода `landing` или `site` без своего
  сервиса (её нет ни в одной колонке `surfaces` реестра, а решение «у
  поверхности `<surface>` своего сервиса нет» записано в
  `architecture.md § Decisions`): её возможность домена не требует —
  ценность дают страница и внешняя система, куда уходят заявки (пометить без
  finding).
- `warning`: бизнес-домен в `services/*/domains/` проекта, у которого не находится
  capability-якорь ни на одной поверхности. Технический домен (auth,
  logging) — норма; бизнес-домен (referrals, billing) без якоря — пробел.
  (Поскольку домены surface-агностичны, обратную сторону — домен без
  capability — точнее видит агент любой поверхности; не дублируй её
  агрессивно, флагай только домен, который явно не покрыт capability этой
  поверхности и по смыслу должен бы.)

**Промпт-добавка:**

```
Source — capability/<surface>.md (умения поверхности <surface> проекта
<slug>); destination — docs/projects/<slug>/services/*/domains/ (бизнес-код,
общий для всех поверхностей: домены разбиваются по bounded-context,
не по surface).

Для каждой capability этой поверхности: есть ли в доменах сервисов проекта (services/*/domains/)
агрегат или use-case, реализующий бизнес-логику? Сопоставь по семантике,
не имени файла. Одна доменная модель обслуживает все поверхности — домен
может нести capability и этой поверхности, и других.

Технические домены (auth, audit, logging) могут не иметь capability-якоря
— отметь, не помечай ошибкой. Поверхность web рода landing или site без
своего сервиса (нет в колонках surfaces, решение «своего сервиса нет» —
в architecture.md § Decisions): её capability домена не требует — ценность
дают страница и внешняя система; верни пустой список с пометкой. В finding
указывай project и surface.
```

## surface-zone

**Source:** `docs/projects/<slug>/surface.md` (реестр, строка `<surface>`).
**Destination:** `docs/projects/<slug>/interface/<surface>/ia.yaml` — зоны
(`zones`: имя, родитель, порядок, объект глоссария) и узлы навигации
(`places`).
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть поверхность `<surface>` с папкой
интерфейса (`interface/<surface>/`). У `web` рода `landing` и `site`
interface нет — композиция у них слой страницы, её сверяет
`surface-design`; такая единица пропускается с пометкой (папка
`interface/<surface>/` у них — структурная находка `/project-audit`).

**Что искать:**

- `error`: surface `stable` маршрута приложения (`web` рода `app`,
  `admin`, `desktop`, `embed`), у которой есть карта
  `interface/<surface>/story-map.yaml`, а в `ia.yaml` **нет ни одной
  зоны** — поверхность без навигации (мёртвый интерфейс). У мобильной
  поверхности и бота зоны по желанию — их отсутствие не флагать.
- `warning`: зоны поверхности по смыслу не покрывают её user или
  основной job-to-be-done (поверхность объявлена, но зоны не образуют
  целостного UX для того, кого она обслуживает).
- `hint`: зона, чьи имя и объект по смыслу относятся к другой поверхности
  (зона заведена «не в той» папке поверхности).

**Промпт-добавка:**

```
Source — строка <surface> реестра surface.md проекта <slug>;
destination — docs/projects/<slug>/interface/<surface>/ia.yaml (zones —
разделы навигации, places — узлы навигации, где живут группы блоков карты).
Структурную привязку зон к поверхности уже даёт папка, циклы и глубину
дерева — sim.py check (за них отвечают /interface-audit и
/project-audit). Здесь — семантика: образуют ли зоны этой поверхности
целостный UX для user, которого surface.user обслуживает.

Surface маршрута приложения существует и stable, карта есть, а зон в
ia.yaml нет — error; у мобильной поверхности и бота зоны по желанию. Зоны
не покрывают user/основной job поверхности — warning. Зона, по имени и
объекту явно относящаяся к другой поверхности (заведена не в той папке), —
hint. В finding указывай project и surface.
```

## surface-screen

**Source:** `docs/projects/<slug>/surface.md` (реестр, строка `<surface>`)
+ `docs/projects/<slug>/interface/<surface>/`.
**Destination:** `docs/projects/<slug>/screens/<surface>/` (если есть).
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть поверхность `<surface>` и папка
`screens/<surface>/` (у поверхностей с `type: bot` и `type: mobile`
композицию сверяют `surface-botflow` и `surface-mobile`). У `web` рода
`landing` и `site` экранов нет — композиция у них слой страницы
`site/<surface>/`, её сверяет `surface-design`; такая единица пропускается с
пометкой.

**Что искать:**

- `error`: surface `stable` с наполненной картой `interface/<surface>/`, у
  которой папка `screens/<surface>/` существует, но пуста (нет ни одного
  flow / screen) — поверхность с UX, но без композиции экранов.
- `warning`: истории и группы блоков карты `interface/<surface>/` без
  отражения в `screens/<surface>/`: историю не называет ни один экран
  (`stories`), группу блоков — ни один блок экрана (`ui-group`); шаги
  поверхности не дошли до композиции экранов.
- `hint`: screen / flow в `screens/<surface>/`, не привязанный по смыслу к
  поверхности (заведён не в той папке).

**Промпт-добавка:**

```
Source — строка <surface> реестра surface.md + interface той же
поверхности docs/projects/<slug>/interface/<surface>/ (карта
story-map.yaml — истории, блоки и группы блоков; ia.yaml — зоны, узлы
навигации, сценарии); destination — docs/projects/<slug>/screens/<surface>/
(композиция экранов и визуальные референсы assets/ той же поверхности).
Экран называет свои истории (stories), носителей (carriers) и, по желанию,
узел навигации (place); блок экрана — свою группу блоков (ui-group).
Поверхности изолированы — сопоставляй в пределах <surface>.

Папка screens/<surface>/ существует, но пуста при наполненной карте
interface/<surface>/ — error. Ключевые истории с блоками и группы блоков
без композиции в screens этой поверхности — warning. По смыслу — посмотри
shell/flow/screen-описания. В finding указывай project и surface.
```

## surface-botflow

**Source:** `docs/projects/<slug>/surface.md` (строка `<surface>` с
`type: bot`) + `docs/projects/<slug>/interface/<surface>/`.
**Destination:** `docs/projects/<slug>/telegram-bot-flow/<surface>/`
(если есть): `features/<feature>/{dialog.md, window.md, use-case.md}` +
`command.md`, `notification.md` корня.
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть поверхность `<surface>` с `type: bot` и
папка `telegram-bot-flow/<surface>/`.

**Что искать:**

- `error`: bot-поверхность `stable` с наполненной картой
  `interface/<surface>/`, у которой папка `telegram-bot-flow/<surface>/`
  существует, но `features/` пуста (нет ни одной фичи — ни диалога, ни
  окна, ни use-case'а бота) — UX бота без композиции диалогов.
- `error`: папка `telegram-bot-flow/<surface>/` у поверхности, чей `type`
  в реестре не `bot` (слой только для ботов; для web — `screens/`).
- `warning`: история или группа блоков карты bot-поверхности, которых не
  называет ни одно окно (window) какой-либо фичи (`stories`, `ui-group`), —
  шаг не дошёл до диалогов.
- `warning`: реестр `command.md` без команды `/start` при наполненных
  фичах — у бота нет объявленного входа.
- `warning`: блоки окна (`ui-blocks` мета-блока секции окна в
  `features/<feature>/window.md`) расходятся с блоками его группы
  (`ui-group` → `ui-groups[].blocks` карты той же поверхности).
- `hint`: фича/диалог/окно, не соотносимое по смыслу ни с одной историей,
  группой блоков или зоной interface поверхности (заведено не в той папке
  или UX-анализ отстал).

**Промпт-добавка:**

```
Source — строка <surface> (type: bot) реестра surface.md + interface той
же поверхности docs/projects/<slug>/interface/<surface>/ (карта
story-map.yaml — истории, блоки и группы блоков; ia.yaml — зоны и узлы
навигации, если они есть); destination —
docs/projects/<slug>/telegram-bot-flow/<surface>/ (фичи в features/<feature>/:
диалоги, окна, use-case'ы бота; плюс команды и уведомления реестрами корня
той же поверхности). Окно называет свою группу блоков (ui-group), её блоки
(ui-blocks), истории (stories) и носителей (carriers). Поверхности
изолированы — сопоставляй в пределах <surface>.

features/ пуста (ни одной фичи) при наполненной карте — error; папка у
поверхности с type ≠ bot — error. История или группа блоков без окна —
warning; command.md без /start — warning; блоки окна (ui-blocks в секции
окна window.md) расходятся с блоками его группы (ui-groups[].blocks) —
warning. Смысловая рифма: зона ≈ фича или диалог (feature/dialog), группа
блоков (ui-group) ≈ окно (window) — её разрывы флагай hint. В finding
указывай project и surface.
```

## botflow-domain

**Source:** `docs/projects/<slug>/telegram-bot-flow/<surface>/`: use-case'ы
бота фич (`features/<feature>/use-case.md`, секция `### Dependencies` с
рефами `use-case:<ctx>.<Operation>` — с точкой); реестр `notification.md`
(`trigger` вида `event:<ctx>.<Event>`, плейсхолдеры `content`).
**Destination:** `docs/projects/<slug>/services/*/domains/` (если есть):
`<ctx>/use-cases/`, `<ctx>/events/` (секция `Payload`).
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть `services/` (с доменами) и папка
`telegram-bot-flow/<surface>/`.

Бот — фронтенд: мост к домену поднят на уровень **use-case бота**
(оркестратора). Каждая зависимость use-case'а бота и каждый триггер уведомления
обязаны опираться на домен, а домен, рождающий события для людей, —
доходить до уведомлений. Связь `widget.action` → use-case бота и
`getter.*.source` → use-case бота — **внутри слоя** (slug-валидируема в пределах
фичи), её сверяет `telegram-bot-flow-audit`; здесь она **не** проверяется.

**Что искать:**

- `error`: реф `use-case:<ctx>.<Operation>` в секции `### Dependencies`
  use-case'а бота (`features/<feature>/use-case.md`) на доменный use-case,
  которого нет в `services/*/domains/<ctx>/use-cases/` — оркестратор бота опирается на
  несуществующий домен.
- `error`: `notification.trigger` со ссылкой `event:<ctx>.<Event>` на
  событие, которого нет в `services/*/domains/<ctx>/events/`.
- `warning`: плейсхолдер `{…}` в `notification.content`, отсутствующий в
  `Payload` события-триггера — текст просит данных, которых событие не несёт.
- `warning`: бизнес-правило («если сумма > 1000») в условии перехода `when`
  окна **или** в секции `### Steps` use-case'а бота, а не как исход
  доменного use-case — доменное решение утекло в бот.
- `warning`: use-case бота `stable` без секции `### Dependencies` на
  доменный use-case (ничего не оркеструет) — кандидат на чистую навигацию
  без use-case либо на пропущенный поход в домен.
- `hint`: доменное событие, по смыслу адресованное человеку (подтверждение,
  напоминание, смена статуса), без уведомления в `notification.md` —
  кандидат на исходящее.

**Промпт-добавка:**

```
Source — use-case'ы бота фич (features/<feature>/use-case.md) и
notification.md слоя telegram-bot-flow/<surface>/ проекта <slug>: собери
рефы use-case:<ctx>.<Operation> (с точкой — доменные) из секций
### Dependencies всех use-case.md фич + рефы event:<ctx>.<Event>
(notification.trigger). Destination — services/*/domains/ проекта: use-cases и events
соответствующих контекстов. widget.action → use-case бота и
getter.source → use-case бота — within-layer (их сверяет
telegram-bot-flow-audit), здесь не проверяй.

Реф зависимости use-case'а бота на несуществующий доменный use-case — error; триггер
на несуществующее событие — error. Плейсхолдер content вне Payload события —
warning. Бизнес-правило в when окна или в Steps use-case'а бота вместо исхода
доменного use-case — warning. Use-case бота stable без Dependencies на домен —
warning. Обратная сторона: события домена, по смыслу адресованные человеку,
без уведомления — hint. Связь семантическая: совпадение по смыслу имени
операции достаточно, точная орфография — вопрос к deep-dive, не error,
если сущность узнаваема. В finding указывай project и surface.
```

## integration-domain

**Source:** `docs/projects/<slug>/integration.md` (`## Провайдеры`, чья
колонка `surface` содержит `<surface>`; их `## Функции`).
**Destination:** `docs/projects/<slug>/services/*/domains/` (если есть;
surface-агностичны): use-case `## Dependencies` колонки `integration` +
`functions`; клиенты `_shared/integrations/<integration>/` (`## Functions`);
для поверхностей без своего сервиса — `services/service.md` (колонка
`surfaces`) и `services/architecture.md § Decisions`.
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть `services/` с доменами; у проекта
есть поверхность `<surface>`.

Сверяет **цепочку функции**: бизнес-каталог (`## Функции` integration.md) ↔
конкретный клиент (`_shared/integrations/<integration>/`) ↔ потребление
(use-case `functions`).

**Что искать:**

- `error`: integration `stable`, обслуживающая `<surface>`, под которую в
  `services/` нет клиента `_shared/integrations/<integration>/` и ни одного
  use-case с этим `integration` в `## Dependencies`. Интеграция объявлена, но
  в коде её нет.
- `error`: функция `## Функции` с `direction: out`, у которой **нет пары** в
  `## Functions` клиента `_shared/integrations/<integration>/` (тот же
  `slug`). Бизнес объявил функцию, но клиент её не реализует.
- `error`: `functions`-запись в use-case (`<integration>.<fn-slug>`), которой
  **нет** ни в `## Функции` провайдера, ни в `## Functions` клиента —
  висячее потребление.
- `warning`: функция клиента (`out`) без потребителя — ни один use-case не
  держит её в `functions` (мёртвая функция клиента).
- `warning`: функция `## Функции` с `direction: in` без **обслуживающего**
  use-case (нет use-case с подходящим `Actor`, принимающего этот вызов).
- `warning`: порт use-case с непустым `integration`, чья запись в
  integration.md не несёт ни одну поверхность в `surface` (рассинхрон).
- Без находки — интеграция, которая обслуживает только поверхности без
  своего сервиса (`web` рода `landing` или `site`: её нет ни в одной
  колонке `surfaces` реестра, решение «у поверхности `<surface>` своего
  сервиса нет» записано в `architecture.md § Decisions`). Заявки такой
  поверхности уходят во внешнюю систему напрямую, поэтому клиента
  `_shared/integrations/<integration>/` и use-case она не требует.

**Промпт-добавка:**

```
Source — integration.md проекта <slug> (## Провайдеры + ## Функции);
сузь до провайдеров, чья `surface` содержит <surface>. Destination — services/ (клиент _shared/ + домены):
клиенты _shared/integrations/<integration>/ (## Functions) и use-case
`## Dependencies` (колонки `integration` + `functions`).

Сверяй цепочку каждой функции (общий slug на трёх высотах):
- функция ## Функции (out) без пары в ## Functions клиента — error;
- функция-потребление в use-case (functions = <integration>.<fn-slug>) без
  строки в ## Функции провайдера или в клиенте — error;
- функция клиента (out) без потребителя (ни один use-case не держит её в
  functions) — warning;
- функция ## Функции (in) без обслуживающего use-case (Actor принимает) —
  warning;
- провайдер, обслуживающий <surface>, без клиента и без use-case — error.

Внутренняя инфра (integration = `—`, functions = `—`) — норма, не флаг.
Транспорт (HTTP/endpoint) держит клиент _shared/, не use-case — если
сигнатура протекла в use-case.Steps, это warning. Интеграция, которая
обслуживает только поверхности без своего сервиса (web рода landing или
site, нет в колонках surfaces, решение «своего сервиса нет» — в
architecture.md § Decisions), клиента _shared/ и use-case не требует:
заявки уходят во внешнюю систему напрямую — не флаг. В finding указывай
project и surface.
```

## constraint-surface

**Source:** `docs/projects/<slug>/constraint.md` (корневой).
**Destination:** `docs/projects/<slug>/surface.md` (строка `<surface>`),
`docs/projects/<slug>/integration.md` (интеграции, чей `surface` содержит
`<surface>`).
**Охват:** по проекту × поверхность.
**Применим если:** product-слой проекта существует; у проекта есть
поверхность `<surface>`.

**Что искать:**

- `warning`: constraint, который семантически касается поверхности
  `<surface>` (или интеграции, обслуживающей её), но эта связь нигде не
  упомянута. Например, `pdn-consent` (152-ФЗ) должен быть связан с
  web-поверхностью, где есть PII.
- `hint`: поверхность `<surface>` с user, обрабатывающая PII / финансы /
  здоровье, но без относящегося constraint. Возможно, пропустили.

**Промпт-добавка:**

```
Constraint (корневой constraint.md проекта <slug>) — обязательное правило
(закон / SLA / контракт). Сузь до поверхности <surface>: строка <surface>
реестра surface.md + интеграции, чья колонка `surface` содержит <surface>.

Для каждого constraint, по смыслу касающегося этой поверхности или её
интеграций: видна ли связь (в description constraint / surface /
integration)? Не видна — warning (152-ФЗ → web с PII; PCI-DSS →
integration с платежами на этой поверхности; HIPAA → surface с
медданными).

Поверхность <surface> с user, обрабатывающая PII / финансы / здоровье,
без относящегося constraint — hint. Не флагай constraint, относящийся к
другой поверхности (его ловит её агент). В finding указывай project и
surface.
```

## market-capability

**Source:** `docs/projects/<slug>/market.md` (корневой,
кросс-поверхностный).
**Destination:** `docs/projects/<slug>/capability/<surface>.md`.
**Охват:** по проекту × поверхность.
**Применим если:** оба наполнены; у проекта есть поверхность `<surface>`
с файлом возможностей.

**Что искать:**

- `hint`: market-аналог покрывает возможность, которой у нас **нет** на
  этой поверхности. Сигнал: либо нужна эта capability, либо явно decide,
  что вне scope.
- `hint`: возможности этой поверхности, которых market-аналог не покрывает
  (мы делаем то, чего конкурент не умеет). Полезно для позиционирования.
- `warning`: market.description упоминает «direct competitor», но
  пересечение с capabilities этой поверхности — почти полное. Возможно,
  недо-дифференциация.

**Промпт-добавка:**

```
Market (корневой market.md проекта <slug>) — рыночные аналоги продукта.
Capability/<surface>.md — умения поверхности <surface>. Сопоставляй
рыночные аналоги с возможностями именно этой поверхности (mobile-аналог —
с capability mobile-поверхности, и т.д.).

Для каждого market-аналога: что он покрывает из возможностей этой
поверхности? Что у него есть, чего у нас на этой поверхности нет (гэп)?
Что у нас на этой поверхности есть, чего у него нет (дифференциация)?

Возвращай hints / warnings — материал для аналитика, не error. В finding
указывай project и surface.
```

## prospective-consistency

**Source:** `docs/projects/<slug>/vision.md` (`market-maturity`,
`addresses-problem`).
**Destination:** `docs/ajtbd/segment.md` (`served`),
`docs/business/business-problem.md` (`served`).
**Охват:** один раз, над всеми проектами.
**Применим если:** есть хотя бы один проект и проспективные сущности
(`served=prospective`) наверху.

**Что искать:**
- `warning`: проект с `vision.market-maturity=prospective`, чьи
  `addresses-problem` указывают только на `served`-проблемы (рассинхрон:
  продукт-разведка целит в уже обслуживаемый рынок) — или наоборот, проект
  с `market-maturity=served`, адресующий `prospective`-проблему.
- `hint`: проспективный сегмент/проблема (`served=prospective`), который
  не адресует ни один проект (разведка без инициативы — нормально, но
  стоит знать).

**Промпт-добавка:**
```
market-maturity на vision описывает, целит ли продукт в обслуживаемый
рынок (served) или разведывает новый (prospective). Проспективный продукт
должен адресовать проспективные сущности наверху (ajtbd/segment.served=
prospective, business/business-problem.served=prospective). Проверь
согласованность: market-maturity проекта ↔ served его addresses-problem
(и связанных сегментов). Проспективная сущность без адресующего проекта —
hint, не error. Проспективные сущности как «висяк» не флагай.
```

## provenance-upstream

**Source:** `docs/business/offering.md`, `docs/business/current-metric.md`,
`docs/business/business-problem.md`, `docs/ajtbd/segment.md` (поле
`from-project` + `served`).
**Destination:** `docs/projects/<slug>/vision.md` (`lifecycle`,
`market-maturity`, `addresses-problem`).
**Охват:** один раз, над всеми проектами.
**Применим если:** есть хотя бы один проект; наверху есть записи с
непустым `from-project` **или** проект на `lifecycle: stable`.

Обратная сторона восходящего потока (reconcile-up): `from-project`
делает контур наблюдаемым — этот угол проверяет происхождение с двух концов
(ссылка верна, контур замкнут, `market-maturity ↔ served ↔ from-project`
согласованы). Дополняет `prospective-consistency` (там — `market-maturity ↔
served`; здесь — измерение происхождения `from-project`).

**Что искать:**
- `error`: `*.from-project` ссылается на проект, которого нет (нет каталога
  `docs/projects/<slug>/`) — происхождение ведёт в несуществующий проект.
- `warning`: рассинхрон `market-maturity ↔ served ↔ from-project`:
  - запись наверху с `from-project = <slug>`, но `served = prospective`
    (продукт проявил/подтвердил, а рынок не повышен — контур не доведён);
  - `served = served` с `from-project = <slug>`, но `vision` проекта
    `<slug>` не `market-maturity: served` и/или не адресует связанную
    проблему (происхождение не подтверждается продуктом).
- `hint`: **обратная сторона** — проект на `lifecycle: stable` (особенно
  `market-maturity: prospective`), у которого связанные сущности наверху
  (offering / current-metric / адресуемые business-problem / сегменты) **не
  несут** `from-project = <slug>` и не повышены до `served` — контур не
  замкнут, повод прогнать `/entrypoint --upstream <slug>`.

**Промпт-добавка:**
```
from-project на offering/current-metric/business-problem/segment — происхождение
восходящего потока: какой дозревший продукт проявил/подтвердил запись.
Триггер потока — vision.lifecycle → stable.

Прямая сторона: каждый from-project резолвится в реальный
docs/projects/<slug>/? Нет — error.

Согласованность market-maturity ↔ served ↔ from-project:
- from-project проставлен, но served=prospective — warning (контур не
  доведён до served);
- served=served + from-project=<slug>, но vision проекта <slug> не
  market-maturity: served и/или не адресует связанную проблему — warning.

Обратная сторона (замкнут ли контур): для каждого проекта на
lifecycle: stable — несут ли связанные сущности наверху его from-project и
повышены ли до served? Нет — hint (повод запустить reconcile-up). Связь
семантическая (не grep): «связанная сущность» — по vision.addresses-problem
и адресуемому сегменту. Проспективную сущность без from-project не флагай
как «висяк». В finding указывай проект происхождения.
```

## stakeholder-subject

**Source:** `docs/business/stakeholder.md` (`deal-role`, `power`,
`attitude`, `motivation`, `win`).
**Destination:** карты `docs/hypothesis-map/<map>/map.yaml` — субъекты. Связь
хранит субъект: `refs` → `business:stakeholder:<slug>`, род
«соответствует»; роль в B2B — `decision` (ЛПР или ЛВР), негативный —
`negative`.
**Охват:** один раз (business ↔ hypothesis-map).
**Применим если:** есть стейкхолдеры и хотя бы одна карта.

**Что искать:**
- `warning`: субъект и стейкхолдер, на которого он ссылается, несут
  **рассинхрон мотивов** — боли и желания субъекта спорят с `motivation` и
  `win` стейкхолдера: один человек, два портрета.
- `warning`: роль в решении расходится — субъект записан ЛПР
  (`decision: ЛПР`), а стейкхолдер в сделке только влияет (`ЛВР`,
  `советник`), или наоборот.
- `warning`: негативный субъект (`negative: true`) ссылается на
  стейкхолдера, у которого видно только несогласие (`скептик`, `противник`)
  без умысла уводить наших субъектов или нас: несогласие ещё не делает
  негативным — это обычный субъект или вопрос заказчику до сессии.
- `hint`: властный стейкхолдер (`power: высокая`), чьё решение по смыслу
  меняет гипотеза карты (ЛПР, ЛВР, сотрудник со своим выбором), без
  субъекта, который на него ссылается, — кандидат в субъект.
- `hint`: властный `противник`, который по материалам **намеренно** уводит
  наших субъектов или нас, не отражён негативным субъектом.

**Не повторяет:** адрес в пустоту — `hm.py check` (HM-S04); исполнитель
на месте субъекта и пояснение связи — лучи `subject-selfmotion` и `links`
`/hypothesis-map-audit`.

**Промпт-добавка:**
```
stakeholder — человек-решатель внутри заказчика; субъект карты гипотез —
роль, которая сама решает и меняет поведение, двигающее метрику. Один
человек бывает обоими: тогда субъект ссылается на стейкхолдера сам
(refs → business:stakeholder:<slug>, род «соответствует») — один человек,
один портрет мотивов.

Для каждого субъекта со ссылкой: спорят ли его мотивы (боли и желания) с
motivation и win стейкхолдера — warning; расходится ли роль в решении
(decision: ЛПР против deal-role ЛВР или советник, и наоборот) —
warning. Негативный субъект (negative: true) — только с умыслом уводить
наших субъектов или нас: стойка скептик или противник без умысла — warning
(это обычный субъект или вопрос заказчику). Обратная сторона: властный
стейкхолдер, чьё решение меняет гипотеза карты, без субъекта — hint;
властный противник, который по материалам намеренно уводит наших
субъектов, без негативного субъекта — hint. Это разные сущности, связь
семантическая. В destination-refs — путь карты и номер субъекта (С-1).
```

## stakeholder-factor

**Source:** `docs/business/stakeholder.md` (`attitude`, `power`).
**Destination:** `docs/swot/<analysis>/swot.yaml` — факторы анализов.
**Охват:** один раз (business ↔ swot).
**Применим если:** оба наполнены.

**Что искать:**
- `hint`: властный `чемпион` (`power: высокая`, `attitude: чемпион`), не
  отражённый ни одним SWOT-фактором — сильный внутренний союзник как
  сила-фактор.
- `hint`: властный `противник`/`скептик` (`power: высокая`), не отражённый ни
  одним фактором — внутреннее сопротивление как слабость/угроза-фактор.

**Промпт-добавка:**
```
Люди-решатели часто и есть внутренние факторы SWOT: властный чемпион —
сила, властный противник/скептик — слабость/угроза. Для властных
стейкхолдеров (power: высокая) с выраженной стойкой: отражён ли каждый
фактором какого-либо анализа (ссылка business:stakeholder:<slug>)? Не
отражён — hint (кандидат в фактор); это материал для аналитика, не error.
```

## stakeholder-strategy

**Source:** `docs/business/stakeholder.md` (`strategic-stance`, `power`).
**Destination:** ставки `docs/swot/<analysis>/swot.yaml` (с их фильтром
`filter`), цели карт `docs/hypothesis-map/<карта>/map.yaml` (`goals`: признаки
успеха `text`, миссия — `kind: миссия`).
**Охват:** один раз (business ↔ swot/hypothesis-map).
**Применим если:** есть стейкхолдеры со `strategic-stance` и есть ставки/цели.

**Что искать:**
- `warning`: ставка анализа SWOT или цель карты гипотез, **противоречащие** стратегической стойке
  властного стейкхолдера (`power: высокая`) — стратегия идёт против ключевого
  лица, которое будет её санкционировать/финансировать (стратегический риск:
  стратегия в вакууме от людей).
- `hint`: властный стейкхолдер, чью стойку **не несёт ни одна** ставка/цель
  — незадействованная опора (мог бы стать чемпионом, но стратегия мимо его
  взглядов).

**Промпт-добавка:**
```
strategic-stance — куда властное лицо хочет/не хочет движения бизнеса;
ставка анализа SWOT (её фильтр `filter` — проверки с `ref:
business:stakeholder:<slug>`, видение лидеров) и цель карты гипотез
(goals[]: признаки успеха; миссия задаёт им направление) — стратегические
шаги. Стратегия не должна
противоречить стойке тех, кто её санкционирует/финансирует, иначе она
мертва на старте.

Для каждой ставки/цели: не бьёт ли она в стойку какого-либо властного
(power: высокая) стейкхолдера (по смыслу — противоречит тому, что он
поддержал бы)? Бьёт — warning (стратегия против ключевого лица).

Обратно: властный стейкхолдер со strategic-stance, чью линию не несёт ни
одна ставка/цель — hint (незадействованная опора). Сузь до властных лиц;
противоречие со слабым лицом — не finding. Связь семантическая, не slug.
```

## material-refs

**Source:** связи с материалом заказчика — `refs` → `business:material:<slug>`,
род «источник»: у факторов анализов `docs/swot/<analysis>/swot.yaml`; у
элементов карт `docs/hypothesis-map/<map>/map.yaml` — основание базы метрики и
формулировок; у историй и форм реализации
`docs/projects/*/interface/*/story-map.yaml`.
**Destination:** `docs/business/material.md` — реестр материалов: вид
(`kind`), чей (`source`), когда (`date`), правило указателя (`pointer`:
`страница` · `таймкод` · `цитата`), где лежит (`uri`).
**Охват:** один раз (общие слои и interface всех проектов).
**Применим если:** в `material.md` есть строки и хотя бы одна связь с
материалом.

Связь с материалом держит элемент метода: в `why`, кроме пояснения связи,
— место по правилу указателя строки и, когда нужно, цитата до ~10 слов в
кавычках (`docs/business/README.md § Кто читает слой`). Строку по адресу
находят утилиты слоёв; угол проверяет, что по найденной строке находится и
место. У узлов карт процесса-опыта ту же сверку ведёт угол `xpm-business`.

**Что искать:**
- `warning`: места в `why` нет — ни страницы, ни отметки времени, ни
  цитаты: строка нашлась, а к основанию внутри материала не вернуться.
- `warning`: место не по правилу указателя строки (`pointer`): отметка
  времени у документа со страницами (`страница`), страница у записи
  (`таймкод`), у веб-страницы или скриншота (`цитата`) — нет цитаты, по
  которой место находят.
- `warning`: цитата в `why` длиннее ~10 слов или пересказывает содержимое
  материала: персональные данные и коммерческая тайна остаются в файле по
  `uri`.

**Не повторяет:** адрес в пустоту — `swot.py check` (SWOT-C13), `hm.py
check` (HM-S04), `sim.py check` (SIM-L05); пояснения нет — SWOT-C06,
HM-S07, SIM-L07; связи узлов карт процесса-опыта — угол `xpm-business`.

**Промпт-добавка:**
```
Материал (docs/business/material.md) — реестр происхождения: по строке
возвращаются к первоисточнику факта и находят в нём место. Строка несёт
вид (kind), чей материал (source), дату (date), правило указателя
(pointer: страница — номер страницы или слайда; таймкод — отметка времени
записи или расшифровки; цитата — место находят по цитате до ~10 слов) и
путь (uri). На материал родом «источник» ссылаются факторы SWOT
(docs/swot/<analysis>/swot.yaml), элементы Карт гипотез
(docs/hypothesis-map/<map>/map.yaml — база метрики, формулировки), истории
и формы реализации КРИ
(docs/projects/<slug>/interface/<surface>/story-map.yaml); в why — кроме
пояснения связи — место по правилу указателя строки и, когда нужно,
цитата до ~10 слов в кавычках.

Для каждой связи refs → business:material:<slug>: найди строку по slug и
сверь место в why с её pointer. Места нет — warning; место не по правилу
(таймкод у документа со страницами, страница у записи, у веб-страницы или
скриншота нет цитаты) — warning; цитата длиннее ~10 слов или пересказ
содержимого материала — warning. Адрес в пустоту и пустой why не ищи — их
ловят утилиты слоёв; узлы карт процесса-опыта не сверяй — их ведёт угол
xpm-business. В source-refs — путь файла и id элемента (номер фактора
СИ-1, номер элемента карты Г-2, история РИ-3 или форма РИ-3.Р1), в
destination-refs — docs/business/material.md:<slug>.
```

## xpm-business

**Source:** карты `docs/xpm/<map>/map.yaml`: связи `refs` с бизнесом — у карты
(`business:business-problem` · служит, `business:offering` · раскрывает), у
дорожек и участников совместных точек (`business:stakeholder` ·
соответствует), у каналов (`business:channel` · соответствует), у узлов
(`business:material` · источник — основание узла); назначение
(`map.purpose`), дорожки (`kind`, `external`), каналы точек, барьеры
(`nodes[].barriers`).
**Destination:** `docs/business/` (`business-problem.md`, `offering.md`,
`stakeholder.md`, `channel.md`, `material.md`).
**Охват:** один раз (общие слои xpm ↔ business, по всем картам).
**Применим если:** есть хотя бы одна карта и слой бизнеса наполнен.

Карта держит связи с бизнесом у себя: адрес `business:<вид>:<slug>` ведёт в
строку файла вида, у связи — род и пояснение. Угол сверяет их и обратную
сторону — что карта нашла, а бизнес ещё не записал.

**Что искать:**
- `error`: адрес `business:<вид>:<slug>` ведёт в строку, которой нет в
  файле вида (`business-problem.md`, `offering.md`, `stakeholder.md`,
  `channel.md`, `material.md`) — опечатка slug или запись не заведена.
- `warning`: место в `why` связи с материалом не по его правилу указателя
  (`pointer`): таймкод у документа со страницами, страница у записи; цитата
  длиннее ~10 слов.
- `warning`: связь и строка о разном — назначение карты (`map.purpose`) и
  её пояснение не о той проблеме, которой карта служит; услуга, которую
  карта раскрывает, — не тот процесс; роль дорожки и кресло человека за ней
  о разном — дорожка «Администратор записи» ведёт к финансовому директору;
  пояснение противоречит строке, в которую ведёт.
- `warning`: канал, по которому актор карты узнаёт о бизнесе, покупает или
  получает ценность, — а среди каналов бизнеса (`channel.md`) его нет.
  Внутренние русла между служащими (рабочий чат, учётная система) — не
  каналы бизнеса, это норма.
- `hint`: за ролью дорожки по материалам карты стоит человек заказчика,
  которого нет в `stakeholder.md`, — кандидат в стейкхолдера (роль →
  стейкхолдер).
- `hint`: барьер — боль бизнеса в деньгах, времени или риске, которой нет в
  реестре проблем, — кандидат в проблему бизнеса.

**Промпт-добавка:**
```
Карта процесса-опыта (docs/xpm/<map>/map.yaml) — процесс бизнеса одной
схемой: дорожки участников, ключевые точки, каналы, барьеры. Связи с
бизнесом карта держит у себя полем refs — {ref, rel, why, claim}: у карты
business:business-problem (служит — карта собрана, чтобы снять проблему) и
business:offering (раскрывает — процесс, которым бизнес отдаёт услугу); у
дорожки и участника совместной точки business:stakeholder (соответствует —
человек в кресле за ролью); у канала business:channel (соответствует); у
узла business:material (источник — узел основан на материале: в why —
место по правилу указателя материала и цитата до ~10 слов).

Прямая сторона: каждый адрес business:<вид>:<slug> резолвится в строку
docs/business/<вид>.md? Нет — error. Назначение карты и пояснение связи не о
той проблеме, услуга не тот процесс, роль дорожки и кресло человека о
разном, пояснение спорит со строкой, место в why не по правилу указателя
материала или цитата длиннее ~10 слов — warning. Канал, по которому актор
(lane.kind: актор) узнаёт о бизнесе, покупает или получает ценность, без
строки в channel.md — warning; внутренние русла между служащими (рабочий
чат, учётная система) каналами бизнеса не бывают — не флагай.

Обратная сторона: человек заказчика за ролью дорожки, которого нет в
stakeholder.md, — hint (кандидат в стейкхолдера); барьер — боль бизнеса в
деньгах, времени или риске, которой нет в реестре, — hint (кандидат в
проблему). Карта draft собирается: недостающие связи у неё — не выше hint.
Связь семантическая, не slug. В source-refs — путь карты и id дорожки,
канала или узла.
```

## xpm-ajtbd

**Source:** карты `docs/xpm/<map>/map.yaml`: связи `refs` с AJTBD — у дорожки
актора (`ajtbd:segment` · соответствует), у её ключевых точек
(`ajtbd:job` · раскрывает, `ajtbd:segment-problem` · раскрывает); барьеры
(`nodes[].barriers` с `basis`).
**Destination:** `docs/ajtbd/` (`segment.md`, `job.md`, `segment-problem.md`,
`solution.md`).
**Охват:** один раз (общие слои xpm ↔ ajtbd, по всем картам).
**Применим если:** есть хотя бы одна карта и слой AJTBD наполнен.

Актор карты — тот, ради кого процесс, — сегмент по работам, его точки
раскрывают работы, барьер — трение пары «решение + работа». Агенты, служащие
процессу, сегментов не несут.

**Что искать:**
- `error`: адрес `ajtbd:<вид>:<slug>` ведёт в запись, которой нет в
  `docs/ajtbd/<вид>.md`.
- `warning`: бандл работ сегмента актора по смыслу не про то, что актор
  делает на карте.
- `warning`: работа точки не про эту точку — работа «записаться к врачу» у
  точки «Оплата приёма»; трение барьера — о другой паре «решение + работа»;
  пояснение связи спорит с записью, в которую ведёт.
- `hint`: барьер актора, подтверждённый исследованием (`basis: исследование`),
  по смыслу — трение с нанятым решением, которого нет в
  `segment-problem.md`, — кандидат в трение (барьер → трение сегмента).
- `hint`: актор без связи с сегментом и ключевая точка актора без связи с
  работой там, где сегмент и работа узнаются по смыслу.

**Промпт-добавка:**
```
Актор карты процесса (lane.kind: актор — тот, ради кого процесс, волен сойти
с линий) — сегмент по работам: refs дорожки актора, ajtbd:segment
(соответствует). Ключевые точки актора раскрывают его работы — ajtbd:job
(раскрывает); барьер точки — трение пары «решение + работа» —
ajtbd:segment-problem (раскрывает). Связи карта держит у себя, у каждой —
пояснение why.

Прямая сторона: каждый адрес ajtbd:<вид>:<slug> резолвится в запись
docs/ajtbd/<вид>.md? Нет — error. Бандл работ сегмента не про то, что актор
делает на карте, — warning; работа точки не про эту точку, трение барьера о
другой паре «решение + работа» (сверяй с solution.md), пояснение спорит с
записью — warning.

Обратная сторона: барьер актора с basis: исследование, по смыслу — трение с
нанятым решением, которого нет в segment-problem.md, — hint (кандидат в
трение); актор без связи с сегментом и точка актора без связи с работой там,
где они узнаются по смыслу, — hint. Дорожки агентов (служащих процесса) с
сегментами не сверяй: сегмент — у актора, а барьер служащего — материал угла
xpm-business. Карта draft собирается: недостающие связи у неё — не выше
hint. Связь семантическая. В source-refs — путь карты и id дорожки или узла.
```

## xpm-hypothesis

**Source:** карты `docs/xpm/<map>/map.yaml`: назначение (`map.purpose`), связи
`refs` с Картой гипотез — у карты (`hm:goal:<карта>/Ц-<n>` · служит,
`hm:hypothesis:<карта>/Г-<n>` · источник или возвращает), у узлов
(`hm:hypothesis` · источник или возвращает); идеи точек (`nodes[].ideas`).
**Destination:** карты Карты гипотез `docs/hypothesis-map/<карта>/map.yaml`:
цели (`goals`), гипотезы (`hypotheses`), их `refs` — связь верхней цели с
проблемой бизнеса, связь гипотезы с точкой процесса (`xpm:point:…`), заметки
и решения у гипотез.
**Охват:** один раз (общие слои xpm ↔ hypothesis-map, по всем картам).
**Применим если:** есть хотя бы одна карта процесса и хотя бы одна Карта
гипотез.

Слой стоит по методу следом за Картой гипотез: цель шага и гипотезы известны,
карта показывает, в каком месте процесса они сработают, и возвращает вопрос,
когда процесс не даёт ожидаемого изменения. Гипотеза, которая родилась из
идеи точки, держит связь сама: у неё в `refs` — `xpm:point:<карта>/<id>` ·
источник.

**Что искать:**
- `error`: адрес `hm:goal:<карта>/Ц-<n>` или `hm:hypothesis:<карта>/Г-<n>`
  ведёт в Карту гипотез, которой нет, или в номер, которого в ней нет; адрес
  `xpm:point:…` гипотезы — в карту процесса или точку, которых нет.
- `warning`: назначение карты (`map.purpose`) по смыслу расходится с целью,
  которой карта служит, или цель — о другой проблеме бизнеса, чем у карты
  (связь верхней цели с `business:business-problem` против связи карты).
- `warning`: гипотеза у узла, чьё «если» по смыслу сработает в другом месте
  процесса; у карты `stable` гипотеза паспорта не стоит ни у одного узла —
  карта не показывает, где гипотеза сработает.
- `warning`: гипотеза ссылается на точку как на источник (`xpm:point:…`), а её
  «если» по смыслу не из этой точки — другой барьер, средство или участник.
- `warning`: связь в обе стороны — гипотеза держит `xpm:point:…` · источник
  (она родилась из идеи точки), а точка держит ту же гипотезу родом
  «источник»: связь живёт у одной стороны — у точки она против потока.
- `hint`: связь «возвращает», а у гипотезы нет заметки, решения или новой
  версии с этим вопросом — вопрос процесса не дошёл до Карты гипотез.
- `hint`: идея точки с замером эффекта — понятно, что изменится и чем это
  измерить, — а ни одна гипотеза не ссылается на эту точку: кандидат в
  гипотезу (идея → гипотеза).

**Не повторяет:** пояснение связи у гипотезы — луч `links`
`/hypothesis-map-audit`.

**Промпт-добавка:**
```
Карта процесса-опыта стоит по методу следом за Картой гипотез. Карта держит
связи вверх полем refs: hm:goal:<карта>/Ц-<n> (служит — где в процессе цель
достигается), hm:hypothesis:<карта>/Г-<n> (источник — карта «как будет» или
идея, средство, ветка узла взяты из её «если»; возвращает — процесс не даёт
изменения, которого ждёт гипотеза). Гипотеза, родившаяся из идеи точки,
держит связь сама: xpm:point:<карта>/<id> · источник в refs гипотезы.
Карта гипотез — docs/hypothesis-map/<карта>/map.yaml: goals, hypotheses,
их refs, notes и decisions.

Прямая сторона: адрес hm:… ведёт в карту и номер, которые есть? Нет — error;
адрес xpm:point:… гипотезы в пустоту — тоже error. Назначение карты не о её
цели или цель о другой проблеме бизнеса, чем у карты (refs верхней цели
против refs карты), — warning. Гипотеза у узла, чьё «если» сработает в
другом месте процесса, — warning; у карты stable гипотеза паспорта ни у
одного узла — warning. Гипотеза, чьё «если» не из точки-источника, —
warning. Связь «источник» и у гипотезы на точку, и у точки на гипотезу —
warning: связь живёт у одной стороны.

Обратная сторона: связь «возвращает» без заметки, решения или новой версии
у гипотезы — hint; идея точки, у которой понятно, что изменится и чем это
измерить, а ни одна гипотеза на точку не ссылается, — hint (кандидат в
гипотезу). Идея без замера эффекта — материал карты, не флагай. Связь
семантическая. В source-refs — путь карты и id узла, в destination-refs —
путь карты гипотез и номер (Ц-1, Г-2).
```

## xpm-project

**Source:** продукт — связи с картами процесса: адреса `xpm:map` ·
`xpm:lane` · `xpm:stage` · `xpm:point` · `xpm:trigger` · `xpm:event`
(`docs/xpm/README.md § Адреса карты`) в файлах проектов
`docs/projects/<slug>/` — возможности (`capability/<surface>.md`, раздел
`## Связи`), interface поверхностей (`interface/*/`), домены сервисов
(`services/*/domains/`).
**Destination:** карты `docs/xpm/<map>/map.yaml`: точки, этапы, дорожки,
события, средства точек со статусом `строим`, каналы точек.
**Охват:** один раз, над всеми картами и проектами (M:N, обе стороны).
**Применим если:** есть хотя бы одна карта и хотя бы один проект.

Ссылок вниз карта не держит: продукт ссылается на карту сам — возможность на
точку со средством «строим», interface по Карте реализации историй на точки,
этапы и дорожки, доменное событие на событие карты. Продукт, который меняет
процесс, виден по этим связям.

**Что искать:**
- `error`: адрес `xpm:<вид>:<карта>/<id>` в продукте ведёт в карту, которой
  нет, или в часть, которой на карте нет; вид адреса не совпадает с частью —
  `xpm:point` на событие.
- `warning`: сущность продукта и часть карты, на которую она ссылается, по
  смыслу о разном — другой участник, момент или изменение.
- `warning`: средство со статусом `строим` у карты, на которую ссылается
  проект, а ни одна возможность проекта на эту точку не ссылается — процесс
  требует того, чего продукт не умеет. Средство, которое по смыслу делает не
  продукт (бланк, договор), — норма.
- `hint`: точка, где по смыслу работает продукт — его поверхность служит
  каналом или средством точки, — а ни одна история interface на неё не
  ссылается; событие карты, которое по смыслу фиксирует продукт (смена
  статуса, подтверждение), без доменного события, которое на него ссылается.
- `hint`: проект, чей `vision` по смыслу меняет процесс карты, а ни одна его
  сущность на карту не ссылается.

**Промпт-добавка:**
```
Карта процесса-опыта ссылок вниз не держит: продукт ссылается на неё сам
адресами xpm:<вид>:<карта>/<id> — xpm:map, xpm:lane, xpm:stage, xpm:point,
xpm:trigger, xpm:event, где <карта> — папка docs/xpm/<карта>/, id — id
части карты. Ищи такие адреса в docs/projects/<slug>/: возможности
capability/*.md (раздел ## Связи), interface поверхностей interface/*/, домены
services/*/domains/.

Прямая сторона: адрес xpm:… на карту или часть, которых нет, или вид адреса
не той части — error. Сущность продукта и часть карты по смыслу о разном —
warning. Средство status: строим на карте, на которую ссылается проект, без
возможности проекта, которая ссылается на эту точку, — warning; средство,
которое по смыслу делает не продукт (бланк, договор), не флагай.

Обратная сторона: точка, где по смыслу работает продукт (его поверхность —
канал или средство точки), без истории interface, которая на неё ссылается,
— hint; событие, которое по смыслу фиксирует продукт (смена статуса,
подтверждение), без доменного события, которое на него ссылается, — hint;
проект, чей vision по смыслу меняет процесс карты, а ни одна его сущность на
карту не ссылается, — hint. У сайта и лендинга interface нет — точкам их
поверхности истории не нужны; у проекта без services/ и у доменного события
без поля связи события не сверяй. Карта draft собирается: недостающие связи у
неё — не выше hint. Поле project ставь = slug проекта находки (у карты, на
которую не ссылается ни один проект, — null). В source-refs — путь файла
продукта и путь карты с id части.
```

## capability-hypothesis

**Source:** `docs/projects/<slug>/capability/<surface>.md` — раздел
`## Связи`, у возможности (`### <slug>`) связи вверх `refs`:
`hm:hypothesis:<карта>/Г-n` — род «источник» (возможность выросла из
принципа гипотезы до решения о воплощении), `hm:task:<карта>/З-n` — род
«воплощает» (задача карты на воплощение, `work: воплощение`); поле `metric`
паспорта (`## Паспорта`) — метрика карты, `hm:metric:<карта>/М-n` или
`…/БМ-n`.
**Destination:** карты `docs/hypothesis-map/<map>/map.yaml` — гипотезы (ресурс
`resource`, проверка `verification`), задачи (`work`, `parked`), метрики —
по проблемам, которые закрывает проект.
**Охват:** по проекту × поверхность.
**Применим если:** оба слоя существуют; у проекта непустой
`addresses-problem` и есть поверхность `<surface>` с файлом возможностей.

**Что искать:**
- `error`: адрес `hm:` возможности ведёт в пустоту — нет карты или номера
  (номер удалён или не выдавался), или вид адреса не совпадает с номером.
- `error`: возможность связана с гипотезой родом «проверяет» — гипотезу
  проверяет задача карты с замером, выпуск функции её не подтверждает; у
  гипотезы род — «источник», у задачи — «воплощает».
- `warning`: возможность опирается на ветку, которую карта не ведёт:
  гипотеза опровергнута (`verification: опровергнута`) или закрыта
  (`resource: закрыта`), задача на парковке (`parked`), — продукт строит то,
  от чего стратегия отказалась или на что не дала ресурса.
- `warning`: возможность «воплощает» задачу, у которой тип работы не
  воплощение (`work` — не `воплощение`, например задача проверки): решения
  о воплощении на карте нет; или задачу воплощения гипотезы, проверка
  которой не подтверждена (`verification` — не `подтверждена`).
- `warning`: метрика возможности (`metric`) — не метрика цели, которой
  служит её гипотеза (через «тогда» гипотезы — `effects`), или
  балансирующая, поданная как двигаемая.
- `hint`: задача воплощения (`work: воплощение`) или ветка с ресурсом
  (`resource: выбрана`) проблемы проекта без возможности на этой
  поверхности, которая на неё ссылается, — может нести другая поверхность
  или соседний проект, не флагай агрессивно.

**Не повторяет:** форму раздела `## Связи` и полноту записи возможности —
`/project-audit`; пояснение связи у карты — луч `links`
`/hypothesis-map-audit`.

**Промпт-добавка:**
```
Возможность продукта (capability/<surface>.md поверхности <surface>
проекта <slug>) держит связи вверх в разделе ## Связи, подраздел
### <slug>, полем refs — {ref, rel, why, claim}
(.claude/rules/method-layers.md §2): hm:hypothesis:<карта>/Г-n — род
«источник», hm:task:<карта>/З-n — род «воплощает»; ajtbd:job:<slug> —
угол capability-job; xpm:point:<карта>/<узел> — угол xpm-project. Поле
metric паспорта (## Паспорта) — метрика карты, в которую целит возможность
(hm:metric:<карта>/М-n, балансирующая — БМ-n). Гипотезу проверяет задача
карты с замером, а
выпуск функции её не подтверждает: рода «проверяет» у возможности нет.

Сузь ветки до проблем проекта: верхняя цель ссылается на проблему
(business:business-problem:<slug>), метрики, гипотезы и задачи относятся
к ней по цепочке (hypothesis-map-audit, § Раскладка по проблемам бизнеса).

Прямая сторона: адрес hm: в пустоту или не того вида — error; род
«проверяет» — error. Ветка, которую карта не ведёт (гипотеза опровергнута
или закрыта, задача parked), — warning. «Воплощает» задачу не на воплощение
(work — не воплощение) или задачу воплощения у неподтверждённой гипотезы
(verification — не подтверждена) — warning. metric — не метрика цели гипотезы
(через её effects) или балансирующая как двигаемая — warning.

Обратная сторона: задача воплощения или ветка с ресурсом
(resource: выбрана) проблемы проекта без возможности этой поверхности со
ссылкой на неё — hint (может нести другая поверхность того же проекта или
соседний проект; не флагай агрессивно). Связь семантическая. В finding
указывай project и surface, в destination-refs — путь карты и номер
(Г-2, З-3, М-1).
```

## capability-job

**Source:** `docs/projects/<slug>/capability/<surface>.md` — раздел
`## Связи`, у возможности (`### <slug>`) `refs` → `ajtbd:job:<slug>`, род
«служит».
**Destination:** `docs/ajtbd/job.md`.
**Охват:** по проекту × поверхность.
**Применим если:** оба слоя существуют; у проекта есть поверхность
`<surface>` с файлом возможностей.

**Что искать:**
- `error`: адрес `ajtbd:job:<slug>` возможности ведёт в работу, которой нет
  в `docs/ajtbd/job.md`.
- `warning`: возможность служит работе сегмента, которого продукт не
  обслуживает (через пользователей проекта ↔ сегменты), или по смыслу
  служит другой работе, чем та, на которую ссылается.
- `hint`: Core/Big Job обслуживаемого сегмента без возможности ни на одной
  поверхности, которая ей прямо служит, — дополняет `mechanic-capability`
  (там через механики ценности, здесь — прямая связь).

**Промпт-добавка:**
```
Возможность (capability/<surface>.md поверхности <surface> проекта <slug>)
держит связи вверх в разделе ## Связи полем refs; ajtbd:job:<slug> с родом
«служит» — прямая связь с работой сегмента (в дополнение к выводимой через
job-graph.value-mechanics; hm:hypothesis и hm:task — угол
capability-hypothesis).

Прямая сторона: каждый ajtbd:job:<slug> этой поверхности ведёт в живую
работу? Нет — error. Работа сегмента, которого продукт не обслуживает, или
по смыслу другая работа — warning. Обратная: Big/Core Job обслуживаемого
сегмента без возможности этой поверхности, которая ей служит, — hint
(может нести другая поверхность; не флагай агрессивно). Связь
семантическая. В finding указывай project и surface.
```

## story-job

**Source:** `docs/projects/<slug>/interface/<surface>/story-map.yaml` —
связи историй `refs` → `ajtbd:job:<slug>` рода «служит».
**Destination:** `docs/ajtbd/job.md`.
**Охват:** по проекту × поверхность.
**Применим если:** оба слоя существуют; у проекта есть поверхность
`<surface>` с картой `interface/<surface>/story-map.yaml`.

**Что искать:**
- `error`: связь истории ведёт в работу, которой нет в
  `docs/ajtbd/job.md` (ссылка в пустоту; её ловит и `sim.py check`, когда
  файл работ есть).
- `warning`: история по смыслу служит другой работе или не держит её
  критерий успеха, а пояснение `why` связи этого не объясняет.
- `warning`: цель истории скопирована из работы сегмента: цель истории —
  смысл шага для деятельности, работа — то, что нужно потребителю; одна в
  другую не копируется.
- `hint`: история поверхности, которая по смыслу служит работе
  обслуживаемого сегмента, без связи «служит» (связь полезна, но не
  обязательна).

**Промпт-добавка:**
```
Связь истории с работой сегмента — refs у истории в
interface/<surface>/story-map.yaml поверхности <surface> проекта <slug>:
{ref: ajtbd:job:<slug>, rel: служит, why} — шаг деятельности служит
работе сегмента и её критерию успеха. Прямая сторона: каждый адрес
резолвится в реальный job? Нет — error. Связь есть, но история по цели,
ситуации и способу служит другой работе, а why этого не держит, — warning;
цель истории — копия формулировки работы — warning. Мягкая связь (опц.),
её отсутствие — норма; не требуй её, историю без связи, которая явно
служит работе обслуживаемого сегмента, отметь hint. В finding укажи
project и surface.
```

## story-task

**Source:** `docs/projects/<slug>/interface/<surface>/story-map.yaml` —
связи `refs` с Картой гипотез адресами `hm:<вид>:<карта>/<номер>`:
история или форма реализации воплощает задачу (`hm:task`, «воплощает»),
история служит цели (`hm:goal`, «служит»), паспорт карты ссылается на
ветку — цель, гипотезу или задачу («служит» · «источник» · «воплощает»),
пробел, который возвращает работу вверх, — на гипотезу или цель
(«возвращает»); поле и форма — канон interface
(`docs/projects/_template/interface/README.md`).
**Destination:** карты `docs/hypothesis-map/<map>/map.yaml` (цели, гипотезы,
задачи, заметки и решения у гипотез) — по проблемам, которые закрывает
проект.
**Охват:** по проекту × поверхность.
**Применим если:** оба слоя существуют; у проекта есть поверхность
`<surface>` с картой `interface/<surface>/story-map.yaml`.

**Что искать:**
- `error`: адрес `hm:` карты ведёт в пустоту — нет карты или номера, или
  вид адреса не совпадает с номером (`sim.py check` сверяет адрес Карты
  гипотез только по форме и роду).
- `error`: связь карты с Картой гипотез родом «проверяет» — у карты этого
  рода нет: гипотезу проверяет задача Карты гипотез с замером, а история
  или форма её воплощает.
- `warning`: история или форма воплощает задачу, но не несёт из её
  гипотезы того, что должна: механизм — в цель истории, задача — в форму
  реализации, субъект — в ситуацию и объекты; носитель истории — не тот,
  чьё поведение гипотеза двигает.
- `warning`: история служит цели или воплощает задачу карты, а по смыслу —
  о другом: другая роль, другой результат; задача, которую воплощает
  история или форма, на парковке (`parked`) или её гипотеза опровергнута.
- `warning`: форма реализации меняет механизм гипотезы задачи, а пробела
  со связью «возвращает» в гипотезу на карте нет.
- `warning`: целевая метрика гипотезы стоит в приёмке формы как условие
  «сделано» — эффект подан требованием; выбор формы — не разрешение
  бюджета.
- `warning`: цель истории со связью «служит» — копия цели Карты гипотез, а
  не смысл шага своими словами.
- `hint`: пробел карты возвращает вопрос в гипотезу («возвращает»), а у
  гипотезы нет ни заметки, ни решения — вопрос повис.
- `hint`: история или форма, которая по смыслу воплощает задачу карты, без
  связи с ней; задача гипотезы проблемы проекта, которую по смыслу
  воплощает эта поверхность, без воплощения ни в одной истории и форме
  карты (может нести другая поверхность того же проекта — не флагай
  агрессивно).

**Промпт-добавка:**
```
Карта interface/<surface>/story-map.yaml поверхности <surface> проекта
<slug> держит связи с Картой гипотез сама — refs {ref, rel, why} с
адресами hm:<вид>:<карта>/<номер> по канону interface: история или форма
реализации воплощает задачу (hm:task, «воплощает»), история служит цели
(hm:goal, «служит»), паспорт карты ссылается на ветку — цель, гипотезу
или задачу («служит» · «источник» · «воплощает»), пробел возвращает
вопрос в гипотезу или цель («возвращает»). Рода «проверяет» у карты нет:
гипотезу проверяет задача Карты гипотез с замером, а история или форма её
воплощает. Адрес Карты гипотез sim.py check сверяет только по форме и
роду.

Сузь ветки до проблем проекта: верхняя цель ссылается на проблему
(business:business-problem:<slug>), гипотезы и задачи относятся к ней по
цепочке (hypothesis-map-audit, § Раскладка по проблемам бизнеса).

Прямая сторона: адрес в пустоту или не того вида — error; род
«проверяет» — error. Что история и форма несут из гипотезы задачи:
механизм — в цель истории, задача — в форму, субъект — в ситуацию и
объекты; расходится, связь по смыслу о другом, задача на парковке или
гипотеза опровергнута — warning. Форма меняет механизм гипотезы, а пробела
«возвращает» нет — warning. Целевая метрика в приёмке формы — warning
(«сделано» смешано со «сработало»). Цель истории, скопированная из цели
Карты гипотез, — warning. Обратная сторона: «возвращает» без заметки или
решения у гипотезы — hint; история или форма, которая по смыслу воплощает
задачу карты, без связи и задача проблемы проекта без воплощения на карте
— hint (может нести другая поверхность; не флагай агрессивно). В finding
укажи project и surface, в destination-refs — путь карты и номер.
```

## surface-capability

**Source:** `docs/projects/<slug>/surface.md` (реестр, строка `<surface>`).
**Destination:** `docs/projects/<slug>/capability/<surface>.md`.
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть поверхность `<surface>` в реестре.

Структурную часть хребта (файл `capability/<surface>.md` без поверхности в
реестре; поверхность реестра без файла возможностей) уже ловит
`/project-audit`. Здесь — **семантика**: для кого поверхность объявлена и
кому её возможности на деле ценны. У `web` рода `landing` и `site` файл
возможностей по желанию — ценность такой поверхности дают страница и
оффер; файла нет — единица без находки.

**Что искать:**
- `error`: поверхность реестра `stable`, чей файл `capability/<surface>.md`
  существует, но **пуст** (нет ни одной возможности) — поверхность без
  единого умения для своего user.
- `warning`: возможность в `capability/<surface>.md`, чьи `user` **не
  входят** в `surface.user` этой поверхности (возможность даётся не тем,
  кого поверхность обслуживает).
- `hint`: user из `surface.user`, которому на этой поверхности не ценна ни
  одна возможность (поверхность объявлена для user, но умений под него
  нет).

**Промпт-добавка:**
```
Source — строка <surface> реестра surface.md проекта <slug> (с колонкой
`user` — кого поверхность обслуживает); destination —
capability/<surface>.md (возможности этой поверхности, у каждой колонка
`user`). Связь capability → поверхность структурная (файл лежит в своей
поверхности — это держит /project-audit); ты проверяешь смысл: совпадают
ли адресаты.

Файл capability/<surface>.md пуст при stable-поверхности — error
(поверхность без умений). Возможность, чьи user не пересекаются с
surface.user поверхности — warning (умение «не тем», кого поверхность
обслуживает). User из surface.user без единой ценной ему возможности —
hint. Связь семантическая (user сопоставляй по смыслу, не только по slug).
У поверхности web рода landing или site файл возможностей по желанию: нет
файла — верни пустой список с пометкой. В finding указывай project и
surface.
```

## integration-crossproject

**Source:** `docs/projects/<slug>/integration.md` (`## Провайдеры` с
`target: sibling-project` + их `## Функции`).
**Destination:** `docs/projects/project-map.md` (рёбра) +
`docs/projects/<sibling>/` (обратная сторона: его `integration.md` +
обслуживающие `services/*/domains/<ctx>/use-cases/*`) +
`docs/projects/<slug>/services/` (наш клиент `_shared/integrations/<integration>/` +
`functions` в use-case'ах доменов).
**Охват:** по проекту (пара `проект × lens`; межпроектный).
**Применим если:** у проекта есть хотя бы одна `integration` с
`target: sibling-project`, **или** в `project-map.md` есть ребро с
`from-project = <slug>`.

Сверяет межпроектный стык **в обе стороны**: продуктовая интеграция
(`integration.md`, авторская сторона) ↔ граф стыков (`project-map.md`,
бизнес-язык) ↔ наше техническое воплощение (клиент `_shared/` + функции в
use-case) ↔ **обслуживающая сторона у соседа** (его use-case, принимающий
наш вызов, или его исходящая функция). Дополняет `projectmap-reciprocity`.

**Что искать:**
- `error`: `integration` с `target: sibling-project = <X>`, для которой в
  `project-map.md` **нет ребра** — стык объявлен, но не сведён в карту.
- `error`: `integration.sibling-project` указывает на проект, у которого
  **нет каталога** `docs/projects/<X>/`.
- `error`: наша `out`-функция к соседу (`## Функции` `direction: out`,
  провайдер `target: sibling-project`) без **обслуживающего use-case у
  соседа** `<X>` — мы зовём функцию, которую сосед не обслуживает
  (caller есть, callee нет).
- `warning`: ребро `project-map.md` (`from-project = <slug>`) **без опорной**
  `integration` с `target: sibling-project` — карта без авторской стороны.
- `warning`: у соседа `<X>` **нет обратной** интеграции/функции на этот
  проект при `duplex`/входящем направлении ребра (асимметрия стыка).
- `warning`: `integration` с `target: sibling-project` без клиента
  `_shared/` и без use-case с её функциями (стык без воплощения, если есть
  `services/`).
- `warning`: техническая деталь (сигнатура функции, endpoint, имя use-case)
  просочилась в `project-map.md` — карта должна быть на бизнес-языке.

**Промпт-добавка:**
```
Межпроектный стык согласован в обе стороны: (1) авторская — integration.md
проекта <slug> (target: sibling-project + ## Функции); (2) граф — ребро в
docs/projects/project-map.md (бизнес-язык, via → integration:<integration>);
(3) наша техника — клиент services/_shared/integrations/<integration>/ +
functions в use-case; (4) сторона соседа <X> — обслуживающий use-case (наш
out ↔ его принимающий Actor) или его исходящая функция.

Прочитай integration.md проекта <slug> (фильтр target: sibling-project +
функции), docs/projects/project-map.md, перечень каталогов docs/projects/,
integration.md соседа <X> и его services/*/domains/*/use-cases/ (если есть),
services/ проекта <slug> (клиент _shared/ + functions в use-case).

Найди рассинхрон сторон:
- integration target: sibling-project без ребра в project-map — error;
- sibling-project на несуществующий проект — error;
- наша out-функция к соседу без обслуживающего use-case у соседа — error
  (caller без callee);
- ребро project-map (from=<slug>) без опорной integration — warning;
- у соседа нет обратной интеграции/функции при duplex/входящем — warning;
- integration sibling-project без клиента _shared/ и потребления — warning;
- техническая деталь (сигнатура/endpoint/use-case) в project-map — warning
  (карта на бизнес-языке).

Связь семантическая, не только slug-матч. В finding ставь project = <slug>
(проект-инициатор), business-problem = null.
```

## projectmap-reciprocity

**Source:** `docs/projects/project-map.md` (все рёбра).
**Destination:** перечень каталогов `docs/projects/` (какие проекты
существуют) + `integration.md` каждого упомянутого проекта.
**Охват:** один раз (верхнеуровневый, над всей картой стыков).
**Применим если:** `docs/projects/project-map.md` непуст.

Проверяет **осмысленность графа стыков как целого** — в отличие от
`integration-crossproject`, который ограничен одним проектом-инициатором.

**Что искать:**
- `error`: ребро, чей `from-project` или `to-project` — slug
  несуществующего проекта (нет каталога `docs/projects/<slug>/`, либо это
  `_template`).
- `error`: ребро-самоссылка (`from-project == to-project`).
- `warning`: **встречная пара рёбер** вместо `duplex` — два ребра
  `A→B` (`out`) и `B→A` (`out`/`in`) по одному и тому же payload, которые
  должны быть одним ребром `direction: duplex` (дубль-встречное ребро).
- `hint`: ребро с `via`, не резолвящимся ни в одну реальную
  `integration`/`event`/`domain-port` проекта-инициатора (карта ссылается
  «в пустоту»).

**Промпт-добавка:**
```
project-map.md — граф стыков между продуктами одного бизнеса. Проверь
осмысленность каждого ребра и пар рёбер:

- from-project / to-project — реальные каталоги docs/projects/<slug>/ (не
  _template)? Нет — error.
- from-project == to-project (самоссылка)? error.
- есть ли встречная пара A→B и B→A по одному payload, которая должна быть
  одним duplex-ребром? warning (дубль вместо duplex).
- via резолвится в реальную integration / event / domain-port
  проекта-инициатора? Нет — hint.

Это верхнеуровневый угол: project = null в findings, business-problem =
null. Согласованность ребра с конкретной integration проекта-инициатора
глубже проверяет integration-crossproject (по проекту) — здесь не дублируй
её, держись уровня графа.
```

## dataitems-crosssurface

**Source / Destination:** объекты оперирования (`data-items`) карт
`docs/projects/<slug>/interface/<surface>/story-map.yaml` **всех**
поверхностей проекта (один агент читает их все сразу) и глоссарий
`docs/projects/<slug>/object.md`.
**Охват:** по проекту (один агент на проект, сразу по всем поверхностям).
**Применим если:** у проекта ≥2 папки поверхностей с картой
`story-map.yaml`.

Объекты оперирования **surface-локальны** (один объект — один id в
пределах поверхности): один и тот же бизнес-объект на web и в боте —
**намеренно** две записи в разных картах, и называют его на языке
носителя, поэтому имена могут расходиться. Понятие за ними одно — объект
глоссария `object.md`, к которому объект сводится связью `refs` рода
«соответствует». Этот угол ищет не сам факт двух записей (он ожидаем) и не
разные имена, а **смысловые расхождения** словаря объектов между
поверхностями.

**Что искать:**
- `hint`: один и тот же бизнес-объект на разных поверхностях сведён к
  **разным объектам глоссария** или на одной поверхности связи
  «соответствует» нет (понятие за объектом расходится между поверхностями).
- `hint`: объекты разных поверхностей сведены к одному объекту глоссария,
  но с **противоречивыми** природой (`nature`), первоисточником (`source`)
  или описанием (один объект — два разных смысла).

**Промпт-добавка:**
```
Прочитай data-items всех карт поверхностей проекта <slug>
(docs/projects/<slug>/interface/*/story-map.yaml) и глоссарий объектов
docs/projects/<slug>/object.md. Объекты оперирования surface-локальны: один
бизнес-объект на разных поверхностях — намеренно разные записи (web и бот
воплощают его по-разному), имя у каждой — на языке её носителей; сам
факт раздельных записей и разные имена не флагай. Связь с понятием —
refs: {ref: project:object:<slug>/<объект>[.<атрибут>], rel: соответствует}.

Ищи только смысловые расхождения словаря объектов между поверхностями:
- один бизнес-объект сведён к разным объектам глоссария, или на одной из
  поверхностей у него нет связи «соответствует» — hint (свести к одному
  понятию);
- объекты, сведённые к одному объекту глоссария, с противоречивыми nature,
  source или description на разных поверхностях — hint (один объект — два
  смысла).

Всё — hint (консистентность словаря, не ошибка). В finding ставь project =
<slug>, surface не указывай (угол охватывает все поверхности сразу).
```

## surface-service

**Source:** `docs/projects/<slug>/surface.md` (строка `<surface>`: `type`,
`web-kind`).
**Destination:** `docs/projects/<slug>/services/service.md` (колонка
`surfaces`) + паспорта `services/<svc>/README.md` (`Exposes`); для
поверхности без своего сервиса — `services/architecture.md § Decisions` и
`docs/projects/<slug>/integration.md` (колонка `surface`).
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть `services/service.md`.

**Что искать:**

- `error`: поверхность реестра, которую не обслуживает ни один сервис
  (нет ни в одной колонке `surfaces`, и никакой `Exposes` не несёт
  `surface:<slug>`) — фронт без бэкенда.
  Исключение — мобильная поверхность, у которой все сущности карты
  `mobile/<surface>/entities.md` имеют `source: local` и `shared-api.md`
  пуст: приложение без бэкенда сервис не требует (пометить без finding).
  Исключение — поверхность `web` рода `landing` или `site`: лендинг и сайт
  живут без бэкенда, если получатели их заявок и событий — строки
  `integration.md` с этой поверхностью в колонке `surface`, а в
  `architecture.md § Decisions` записано решение «у поверхности `<surface>`
  своего сервиса нет» (пометить без finding).
- `warning`: поверхность `web` рода `landing` или `site` без сервиса, у
  которой решение не записано или получателей заявок в `integration.md` нет, —
  «лендинг без бэкенда без записанного решения». Это не `error`: своего
  бэкенда у лендинга может и не быть, но решение принимает архитектор.
- `error`: bot-поверхность (`type: bot`), у которой нет ровно одного
  сервиса `type: bot` (ноль или два).
- `warning`: сервис экспонирует поверхность, которой нет в реестре, или
  обслуживает поверхность, по смыслу не свою (admin-сервис в колонке
  `surfaces` клиентского web).

**Промпт-добавка:**

```
Source — строка поверхности <surface> реестра surface.md проекта <slug>;
destination — services/service.md (колонка surfaces) и Exposes паспортов.
Поверхность реальна, только если её кто-то обслуживает: найди сервисы с
<surface> в surfaces и функции Exposes с audience surface:<surface>.
Сопоставь смыслом: тот ли это сервис, который должен нести эту поверхность?
Поверхность web рода landing или site без сервиса — не error: без находки,
если получатели её заявок — строки integration.md с этой поверхностью в
surface и в architecture.md § Decisions записано «у поверхности <surface>
своего сервиса нет»; не хватает решения или получателей — warning
«лендинг без бэкенда без записанного решения». В finding указывай project
и surface.
```

## service-capability

**Source:** `docs/projects/<slug>/services/service.md` + паспорта
(`Owned Contexts`, `Exposes`).
**Destination:** `docs/projects/<slug>/capability/*.md` (все поверхности).
**Охват:** по проекту (один агент — сервисы кросс-поверхностны).
**Применим если:** у проекта есть `services/`.

**Что искать:**

- `warning`: бизнес-сервис (`type: api`/`worker`), чьи контексты не несут
  ни одной capability ни на одной поверхности — сервис без продуктового
  якоря («сервис ради сервиса»). Технические `gateway`/`edge`/`bot` —
  норма, пометить без finding.
- `hint`: capability `stable`, чьи домены живут в сервисе, который не
  обслуживает поверхность этой capability ни напрямую (`surfaces`), ни
  транзитом (через `Exposes` к edge/bot) — путь ценности до пользователя
  неочевиден.

**Промпт-добавка:**

```
Source — реестр сервисов и паспорта services/ проекта <slug>; destination —
capability/*.md всех поверхностей. Для каждого api/worker-сервиса: какие
capability реализуют его контексты (семантикой, не grep)? Сервис, чьи
домены не держат ни одну capability, — кандидат на лишнего. В finding
указывай project и сервис.
```

## botflow-service

**Source:** `docs/projects/<slug>/telegram-bot-flow/<surface>/features/*/use-case.md`
(рефы `use-case:<ctx>.<Operation>`) + `notification.md`
(`trigger: event:<ctx>.<Event>`).
**Destination:** `docs/projects/<slug>/services/service.md` + паспорта
сервисов-владельцев контекстов (`Exposes`, `Messaging`).
**Охват:** по проекту × поверхность (`type: bot`).
**Применим если:** у проекта есть `services/` и папка
`telegram-bot-flow/<surface>/`.

**Что искать:**

- `error`: контекст `<ctx>` из зависимостей бота не имеет сервиса-владельца
  (нет папки `services/*/domains/<ctx>/`).
- `error`: уведомление с `trigger: event:<ctx>.<Event>`, событие которого
  сервис-владелец не публикует в брокер (нет строки `produces` с этим
  `event` в его `Messaging`) — бот сигнал не получит.
- `warning`: в реестре сервисов нет сервиса `type: bot` при наличии
  bot-поверхности с диалогами (оркестратору бота негде жить).
- `hint`: операции, которые бот дёргает (`use-case:<ctx>.<Op>`), у
  сервиса-владельца не видны ни в `Exposes`, ни смыслом в `Owned
  Contexts` — стоит проверить достижимость.

**Промпт-добавка:**

```
Source — рефы use-case:<ctx>.<Operation> и event:<ctx>.<Event> слоя
telegram-bot-flow/<surface>/ проекта <slug>; destination — реестр
service.md и паспорта сервисов-владельцев этих контекстов (владелец =
сервис с папкой services/<svc>/domains/<ctx>/). Сверь: владелец существует;
событие-триггер каждого уведомления публикуется владельцем в Messaging
(produces, тот же event); бот заведён сервисом type: bot. Содержание
диалогов и зеркала окон не проверяй (это telegram-bot-flow-audit и
botflow-domain). В finding указывай project и surface.
```

## surface-mobile

**Source:** `docs/projects/<slug>/surface.md` (строка `<surface>` с
`type: mobile`) + `docs/projects/<slug>/interface/<surface>/` +
`docs/projects/<slug>/capability/<surface>.md`.
**Destination:** `docs/projects/<slug>/mobile/<surface>/` (если есть): 12
файлов карты приложения.
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть поверхность `<surface>` с `type: mobile`
и папка `mobile/<surface>/`.

**Что искать:**

- `error`: мобильная поверхность `stable` с наполненной картой
  `interface/<surface>/`, у которой папка `mobile/<surface>/` существует,
  но `screens.md` и `features.md` пусты — UX приложения без карты.
- `error`: папка `mobile/<surface>/` у поверхности, чей `type` в реестре не
  `mobile`; папка `screens/<surface>/` или `fsd/<surface>/` у мобильной
  поверхности (её место занимает `mobile/`).
- `warning`: история или группа блоков карты interface мобильной
  поверхности без воплощения в карте приложения — ни экрана, ни фичи, ни
  системного действия, ни виджета, ни фоновой задачи: шаг не дошёл до
  приложения.
- `warning`: возможность `capability/<surface>.md`, чья ценность по смыслу
  живёт **вне экранов** (узнать вовремя, напомнить, увидеть на лету, сделать
  не открывая приложение, продолжить без сети), а в карте нет
  соответствующего воплощения (точка входа `push`, фоновая задача, виджет,
  системное действие, офлайн-политика оболочки).
- `hint`: экран, фича, виджет или фоновая задача, не соотносимые по смыслу
  ни с одной историей, группой блоков, узлом навигации или зоной interface
  поверхности (заведено не в той папке или UX-анализ отстал).

**Промпт-добавка:**

```
Source — строка <surface> (type: mobile) реестра surface.md + interface
той же поверхности docs/projects/<slug>/interface/<surface>/ (карта
story-map.yaml — истории, формы реализации, блоки и группы блоков; ia.yaml
— зоны и узлы навигации, если они есть) + возможности
capability/<surface>.md; destination — docs/projects/<slug>/mobile/<surface>/
(карта приложения той же поверхности: entities, screens, flows, features,
shell, entry-points, permissions, system-actions, widgets, background-tasks,
shared-api, shared-lib). Поверхности изолированы — сопоставляй в пределах
<surface>.

Карта приложения пуста (нет экранов и фич) при наполненной карте interface
— error; папка mobile/ у поверхности с type ≠ mobile либо screens/ / fsd/ у
мобильной — error. История или группа блоков без воплощения в карте
приложения — warning. Отдельно пройди возможности: ценность «вне экранов»
(вовремя узнать, напомнить, увидеть на лету, сделать не открывая,
работать без сети) должна иметь воплощение в entry-points /
background-tasks / widgets / system-actions / shell#Offline — иначе
warning; подсказку дают ситуации историй (when) и их формы реализации.
Смысловая рифма: зона ≈ группа экранов / таб, узел навигации ≈ экран,
история ≈ фича, история носителя-машины ≈ фоновая задача — её разрывы
флагай hint. Структуру слоя (битые рефы, enum'ы, зеркало widgets.actions)
не проверяй — это mobile-audit. В finding указывай project и surface.
```

## mobile-domain

**Source:** `docs/projects/<slug>/mobile/<surface>/`: `entities.md`
(`source`, `domain-ref`, `ключевые поля`), рефы `event:<ctx>.<Event>` в
`entry-points.trigger`, `widgets.refresh`, `background-tasks.when`, описания
`features.md`, `system-actions.md`, `background-tasks.md`.
**Destination:** `docs/projects/<slug>/services/*/domains/` (если есть):
агрегаты (`Properties`), `<ctx>/events/` (секция `Payload`), `<ctx>/use-cases/`.
**Охват:** по проекту × поверхность.
**Применим если:** у проекта есть `services/` (с доменами) и папка
`mobile/<surface>/`.

Приложение — клиент домена: правила живут в домене, приложение показывает и
запускает. Сущности карты обязаны опираться на агрегаты, сигналы вне
экранов — на события, а события, адресованные человеку, — доходить до
приложения.

**Что искать:**

- `error`: `entities.domain-ref` на агрегат/сущность, которых нет в
  `services/*/domains/<ctx>/`.
- `error`: реф `event:<ctx>.<Event>` (push-вход, обновление виджета, фоновая
  задача `remote-event`) на событие, которого нет в
  `services/*/domains/<ctx>/events/`.
- `warning`: `ключевые поля` сущности называют поле, которого агрегат по
  смыслу не несёт (или теряют поле, без которого экран/виджет
  бессмысленны).
- `warning`: данные, которые показывает уведомление или виджет по смыслу
  записи, отсутствуют в `Payload` события-триггера.
- `warning`: бизнес-правило («если сумма > 1000», расчёт, право доступа) в
  описании фичи, системного действия или фоновой задачи вместо исхода
  доменного use-case — доменное решение утекло в приложение.
- `hint`: сущность `source: local`, у которой в домене есть агрегат того же
  смысла, — кандидат на дублирование источника истины.
- `hint`: доменное событие, по смыслу адресованное человеку (подтверждение,
  напоминание, смена статуса), без push-входа и без обновления виджета.

**Промпт-добавка:**

```
Source — карта приложения mobile/<surface>/ проекта <slug>: entities
(source, domain-ref, ключевые поля), все рефы event:<ctx>.<Event> из
entry-points.trigger, widgets.refresh, background-tasks.when, описания фич,
системных действий и фоновых задач. Destination — services/*/domains/
проекта: агрегаты, события (Payload), use-case'ы соответствующих контекстов.

domain-ref на несуществующий агрегат — error; event: на несуществующее
событие — error. Поля сущности против Properties агрегата и данные
уведомления/виджета против Payload события — warning при расхождении
смыслом. Бизнес-правило в описании фичи/действия/фоновой задачи вместо
исхода доменного use-case — warning. Обратная сторона: события домена для
людей без push-входа/виджета — hint; local-сущность при агрегате того же
смысла — hint. Связь семантическая: узнаваемость по смыслу достаточна,
орфография — вопрос к deep-dive. Приложение без бэкенда (все сущности
local, shared-api пуст) — угол неприменим, верни пустой список с пометкой.
В finding указывай project и surface.
```

## mobile-service

**Source:** `docs/projects/<slug>/mobile/<surface>/shared-api.md` (ресурсы:
`владелец`, `операции`) + push-входы `entry-points.md` с
`trigger: event:<ctx>.<Event>`.
**Destination:** `docs/projects/<slug>/services/service.md` (колонка
`surfaces`) + паспорта сервисов-владельцев (`Exposes`, `Messaging`,
`Workers`) + `docs/projects/<slug>/integration.md`.
**Охват:** по проекту × поверхность (`type: mobile`).
**Применим если:** у проекта есть `services/` и папка `mobile/<surface>/`.

**Что искать:**

- `error`: ресурс `shared-api` с владельцем, которого нет в реестре
  сервисов, либо контекст ресурса без сервиса-владельца (нет папки
  `services/*/domains/<ctx>/`).
- `error`: push-вход с `trigger: event:<ctx>.<Event>`, событие которого
  сервис-владелец не публикует в брокер (нет строки `produces` с этим
  `event` в его `Messaging`) — сигнал не покинет домен.
- `warning`: событие-триггер публикуется, но отправить уведомление некому:
  ни один воркер/сервис его не потребляет ради доставки, либо в
  `integration.md` проекта нет провайдера доставки уведомлений,
  обслуживающего эту поверхность.
- `warning`: сервис-владелец ресурса не несёт мобильную поверхность в
  колонке `surfaces` и не виден транзитом (edge/gateway) — приложению до
  него не дойти.
- `hint`: операции ресурса по смыслу не видны ни в `Exposes`, ни в `Owned
  Contexts` владельца — стоит проверить достижимость.

**Промпт-добавка:**

```
Source — shared-api.md (ресурсы, владельцы, операции) и push-входы
entry-points.md с trigger: event:<ctx>.<Event> слоя mobile/<surface>/
проекта <slug>; destination — реестр service.md (surfaces), паспорта
сервисов-владельцев (Exposes, Messaging, Workers) и integration.md проекта.
Сверь: владелец каждого ресурса существует и обслуживает мобильную
поверхность; событие-триггер каждого push публикуется владельцем
(produces, тот же event); есть кому довезти уведомление до устройства —
потребитель события (воркер) и провайдер доставки уведомлений в
integration.md с этой поверхностью в surface. Содержимое экранов и
внутрислойные рефы не проверяй (это mobile-audit), поля сущностей — это
mobile-domain. В finding указывай project и surface.
```

## mobile-web

**Source:** `docs/projects/<slug>/mobile/<surface>/entry-points.md` (строки
`kind: deep-link`: `pattern`, `target`) + `screens.md` целевых экранов.
**Destination:** web-поверхности того же проекта: `fsd/<web-surface>/pages.md`
(`path`) и/или `screens/<web-surface>/` (`screen.route`); у веб-поверхности
рода `site` адреса берутся из карты сайта `site/<web-surface>/site-map.yaml`
(`pages[].url`, `collections[].url_pattern`).
**Охват:** по проекту × поверхность (`type: mobile`).
**Применим если:** у проекта есть мобильная поверхность с deep link'ами и
хотя бы одна web-поверхность с `fsd/`, `screens/` или картой сайта.

Одна ссылка должна открываться и в вебе, и в приложении: путь — общий
идентификатор места продукта на двух поверхностях.

**Что искать:**

- `warning`: путь deep link, которому не соответствует ни одна страница
  web-поверхности, — в приложении ссылка откроется, в вебе ведёт в никуда.
- `warning`: путь совпадает, но целевой экран приложения и web-страница по
  смыслу о разном.
- `hint`: web-страница, по смыслу равная экрану приложения с входом по
  ссылке, но с другим путём — кандидат на общий путь.
- `hint`: ключевой экран приложения, у которого есть web-двойник, но нет
  входа `deep-link`.

**Промпт-добавка:**

```
Source — deep-link-входы mobile/<surface>/entry-points.md проекта <slug>
(pattern, target) + назначение целевых экранов из screens.md; destination —
web-поверхности того же проекта: fsd/<web-surface>/pages.md (path) и
screens/<web-surface>/ (screen.route), у веб-поверхности рода site — карта
сайта site/<web-surface>/site-map.yaml (pages[].url,
collections[].url_pattern). Это намеренно кросс-поверхностный
угол: сопоставляй пути и смысл «экран приложения ↔ web-страница».

Путь deep link без web-страницы — warning; совпавший путь при разном
смысле цели — warning. Web-страница-двойник с другим путём и экран с
web-двойником без входа по ссылке — hint. Хосты, схемы и отпечатки не
проверяй — это stack код-репо. В finding указывай project, в surface —
мобильную поверхность <surface>, а web-поверхность — в evidence и
destination-refs.
```

## service-placement

**Source:** реестры `docs/projects/*/services/service.md` + проектные
`platform.md` (строки `provided-by: own`).
**Destination:** `docs/projects/infrastructure/placement.md` +
`runtime.md` + `server.md`.
**Охват:** верхнеуровневый, прогон один раз (по всем проектам).
**Применим если:** существует `docs/projects/infrastructure/` и хотя бы у
одного проекта есть `services/`.

**Что искать:**

- `error`: сервис проекта без строки `placement` хотя бы в одном
  prod-рантайме (`runtime.environment: prod`).
- `error`: проектный платформенный ресурс `provided-by: own` без
  размещения.
- `warning`: размещение, противоречащее смыслу: prod-сервис на рантайме
  `environment: dev`; юнит на сервере, чьё `purpose` явно про другое;
  ёмкость сервера очевидно не бьётся с ролью юнита.
- `hint`: рантайм, в который ничего не размещено; сервер без рантаймов.

**Промпт-добавка:**

```
Source — реестры service.md и platform.md (own) всех проектов; destination
— infrastructure/{placement,runtime,server}.md. Это сверка полноты и
осмысленности размещения: каждый сервис и own-ресурс живёт где-то в prod?
размещение не противоречит назначению/ёмкости сервера? Битые рефы
placement (unit/runtime/servers) не ищи — это /infrastructure-audit;
здесь — семантика.
```

## platform-shared

**Source:** `docs/projects/*/services/platform.md` (строки
`provided-by: shared:<slug>`).
**Destination:** `docs/projects/infrastructure/shared-platform.md` +
`placement.md`.
**Охват:** верхнеуровневый, прогон один раз (по всем проектам).
**Применим если:** существует `docs/projects/infrastructure/`.

**Что искать:**

- `error`: потребность проекта `shared:<slug>` без записи в
  `shared-platform.md` (проект ждёт общий ресурс, которого у бизнеса нет).
- `error`: технологическое противоречие: проектная строка ждёт одну
  технологию (например `kafka`), а общий ресурс несёт другую (`nats`).
- `warning`: общий ресурс, который не потребляет ни один проект (сирота),
  или не размещён в `placement.md`.
- `hint`: два проекта держат `own`-ресурсы одной технологии и типа —
  напрашивается общий ресурс (осознанная изоляция допустима — отметить,
  не настаивать).

**Промпт-добавка:**

```
Source — строки provided-by: shared:<slug> в platform.md всех проектов;
destination — infrastructure/shared-platform.md и placement.md. Сверь
цепочку «потребность проекта → общий ресурс бизнеса → размещение» в обе
стороны: каждая потребность закрыта, каждый общий ресурс кому-то нужен и
где-то живёт, технологии совпадают.
```

## surface-design

**Source:** `docs/projects/<slug>/surface.md` (строка `<surface>`: `type`,
`web-kind`, `user`, `status`) + композиция поверхности: у `web` рода
`landing` и `site` — слой страницы (планы `site/<surface>/plans/`, тексты
`site/<surface>/copy/`, у рода `site` — карта `site/<surface>/site-map.yaml`),
у `web` рода `app` и у `admin`, `desktop`, `embed` — экраны
`screens/<surface>/` (статусы экранов, свод `map.md`).
**Destination:** `docs/projects/<slug>/design/` (статус ДС — карта решений
`system.yaml`; бриф на вид кабинета `app-brief.yaml`) +
`docs/projects/<slug>/design/<surface>/` (таблица «Приёмка»
`…/design/<surface>/review/REVIEW.md`, манифест `ready.yaml`; у сайта —
арт-дирекция `design/<surface>/art-direction.json`).
**Охват:** по проекту × поверхность.
**Применим если:** у поверхности маршрут дизайна (`type` — `web`, `admin`,
`desktop` или `embed`) и есть папка композиции (`site/<surface>/` или
`screens/<surface>/`). У `mobile`, `bot`, `api` и `other` своего макета
нет — облик мобильного приложения и бота — токены ДС и голос продукта;
единица пропускается с этой пометкой.

Макет страницы или экрана принят, когда в таблице «Приёмка» `REVIEW.md` у
него вердикт `accepted` или `accepted_with_notes`, а отпечаток одобрения
совпадает с текущими исходниками холста и входа, — тот же признак читают
`/design-audit` и репозиторий кода. Композиция закрыта: у сайта — планы
страниц `approved` (у рода `site` — всех страниц карты), у кабинета —
экраны `stable`. Форму, производные и свежесть файлов дизайна держит
`/design-audit`; здесь — ребро «закрытая композиция → принятый дизайн» и
смысл облика против назначения поверхности.

**Что искать:**

- `error`: папка `design/<surface>/` заведена, композиция закрыта, а
  принятого макета нет ни одного — дизайн начат и брошен (по образцу
  `surface-screen`).
- `warning`: закрытая страница или экран без принятого макета — одобрения
  нет или его отпечаток не совпадает с текущими исходниками.
- `warning`: облик поверхности противоречит её назначению по смыслу — бриф
  на вид кабинета или арт-дирекция сайта написаны для другой аудитории, чем
  `surface.user` (иллюстрация: рабочий кабинет бухгалтера с плотными
  таблицами описан как «праздничный, для подростков»).
- `hint`: строка приёмки страницы или экрана, которых больше нет в
  композиции (страницу убрали из карты или брифа, экран удалён).

Пример находки — иллюстрация, а не данные проекта:

```
Ошибка. У лендинга promo оба плана страниц утверждены и папка
  design/promo/ заведена, а в «Приёмке» REVIEW.md нет ни одной принятой
  страницы (surface-design, error).
```

**Промпт-добавка:**

```
Source — строка <surface> реестра surface.md проекта <slug> (type,
web-kind, user, status) и композиция поверхности: у web рода landing и
site — слой страницы site/<surface>/ (планы plans/, тексты copy/, у рода
site — карта site-map.yaml), у web рода app и у admin, desktop, embed —
экраны screens/<surface>/ (статусы экранов, свод map.md). Destination —
design/ проекта (system.yaml — статус ДС, app-brief.yaml — бриф на вид
кабинета) и design/<surface>/ (review/REVIEW.md — таблица «Приёмка»,
ready.yaml; у сайта — art-direction.json).

Макет страницы или экрана принят, если в «Приёмке» вердикт accepted или
accepted_with_notes и отпечаток одобрения совпадает с текущими
исходниками холста и входа. Композиция закрыта: у сайта — планы страниц
approved (у рода site — все страницы карты), у кабинета — экраны stable.

design/<surface>/ заведена, композиция закрыта, а принятого макета нет ни
одного — error. Закрытая страница или экран без принятого макета или с
несовпавшим отпечатком — warning. Облик (бриф на вид, арт-дирекция) по
смыслу для другой аудитории, чем surface.user, — warning. Строка приёмки
страницы или экрана, которых нет в композиции, — hint. Схемы, покрытие
слотов, производные и свежесть файлов дизайна не проверяй — это
/design-audit. В finding указывай project и surface.
```

## facts-business

**Source:** `docs/projects/<slug>/facts.yaml` — факты продукта (второй язык
— `docs/projects/<slug>/facts.<lang>.yaml` с теми же id).
**Destination:** `docs/business/` (`profile.md`, `offering.md`,
`current-metric.md`, `competitor.md`, `material.md`) +
`docs/projects/<slug>/market.md`.
**Охват:** по проекту: факты — файл уровня продукта, один на все
поверхности.
**Применим если:** у проекта есть `facts.yaml`. Слоя бизнеса нет — единица
пропускается с пометкой: у продукта, начатого «просто сайтом», факты с
источником «сообщение заказчика» законны, и сверять их не с чем.

Факт — то, что страница утверждает от имени заказчика: его число, условие и
основание не должны спорить с тем, что бизнес записал о себе. Структуру
фактов — источник у каждого факта, схему, сроки, разрешения — проверяет
`/design-audit` (`claims_check.py lint-facts`); здесь — смысл факта против
бизнеса.

**Что искать:**

- `error`: факт по смыслу противоречит бизнесу — число расходится с
  `current-metric` той же величины, даты и охвата; условия оффера (цена,
  срок, что входит, гарантия) — с `offering`; сравнение с конкурентами — с
  `competitor` и `market.md`.
- `error`: источник факта — документ из `material.md` — не существует или о
  факте не говорит.
- `warning`: факт старше записи `current-metric` о той же величине — на
  странице прошлое число, в бизнесе уже свежее.
- `hint`: в бизнесе есть доказательство — награда, клиенты, сертификат,
  рейтинг, — которого нет в фактах.

Пример находки — иллюстрация, а не данные проекта:

```
Ошибка. Факт «500 постоянных клиентов» (источник — сообщение заказчика)
  спорит с текущим числом бизнеса (current-metric) «320 активных клиентов»
  той же даты и охвата (facts-business, error).
```

**Промпт-добавка:**

```
Source — facts.yaml проекта <slug> (и facts.<lang>.yaml, если есть):
факты с числом, условием, основанием и источником (source: type,
document, date). Destination — docs/business/ (profile, offering,
current-metric, competitor, material) и market.md проекта.

Для каждого факта найди, что бизнес записал о той же величине, условии
или признании. Число против current-metric той же величины, даты и
охвата, условие оффера против offering, сравнение с конкурентами против
competitor и market — противоречие по смыслу — error. Документ-источник
ведёт в запись material.md, которой нет, или материал о факте не говорит
— error. Факт старше записи current-metric о той же величине — warning.
Доказательство в бизнесе (награда, клиенты, сертификат, рейтинг), которого
нет в фактах, — hint. Факт со слов заказчика без записи в бизнесе — не
находка: сверяй то, что есть с обеих сторон. Схему, наличие источника,
сроки и разрешения не проверяй — это /design-audit. В finding указывай
project.
```

## promise-product

**Source:** слой страницы поверхностей `web` рода `landing` и `site`:
смысл `site/<surface>/meaning.yaml` (ценностное предложение,
позиционирование, аудитория, границы), бриф `site/<surface>/site-brief.yaml`
(`offer`, `business.kpi`), утверждённые тексты страниц
`site/<surface>/copy/<page-id>.yaml` (заголовки, выгоды, обещания).
**Destination:** `docs/projects/<slug>/vision.md` (`Problem`, `Success`,
`Non-goals`, `Positioning`), `docs/projects/<slug>/capability/<surface>.md`
всех поверхностей, `boundary.md`, `user.md`, `market.md` проекта.
**Охват:** по проекту: обещания всех страниц продукта сверяются с одним
продуктом.
**Применим если:** у проекта есть поверхность `web` рода `landing` или
`site` со смыслом или планами страниц.

Продающий текст живёт только в текстах страницы, и он же — главный риск
маркетинговой копии: страница может пообещать то, чего продукт не делает.
`/project-audit` смотрит внутрь продукта, `/design-audit` — форму файлов
слоя страницы; обещание страницы против продукта сверяет этот угол.

**Что искать:**

- `error`: страница обещает то, что продукт намеренно не делает (`boundary`,
  vision `Non-goals`), или подаёт цель как гарантию результата — та же
  рамка, что у `goal-vision`: метрика — совместная цель, а не обещание.
- `warning`: выгода или обещание страницы без возможности ни на одной
  поверхности продукта. У продукта только из сайтов и лендингов файлов
  возможностей может не быть — тогда выгоды сверяются с vision (`Problem`,
  `Success`) и границами, а находки «без возможности» нет.
- `warning`: аудитория смысла (основной сегмент `meaning.audience`) не
  сходится с `user` продукта.
- `hint`: сильная боль пользователя (`user.pains`, vision `Problem`) без
  секции или сообщения страницы.
- `hint`: отличие из `market` не отражено в позиционировании.

Пример находки — иллюстрация, а не данные проекта:

```
Ошибка. Заголовок первого экрана лендинга обещает «доставку за час», а
  граница продукта (boundary.md) — «своей доставки нет — только самовывоз»
  (promise-product, error).
```

**Промпт-добавка:**

```
Source — слой страницы поверхностей web рода landing и site проекта
<slug>: meaning.yaml (value_proposition, positioning, audience,
boundaries), site-brief.yaml (offer, business.kpi), утверждённые тексты
страниц copy/<page-id>.yaml (заголовки, выгоды, обещания; черновые
варианты не сверяются). Destination — vision.md (Problem, Success,
Non-goals, Positioning), capability/<surface>.md всех поверхностей,
boundary.md, user.md, market.md.

Для каждого обещания страницы найди, что продукт делает на деле.
Обещание того, что продукт намеренно не делает (boundary, Non-goals), —
error. Цель или выгода, поданная как гарантия результата (иллюстрация:
«гарантируем рост заявок вдвое»), — error: метрика — совместная цель, не
обещание. Выгода без возможности ни на одной поверхности — warning; у
продукта без файлов возможностей (только сайт или лендинг) выгоды сверяй
с vision и boundary, находку «без возможности» не ставь. Аудитория смысла
не сходится с user продукта — warning. Сильная боль user или
vision.Problem без секции или сообщения страницы — hint; отличие из
market не отражено в позиционировании — hint. Факты против бизнеса —
угол facts-business, форма текстов и покрытие слотов — /design-audit. В
finding указывай project, а поверхность страницы — в evidence и
source-refs.
```
