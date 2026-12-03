# Формат findings из агентов

Каждый агент-lens возвращает валидный JSON-массив findings и ничего
больше: оркестратор сводит ответы всех агентов в один отчёт, и текст вокруг
массива ему мешает. Находка об элементе слоя метода ложится ещё и у этого
элемента — записью файла находок его карты или разбора (`../SKILL.md`,
«Находки у элементов карт методов»): поля `ref`, `field`, `severity`,
`title`, `risk`, `suggestion` и `evidence` переходят в запись, `lens` —
в её `lens` и `code`.

## Schema

```json
[
  {
    "lens": "<lens-name>",
    "project": "<project-slug>" | null,
    "surface": "<surface-slug>" | null,
    "business-problem": "<business-problem-slug>" | null,
    "ref": "<адрес элемента слоя метода>" | null,
    "field": "<поле элемента, когда находка о нём одном; иначе поля нет>",
    "severity": "error" | "warning" | "hint",
    "title": "<одна строка>",
    "risk": "<чем грозит — одна строка>",
    "evidence": "<2-4 строки>",
    "suggestion": "<1-2 строки>",
    "source-refs": ["<file>:<slug>" or "<file>"],
    "destination-refs": ["<file>:<slug>" or "<file>"]
  }
]
```

### Поля

| поле | тип | назначение |
|---|---|---|
| `lens` | string | имя угла (как в angles.md) — для группировки в отчёте |
| `project` | string \| null | slug проекта, к которому относится finding (для пар и троек); у верхнеуровневых — `null`, кроме находки про конкретный проект (например, `addresses-problem-bizproblem` ставит проект-источник) |
| `surface` | string \| null | slug поверхности из `surface.md`, к которой относится finding (для троек `проект × поверхность × lens`); `null` для пар, верхнеуровневых и `dataitems-crosssurface` (охватывает все поверхности сразу) |
| `business-problem` | string \| null | slug проблемы из реестра `business-problem`, если finding касается конкретной проблемы (углы business-problem ↔ продукт, `addresses-problem-bizproblem`; у элемента Карты гипотез — проблема его верхней цели по цепочке); иначе `null` |
| `ref` | string \| null | адрес элемента слоя метода, о котором находка (`.claude/rules/method-layers.md` §1): у находки о связи — элемент, который её держит (сущность ниже по потоку: история КРИ, гипотеза Карты гипотез, точка или дорожка карты процесса, фактор SWOT); у находки обратной стороны — сущность метода, которую она называет. Адрес — `<код>:<вид>:<карта>/<id>`, карта или разбор целиком — `<код>:map:<карта>`: `xpm:point:zapis-k-vrachu/6`, `hm:hypothesis:growth/Г-2`, `swot:factor:<analysis>/СИ-1`, `sim:story:<project-slug>.<surface>/РИ-3`, `ia:zone:<project-slug>.<surface>/<id>`. Элемента слоя метода у находки нет — `null` |
| `field` | string | поле элемента по ключу схемы его слоя, когда находка о нём одном: связь — `refs`, у точки карты процесса — ещё `barriers`, `means`, `ideas`; у истории КРИ — карточка `goal`, `carrier`, `when`, `method`, `objects`; находка об элементе целиком — без поля |
| `severity` | enum | `error` / `warning` / `hint` — уровень тяжести |
| `title` | string | одна строка, что найдено |
| `risk` | string | чем грозит — по смыслу карточки угла (`angles.md`), не сочиняется сверх неё |
| `evidence` | string | конкретные доказательства: какие slug, какие поля, какой контраст |
| `suggestion` | string | что аналитику дальше делать (текст, какую команду запустить) |
| `source-refs` | array | ссылки на source-слой (file или file:slug; пути уже несут `docs/projects/<slug>/...` и для троек — per-surface `capability/<surface>.md`, `interface/<surface>/...`, `screens/<surface>/...`; у карты interface — `interface/<surface>/story-map.yaml:<id>` или `ia.yaml:<id>`, id записи: `РИ-<N>`, `РИ-<N>.Р<k>`, slug носителя или объекта; у карты процесса — `docs/xpm/<map>/map.yaml:<id>`, id дорожки или узла; у Карты гипотез — `docs/hypothesis-map/<map>/map.yaml:<номер>`, номер элемента: Ц-1, М-2, Г-3) |
| `destination-refs` | array | ссылки на destination-слой — в той же форме |

