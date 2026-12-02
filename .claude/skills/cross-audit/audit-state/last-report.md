---
ran-on: 2026-12-02T10:45:00Z
projects: [app]
surfaces:
  app: [web, agent-api]
top-level-lenses-run: 2
pair-lens-runs: 1
triple-lens-runs: 17
dataitems-runs: 0
per-project-layers:
  app: { project: yes, interface: yes, domain: yes, screen: yes, botflow: no, mobile: no, site: no, design: yes }
findings: { error: 0, warning: 40, hint: 18 }
verdicts: { accepted: 0, needs-fix: 32, false-positive: 0, deferred: 26 }
method-findings:
  docs/projects/app/interface/web/story-map.findings.yaml: { added: 12, updated: 0, removed: 0 }
decided-in-files: 0
backlog: []
---

# Reasoning trace

Прогон перед коммитом стратегии stit-core-app с правками продукта, interface, экранов, FSD-карты, дизайна, сервисов
и ИТ-периметра. Верхние слои — бизнес, AJTBD, SWOT, Карта гипотез, Карта процесса-опыта — пусты по решению
владельца (`vision.addresses-problem` — `[]`), `project-map.md` пуст, фактов продукта (`facts.yaml`) нет, у
поверхности `agent-api` нет interface и экранов, карта КРИ одна. Поэтому работали 20 единиц: 16 — агентами, 4 —
оркестратором прогона: `platform-shared` (потребностей `shared:` нет, общих ресурсов нет, проект один) и три тройки
`agent-api` — `surface-service`, `constraint-surface`, `market-capability`: агентов не дал предел параллельных
агентов сессии. Ответ единицы — JSON-массив файлом, отчёт сводит файлы.

Итог: ошибок 0, предупреждений 40, подсказок 18. После прогона в рабочей
копии исправлено 18 находок — правками по словам владельца, принятому макету и канону; 14 — дальше
скиллами слоёв (next-actions ниже); 26 ждут решения владельца — пункты А1–А12 доклада владельцу.
Решения «принята» и «ложная» — за владельцем (заметка «Условия работы»), поэтому в файле находок карты КРИ
находки прогона лежат открытыми; исправленные в файл не пошли — следующий прогон их не даст.

Вердикты: `исправлено` — needs-fix, правка уже в рабочей копии; `needs-fix` — что запустить дальше;
`deferred` — решение владельца.

## Общие слои

### Lens: service-placement
- agent: a95f41826197b5acf
- duration: 7m42s
- findings: 2
- verdicts: [deferred, needs-fix]
- details:
  - finding-1 (warning): Сервер приложения назначен «для команды», а бэкенд рассчитан на одного пользователя → verdict: deferred — решение владельца А5 — сервер для одного или для команды
  - finding-2 (hint): Выгрузка обещана «с другого устройства», а на компьютере аналитика вход открыт только с этой машины → verdict: исправлено — решение 9 и `Export`: с другого устройства — на сервере

### Lens: platform-shared
- agent: оркестратор прогона
- duration: —
- findings: 0

## Проект: app (пары)

### Lens: service-capability
- agent: a078c0e2d7a2827cf
- duration: 11m16s
- findings: 5
- verdicts: [deferred, deferred, deferred, needs-fix, deferred]
- details:
  - finding-1 (warning): Коммит, который аналитик сделал сам, кабинету отметить нечем: сообщить коммит сервису может только агент → verdict: deferred — решение владельца А1 — коммит человека
  - finding-2 (warning): Связи с методами: имя записи соседнего слоя кабинету взять неоткуда — сервис соседние слои не читает → verdict: deferred — решение владельца А2 — связи с соседними слоями
  - finding-3 (warning): Подготовка к встрече: возможность кабинета держит подготовку на каждую встречу и её удаление, а сервис — одну подготовку на карту без удаления → verdict: deferred — решение владельца А3 — подготовки
  - finding-4 (hint): Сервис считает, что агенту нечем собрать PDF подготовки без кабинета, а возможность агента «Взять выгрузку» собирает его скиллом слоя → verdict: исправлено — решение 9 свода и паспорт `backend` сведены с «Взять выгрузку»
  - finding-5 (hint): Агенту открыты три изменяющие операции сервиса без возможности на agent-api: завести карту, убрать её в архив, перезаписать файлы → verdict: deferred — решение владельца А6 — возможности агента

## Проект: app · поверхность web (тройки)

