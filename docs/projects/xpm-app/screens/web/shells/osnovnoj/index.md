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
    overlay: fullscreen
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

Диапазоны ширины — по границам дизайн-системы `breakpoint.desktop` 1024 и `breakpoint.wide` 1440: `xs` — окно уже
1024 CSS px, то есть увеличение страницы на ноутбуке, до 400 % (WCAG 1.4.10), `sm` — ноутбук, `md` — большой и широкий
монитор. Мобильного и планшетного вида у кабинета нет (vision, `Devices and accessibility`): на `xs` лист и формы
встают в одну колонку, окно разворачивается на всё окно браузера, пункты навигации переносятся на вторую строку
панели — свёрнутого меню на десктопе нет.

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
          - ui:Menu:
              - ui:Menu.Trigger:
                  - ui:IconButton:
                      - icon:user
                      - text:app.shell.account.tooltip
              - ui:Menu.Content:
                  - ui:Menu.Item:
                      - text:app.shell.logout.action
      - layout:stack fills=$main
      - layout:layer fills=$overlay
```

## Состояния приложения

| состояние | где видно | форма | тексты |
|---|---|---|---|
| `service-unavailable` | под `ui:TopBar`, над слотами | баннер под шапкой: сервис целиком не отвечает (ux 04/08 §2.2, строка 8) | `text:app.shell.service-unavailable.banner` |
| `maintenance` | не применимо: плановых работ у кабинета нет — он поднят локально у аналитика или на сервере заказчика, а развёртывание и обновление ведёт агент (vision, `Constraints`) | — | — |
| `session-expiry` | слот `overlay` | модальное окно с продлением — заранее, не меньше чем за 20 с, продлевать можно многократно (ux 04/08 §2.2, строка 14; WCAG 2.2.1) | `text:app.shell.session-expiry.confirm-title`, `text:app.shell.session-expiry.confirm-body`, `text:app.shell.session-expiry.action` |
| `connection-lost` | под `ui:TopBar` | баннер, введённое в полях сохраняется и уходит, когда связь вернулась (ux 04/08 §2.2, строка 15) | `text:app.shell.connection-lost.banner` |
| `demo-mode` | не применимо: демо-режима нет — тестовая карта обучения открывается как обычная карта (форма `РИ-2.Р3`) | — | — |
