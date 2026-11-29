---
ran-on: 2026-11-29T15:48:23Z
projects: [xpm-app]
surfaces:
  xpm-app: [web, agent-api]
top-level-lenses-run: 0
pair-lens-runs: 0
triple-lens-runs: 7
dataitems-runs: 0
per-project-layers:
  xpm-app: { project: yes, interface: yes, domain: no, screen: no, botflow: no, mobile: no, site: no, design: yes }
findings: { error: 1, warning: 5, hint: 9 }
verdicts: { accepted: 0, needs-fix: 15, false-positive: 0, deferred: 0 }
---

# Reasoning trace

Прогон перед тегом `app-v0.1.0` стратегии XPM-app на шаблоне 0.11.0. Верхние слои стратегии — бизнес,
AJTBD, SWOT, Карта гипотез, Карта процесса-опыта — пусты по решению владельца (`vision.addresses-problem`
— `[]`), у продукта нет экранов, сервисов, слоя страницы, фактов и записей рынка. Поэтому работали 7 троек
по двум поверхностям, остальные углы пропущены (раздел «Пропущено»). Дефектов проверки нет: каждая находка
опирается на записи, которые есть в файлах.

Решения владельца — ответами на четыре вопроса прогона; находки, которые закрывают постоянные слова
владельца или канон, — `needs-fix` с этой причиной.

## Проект: xpm-app · поверхность web (тройки)

### Lens: surface-capability
- agent: surface-capability · web
- duration: 6m47s
- findings: 1
- verdicts: [needs-fix]
- details:
  - finding-1 (hint): участник встречи назван в `surface.md:web`, а возможности, адресованные участникам
    (`export-map`, `prepare-meeting`), называют только `analyst` → verdict: needs-fix — владелец: «дописать
    участника везде»

### Lens: user-carrier
- agent: user-carrier · web
- duration: 8m59s
- findings: 2
- verdicts: [needs-fix, needs-fix]
- details:
  - finding-1 (error): носитель `proektirovshchik` («Проектировщик продукта», РИ-18) не сводится ни к одному
    пользователю → verdict: needs-fix — владелец: «завести адресатом» без входа, как участника
  - finding-2 (hint): в `user.md:participant` нет шага до встречи, который несёт носитель `uchastnik`
    (РИ-24) → verdict: needs-fix — владелец: «дописать участника везде»

### Lens: surface-zone
- agent: surface-zone · web
- duration: 9m56s
- findings: 3
- verdicts: [needs-fix, needs-fix, needs-fix]
- details:
  - finding-1 (warning): узел `podgotovka-k-vstreche` не связан со своей картой — нет переходов к `holst` и
    `spisok-pravok`, не сказано, подготовку какой карты и встречи он открывает → verdict: needs-fix — пробел
    навигации, выбора нет
  - finding-2 (hint): ни один узел не называет `uchastnik`, хотя легенда холста (РИ-7) и его ход в сценарии
    `otkryt-kartu` — на `holst` → verdict: needs-fix — владелец: «дописать участника везде»
  - finding-3 (hint): путь новичка к обучению не сведён в узлы — вход только в `vse-proekty`, у команды
    «Открыть тестовую карту» нет узла-цели → verdict: needs-fix — пробел навигации, выбора нет

### Lens: capability-story
- agent: capability-story · web
- duration: 11m58s
- findings: 7
- verdicts: [needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix]
- details:
  - finding-1 (warning): ядро `method-links` — связывание, а РИ-19 связи только смотрит → verdict:
    needs-fix — слово владельца: всё в кабинете — и агентом, и руками
  - finding-2 (warning): РИ-15 «Фиксация версии» держится за `export-map` оговоркой → verdict: needs-fix —
    владелец: завести «Зафиксировать версию»
  - finding-3 (warning): сценарий `razobrat-pravki-agenta` (`live-sync`) мерит исходы фиксацией версии →
    verdict: needs-fix — у разбора свои исходы, у фиксации свой сценарий
  - finding-4 (warning): сценарий хаба `otkryt-kartu` описывает запись поправки (РИ-8), а не открытие карты
    → verdict: needs-fix — владелец: «сценарий до показа», РИ-8 — в сценарий правки карты
  - finding-5 (hint): правки агента в подготовке разобрать негде — РИ-9 только о карте, РИ-3.Р2 не связан с
    `live-sync` → verdict: needs-fix — канон: правка агента в подготовке приходит допущением
  - finding-6 (hint): РИ-16 «Устойчивая карта» без возможности → verdict: needs-fix — владелец: завести
    «Сделать карту устойчивой»
  - finding-7 (hint): РИ-23 «Удаление карты» без возможности → verdict: needs-fix — владелец: завести
    «Удалить карту»; паспорту нужен ответ владельца на пробел `novaya-i-udalenie-karty`

