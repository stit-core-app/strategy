# Критерии приёмки — web (кабинет), этап mockup

Производный файл: собирает `canvas_input` вместе со входом по роду поверхности, уровню и партии входа; руками не правится. Серьёзность: B — блокирует (critical): на макете — честность макета, тексты, числа, факты и картинки только из входа; после сборки — страницу; S — исправить или принять с записью заказчика (major); D — по месту (minor). Где: «макет» — проверяется на холсте (способ «скрипт» — на статичных копиях артбордов, когда заказчик попросил проверки макета), «после сборки» — на собранной странице в репозитории кода, пункт со способом проверки уходит в манифест готовности. Этап — с какого этапа холста пункт проверяется. Итог и одобрение — `review/REVIEW.md`.

Партия входа (экраны): element, fajly-karty, holst, karty-v-proekte, ne-najdeno, obuchenie-i-baza, podgotovka-k-vstreche, spisok-pravok, versiya-i-vygruzka, vse-proekty.

Уровень: вне уровней · темы: dark · артборды — все ширины приёмки: 2560, 1920, 1440, 1280; вылет на 320, ресайз и зум — на сборке

## A. Структура

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| A1 | Экраны и маршруты — карта экранов (contract.md § Карта экранов); ссылок вне списка 0 | S | скрипт | макет | mockup | ux 13/04 §29; map.md |
| A2 | На экране одно ключевое действие — key-action экрана | S | глаза | макет | mockup | экраны; contract.md |

## B. Честность

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| B1 | Тексты — литералы copy.md (строки texts.md); строка на утверждении — заглушка | B | глаза | макет | mockup | copy.md; texts.md |
| B2 | Числа, имена, даты и записи — только из демо-набора demo-data.json | B | глаза | макет | mockup | demo-data.json |
| B3 | Картинки и иллюстрации — только загрузки из assets.md | B | скрипт | макет | mockup | assets.md |

## C. Система

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| C1 | Шрифты — только объявленные в ДС и реально отрисованные | S | скрипт | макет | mockup | cd 06/04 §3 (fonts_missing) |
| C2 | Каждое значение на артборде — литерал из значений токенов ДС | S | скрипт | макет | mockup | cd 06/02 §2; literal_tokens.py |
| C3 | Кегли — по шкале ДС; заголовок не длиннее 2 строк на 1440 и 4 строк на 390 | S | скрипт | макет | mockup | cd 06/02 §4 (C3) |
| C4 | Нет кластера примет бан-листа brief.yaml#design_system.bans (одиночная примета — вопрос заказчику); приметы design_system.allow — только заказанные | S | скрипт, глаза | макет | mockup | brief.yaml; kb/common/tells.yaml |
| C5 | Компоненты — только из карты решений system.yaml (components, extensions) | S | скрипт | макет | mockup | system.yaml; ds_coverage |

## D. Адаптив и доступность

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| D1 | Артборды — по классу экрана: viewport экрана → by_viewport, первый брейкпоинт ДС 1024 px (токены ДС); горизонтальный вылет 0 на каждом (таблица ниже) | S | скрипт | макет | mockup | kb/common/acceptance-widths.yaml#by_viewport |
| D2 | На 390 навигация видна (меню ≥ 44×44 или две видимые ссылки), тело ≥ 16 px, основные цели касания ≥ 44 px, никакие — меньше 24 px | S | скрипт | макет | mockup | cd 06/04 §3 |
| D3 | Ничего мельче 12 px; один h1; lang = язык страницы | D | скрипт | макет | mockup | cd 06/04 §3 |
| D4 | Фокус с клавиатуры виден на каждой остановке; контраст текста ≥ 4,5:1, крупного и контролов ≥ 3:1; цель доступности — wcag22-aa | S | скрипт | макет | mockup | ux 08/01; app-brief constraints |
| D5 | Горизонтальный вылет 0 на 320 (только вылет) у экранов классов mobile и any | S | скрипт | после сборки | — | acceptance-widths.yaml#overflow_only; ux 08/01 §3.2; ui_audit.py --acceptance |

Артборды по классу экрана (`viewport` экрана → `by_viewport`; вылет на 320 — на сборке, пункт D5):

| экран | класс | артборды |
|---|---|---|
| `element` | desktop | 2560, 1920, 1440, 1280 |
| `fajly-karty` | desktop | 2560, 1920, 1440, 1280 |
| `holst` | desktop | 2560, 1920, 1440, 1280 |
| `karty-v-proekte` | desktop | 2560, 1920, 1440, 1280 |
| `ne-najdeno` | desktop | 2560, 1920, 1440, 1280 |
| `obuchenie-i-baza` | desktop | 2560, 1920, 1440, 1280 |
| `podgotovka-k-vstreche` | desktop | 2560, 1920, 1440, 1280 |
| `spisok-pravok` | desktop | 2560, 1920, 1440, 1280 |
| `versiya-i-vygruzka` | desktop | 2560, 1920, 1440, 1280 |
| `vse-proekty` | desktop | 2560, 1920, 1440, 1280 |