`project` обязателен (не `null`) у всех пар и троек; агент получает свой
`<project-slug>` в промпте и проставляет его. `surface` обязателен (не
`null`) у всех троек; агент получает свой `<surface>` в промпте.
`business-problem` заполняется, когда finding можно отнести к конкретной
проблеме реестра. `ref` заполняется у каждой находки, чей элемент —
сущность слоя метода; у одного угла одна находка на элемент и поле: дефект
у трёх историй — три находки, два дефекта одного элемента — одна находка.
`source-refs` и `destination-refs` остаются доказательством обеих сторон:
`ref` называет, у какого элемента находка лежит.

## Примеры

### Error (тройка проект × поверхность × lens)

```json
{
  "lens": "user-carrier",
  "project": "referral-network",
  "surface": "web-partner",
  "business-problem": null,
  "ref": "sim:carrier:referral-network.web-partner/koordinator",
  "field": "refs",
  "severity": "error",
  "title": "носитель «Координатор направлений» поверхности web-partner не сводится ни к одному user",
  "risk": "У роли нет пользователя продукта: её истории и экраны не на кого опереть, права и постура не названы.",
  "evidence": "В interface/web-partner/story-map.yaml носитель koordinator (kind: позиция) без связи «соответствует»; по смыслу его истории (разбор входящих направлений) не относятся ни к одному user проекта (doctor, nurse).",
  "suggestion": "Завести пользователя через /project-deep-dive referral-network user или свести роль к существующему связью «соответствует» через /interface-deep-dive referral-network web-partner carrier:koordinator.",
  "source-refs": ["docs/projects/referral-network/user.md"],
  "destination-refs": ["docs/projects/referral-network/interface/web-partner/story-map.yaml:koordinator"]
}
```

### Error (тройка — поверхность без возможностей)

```json
{
  "lens": "surface-capability",
  "project": "referral-network",
  "surface": "web-partner",
  "business-problem": null,
  "ref": null,
  "severity": "error",
  "title": "поверхность web-partner stable, но файл возможностей пуст",
  "risk": "Кабинет объявлен готовым, а что он умеет — не названо.",
  "evidence": "surface.md:web-partner status=stable, surface.user=[`doctor`]. Файл capability/web-partner.md содержит 0 записей — поверхность объявлена, но ни одного умения для врача нет.",
  "suggestion": "Завести возможности через /project-deep-dive referral-network capability:web-partner, либо понизить поверхность в draft.",
  "source-refs": ["docs/projects/referral-network/surface.md:web-partner"],
  "destination-refs": ["docs/projects/referral-network/capability/web-partner.md"]
}
```

### Error (верхнеуровневый M:N — addresses-problem ↔ business-problem)

```json
{
  "lens": "addresses-problem-bizproblem",
  "project": "loyalty-app",
  "surface": null,
  "business-problem": "legacy-sync",
  "ref": null,
  "severity": "error",
  "title": "проект loyalty-app бьёт в несуществующую проблему legacy-sync",
  "risk": "Продукт решает проблему, которой бизнес не называл.",
  "evidence": "projects/loyalty-app/vision.md addresses-problem = [`paid-churn`, `legacy-sync`]. В docs/business/business-problem.md строки: `paid-churn`, `slot-utilization`. Проблемы `legacy-sync` нет.",
  "suggestion": "Завести проблему `legacy-sync` через /business-deep-dive business-problem, либо убрать ref в /project-deep-dive loyalty-app (опечатка slug?).",
  "source-refs": ["docs/projects/loyalty-app/vision.md"],
  "destination-refs": ["docs/business/business-problem.md"]
}
```

### Error (межпроектный стык — integration ↔ project-map)

```json
{
  "lens": "integration-crossproject",
  "project": "referral-network",
  "surface": null,
  "business-problem": null,
  "ref": null,
  "severity": "error",
  "title": "integration:loyalty-sync (target: sibling-project) не сведена в project-map",
  "risk": "Стык между продуктами записан с одной стороны — на карте проектов его не видно.",
  "evidence": "integration.md:loyalty-sync target=sibling-project, sibling-project=`loyalty-app`. В docs/projects/project-map.md нет ребра от referral-network с via=`integration:loyalty-sync` (есть только loyalty-to-store). Авторская сторона ребра есть, граф её не несёт.",
  "suggestion": "Завести ребро в project-map.md через /project-deep-dive referral-network (карта сводит интеграции target:sibling-project), либо поправить target, если это внешняя система.",
  "source-refs": ["docs/projects/referral-network/integration.md:loyalty-sync"],
  "destination-refs": ["docs/projects/project-map.md"]
}
```

