---
project: xpm-app
ran-on: all
files-read: 9 корневых + 2 файла возможностей + interface/web (story-map.yaml, ia.yaml) + ветка state продукта
records-checked: 135
vision-set: full
totals: { error: 4, warning: 48, hint: 4 }
---

# Reasoning trace

Прогон после прохода по продукту по находкам сквозного аудита: файлы приведены к форме шаблона 0.11.0, заведены
пользователь `designer`, возможности `new-map`, `commit-version`, `promote-map`, `remove-map`, `pull-files`
(кабинет), `commit-version`, `import-files` (API) и действия `commit`, `pull`. Все записи — `draft`. Правила прошли
пятью группами; находки, внесённые самим проходом, исправлены в том же заходе — пометка «исправлено» у находки.

## Структура (R-STRUCT-*)
- R-STRUCT-001…010: находок нет. Дублей slug нет; значения перечней, статусы, набор vision (полный, 12 разделов),
  файлы возможностей по реестру, род веб-поверхности и папки слоёв — по форме. R-STRUCT-002 и 006 не применимы:
  записей `stable` нет.

## Семантика (R-SEM-*) и покрытие (R-COV-*)
- R-SEM-007 (warning): описание `agent-api:get-findings` пересказывает имя.
- R-COV-004 (hint): девять хабов и критичных (`web`: open-map, prepare-meeting, navigate-map, inspect-element,
  edit-map, live-sync, learn-method; `agent-api`: read-map, write-map) без паспорта и без вопроса о нём в заметке
  записи — долг назван в заметке пропусков.
- R-COV-004 (hint): у `object:change` пусты `examples` и `deletes`, заметки нет.
- R-COV-004 (hint): у `action:navigate` пусты `past` и `reversibility`, заметки нет.
- Остальные правила — без находок или не применимы: границ, ограничений, рынка и интеграций нет.

## Vision (R-VS-*)
- R-VS-008 (error): Positioning называет альтернативы прозой, записей `market.md` нет — фаза `market`.
- R-VS-008 (error): десять пунктов Constraints без записей `constraint.md` — фаза `constraint`.
- R-VS-008 (error): четыре пункта Non-goals без записей `boundary.md` — фаза `cohesion`.
- R-VS-008 (warning): Voice ссылается на профили голоса, которых нет — `/design-deep-dive xpm-app`.
- R-VS-007 (warning): в Users не было `designer` и сводки постур — исправлено: список и сводка выведены из `user.md`.
- R-VS-002 (warning): у трёх строк Success сдвиг не назван — слово владельца, долг записан.
- R-VS-002 (warning): задач приёмки нет — слово владельца, долг записан.
- R-VS-004 (warning): MVP без решений по двенадцати системным сценариям — фаза `cohesion`.
- Чтением (R-VS-006): Non-goals «вёрстку под телефон и узкий экран» шире канона §4 «Экраны» — перестройка при
  400 % — долг записан.

## Роли и постуры (R-RL-*)
- R-RL-001…004: находок нет; три строки постуры, адресата «все пользователи» нет, связей вверх нет — верхние слои
  пусты.

## Объекты и действия (R-GL-*)
- R-GL-002 (warning): «файлов» в именах `web:pull-files` и `agent-api:import-files` — запрещённый синоним
  «Выгрузки»; решение глоссария — фаза `objects`.
- R-GL-002 (warning): «пробелы» в группе блоков `nakhodki-i-probely` карты КРИ — синоним «серой зоны».
- R-GL-005 (warning): «Выгрузка» (`object:export`) по чтению — представление, а не объект — фаза `objects`.
- R-GL-002 — дефект проверки: «база» внутри термина «база знаний» (узел `obuchenie-i-baza`) — не синоним
  «Проекта»; записано в бэклог шаблона `project-audit-gl002-terms`.

## Возможности (R-CAP-*)
- R-CAP-002 (warning): ядро `method-links` (web и API) — действие `relate`, у которого `objects` пуст.
- R-CAP-003 (warning, 14): имя не на глаголе действия ядра — prepare-meeting, navigate-map, edit-map, live-sync,
  see-findings, learn-method, method-links, manage-projects (web); read-map, write-map, method-links, get-findings,
  make-export (API); `new-map` — исправлено: «Добавить карту».
- R-CAP-004 (warning, 8): слова интерфейса и техники — open-map («холст»), navigate-map, inspect-element,
  see-findings, read-map; исправлено у learn-method (источник содержания — в vision Constraints), commit-version,
  import-files.
- R-CAP-010 (warning, 13): больше одного действия или объекта под ядром — inspect-element, edit-map, live-sync,
  comment-element, learn-method, method-links (web); read-map, write-map, method-links, make-export (API);
  исправлено у prepare-meeting (выгрузка подготовки — своя возможность `export-prep`), export-map (поведение
  системы убрано), pull-files (перезапись — ветвление сценария).
- R-CAP-006 (hint): у `agent-api` нет карты КРИ — покрытие вниз не строится.
- R-CAP-001, 007, 008, 009 не применимы: записей `stable` нет, паспортов и ИИ-функций нет.

## Матрица (R-MX-*)
- R-MX-002 (error): у участника было изменение подготовки без просмотра — из `prepare-meeting` — исправлено:
  участник — пользователь `export-prep` (просмотр выгрузки), подготовку правит аналитик.
- R-MX-001, 003, 004: находок нет; R-MX-001 сработает при `stable` у «Правки» и «Связи с методом».

Отнесение действий: смотреть — open, navigate, export; создать — add, comment, relate; изменить — edit, move,
connect, resolve, promote, confirm, reject, commit, pull; удалить — remove, remove-map.

| пользователь | Карта | Подготовка | Находка | Проект | Правка | Связь с методом | элементы карты |
|---|---|---|---|---|---|---|---|
| Аналитик-ведущий (`analyst`) | смотреть · изменить · создать · удалить | смотреть · изменить · создаёт | смотреть | создать | изменить | создать | создаёт · удаляет |
| Участник встречи (`participant`) | смотреть | смотреть (выгрузка) | — | — | — | — | — |
| Проектировщик продукта (`designer`) | смотреть (выгрузка) | — | — | — | — | — | — |

Элементы карты — дорожка, точка, триггер, событие, линия, барьер, артефакт, канал, этап, серая зона, комментарий.
