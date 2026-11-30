---
slug: osnovnoj
name: 'Основной каркас кабинета'
description: 'Верхняя панель с навигацией по разделам, помощью и меню, под ней лист экрана на столе и слот окон'
slots:
  main:    { required: true,  accepts: 'block | tree', landmark: main }
  overlay: { required: false, accepts: 'block (modal/drawer)', landmark: — }
responsive:
  xs:
    main:    visible
    overlay: visible
  sm:
    main:    visible
    overlay: visible
  md:
    main:    visible
    overlay: visible
status: draft
---

# osnovnoj

Капсула экранов-листов: проекты и карты проекта, подготовка к встрече, версия и выгрузка, обучение, служебный экран.
Экраны полотна живут в каркасе `polotno`. Навигация — верхняя панель приложения без бокового меню: разделов четыре,
переключаются между ними редко, а холсту нужна вся ширина окна (ux 02/02 §1.4, §1.6). Панель и её пункты у двух
каркасов одни: навигация одна на продукт, помощь — в одном месте на всех экранах (WCAG 3.2.6).

«Карта» ведёт к последней открытой карте, «Подготовка к встрече» — к последней открытой подготовке. Открывать ещё
нечего — пункт ведёт туда, где выбирают: к картам последнего проекта, а если проекта не было — к списку проектов.
«Правки агента» показаны под «Картой», пока открыт раздел карты, и относятся к открытой карте.

**Меню кабинета** — кнопка справа на верхней панели, в нём подпись и «Выйти». Подпись — имя или роль, которой
подписаны правки, комментарии, метки, подтверждения и ответы; учётной записи за ней нет (канон общего контекста, «Кто»).
Её задают в меню: «Задать подпись», рядом — «Подпись задана» (действие `set`). Подписи нет — перед первой записью, где
она нужна, кабинет открывает окно «Задать подпись». Окно открывает действие человека, а не система; введённое в поле
правки остаётся на месте, и запись идёт сразу после подписи, а «Отмена» закрывает окно — правка не записана, введённое в
поле. У истории `РИ-28` на карте КРИ нет блоков, поэтому подпись живёт в каркасе.

Диапазоны ширины — по границам дизайн-системы `breakpoint.desktop` 1024 и `breakpoint.wide` 1440: `xs` — окно уже
1024 CSS px, то есть увеличение страницы на ноутбуке, до 400 % (WCAG 1.4.10), `sm` — ноутбук, `md` — большой и широкий
монитор. Мобильного и планшетного вида у кабинета нет (vision, `Devices and accessibility`): на `xs` лист и формы
встают в одну колонку, окно — не шире окна браузера за вычетом `space-md` с каждой стороны, кнопки в нём переносятся
(`DESIGN.md`, «Правило раскладки по ступеням»), пункты навигации — на вторую строку панели: свёрнутого меню на
десктопе нет.

Уведомления на всех экранах — внизу по центру окна, на полотне — над панелью вида. Место одно на продукт (реестр
противоречий ux, № 11), а углы полотна заняты легендой и панелью экрана. Пока уведомление на экране, содержимое под
ним можно прокрутить выше: уведомление не закрывает то, что в фокусе (WCAG 2.4.11).

```yaml
tree:
  - layout:stack:
      - ui:TopBar items=nav:
          - ui:Link:
              - text:app.shell.product.link
          - ui:Popover:
              - ui:Popover.Trigger:
                  - ui:IconButton:
                      - icon:help
                      - text:app.shell.help.tooltip
              - ui:Popover.Content:
                  - text:app.shell.help.section-title
                  - data:instrukciya
                  - ui:Link:
                      - text:app.shell.help-learning.link
          - ui:Popover:
              - ui:Popover.Trigger:
                  - ui:IconButton:
                      - icon:user
                      - text:app.shell.account.tooltip
              - ui:Popover.Content:
                  - layout:stack gap=sm:
                      - text:app.shell.account.section-title
                      - ui:Field:
                          - ui:Field.Label:
                              - text:app.shell.signature.label
                          - ui:TextInput value=data:podpis.name
                          - ui:Field.Hint:
                              - text:app.shell.signature.hint
                          - ui:Field.Error:
                              - text:app.shell.signature.error
                      - layout:row align=center gap=sm:
                          - ui:Button level=secondary action=set:
                              - text:app.shell.signature-set.action
                          - text:app.shell.signature-set.status
                      - text:app.shell.signature-failed.caption
                      - ui:Button level=tertiary:
                          - text:app.shell.logout.action
      - layout:stack fills=$main
      - layout:layer fills=$overlay
      - ui:Modal:
          - ui:Modal.Header:
              - text:app.shell.signature-dialog.title
          - ui:Modal.Body:
              - layout:stack gap=md:
                  - text:app.shell.signature-dialog.body
                  - ui:Field:
                      - ui:Field.Label:
                          - text:app.shell.signature-dialog-name.label
                      - ui:TextInput value=data:podpis.name
                      - ui:Field.Hint:
                          - text:app.shell.signature-dialog-name.hint
                      - ui:Field.Error:
                          - text:app.shell.signature-dialog-name.error
          - ui:Modal.Footer:
              - layout:row justify=end gap=sm:
                  - ui:Button level=secondary:
                      - text:app.shell.signature-dialog-cancel.action
                  - ui:Button level=primary action=set:
                      - text:app.shell.signature-dialog-submit.action
```

## Состояния приложения

| состояние | где видно | форма | тексты |
|---|---|---|---|
| `service-unavailable` | под `ui:TopBar`, над слотами | баннер под шапкой: сервис целиком не отвечает (ux 04/08 §2.2, строка 8) | `text:app.shell.service-unavailable.banner` |
| `maintenance` | не применимо: плановых работ у кабинета нет — он поднят локально у аналитика или на сервере заказчика, а развёртывание и обновление ведёт агент (vision, `Constraints`) | — | — |
| `session-expiry` | под `ui:TopBar`, над слотами | строка с «Продлить» и «Выйти» — заранее и без окна, одна форма на двух каркасах: на холсте окно закрыло бы карту на встрече (форма `РИ-5.Р3`), а предупреждение строкой норма допускает (ux 05/04 §4.3). Продлить можно сколько угодно раз (WCAG 2.2.1). Сеанс кончился — вход на том же экране, после него введённое на месте, запись повторяет аналитик | `text:app.shell.session-expiry.banner`, `text:app.shell.session-extend.action`, `text:app.shell.session-logout.action` |
| `connection-lost` | под `ui:TopBar` | баннер: правки не записываются, экраны — только для чтения. Введённое не пропадает и остаётся в поле, а записывает его аналитик, когда связь вернётся: без связи правки не копятся и сами не уходят (ux 04/08 §2.2, строка 15; голос продукта, принцип «О записи — ровно то, что есть») | `text:app.shell.connection-lost.banner` |
| `demo-mode` | не применимо: демо-режима нет — тестовая карта обучения открывается как обычная карта (форма `РИ-2.Р3`) | — | — |