### Warning (тройка — capability поверхности ↔ домен)

```json
{
  "lens": "capability-domain",
  "project": "referral-network",
  "surface": "web-partner",
  "business-problem": null,
  "ref": null,
  "severity": "warning",
  "title": "capability:send-referral (web-partner) не имеет домена в services/*/domains/ проекта",
  "risk": "Возможность обещана, а бэкенду её нечем исполнить.",
  "evidence": "capability/web-partner.md:send-referral.value = «один клик вместо звонка». В projects/referral-network/services/*/domains/ существуют контексты: auth, billing, inventory. Ни один не покрывает доменную область направлений.",
  "suggestion": "Добавить домен `referrals` через /domain-deep-dive, или подтвердить, что capability реализуется на уровне адаптеров (тогда уточнить в state).",
  "source-refs": ["docs/projects/referral-network/capability/web-partner.md:send-referral"],
  "destination-refs": ["docs/projects/referral-network/services/"]
}
```

### Warning (верхнеуровневый — связь карты процесса с бизнесом)

Связь держит дорожка карты процесса — находка ложится у неё, в файле
находок её карты (`docs/xpm/<map>/map.findings.yaml`).

```json
{
  "lens": "xpm-business",
  "project": null,
  "surface": null,
  "business-problem": null,
  "ref": "xpm:lane:zapis-k-vrachu/admin",
  "field": "refs",
  "severity": "warning",
  "title": "дорожка «Администратор записи» связана со стейкхолдером, который в процессе записи не участвует",
  "risk": "Роль на карте и кресло за ней о разном: на сессию позовут не того человека, а цепочка «роль → стейкхолдер» поведёт не туда.",
  "evidence": "docs/xpm/zapis-k-vrachu/map.yaml: lanes[admin].refs → business:stakeholder:finansovyy-direktor, why «отвечает за запись»; в stakeholder.md:finansovyy-direktor — бюджет и закупки, записью пациентов не занимается.",
  "suggestion": "Связать дорожку с тем, кто ведёт запись, или снять связь — /xpm-deep-dive zapis-k-vrachu; нет такого человека в реестре — /business-deep-dive stakeholder.",
  "source-refs": ["docs/xpm/zapis-k-vrachu/map.yaml:admin"],
  "destination-refs": ["docs/business/stakeholder.md:finansovyy-direktor"]
}
```

### Hint (верхнеуровневый — общие слои)

```json
{
  "lens": "currentmetric-metric",
  "project": null,
  "surface": null,
  "business-problem": "paid-churn",
  "ref": null,
  "severity": "hint",
  "title": "текущий показатель no-show-rate не стал базой ни одной метрики карт",
  "risk": "Число, которое бизнес уже меряет, не служит ни одной цели: метрика без базы сравнивать не с чем.",
  "evidence": "business/current-metric.md:no-show-rate = 18% (as-of 2026-03-31). На карте vozvrat-pacientov у цели Ц-1 — основная метрика М-1 «доля вернувшихся платных пациентов»; ни одна метрика карт не ссылается на business:current-metric:no-show-rate и не берёт из него базу.",
  "suggestion": "Решить через /hypothesis-map-deep-dive vozvrat-pacientov: возможно, неявки — кандидат в метрику цели Ц-1 (основную или балансирующую) для проблемы paid-churn.",
  "source-refs": ["docs/business/current-metric.md:no-show-rate"],
  "destination-refs": ["docs/hypothesis-map/vozvrat-pacientov/map.yaml:Ц-1"]
}
```

### Hint (тройка — рынок ↔ возможности поверхности)

```json
{
  "lens": "market-capability",
  "project": "loyalty-app",
  "surface": "mobile",
  "business-problem": null,
  "ref": null,
  "severity": "hint",
  "title": "конкурент klara-app покрывает push-кампании, у поверхности mobile такой возможности нет",
  "risk": "На рынке это есть, у продукта — нет, и не записано почему.",
  "evidence": "market:klara-app.description = «push loyalty campaigns». В projects/loyalty-app/capability/mobile.md → 0 записей про кампании/рассылки.",
  "suggestion": "Решить через /project-deep-dive loyalty-app capability:mobile: завести capability push-кампаний или зафиксировать boundary «не делаем кампании, потому что Y».",
  "source-refs": ["docs/projects/loyalty-app/market.md:klara-app"],
  "destination-refs": ["docs/projects/loyalty-app/capability/mobile.md"]
}
```