### Lens: constraint-surface
- agent: constraint-surface · web
- duration: 4m27s
- findings: 1
- verdicts: [needs-fix]
- details:
  - finding-1 (hint): кабинет хранит и выгружает имена и участки людей заказчика (`object.md:attendee`,
    РИ-4.Р3), а ограничения о персональных данных нет → verdict: needs-fix — в фазе ограничений; применим ли
    152-ФЗ, решает владелец

## Проект: xpm-app · поверхность agent-api (тройки)

### Lens: surface-capability
- agent: surface-capability · agent-api
- duration: 4m54s
- findings: 0

### Lens: constraint-surface
- agent: constraint-surface · agent-api
- duration: 4m44s
- findings: 1
- verdicts: [needs-fix]
- details:
  - finding-1 (hint): `read-map`, `write-map` и `make-export` отдают агенту имена людей заказчика из
    подготовки, а ограничения о персональных данных и их передаче агенту нет; долг фазы `constraint` их не
    называет → verdict: needs-fix — в фазе ограничений; решение — за владельцем

## Пропущено

- **Общие слои — все 20 углов.** SWOT, Карт гипотез и карт процесса нет; реестры бизнеса и AJTBD пусты;
  связей с материалами нет; карта проектов пуста, проект один; сервисов и ИТ-периметра нет.
- **Пары xpm-app — все 9.** Нет Карт гипотез (`goal-vision`, `subject-user`); AJTBD пуст (`segment-user`,
  `job-vision`, `segmentproblem-vision`); стыков с соседними проектами нет (`integration-crossproject`);
  нет сервисов (`service-capability`), фактов (`facts-business`) и слоя страницы (`promise-product`).
- **Тройки web.** Пусты верхние слои: `mechanic-capability`, `bet-capability`, `capability-hypothesis`,
  `capability-job`, `story-job`, `story-task`. Реестр рынка пуст: `market-capability`. Экранов и
  композиции нет: `surface-screen`, `surface-design`. Сервисов нет: `surface-service`,
  `capability-domain`, `integration-domain`. Не бот и не мобильное: углы бота и мобильного.
- **Тройки agent-api.** Нет папки interface: `user-carrier`, `surface-zone`, `capability-story`; остальное —
  по тем же причинам, что у web.
- **`dataitems-crosssurface`.** Карта КРИ — только у одной поверхности.

## Дальше

1. `/project-deep-dive xpm-app`:
   - пользователи — проектировщик продукта адресатом без входа; у участника шаг до встречи в контексте и
     работах;
   - возможности web — «Зафиксировать версию», «Сделать карту устойчивой», «Удалить карту» с паспортами
     (удалению — ответ владельца, когда карту удаляют); участник — в `export-map` и `prepare-meeting`;
     `live-sync` — карта и подготовка; `method-links` — связывание руками;
   - фаза ограничений — персональные данные людей заказчика и их передача агенту.
2. `/interface-deep-dive xpm-app web`:
   - носитель `proektirovshchik` — связь «соответствует» с новым пользователем;
   - сценарий `otkryt-kartu` — до показа (РИ-5, РИ-7), РИ-8 — в сценарий правки карты;
   - РИ-15, РИ-16, РИ-23 — связи с новыми возможностями; у разбора правок агента — свои исходы, у фиксации —
     свой сценарий;
   - `uchastnik` — носитель `holst`; переходы `podgotovka-k-vstreche` ↔ `holst` и `spisok-pravok`, выбор
     подготовки по карте и встрече; `obuchenie-i-baza` → `holst` для тестовой карты и путь первого входа к
     обучению;
   - РИ-9 — и правки подготовки, РИ-3.Р2 → `live-sync`; история связывания элемента с другим методом.
