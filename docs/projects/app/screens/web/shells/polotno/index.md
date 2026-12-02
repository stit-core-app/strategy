---
slug: polotno
name: 'Каркас полотна'
description: 'Шапка и левая панель основного каркаса, полотно карты во всё остальное окно, панель над полотном справа и слот окон'
slots:
  crumb:   { required: false, accepts: 'tree', landmark: — }
  canvas:  { required: true,  accepts: 'block | tree', landmark: main }
  panel:   { required: false, accepts: 'block | tree', landmark: complementary }
  overlay: { required: false, accepts: 'block (modal/drawer)', landmark: — }
responsive:
  xs:
    crumb:   visible
    canvas:  visible
    panel:   fullscreen
    overlay: visible
  sm:
    crumb:   visible
    canvas:  visible
    panel:   overlay
    overlay: visible
  md:
    crumb:   visible
    canvas:  visible
    panel:   overlay
    overlay: visible
status: draft
---

# polotno

Полноэкранная капсула двух экранов карты: сам холст (`holst`) и элемент (`element`). Шапка с переключателем методов,
крошками, оформлением, помощью и меню и левая панель разделов — те же, что у основного каркаса `osnovnoj`, вместе с
правилами крошек, пунктов панели и `xs` (на кнопке метода остаётся код); меню кабинета и окно «Задать подпись» —
тоже оттуда. Левая панель по умолчанию свёрнута в рельс: карте нужна вся ширина окна. Правее панели — описание
карты и под ним окно полотна до низа окна браузера, без полей страницы. Полотно прокручивается полосами прокрутки и
масштабируется в своём окне.

**Места частей над полотном** — одни на двух экранах, чтобы части не закрывали друг друга (дизайн-система, раздел
Layout, «Каркас полотна»):

- у левого края окна полотна — колонка заголовков дорожек, в левом нижнем углу — легенда (`MapCanvas`);
- вверху по центру — панель правки, внизу по центру — панель вида, уведомления — над панелью вида;
- справа — панель экрана (`panel`): на холсте — находки и серые зоны, на элементе — сам элемент. Она плавает над
  полотном и его не сжимает: её открыли или закрыли — карта осталась на месте экрана;
- сообщение о карте целиком — ошибка, нет связи, карта только для чтения — вверху окна полотна, под описанием карты;
- поле, меню и сообщение у знака — у самого знака.

Знак в фокусе под эти части не уходит: вид сдвигается, чтобы знак и поле у него было видно (WCAG 2.4.11).

**Панель экрана** на `sm` и `md` — немодальная: фокус не захватывает, а закрывают её кнопка «Закрыть» и Esc. Esc
делает первое подходящее, изнутри наружу (конвенция `map.md`): закрывает меню, возвращает записанное значение в поле,
выходит из режима правки, снимает выбор знака и только потом закрывает панель. Фокус возвращается на знак или ссылку,
которые её открыли (ux 08/02 §8.12). Закрытую панель холста открывает кнопка «Находки и серые зоны» у правого края.

**Увеличение до 400 %** (`xs`, WCAG 1.4.10). Страница прокручивается: шапка, описание карты и панели инструментов
встают над окном полотна в поток, а окно полотна — не ниже окна браузера, поэтому полотну всегда хватает высоты. Само
полотно — двумерное содержание, исключение критерия: оно прокручивается в своём окне, заголовки дорожек остаются у его
левого края, легенда свёрнута до кнопки. Левая панель — рельсом. Панель экрана — во всю ширину окна поверх полотна, с
«Закрыть». Панель находок на холсте закрыта и открывается только кнопкой: полотно ею не закрыто. Окна — не шире окна
браузера за вычетом `space-md` с каждой стороны, кнопки в них переносятся (`DESIGN.md`, «Правило раскладки по
ступеням»).

