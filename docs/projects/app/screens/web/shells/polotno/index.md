---
slug: polotno
name: 'Каркас полотна'
description: 'Шапка и левая панель основного каркаса, полотно карты во всё остальное окно, островок кнопок, панель справа и слот окон'
slots:
  status:  { required: false, accepts: 'tree', landmark: — }
  canvas:  { required: true,  accepts: 'block | tree', landmark: main }
  panel:   { required: false, accepts: 'block | tree', landmark: complementary }
  overlay: { required: false, accepts: 'block (modal/drawer)', landmark: — }
responsive:
  xs:
    status:  visible
    canvas:  visible
    panel:   fullscreen
    overlay: visible
  sm:
    status:  visible
    canvas:  visible
    panel:   overlay
    overlay: visible
  md:
    status:  visible
    canvas:  visible
    panel:   overlay
    overlay: visible
status: draft
---

# polotno

Полноэкранная капсула двух экранов карты: сам холст (`holst`) и элемент (`element`). Шапка — значок метода,
переключатель карты и строка записи — и левая панель разделов с «Помощью» и профилем внизу — те же, что у основного
каркаса `osnovnoj`, вместе с правилами переключателя, пунктов панели и `xs`; окно «Задать подпись» — тоже оттуда.
Левая панель по умолчанию свёрнута в рельс: карте нужна вся ширина окна. Правее панели — окно полотна до низа окна
браузера, без полей страницы и без строки над картой: имя карты — в переключателе карты в шапке. Полотно
цельное, как в Фигме: его двигают и масштабируют в своём окне, а колонка имён дорожек и ряд этапов — части карты и к
краю окна не прилипают.

**Места частей над полотном** — одни на двух экранах, чтобы части не закрывали друг друга (дизайн-система, раздел
Layout, «Каркас полотна»):

- островок кнопок — внизу по центру видимой части окна полотна, одни иконки с подсказками: «Добавить» и «Отменить»;
  комментарии, «Что разобрать», описание карты и легенда; поиск, «Подробности», «Вся карта» и «Только карта». Строка
  режима правки — отдельной полосой над островком, уведомления — над ней. Состав островка зависит только от состояния
  карты, а не от того, встроенный ли проект: правимая карта — полный островок; карта только для чтения (доступ
  `read-only`, проект в архиве, нет связи) — без группы правки; устойчивая — без правки знаков, а комментарии и ответы
  на находки остаются. «Подробности» сжимают карту плавно, при `prefers-reduced-motion` — без движения;
- справа — панель экрана (`panel`) на всю высоту под шапкой: на элементе — сам элемент, а по кнопкам островка — его
  виды: комментарии, «Что разобрать», описание карты, легенда и поиск. Панель лежит над полотном и его не сжимает:
  открыли, сменили или спрятали панель — карта стоит на месте. Видимая часть окна — всё, что левее панели: по ней
  считаются середина островка, уведомления, «Вся карта» и переход к знаку;
- имя дорожки, ушедшее за край или ставшее мельче читаемого, повторяет ярлычок у левого края видимой части;
- сообщение о карте целиком — ошибка, нет связи, карта только для чтения — полосой под шапкой, в потоке: окно полотна
  сдвигается вниз, знаков полоса не закрывает;
- плашка, поле, меню и сообщение у знака — у самого знака.

Знак в фокусе под эти части не уходит: вид сдвигается, чтобы знак и поле у него было видно (WCAG 2.4.11).

**Панель экрана** на `sm` и `md` — немодальная: фокус не захватывает. Её прячет к правому краю кнопка «Скрыть панель»
справа вверху; спрятанная панель не теряет ни выбора знака, ни набранного, а та же кнопка на том же месте — со знаком
и именем выбранного — возвращает её. Esc и нажатие на пустое место карты снимают выбор. Esc делает одно на нажатие,
по шагам изнутри наружу (конвенция `map.md`): меню, карточку знака, режим правки, поле, строку списка, список, панель,
выбор. Фокус возвращается на знак или кнопку, которые открыли панель (ux 08/02 §8.12).

**«Только карта»** на островке гасит шапку и левую панель на месте и раскрывает лист карты до краёв окна; островок
остаётся, где был. Выход — та же кнопка и Esc.

**Увеличение до 400 %** (`xs`, WCAG 1.4.10). Страница прокручивается: шапка и полоса сообщения встают над окном полотна
в поток, а окно полотна — не ниже окна браузера, поэтому полотну всегда хватает высоты. Само полотно — двумерное
содержание, исключение критерия: оно прокручивается в своём окне. Левая панель — рельсом. Панель экрана — во всю
ширину окна поверх полотна, с «Скрыть панель», и открывается только кнопкой: полотно ею не закрыто. Окна — не шире окна
браузера за вычетом `space-md` с каждой стороны, кнопки в них переносятся (`DESIGN.md`, «Правило раскладки по
ступеням»).

```yaml
tree:
  - layout:stack:
      - ui:TopBar:
          - layout:row justify=between align=center gap=md:
              - layout:row align=center gap=sm:
                  - block:metody
                  - ui:Menu:
                      - ui:Menu.Trigger:
                          - text:app.shell.map-switch.aria
                          - ui:Button level=tertiary:
                              - data:karta.name
                          - text:app.shell.map-switch.read-only.status
                          - icon:chevron-down
                      - ui:Menu.Content:
                          - ui:Menu.Group:
                              - data:proekt.name
                              - layout:row align=center gap=sm:
                                  - ui:Menu.Item action=open:
                                      - icon:check
                                      - data:karta.name
                                  - text:app.shell.map-switch.stable.status
                                  - text:app.shell.map-switch.read-only.status
                          - ui:Menu.Separator
                          - ui:Menu.Item:
                              - text:app.shell.all-maps.action
                          - ui:Menu.Item:
                              - ui:Link:
                                  - text:app.shell.projects.link
              - layout:row align=center fills=$status
      - layout:row:
          - ui:Sidebar items=nav:
              - text:app.shell.nav.aria
              - ui:IconButton:
                  - icon:layout-sidebar-left-expand
                  - text:app.shell.nav-toggle.tooltip
              - ui:Sidebar.Item:
                  - icon:map
                  - text:app.shell.nav-map.nav
              - ui:Sidebar.Item:
                  - icon:folder
                  - text:app.shell.nav-files.nav
              - ui:Sidebar.Group:
                  - ui:Sidebar.Item:
                      - ui:Link action=open:
                          - icon:help
                          - text:app.shell.help.link
                  - ui:Menu:
                      - ui:Menu.Trigger:
                          - ui:Sidebar.Item:
                              - icon:user
                              - text:app.shell.account.nav
                      - ui:Menu.Content:
                          - text:app.shell.account.tooltip
                          - ui:Menu.Item:
                              - text:app.shell.signature.action
                          - ui:Menu.Item:
                              - text:app.shell.logout.action
          - layout:stack fills=$canvas
      - layout:layer:
          - ui:IconButton:
              - icon:layout-sidebar-right-collapse
              - text:app.shell.side-toggle.tooltip
          - layout:stack fills=$panel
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