## E. Движение

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| E1 | Отклик компонентов — токены движения ДС; без transition: all и анимации свойств раскладки; движения подачи у рабочих экранов нет | S | скрипт | макет | mockup | creative 01/03 §1.3; токены ДС |

## F. Ассеты и скорость

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| F1 | Ассеты — в бюджетах владельцев | S | скрипт | макет | mockup | ai-media 10/04 §1.1 |
| F2 | Скорость — поле p75 и живые замеры (RUM): лабораторных порогов у экранов нет | S | скрипт | после сборки | — | design/README.md § Пакет для кода |

## G. Публикация и слияние

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| G1 | Публикация принята инструментом; консоль HTML-копий без ошибок | S | протокол | макет | mockup | claude-design.md § Создание и публикация |
| G2 | Изменены только свои файлы; правки заказчика слиты по «прочитать → слить → опубликовать», чужие ключи и маркеры сохранены | S | протокол | макет | mockup | claude-design.md § Синхронизация |

## H. Арт-директор

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| H1 | ui_audit.py — без blocker и serious | S | скрипт | макет | mockup | ui_audit.py |
| H2 | Приметы доменов house-style, app-visual, text-interface — ниже порогов владельцев с учётом ключей --allow | S | скрипт | макет | mockup | kb/common/tells.yaml |

## N. Доступность и узкий экран

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| N1 | Один main; один заголовок роли title вне оверлеев | S | скрипт | макет | mockup | screens/README.md § Доступность и узкий экран |
| N2 | Порядок фокуса — по дереву экрана | S | скрипт | макет | mockup | tree экранов |
| N3 | Оверлей на узком экране — fullscreen или bottom-sheet | S | глаза | макет | mockup | экраны |
| N4 | 3–5 разделов навигации на узком экране — ui:BottomNav | S | глаза | макет | mockup | экраны |
| N5 | master-detail на узком экране — серия из двух экранов | S | глаза | макет | mockup | экраны |