```yaml
tree:
  - layout:stack:
      - ui:TopBar:
          - layout:row align=center gap=md:
              - block:metody
              - ui:Breadcrumbs:
                  - text:app.shell.crumbs.aria
                  - ui:Breadcrumbs.Item:
                      - ui:Link:
                          - text:app.shell.projects.link
                  - ui:Breadcrumbs.Item:
                      - ui:Link:
                          - data:proekt.name
                  - ui:Breadcrumbs.Item:
                      - ui:Menu:
                          - ui:Menu.Trigger:
                              - ui:Button level=tertiary:
                                  - data:karta.name
                                  - icon:chevron-down
                          - ui:Menu.Content:
                              - ui:Menu.Item action=open:
                                  - data:karta.name
                                  - ui:Badge value=data:karta.status
                              - ui:Menu.Item:
                                  - text:app.shell.all-maps.action
                  - ui:Breadcrumbs.Item fills=$crumb
          - layout:row align=center gap=sm:
              - ui:SegmentedControl:
                  - text:app.shell.theme.aria
                  - ui:SegmentedControl.Item:
                      - icon:sun
                      - text:app.shell.theme-light.tab
                  - ui:SegmentedControl.Item:
                      - icon:moon
                      - text:app.shell.theme-dark.tab
                  - ui:SegmentedControl.Item:
                      - icon:device-desktop
                      - text:app.shell.theme-system.tab
              - ui:Link action=open:
                  - icon:help
                  - text:app.shell.help.link
              - ui:Menu:
                  - ui:Menu.Trigger:
                      - ui:IconButton:
                          - icon:user
                          - text:app.shell.account.tooltip
                  - ui:Menu.Content:
                      - ui:Menu.Item:
                          - text:app.shell.signature.action
                      - ui:Menu.Item:
                          - text:app.shell.logout.action
      - layout:row:
          - ui:Sidebar items=nav:
              - text:app.shell.nav.aria
              - ui:Sidebar.Item:
                  - icon:map
                  - text:app.shell.nav-map.nav
              - ui:Sidebar.Item:
                  - icon:list-check
                  - text:app.shell.nav-changes.nav
                  - ui:Badge:
                      - text:app.shell.nav-changes.badge
              - ui:Sidebar.Item:
                  - icon:folder
                  - text:app.shell.nav-files.nav
              - ui:Sidebar.Item:
                  - icon:book
                  - text:app.shell.nav-knowledge.nav
              - ui:IconButton:
                  - icon:layout-sidebar-left-expand
                  - text:app.shell.nav-toggle.tooltip
          - layout:stack fills=$canvas
      - layout:layer fills=$panel
      - layout:layer fills=$overlay
      - ui:Modal:
          - ui:Modal.Header:
              - text:app.shell.signature-dialog.title
          - ui:Modal.Body:
              - block:podpis-zapisej
          - ui:Modal.Footer:
              - layout:row justify=end gap=sm:
                  - ui:Button level=secondary:
                      - text:app.shell.signature-dialog-close.action
                  - ui:Button level=primary action=set:
                      - text:app.shell.signature-dialog-submit.action
```

## Состояния приложения

Те же, что у основного каркаса `osnovnoj`, и на том же месте — под шапкой: состояния приложения одни на продукт,
каркас полотна их не меняет.

| состояние | где видно | форма | тексты |
|---|---|---|---|
| `service-unavailable` | под `ui:TopBar`, над левой панелью и полотном | баннер под шапкой: сервис целиком не отвечает (ux 04/08 §2.2, строка 8) | `text:app.shell.service-unavailable.banner` |
| `maintenance` | не применимо: плановых работ у кабинета нет — он поднят локально у аналитика или на сервере заказчика, а развёртывание и обновление ведёт агент (vision, `Constraints`) | — | — |
| `session-expiry` | под `ui:TopBar`, над левой панелью и полотном | строка с «Продлить» и «Выйти» — заранее, без окна поверх карты: за встречу кабинет окон поверх карты не открывает (форма `РИ-5.Р3`), а предупреждение строкой норма допускает (ux 05/04 §4.3). Продлить можно сколько угодно раз (WCAG 2.2.1). Сеанс кончился — вход на том же экране, после него введённое на месте, запись повторяет аналитик | `text:app.shell.session-expiry.banner`, `text:app.shell.session-extend.action`, `text:app.shell.session-logout.action` |
| `connection-lost` | под `ui:TopBar`, над левой панелью и полотном | баннер: правки не записываются, карта — только для чтения. Введённое не пропадает и остаётся в поле, а записывает его аналитик, когда связь вернётся: без связи правки не копятся и сами не уходят (ux 04/08 §2.2, строка 15; голос продукта, принцип «О записи — ровно то, что есть»). Что с картой, говорит состояние `offline` экрана | `text:app.shell.connection-lost.banner` |
| `demo-mode` | не применимо: демо-режима нет — тестовая карта обучения открывается как обычная карта (форма `РИ-2.Р3`) | — | — |
