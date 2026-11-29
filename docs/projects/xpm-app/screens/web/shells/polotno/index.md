---
slug: polotno
name: 'Каркас полотна'
description: 'Верхняя панель с навигацией, полотно карты во всё остальное окно, панель над полотном справа и слот окон'
slots:
  canvas:  { required: true,  accepts: 'block | tree', landmark: main }
  panel:   { required: false, accepts: 'block | tree', landmark: complementary }
  overlay: { required: false, accepts: 'block (modal/drawer)', landmark: — }
responsive:
  xs:
    canvas:  visible
    panel:   fullscreen
    overlay: fullscreen
  sm:
    canvas:  visible
    panel:   overlay
    overlay: visible
  md:
    canvas:  visible
    panel:   overlay
    overlay: visible
status: draft
---

# polotno

Полноэкранная капсула трёх экранов карты: сам холст (`holst`), элемент (`element`) и разбор правок агента
(`spisok-pravok`). Под верхней панелью приложения — полотно карты во всё окно, без полей страницы и без её прокрутки:
полотно прокручивается и масштабируется в своём окне. Панель справа (`panel`) плавает над полотном и его не сжимает.
Её открыли или закрыли — карта осталась на месте экрана (дизайн-система, раздел Layout, «Каркас полотна»). На холсте в
панели находки и серые зоны, на элементе — сам элемент, на разборе — список правок. Верхняя панель с навигацией,
помощью и меню та же, что у основного каркаса `osnovnoj`, как и правило, куда ведут её пункты.

На `sm` и `md` панель — немодальная: фокус не захватывает, Esc её закрывает, фокус возвращается на знак, который её
открыл (ux 08/02 §8.12). На `xs` — увеличение страницы до 400 % (WCAG 1.4.10) — панель встаёт во всю ширину окна поверх
полотна с «Закрыть», окна — на всё окно браузера; само полотно — двумерное содержание, исключение критерия: оно
прокручивается в своём окне, панель инструментов и заголовки дорожек остаются на месте.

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
      - layout:stack fills=$canvas
      - layout:layer fills=$panel
      - layout:layer fills=$overlay
```

## Состояния приложения

Те же, что у основного каркаса `osnovnoj`, и на том же месте — под верхней панелью: состояния приложения одни на
продукт, каркас полотна их не меняет.

| состояние | где видно | форма | тексты |
|---|---|---|---|
| `service-unavailable` | под `ui:TopBar`, над полотном | баннер под шапкой: сервис целиком не отвечает (ux 04/08 §2.2, строка 8) | `text:app.shell.service-unavailable.banner` |
| `maintenance` | не применимо: плановых работ у кабинета нет — он поднят локально у аналитика или на сервере заказчика, а развёртывание и обновление ведёт агент (vision, `Constraints`) | — | — |
| `session-expiry` | слот `overlay` | модальное окно с продлением — заранее, не меньше чем за 20 с, продлевать можно многократно (ux 04/08 §2.2, строка 14; WCAG 2.2.1) | `text:app.shell.session-expiry.confirm-title`, `text:app.shell.session-expiry.confirm-body`, `text:app.shell.session-expiry.action` |
| `connection-lost` | под `ui:TopBar`, над полотном | баннер, введённое в полях сохраняется и уходит, когда связь вернулась (ux 04/08 §2.2, строка 15) | `text:app.shell.connection-lost.banner` |
| `demo-mode` | не применимо: демо-режима нет — тестовая карта обучения открывается как обычная карта (форма `РИ-2.Р3`) | — | — |