### Lens: surface-capability
- agent: a40926a48de8a2ca0
- duration: 6m15s
- findings: 1
- verdicts: [deferred]
- details:
  - finding-1 (hint): «Зафиксировать версию» не называет проектировщика продукта, хотя он работает именно по зафиксированной версии → verdict: deferred — решение владельца А10 — проектировщик продукта

### Lens: user-carrier
- agent: aab3d41cd1598039b
- duration: 13m03s
- findings: 2
- verdicts: [deferred, deferred]
- details:
  - finding-1 (warning) (`sim:carrier:app.web/uchastnik`): Носитель «Участник встречи» держит и того, кто знает свой участок, и того, кто решает, что менять, а его истории несут только первого → verdict: deferred — решение владельца А9 — участник встречи
  - finding-2 (hint) (`sim:story:app.web/РИ-18`): Шаг проектировщика «Карта без автора» не берёт заметок, которые автор оставил преемнику, и не показывает, где продукт меняет процесс → verdict: deferred — решение владельца А10 — проектировщик продукта

### Lens: capability-story
- agent: aee6cf2be39219d6b
- duration: 13m09s
- findings: 4
- verdicts: [deferred, deferred, needs-fix, needs-fix]
- details:
  - finding-1 (warning) (`sim:story:app.web/РИ-3`): Хаб «Подготовиться к встрече» держит одна история: перенос и отмена встречи — только формой, удаления подготовки нет → verdict: deferred — решение владельца А3 — подготовки
  - finding-2 (warning) (`sim:realization:app.web/РИ-17.Р3`): «Выгрузить карту» и карта расходятся: читаемый текст по запросу и проектировщик есть только в реестре возможностей → verdict: deferred — решение владельца А7 — выгрузка карты в кабинете
  - finding-3 (warning) (`sim:realization:app.web/РИ-15.Р10`): «Перенести изменения из файлов» без своего шага — её воплощает только форма фиксации версии → verdict: needs-fix — `/interface-deep-dive app web`: шаг «Перенести изменения из файлов» историей (пункт К6)
  - finding-4 (warning) (`sim:story:app.web/РИ-32`): «Архив проекта» (РИ-32) воплощает и «Вернуть проект из архива», а объекты шага ведут только в архив → verdict: исправлено — заготовка `РИ-35` «Возврат из архива» с командой «Вернуть проект из архива» и связью с возможностью; в FSD-карте — фича `unarchive-project`

### Lens: surface-zone
- agent: a2663072aceb8c1df
- duration: 15m57s
- findings: 3
- verdicts: [needs-fix, needs-fix, needs-fix]
- details:
  - finding-1 (warning) (`ia:zone:app.web/pravki`): зона «Правки» (`pravki`) стоит пунктом левой панели, а в принятой оболочке такого пункта нет: правки агента разбирают на карте → verdict: исправлено — у зоны `pravki` снят `order`
  - finding-2 (warning) (`ia:zone:app.web/obuchenie`): зона «База знаний» (`obuchenie`) стоит пунктом левой панели, а в принятой оболочке в статьи ведёт «Помощь» с любого экрана → verdict: исправлено — у зоны `obuchenie` снят `order`
  - finding-3 (hint) (`ia:place:app.web/vse-proekty`): к списку проектов архитектура ведёт крошкой «Проекты», которой в принятой шапке нет, а входа в узел «Проекты заказчиков» из разделов не записано → verdict: исправлено — у узла `vse-proekty` — `from-zones` из разделов с картой