### Hint (консистентность словаря между поверхностями)

```json
{
  "lens": "dataitems-crosssurface",
  "project": "referral-network",
  "surface": null,
  "business-problem": null,
  "ref": "sim:data-item:referral-network.tg-bot/napravlenie-patsienta",
  "field": "refs",
  "severity": "hint",
  "title": "объект «направление» на web сведён к глоссарию, а в боте — нет",
  "risk": "Одно понятие на поверхностях разойдётся: бот и кабинет начнут называть и хранить направление по-разному.",
  "evidence": "interface/web-partner/story-map.yaml:napravlenie («Направление пациента», соответствует project:object:referral-network/referral); interface/tg-bot/story-map.yaml:napravlenie-patsienta («то же направление», связи с объектом глоссария нет). Один бизнес-объект, понятие за ним на поверхностях разошлось.",
  "suggestion": "Свести объект бота к объекту глоссария referral связью «соответствует» через /interface-deep-dive referral-network tg-bot (раздельные записи и разные имена — норма, понятие за ними одно).",
  "source-refs": ["docs/projects/referral-network/interface/web-partner/story-map.yaml:napravlenie"],
  "destination-refs": ["docs/projects/referral-network/interface/tg-bot/story-map.yaml:napravlenie-patsienta"]
}
```

## Пустой результат

Если агент ничего не нашёл:

```json
[]
```

Это нормальный результат: в отчёте по этому lens будет «0 findings», и
это сигнал, что слой в этом углу согласован.

## Требования к findings

- Каждый finding — реальный семантический пробел: пустой массив лучше
  натянутых находок, количество ничего не значит.
- Severity по смыслу: `error` ломает целостность; `warning` —
  подозрительно, требует разбора; `hint` — повод подумать, не действие.
- `evidence` — конкретные slug, поля и тексты, а не общие фразы вроде
  «не похоже на правильное».
- `suggestion` — рекомендация аналитику, что сделать и какой скилл
  запустить, а не действие от первого лица («я исправлю»).
- Один finding = один пробел; одинаковые находки не повторяются.
- Ответ — JSON, не markdown: первый символ `[`, последний `]`.
- `project` и `surface` берутся из промпта агента (правило заполнения —
  под таблицей полей выше): перепутанный или пропущенный slug ломает
  группировку отчёта.
- `ref` — адрес элемента, который есть в слое метода: у связи — элемента,
  который её держит; перепутанный адрес кладёт находку не туда или
  оставляет её только в отчёте.
- Сопоставление держится в границах своего `<project-slug>`, для троек — в
  границах `<surface>`, для углов business-problem ↔ продукт — в границах
  проблем этого проекта. Запись чужой поверхности — материал агента той
  поверхности.

## Решённые находки

Решения аналитика по находкам у элементов карт методов лежат в файлах
находок этих карт (`../SKILL.md`, «Находки у элементов карт методов»).
Агент получает решённые находки своего угла у элементов карт, которые
проходит его единица, — угол, элемент, поле, что найдено, решение и
причина:

```
Решено аналитиком, не поднимай снова (угол <lens>):
- <ref> · <field | —>: «<title>» — <принята | ложная>: <why>
- ...
```

и не поднимает их снова: решает по смыслу, а не по совпадению строк. Тот же
дефект у другого элемента — новая находка.

## Suppressions context

Если в `audit-state/suppressions.md` есть relevant записи для текущей
единицы прогона — тройки `(проект, поверхность, lens)`, пары `(проект,
lens)` или верхнеуровневого `lens` — агенту передаются они в промпте:

```
Suppressions для lens <lens> (проект <project-slug | —>, поверхность <surface | —>):
- "<pattern>": <reason>
- ...

Findings, подпадающие под эти suppressions, не генерируй: аналитик уже
разобрал их как ложные.
```

Подавление в одной поверхности/проекте не приходит агенту другой
поверхности/проекта по тому же lens. Агент сам решает, подпадает ли его
finding под suppression (по семантике, не строковому матчу).
