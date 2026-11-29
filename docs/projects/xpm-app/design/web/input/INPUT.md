---
stage: directions
project: xpm-app
surface: web
route: app
units: []
built_by: canvas_input
acceptance_widths:
- 2560
- 1920
- 1440
- 1280
check:
  error: 0
  warning: 1
  hint: 0
files:
  ACCEPTANCE.md: sha256:6be45c4bf395a62e36d3e3c41b9ea805b89b19f286a978775dfd9df48320dc7e
  brief.yaml: sha256:bb7b17bdd07db8f050bd7e3f2344b5bc583c6ed4430fad496721590b2556bffd
manifest: sha256:5a5d535cb58800586cb9a5069f0025a0a2bcc2579177ae9016dcb5202c98d05c
---
# Вход холста — `web` (web · app), этап `directions`

Производный файл: вход собирает `scripts/project/canvas_input.py build xpm-app web --stage directions` из источников ниже; руками вход не правится — изменился источник, вход пересобирается. Исполнитель читает файлы этой папки и источники из таблицы по их путям: копий источников во входе нет.

Партия входа: — (все единицы поверхности).

Ширины приёмки: 2560, 1920, 1440, 1280 — набор проекта, строка «Ширины приёмки» раздела «Условия холста» ARTIFACTS.md.

## Источники

| документ | путь | статус | отпечаток |
|---|---|---|---|
| artifacts | `docs/projects/xpm-app/design/ARTIFACTS.md` | — | `sha256:1887f81049edeed74d82b38726e32ddc8f51a0c2edb9698a85cca0a9f009ef91` |
| app-brief | `docs/projects/xpm-app/design/app-brief.yaml` | proposed | `sha256:3967d790b63c4eade942706b7c49483f6f3cdee2ef4038ce70ba46673250acb6` |
| brand | `docs/projects/xpm-app/design/brand.yaml` | draft | `sha256:3e91210fb2ff697d2d441ea3b5cde93bd686c6700d50b940c2b94af54a213e4b` |
| tokens-css | `docs/projects/xpm-app/design/system.tokens.css` | — | `sha256:46f69be779d1d6de75af904755696dfdd50701a9d215f18cf38de11337a83cec` |
| user | `docs/projects/xpm-app/user.md` | — | `sha256:ef70bf9a7aef5c9bfbb403b4591bf014656ecd75f4c58ae7d424fc2edd399ddd` |
| vision | `docs/projects/xpm-app/vision.md` | draft | `sha256:9ad84ee4978c32925aca7704b82d41b52c41011f9e038ce92072bf837be07794` |
| acceptance-criteria | `kb/common/acceptance-criteria.yaml` | база | `sha256:a889792f43d90332f785af1511f323b6f32b99918173cf342717aac4162346fd` |
| acceptance-widths | `kb/common/acceptance-widths.yaml` | база | `sha256:d4526b119a7da5391670c82cbd16e7458455c5fd7b84cf72c11bb0add78a2d7c` |
| tells | `kb/common/tells.yaml` | база | `sha256:492abdd45c3de10f3a717a2ad8046fa3ff43b8e7ea6c287abc068cbabb7056a9` |

## Файлы входа

| файл | что |
|---|---|
| `ACCEPTANCE.md` | критерии приёмки по роду и уровню, у пункта — где он проверяется |
| `brief.yaml` | бриф холста — поля cd 06/01 §7 по картам x-canvas-map; он же стикер брифа на холсте |

## Going with

- Условия холста — умолчания формы ARTIFACTS.md: макет с прототипом пути главного действия, вариантов 1, раундов на экран 3, приёмы вне холста — запись и живая страница (строки поверхности в «Условиях холста» нет)

## Пробелы

- голоса поверхности нет: строки тона во входе нет; тексты во входе — из texts.md, сверка с голосом — после профиля голоса (этап meaning)

## Итог проверки

0 error · 1 warning · 0 hint — вход без ошибок: этап можно публиковать, когда готов его вход по phases.md; предупреждения — доклад заказчику, решает он.

| тяжесть | правило | где | что |
|---|---|---|---|
| warning | R-COV-007 | voice voice | нет профиля голоса с каналом product-ui — design_system.tone_of_voice во входе пуст |