### Lens: surface-screen
- agent: afa25d733fd218cf7
- duration: 19m29s
- findings: 13
- verdicts: [needs-fix, deferred, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, needs-fix, deferred]
- details:
  - finding-1 (warning) (`sim:ui-block:app.web/zafiksirovat-komanda`): Экраны делают из команды «Проверить файлы карты к версии» кнопку коммита «Зафиксировать версию» → verdict: needs-fix — к рубежу Б: экран «Версия карты» по слову о коммитах (решено словом владельца о коммитах)
  - finding-2 (warning) (`sim:ui-group:app.web/vygruzki-karty`): Команда «Выгрузить карту» и выбор вида выгрузки группы «Выгрузка карты» не дошли до экранов → verdict: deferred — решение владельца А7 — выгрузка карты в кабинете
  - finding-3 (warning) (`sim:realization:app.web/РИ-19.Р2`): Связь по форме открывает карту соседнего метода в том же кабинете, а экраны — отдельное приложение → verdict: needs-fix — `/screen-deep-dive app web`: связь открывает карту соседнего метода в том же кабинете — по слову об одном приложении; тексты — у автора реестра, блок экрана — с повторной приёмкой элемента
  - finding-4 (warning) (`ia:zone:app.web/pravki`): Зона «Правки» в ia.yaml — пункт левой панели со счётчиком, а в экранах такого пункта нет → verdict: исправлено — у зоны `pravki` снят `order`
  - finding-5 (warning) (`ia:zone:app.web/obuchenie`): Зона «База знаний» в ia.yaml — пункт левой панели, а в экранах в статьи ведёт только «Помощь» → verdict: исправлено — у зоны `obuchenie` снят `order`, у узла `obuchenie-i-baza` — `from-zones`
  - finding-6 (warning) (`sim:ui-group:app.web/nakhodki-i-probely`): Блок экранов «Что разобрать» разбирает и правки агента, а группа «Находки и пробелы» их не держит → verdict: needs-fix — `/interface-deep-dive app web`, потом `/screen-deep-dive app web`: блок неразобранных правок агента в группе «Находки и пробелы» — правка блока экрана снимает приёмку холста, поэтому вместе с повторной приёмкой холста после коммита
  - finding-7 (warning) (`sim:ui-block:app.web/tochka-po-nomeru-vvod`): Поиск по карте и переход к точке по номеру есть в экранах только кнопкой: вида «Поиск» нет ни в одном дереве → verdict: needs-fix — `/screen-deep-dive app web`: вид «Поиск» панели справа в деревьях экранов — с повторной приёмкой холста и элемента
  - finding-8 (warning) (`sim:realization:app.web/РИ-6.Р2`): Подтверждённая детализация по масштабу в экранах заменена кнопкой «Подробности» → verdict: исправлено — форма `РИ-6.Р2` по принятому макету — допущением
  - finding-9 (warning) (`sim:ui-group:app.web/metki`): «Добавить метку» в блоке экранов не опирается ни на историю, ни на блок интерфейса → verdict: needs-fix — `/interface-deep-dive app web`: ручная метка — форма шага «Перепроверить»; блок экрана — с повторной приёмкой элемента
  - finding-10 (hint) (`ia:zone:app.web/proekty`): Заметка зоны «Проекты» ведёт к проектам крошкой в шапке, а крошек в экранах нет → verdict: исправлено — заметка зоны `proekty` — пункт «Проекты» в меню переключателя карты
  - finding-11 (hint) (`ia:place:app.web/karty-v-proekte`): Заметка узла «Карты проекта» называет вход крошкой проекта, которой в экранах нет → verdict: исправлено — заметка узла `karty-v-proekte` — «Все карты проекта» в меню переключателя
  - finding-12 (hint) (`sim:realization:app.web/РИ-5.Р6`): Форма ставит описание карты над картой, а экраны — в панель справа по кнопке островка → verdict: исправлено — форма `РИ-5.Р6` — описание видом панели справа, допущением
  - finding-13 (hint) (`sim:realization:app.web/РИ-12.Р7`): Таблица решений триггера по форме правится руками, а в экранах её только читают → verdict: deferred — решение владельца А12 — таблица решений триггера

### Lens: capability-domain
- agent: a2987d5470b8517d7
- duration: 11m35s
- findings: 4
- verdicts: [deferred, deferred, deferred, needs-fix]
- details:
  - finding-1 (warning): «Связи с другими методами» (web): домен покрывает только правку связей, а имён записей соседних слоёв и обратной стороны связей бэкенд не даёт → verdict: deferred — решение владельца А2 — связи с соседними слоями
  - finding-2 (warning): «Подготовиться к встрече» (web): у карты подготовки её встреч, по одной на встречу, и их удаляют, а домен держит одну подготовку на карту без удаления → verdict: deferred — решение владельца А3 — подготовки
  - finding-3 (warning): «Зафиксировать версию» (web): коммит, который аналитик сделал сам, кабинету не сообщить — записать коммит в домене может только агент → verdict: deferred — решение владельца А1 — коммит человека
  - finding-4 (hint): «Сделать карту устойчивой» (web): контрольный список полноты, по которому аналитик решает, бэкенд не отдаёт — инструкции метода его не называют → verdict: needs-fix — `/domain-deep-dive app xpm`: контрольный список полноты в инструкциях метода (`GetMethodGuide`)

