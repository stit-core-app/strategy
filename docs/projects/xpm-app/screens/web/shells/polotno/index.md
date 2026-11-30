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
    overlay: visible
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
(`spisok-pravok`). Под верхней панелью приложения — шапка карты, под ней окно полотна до низа окна браузера, без полей
страницы. Полотно прокручивается полосами прокрутки и масштабируется в своём окне. Верхняя панель с навигацией,
помощью и меню та же, что у основного каркаса `osnovnoj`, как и правило, куда ведут её пункты. Меню кабинета с подписью
и окно «Задать подпись» перед первой записью — тоже оттуда.

**Места частей над полотном** — одни на трёх экранах, чтобы части не закрывали друг друга (дизайн-система, раздел
Layout, «Каркас полотна»):

- у левого края окна — колонка заголовков дорожек, в левом нижнем углу — легенда (`MapCanvas`);
- вверху по центру — панель правки, внизу по центру — панель вида, уведомления — над панелью вида;
- справа — панель экрана (`panel`): на холсте — находки и серые зоны, на элементе — сам элемент, на разборе — список
  правок. Она плавает над полотном и его не сжимает: её открыли или закрыли — карта осталась на месте экрана;
- сообщение о карте целиком — ошибка, нет связи, карта только для чтения — вверху окна полотна, под шапкой карты;
- поле, меню и сообщение у знака — у самого знака.

Знак в фокусе под эти части не уходит: вид сдвигается, чтобы знак и поле у него было видно (WCAG 2.4.11).

**Панель экрана** на `sm` и `md` — немодальная: фокус не захватывает, а закрывают её кнопка «Закрыть» и Esc. Esc
делает первое подходящее, изнутри наружу (конвенция `map.md`): закрывает меню, возвращает записанное значение в поле,
выходит из режима правки, снимает выбор знака и только потом закрывает панель. Фокус возвращается на знак или ссылку,
которые её открыли (ux 08/02 §8.12). Закрытую панель холста открывает кнопка «Находки и серые зоны» у правого края.

**Увеличение до 400 %** (`xs`, WCAG 1.4.10). Страница прокручивается: верхняя панель, шапка карты и панели инструментов
встают над окном полотна в поток, а окно полотна — не ниже окна браузера, поэтому полотну всегда хватает высоты. Само
полотно — двумерное содержание, исключение критерия: оно прокручивается в своём окне, заголовки дорожек остаются у его
левого края, легенда свёрнута до кнопки. Панель экрана — во всю ширину окна поверх полотна, с «Закрыть». Панель
находок на холсте закрыта и открывается только кнопкой: полотно ею не закрыто. Окна — не шире окна браузера за
вычетом `space-md` с каждой стороны, кнопки в них переносятся (`DESIGN.md`, «Правило раскладки по ступеням»).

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
      - layout:stack fills=$canvas
      - layout:layer fills=$panel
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

Те же, что у основного каркаса `osnovnoj`, и на том же месте — под верхней панелью: состояния приложения одни на
продукт, каркас полотна их не меняет.

| состояние | где видно | форма | тексты |
|---|---|---|---|
| `service-unavailable` | под `ui:TopBar`, над полотном | баннер под шапкой: сервис целиком не отвечает (ux 04/08 §2.2, строка 8) | `text:app.shell.service-unavailable.banner` |
| `maintenance` | не применимо: плановых работ у кабинета нет — он поднят локально у аналитика или на сервере заказчика, а развёртывание и обновление ведёт агент (vision, `Constraints`) | — | — |
| `session-expiry` | под `ui:TopBar`, над полотном | строка с «Продлить» и «Выйти» — заранее, без окна поверх карты: за встречу кабинет окон поверх карты не открывает (форма `РИ-5.Р3`), а предупреждение строкой норма допускает (ux 05/04 §4.3). Продлить можно сколько угодно раз (WCAG 2.2.1). Сеанс кончился — вход на том же экране, после него введённое на месте, запись повторяет аналитик | `text:app.shell.session-expiry.banner`, `text:app.shell.session-extend.action`, `text:app.shell.session-logout.action` |
| `connection-lost` | под `ui:TopBar`, над полотном | баннер: правки не записываются, карта — только для чтения. Введённое не пропадает и остаётся в поле, а записывает его аналитик, когда связь вернётся: без связи правки не копятся и сами не уходят (ux 04/08 §2.2, строка 15; голос продукта, принцип «О записи — ровно то, что есть»). Что с картой, говорит состояние `offline` экрана | `text:app.shell.connection-lost.banner` |
| `demo-mode` | не применимо: демо-режима нет — тестовая карта обучения открывается как обычная карта (форма `РИ-2.Р3`) | — | — |