## S. Состояния экранов

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| ST-element-S01 | Экран element: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S02 | Экран element: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S04 | Экран element: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S05 | Экран element: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S06 | Экран element: состояние stale (S06) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S07 | Экран element: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S08 | Экран element: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S11 | Экран element: состояние saving (S11) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S12 | Экран element: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S13 | Экран element: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S14 | Экран element: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S15 | Экран element: состояние partial-failure (S15) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S16 | Экран element: состояние offline (S16) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S18 | Экран element: состояние no-permission (S18) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S19 | Экран element: состояние locked (S19) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S22 | Экран element: состояние read-only (S22) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-element-S23 | Экран element: состояние not-found (S23) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S01 | Экран fajly-karty: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S02 | Экран fajly-karty: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S04 | Экран fajly-karty: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S05 | Экран fajly-karty: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S06 | Экран fajly-karty: состояние stale (S06) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S07 | Экран fajly-karty: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S08 | Экран fajly-karty: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S12 | Экран fajly-karty: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S13 | Экран fajly-karty: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S14 | Экран fajly-karty: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S15 | Экран fajly-karty: состояние partial-failure (S15) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S22 | Экран fajly-karty: состояние read-only (S22) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-fajly-karty-S23 | Экран fajly-karty: состояние not-found (S23) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S01 | Экран holst: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S02 | Экран holst: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S04 | Экран holst: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S05 | Экран holst: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S06 | Экран holst: состояние stale (S06) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S07 | Экран holst: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S08 | Экран holst: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S11 | Экран holst: состояние saving (S11) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S12 | Экран holst: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S13 | Экран holst: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S14 | Экран holst: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S15 | Экран holst: состояние partial-failure (S15) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S16 | Экран holst: состояние offline (S16) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S18 | Экран holst: состояние no-permission (S18) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S19 | Экран holst: состояние locked (S19) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S20 | Экран holst: состояние archived-deleted (S20) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S22 | Экран holst: состояние read-only (S22) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-holst-S23 | Экран holst: состояние not-found (S23) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S01 | Экран karty-v-proekte: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S02 | Экран karty-v-proekte: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S04 | Экран karty-v-proekte: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S05 | Экран karty-v-proekte: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S07 | Экран karty-v-proekte: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S08 | Экран karty-v-proekte: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S12 | Экран karty-v-proekte: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S13 | Экран karty-v-proekte: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S14 | Экран karty-v-proekte: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S22 | Экран karty-v-proekte: состояние read-only (S22) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-karty-v-proekte-S23 | Экран karty-v-proekte: состояние not-found (S23) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-ne-najdeno-S07 | Экран ne-najdeno: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-ne-najdeno-S13 | Экран ne-najdeno: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-obuchenie-i-baza-S01 | Экран obuchenie-i-baza: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-obuchenie-i-baza-S02 | Экран obuchenie-i-baza: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-obuchenie-i-baza-S04 | Экран obuchenie-i-baza: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-obuchenie-i-baza-S05 | Экран obuchenie-i-baza: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-obuchenie-i-baza-S07 | Экран obuchenie-i-baza: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-obuchenie-i-baza-S08 | Экран obuchenie-i-baza: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-obuchenie-i-baza-S13 | Экран obuchenie-i-baza: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S01 | Экран podgotovka-k-vstreche: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S02 | Экран podgotovka-k-vstreche: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S04 | Экран podgotovka-k-vstreche: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S05 | Экран podgotovka-k-vstreche: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S06 | Экран podgotovka-k-vstreche: состояние stale (S06) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S07 | Экран podgotovka-k-vstreche: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S08 | Экран podgotovka-k-vstreche: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S11 | Экран podgotovka-k-vstreche: состояние saving (S11) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S12 | Экран podgotovka-k-vstreche: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S13 | Экран podgotovka-k-vstreche: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S14 | Экран podgotovka-k-vstreche: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S19 | Экран podgotovka-k-vstreche: состояние locked (S19) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S20 | Экран podgotovka-k-vstreche: состояние archived-deleted (S20) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S22 | Экран podgotovka-k-vstreche: состояние read-only (S22) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-podgotovka-k-vstreche-S23 | Экран podgotovka-k-vstreche: состояние not-found (S23) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S01 | Экран spisok-pravok: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S02 | Экран spisok-pravok: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S03 | Экран spisok-pravok: состояние empty-cleared (S03) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S04 | Экран spisok-pravok: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S05 | Экран spisok-pravok: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S06 | Экран spisok-pravok: состояние stale (S06) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S07 | Экран spisok-pravok: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S08 | Экран spisok-pravok: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S12 | Экран spisok-pravok: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S13 | Экран spisok-pravok: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S14 | Экран spisok-pravok: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S15 | Экран spisok-pravok: состояние partial-failure (S15) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S16 | Экран spisok-pravok: состояние offline (S16) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S22 | Экран spisok-pravok: состояние read-only (S22) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-spisok-pravok-S23 | Экран spisok-pravok: состояние not-found (S23) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S01 | Экран versiya-i-vygruzka: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S02 | Экран versiya-i-vygruzka: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S04 | Экран versiya-i-vygruzka: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S05 | Экран versiya-i-vygruzka: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S06 | Экран versiya-i-vygruzka: состояние stale (S06) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S07 | Экран versiya-i-vygruzka: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S08 | Экран versiya-i-vygruzka: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S11 | Экран versiya-i-vygruzka: состояние saving (S11) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S12 | Экран versiya-i-vygruzka: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S13 | Экран versiya-i-vygruzka: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S14 | Экран versiya-i-vygruzka: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S22 | Экран versiya-i-vygruzka: состояние read-only (S22) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-versiya-i-vygruzka-S23 | Экран versiya-i-vygruzka: состояние not-found (S23) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S01 | Экран vse-proekty: состояние empty-first-run (S01) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S02 | Экран vse-proekty: состояние empty-filtered (S02) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S04 | Экран vse-proekty: состояние partial-few (S04) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S05 | Экран vse-proekty: состояние overflow-many (S05) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S07 | Экран vse-proekty: состояние loading-initial (S07) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S08 | Экран vse-proekty: состояние loading-refresh (S08) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S12 | Экран vse-proekty: состояние success (S12) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S13 | Экран vse-proekty: состояние error-load (S13) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | S | глаза | макет | mockup | contract.md § Экран; states |
| ST-vse-proekty-S14 | Экран vse-proekty: состояние error-action (S14) — что показать и что предложить (ux 06/01 §2) видны на артборде состояния | D | глаза | макет | mockup | contract.md § Экран; states |
| ST-DYN | Динамика состояний — задержка 3 с, отключение сети, двойная отправка — сценариями shared-api FSD-карты | S | скрипт | после сборки | — | ux 06/01 §2; FSD-карта |

## V. Среда

| id | вопрос (да = норма) | серьёзность | способ | где | этап | источник |
|---|---|---|---|---|---|---|
| V1 | Темы ДС (dark) — на всех ширинах приёмки; на холсте тёмная тема — твиком | S | скрипт | после сборки | — | acceptance-widths.yaml#themes; ux 06/01 §7.3 |
| V2 | Сокращённое движение: конечные состояния, невидимого текста 0 (ui_audit.py --reduced-motion) | S | скрипт | макет | mockup | ux 06/01 §7.3 |
| V3 | Зум браузера 200 % на 1280 — без потери текста и функций | S | скрипт | после сборки | — | ux 08/01 §3.2 |
| V4 | forced-colors — смысл не потерян; кадр с эмуляцией смотрят глазами | D | глаза | макет | mockup | ux 06/01 §7.3 |