### Lens: integration-domain
- agent: ae9f8b2af9227775e
- duration: 11m35s
- findings: 6
- verdicts: [needs-fix, deferred, deferred, needs-fix, needs-fix, needs-fix]
- details:
  - finding-1 (warning): Открыть файл карты (`get-map-file`) читает стратегию заказчика, а ни одна функция интеграции это чтение не держит → verdict: needs-fix — `/service-deep-dive app`: функция чтения файла карты у клиента `strategy-fork`
  - finding-2 (warning): Связи с методами в кабинете читают соседние слои стратегии, а функции такого чтения нет ни на одной высоте цепочки → verdict: deferred — решение владельца А2 — связи с соседними слоями
  - finding-3 (warning): Перечень карт (`list-maps`) не видит карт в архиве слоя, а загрузка должна узнать архив по месту папки → verdict: deferred — решение владельца А4 — архив карт
  - finding-4 (warning): Запись подготовки к встрече в стратегию не держит ни одна высота цепочки `write-map-folder` → verdict: needs-fix — частично: `write-map-folder` в `integration.md` держит подготовку; `/service-deep-dive app` — клиент `strategy-fork` и `EditPrep`
  - finding-5 (warning): Клиент форка обслуживает и папки в данных приложения, где схем форка нет: сверка версий форматов там не определена → verdict: needs-fix — `/service-deep-dive app`, рубеж «сервер»: сверка формата для папок в данных приложения
  - finding-6 (hint): Заметка state сервиса держит снятый blocker: провайдер `strategy-fork` уже есть в integration.md → verdict: исправлено — снят блокер в заметке state сервиса `backend`

### Lens: surface-service
- agent: a0ff4897e1781cd46
- duration: 5m30s
- findings: 0

### Lens: constraint-surface
- agent: ac66dd6a74433bac7
- duration: 9m15s
- findings: 2
- verdicts: [needs-fix, deferred]
- details:
  - finding-1 (warning): Проверка слоя и читаемый вид поданы функциями форка заказчика, а `method-content-from-skill` запрещает запускать код из его папки → verdict: исправлено — функции `check-layer` и `build-readable` — утилитой слоя из образа, код папки заказчика не запускается
  - finding-2 (warning): `move-map-folder` убирает карту в «архив слоя», которого в формате слоя КПО нет → verdict: deferred — решение владельца А4 — архив карт

### Lens: market-capability
- agent: ae4fabe3a9020b411
- duration: 8m11s
- findings: 3
- verdicts: [deferred, deferred, deferred]
- details:
  - finding-1 (warning): Прямой конкурент — инструмент автора метода в Социотехе — описан без своих умений: с возможностями кабинета его не сравнить → verdict: deferred — решение владельца А8 — рынок
  - finding-2 (hint): Отличия кабинета, которых нет в описаниях аналогов, в market не названы: подготовка к встрече, обучение методу, связи между методами → verdict: deferred — решение владельца А8 — рынок
  - finding-3 (hint): Возможности кабинета противопоставлены работе с файлом карты и агентом, а такой альтернативы в market нет → verdict: deferred — решение владельца А8 — рынок

### Lens: surface-design
- agent: a1aa271f904c5c9e0
- duration: 8m23s
- findings: 2
- verdicts: [deferred, needs-fix]
- details:
  - finding-1 (warning): Бренд кабинета обоснован передачей приложения автору КПО, а поверхность — общий кабинет stit на четыре метода → verdict: deferred — решение владельца А11 — обоснование бренда
  - finding-2 (hint): В «Известных проблемах» ДС легенду открывает сам участник встречи, а он в кабинет не входит → verdict: исправлено — `DESIGN.md` «Известные проблемы»: легенду открывает аналитик на общем экране; README ДС пересобран

## Проект: app · поверхность agent-api (тройки)

### Lens: surface-capability
- agent: a8c93b208d2ebf2d5
- duration: 3m50s
- findings: 0

### Lens: capability-domain
- agent: a8652578dcf236cad
- duration: 10m38s
- findings: 4
- verdicts: [deferred, deferred, needs-fix, deferred]
- details:
  - finding-1 (warning): Выход на сервер в домене `exchange` — функции только агента, а возможности агента под них нет → verdict: deferred — решение владельца А6 — возможности агента
  - finding-2 (warning): Завести карту и убрать её в архив агенту даёт бэкенд, а среди возможностей агента этого нет → verdict: deferred — решение владельца А6 — возможности агента
  - finding-3 (warning): «Взять выгрузку» (`make-export`) и свод сервисов по-разному отвечают, кто собирает PDF подготовки без открытого кабинета → verdict: исправлено — решение 9 свода и паспорт `backend`: PDF подготовки без кабинета агент собирает скиллом слоя, сервис его не собирает
  - finding-4 (hint): Перезаписать файлы карты до выпуска 0.4 может только агент, а у агента есть лишь перенос из файлов (`import-files`) → verdict: deferred — решение владельца А6 — возможности агента

### Lens: integration-domain
- agent: ac140a2b5d9122c33
- duration: 14m15s
- findings: 6
- verdicts: [needs-fix, deferred, needs-fix, needs-fix, needs-fix, needs-fix]
- details:
  - finding-1 (warning): Провайдер «Стратегия заказчика» описан как форк на этом устройстве, а в выходе на сервер его функции пишут в собственную папку данных приложения → verdict: исправлено — описание провайдера `strategy-fork`: папка форка у аналитика и папка проекта на сервере
  - finding-2 (warning): Перечень карт (`list-maps`) не знает архива слоя, куда `move-map-folder` уносит карту → verdict: deferred — решение владельца А4 — архив карт
  - finding-3 (warning): Чтение файла карты из стратегии (`get-map-file`) идёт мимо цепочки функции: ни use-case с портом, ни функции клиента под него → verdict: needs-fix — `/service-deep-dive app`: функция чтения файла карты у клиента `strategy-fork` и use-case под `get-map-file`, `list-map-files`
  - finding-4 (warning): На сервере версии формата сверять не по чему: `fingerprint-map-folder` берёт их из схем форка, а агент приносит только файлы карты и реестр материалов → verdict: needs-fix — `/service-deep-dive app`, рубеж «сервер»: откуда версии формата на сервере
  - finding-5 (warning): `build-readable` в выгрузке с сервера собирает `map.md` на снимке во временной папке, а клиент и каталог знают только сборку рядом с файлом карты в форке → verdict: needs-fix — `/domain-deep-dive app exchange`: `ExportMapFiles` — сборка читаемого вида без подробностей временной папки в шагах
  - finding-6 (hint): Отключение проекта обещает, что всё лежит в файлах стратегии, но диск не сверяет: `fingerprint-map-folder` DisconnectProject не потребляет → verdict: needs-fix — `/domain-deep-dive app project`: `DisconnectProject` сверяет отпечатки файлов

### Lens: surface-service
- agent: оркестратор прогона
- duration: —
- findings: 0

### Lens: constraint-surface
- agent: оркестратор прогона
- duration: —
- findings: 1
- verdicts: [needs-fix]
- details:
  - finding-1 (hint): «Перенос данных — кодом» говорит, что текст карты через агента не идёт, а на сервер файлы карт носит агент → verdict: исправлено — ограничение `transfer-by-code`: файлы на сервер агент носит той же командой, текст карты через его рассуждения не идёт

### Lens: market-capability
- agent: оркестратор прогона
- duration: —
- findings: 0

## Пропущено

- Верхнеуровневые углы о бизнесе, AJTBD, SWOT, Карте гипотез и Карте процесса-опыта (17) — слои пусты.
- `projectmap-reciprocity` — `project-map.md` пуст; `integration-crossproject` — у проекта нет стыков с соседними
  проектами; `facts-business`, `promise-product` — нет фактов продукта и слоя страницы.
- `goal-vision`, `subject-user`, `segment-user`, `job-vision`, `segmentproblem-vision`, `mechanic-capability`,
  `bet-capability`, `capability-hypothesis`, `capability-job`, `story-job`, `story-task` — верхние слои пусты.
- Тройки `agent-api` — `user-carrier`, `capability-story`, `surface-zone`, `surface-screen`, `surface-design`: у
  поверхности нет interface и экранов, маршрут дизайна — только у `web`.
- Углы ботов и мобильного — таких поверхностей нет; `dataitems-crosssurface` — карта КРИ одна.

## Дальше

- `/interface-deep-dive app web` — шаг переноса из файлов своей историей, ручная метка; потом
  `/screen-deep-dive app web` — вид «Поиск», связь в том же кабинете (тексты — у автора реестра текстов).
- Правки агента в «Что разобрать» — группа КРИ и блок экрана — вместе с повторной приёмкой холста после коммита:
  правка блока экрана снимает его приёмку.
- `/service-deep-dive app` и `/domain-deep-dive app` — чтение файла карты, запись подготовки, сверка отпечатков при
  отключении, контрольный список полноты; к рубежу «сервер» — версии формата и сборка читаемого вида.
- Решения владельца А1–А12 — после них правки продукта, КРИ, экранов и сервисов и повторный `/cross-audit app`.
