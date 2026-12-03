---
slug: element
name: 'Элемент карты'
description: 'Карта с открытым элементом: справа панель на всю высоту — шапка со знаком и именем, что требует внимания, разделы по виду элемента; поля правятся на месте'
type: object
object: —
main-task: inspect-element
key-action: edit
zone: karta
place: element
shell: polotno
blocks: [karta-processa, dvizhenie-po-karte, pravka-karty, podrobnosti-elementa, metki, blok-pod-tochkoj, svyazi-s-metodami, kommentarii-elementa, istoriya-pravok, stolknovenie-pravok]
stories: [РИ-5, РИ-6, РИ-7, РИ-8, РИ-9, РИ-10, РИ-11, РИ-12, РИ-13, РИ-19, РИ-20, РИ-21, РИ-25, РИ-27, РИ-29, РИ-31]
carriers: [analitik, uchastnik]
route: /projects/:project/maps/:map/elements/:element
params: {project: project, map: map, element: text}
access: authenticated
url-state: [view]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: 'Esc до снятия выбора или нажатие на пустое место карты', keeps: 'участок и масштаб карты', back: 'нажатие на знак — панель открывается снова'}
  - {to: holst, trigger: '«К находкам» у находки элемента — вид «Что разобрать» открыт на этой находке', keeps: 'участок и масштаб карты', back: 'нажатие на знак — панель элемента открывается снова'}
  - {to: holst, trigger: 'ссылка на вложенную карту в свойствах точки', keeps: '—', back: 'назад в браузере — элемент открыт, карта на прежнем месте'}
  - {to: spisok-pravok, trigger: '«Открыть правку» у места с правкой агента — лист правок открыт на ней', keeps: 'участок и масштаб карты — в адресе элемента', back: 'назад в браузере — элемент открыт, карта на прежнем месте'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия карты» в описании карты или «Открыть версию» в сообщении о файлах', keeps: 'участок и масштаб карты', back: 'назад в браузере — элемент открыт'}
status: draft
---

# element

Тот же холст, а справа — панель открытого элемента на всю высоту под шапкой (история `РИ-11`). Панель лежит над
полотном и его не сжимает: карта под ней рабочая, выбрали другой знак — в панели его содержимое. Прячет панель к
правому краю кнопка «Скрыть панель» справа вверху (каркас `polotno`); спрятанная панель не теряет ни выбора, ни
набранного, а на той же кнопке — знак и имя выбранного. Строка записи — справа в шапке, слотом `status`, как на
холсте; островок кнопок — тот же. Участок и масштаб карты — в адресе (`view`), поэтому ссылку на элемент можно
переслать и открыть снова.

**Шапка панели** стоит на экране, а не в блоке: её действия зависят от состояния экрана. Сверху — вид элемента, справа
от него иконками «К комментариям» с числом открытых и «Ещё». Ниже — знак, как на карте, имя, которое правится на
месте. Под именем — плитка и имя роли: нажатие открывает панель дорожки; справа в той же строке — переходы к
разделам «Линии», «Свойства» и «Связи с методами» значком и числом, у всех трёх и при нуле. Открыт элемент из вида
панели справа — комментариев, «Что разобрать» или поиска — над шапкой «←»: назад к списку того же вида.

**Что требует внимания** — находка проверки и метка «перепроверить» — по короткой строке под шапкой, со значком и
словом: нажатие открывает свой раздел. Нечего показать — строк нет. Правка агента без ответа держит поле: причина и
«Открыть правку» — вверху тела панели, поле закрыто (состояние `locked`).

**Разделы** сворачиваются: заголовок — значок, слово и число, «+» там, где можно добавить; что открыто, панель
помнит. Порядок у всех видов один, у вида есть только свои разделы: «Блок под точкой», «Линии», «Свойства», «Точки»,
«Связи с методами», «Метки «перепроверить»», «Находки проверки», «Комментарии», «История правок». Сначала открыты
«Блок под точкой», «Линии», «Свойства» и «Точки», остальные — по нажатию.

**Правка на месте.** Поля всегда открыты для правки, кнопок «Изменить» и «Закончить правку» нет: Enter или уход из
поля записывают, Esc возвращает прежнее, отмена — Ctrl+Z и «Отменить» на островке. Короткие поля — строкой «подпись
слева, поле справа» на одних вертикалях, длинный текст — на всю ширину, поле растёт с ним. Пустые поля и подразделы —
одной строкой «Не заполнено» в конце раздела: плашка открывает поле или подраздел (блок `podrobnosti-elementa`). Карта
только для чтения — те же разделы обычным текстом, без рамок, «Ещё» нет.

**Ширина** — от 320 до 560, обычная 360: левый край тянут мышью, двойное нажатие возвращает обычную, с клавиатуры
ширину меняют стрелками; панель её помнит.

## Состав панели по видам

Состав — по демо принятого макета (доски `Element-*`, панель элемента). Подписи — ключи реестра `texts.md`; разделы
блоков — в самих блоках.

| вид | шапка | разделы | «Ещё» |
|---|---|---|---|
| ключевая точка | знак, имя (`karta.pravka-karty.point-name.label`), роль, переходы | «Блок под точкой» (блок `blok-pod-tochkoj`), «Линии», «Свойства» (`point-*`), «Связи с методами», «Метки», «Находки», «Комментарии», «История правок» | «Соединить», «Перенести», «Удалить» |
| триггер | знак, вопрос (`karta.pravka-karty.trigger-question.label`), роль, переходы | «Линии», «Свойства» (`trigger-*`, ряд, таблица решений, свои разделы файла), «Связи с методами», «Метки», «Находки», «Комментарии», «История правок» | как у точки |
| событие | знак, «Что произошло» (`karta.pravka-karty.event-name.label`), роль, переходы | «Линии», «Свойства» (`event-*`, ряд, свои разделы файла), «Связи с методами», «Метки», «Находки», «Комментарии», «История правок» | как у точки |
| линия | знак начала, образец линии, знак конца; нажатие на знак открывает его | «Свойства» (`karta.podrobnosti-elementa.lines-from.label`, `lines-to.label`, `link-*`), «Комментарии», «История правок» | «Удалить» |
| дорожка | цвет полосы и значок человека или машины, роль (`karta.pravka-karty.lane-name.label`), «Кто это — одной строкой» (`karta.pravka-karty.lane-note.placeholder`) | «Свойства» (`lane-*` с подсказкой `karta.pravka-karty.lane-kind.hint`), «Точки» по этапам и «Взаимодействия», «Связи с методами», «Метки», «Находки», «Комментарии», «История правок» | «Перенести выше», «Перенести ниже», «Удалить» |
| коридор | вид «Коридор» | «Свойства» (`corridor-*` с подсказкой `karta.pravka-karty.corridor-to.hint`), «История правок» | «Удалить» |

Свойства — подписи `karta.pravka-karty.<поле>.label`, ряд и «Ещё участвуют» — `karta.podrobnosti-elementa.row.label` и
`joint.label`; состав и зависимые поля — блок `podrobnosti-elementa`. «Линии» точки, триггера и события — группами
«Откуда», «Куда» и «Взаимодействия»: в строке образец линии, знак на другом конце с именем, подпись, канал и
задержка; наведение выделяет линию на карте, нажатие на знак открывает его, нажатие на образец — свойства линии. Линий
нет — «Линий пока нет…» с советом «Соединить», а на карте только для чтения — «Линий нет». «Точки» дорожки — по этапам
слева направо: имя, число барьеров, находка и число открытых комментариев; ниже — «Взаимодействия» дорожки.

Барьер, серая зона и этап своей панели не имеют. Барьер правят в панели его точки: «Барьер» на островке открывает
точку на «Блоке под точкой» с пустой строкой «Что мешает»; там же основа, средства снятия с пометками и «Удалить
барьер». Серая зона и белое пятно — строки «Что разобрать»: нажатие на зону открывает её разбор (блок
`nakhodki-i-probely`). Этап — подпись над столбцом, имя правится на месте; в панели дорожки по этапам идут точки.
Решение «без объекта» — в «Решениях» `map.md`; открытые вопросы по видам — в заметке экранов.

## Состояния

Набор складывается из строки карточки объекта (`loading-initial`, `error-load`, `error-action`, `success`), параметра
маршрута (`not-found`), отказов историй (`partial-failure` у `РИ-11`, `offline` у `РИ-19`), коллекций
(`empty-first-run`, `partial-few`) и того же, что у холста: `saving`, `locked`, `read-only`, `stale`. Свои состояния у
истории правок — у неё свой источник (блок `istoriya-pravok`). Что важно:

- **Карта.** Не загрузилась, не найдена или лежит в архиве — состояния холста. Здесь `error-load` значит, что не
  загрузился элемент: карта на месте, знак выбран.
- **`not-found` — элемента на карте нет.** Его удалили, а комментарии к нему остались — панель называет его удалённым
  и показывает только комментарии: в них отвечают и их решают, пока не решат все (канон общего контекста). Комментариев
  нет или элемента по адресу не было — «Элемента нет на карте» и «Вся карта».
- **`offline` — две причины, у каждой своё место.** Нет связи с кабинетом — полоса под шапкой, как на холсте; карта и
  панель только для чтения, а введённое остаётся в своём поле до повтора (канон слоёв методов §4, «Версия»).
  Приложение соседнего метода не запущено — это видно у самой связи (отказ `offline` истории `РИ-19`, блок
  `svyazi-s-metodami`): род и пояснение видны здесь, а запись читают в стратегии заказчика.
- **`locked` — про одно место**, как на холсте: место правки агента без ответа — поле элемента или элемент целиком.
  Остальное в панели правится; у запертого поля — причина и «Открыть правку».
- **`read-only`.** На устойчивой карте элемент читают и комментируют, отвечают на его находки и снимают метку: в журнал
  правок это не идёт и версию не двигает (канон общего контекста). Поля — текстом, «Ещё» нет. В архивном проекте
  элемент только читают — нет и «К комментариям».
- **`error-action` — ошибка там, где писали.** Правка у знака — сообщение у знака, правка в панели — вверху панели,
  фокус — на её поле, как на холсте; комментарий — над полем комментария с «Повторить» (блок `kommentarii-elementa`).
  Введённое остаётся в поле. Удалённый комментарий не вернуть, когда после удаления карту перенесли из файлов: вместо
  возврата — уведомление об этом.
- **Связи и комментарии пусты отдельно.** Каждое `empty-first-run` стоит у своего раздела, форма раздела остаётся на
  месте. Записи по адресу связи нет — это видно у самой связи (блок `svyazi-s-metodami`).
- **`success`** — уведомления об удалении элемента, связи и комментария и об оставленной правке держат «Отменить» и
  живут до закрытия; та же отмена — «Отменить» на островке и Ctrl+Z. Уведомления о метке — без действия, 6 с.

```yaml
slot-fills:
  status:
    - text:karta.element.written.status
  canvas:
    - block:karta-processa
    - layout:layer:
        - layout:row justify=center align=center gap=sm:
            - block:pravka-karty
            - ui:Toolbar:
                - ui:IconButton:
                    - icon:messages
                    - text:karta.holst.comments-open.tooltip
                - ui:IconButton:
                    - icon:alert-triangle
                    - text:karta.holst.findings-open.tooltip
                - ui:IconButton:
                    - icon:info-circle
                    - text:karta.holst.summary-open.tooltip
                - ui:IconButton:
                    - icon:list-details
                    - text:karta.holst.legend-open.tooltip
            - block:dvizhenie-po-karte
  panel:
    - layout:stack gap=sm:
        - layout:stack gap=xs:
            - ui:IconButton action=navigate:
                - icon:arrow-left
                - text:app.shell.back-to-list.aria
            - layout:row justify=between align=center gap=sm:
                - text:karta.element.kind.caption
                - layout:row align=center gap=2xs:
                    - ui:Button level=tertiary action=comment:
                        - icon:messages
                        - text:karta.element.comment.action
                    - ui:Menu:
                        - ui:Menu.Trigger:
                            - ui:IconButton:
                                - icon:dots
                                - text:karta.pravka-karty.sign-menu.tooltip
                        - ui:Menu.Content:
                            - ui:Menu.Item action=connect:
                                - text:karta.pravka-karty.sign-connect.action
                            - ui:Menu.Item action=move:
                                - text:karta.pravka-karty.sign-move.action
                            - ui:Menu.Item action=move:
                                - text:karta.pravka-karty.lane-up.action
                            - ui:Menu.Item action=move:
                                - text:karta.pravka-karty.lane-down.action
                            - ui:Menu.Separator
                            - ui:Menu.Item action=remove:
                                - text:karta.pravka-karty.sign-remove.action
            - layout:row align=start gap=sm:
                - data:element-karty
                - ui:Field:
                    - ui:Field.Label:
                        - text:karta.pravka-karty.point-name.label
                        - text:karta.pravka-karty.trigger-question.label
                        - text:karta.pravka-karty.event-name.label
                        - text:karta.pravka-karty.lane-name.label
                    - ui:Textarea value=data:element-karty
            - ui:Textarea value=data:dorozhka.note:
                - text:karta.pravka-karty.lane-note.placeholder
            - layout:row justify=between align=center gap=sm:
                - ui:Tooltip:
                    - ui:Tooltip.Trigger:
                        - ui:Button level=tertiary action=open:
                            - data:dorozhka.name
                    - ui:Tooltip.Content:
                        - text:karta.podrobnosti-elementa.open-lane.tooltip
                - ui:Toolbar:
                    - ui:IconButton action=navigate:
                        - icon:route
                        - text:karta.podrobnosti-elementa.properties-jump.tooltip
        - layout:stack gap=2xs:
            - ui:Button level=tertiary action=navigate:
                - data:nakhodka.severity
                - data:nakhodka.title
            - ui:Button level=tertiary action=navigate:
                - data:metka.kind
                - data:metka.why
        - ui:ScrollArea:
            - layout:stack:
                - block:blok-pod-tochkoj
                - block:podrobnosti-elementa
                - block:svyazi-s-metodami
                - block:metki
                - ui:Accordion:
                    - ui:Accordion.Item:
                        - ui:Accordion.Trigger:
                            - text:karta.podrobnosti-elementa.findings.section-title
                        - ui:Accordion.Content:
                            - ui:Alert:
                                - layout:row align=center gap=xs:
                                    - data:nakhodka.severity
                                    - data:nakhodka.audit
                                    - ui:Badge value=data:nakhodka.state
                                - data:nakhodka.title
                                - data:nakhodka.risk
                                - data:nakhodka.suggestion
                                - data:nakhodka.evidence
                            - data:nakhodka.decided
                            - ui:Link action=open:
                                - text:karta.podrobnosti-elementa.to-findings.link
                            - ui:EmptyState:
                                - text:karta.nakhodki-i-probely.empty-first-run.empty
                - block:kommentarii-elementa
                - block:istoriya-pravok
  overlay: —

states:
  loading-initial:
    status: —
    canvas:
      - layout:stack gap=md:
          - text:karta.element.loading.title
          - ui:Skeleton:
              - text:karta.element.loading-initial.status
    panel:
      - layout:stack gap=md:
          - text:karta.element.panel.section-title
          - ui:Skeleton:
              - text:karta.element.loading-element.status
  error-load:
    panel:
      - layout:stack gap=md:
          - text:karta.element.panel.section-title
          - ui:Alert:
              - text:karta.element.error-load.inline-message
              - ui:Button level=secondary:
                  - text:karta.element.retry.action
  not-found:
    panel:
      - layout:stack gap=md:
          - text:karta.element.removed.section-title
          - text:karta.element.removed.body
          - block:kommentarii-elementa
          - text:karta.element.not-found.section-title
          - text:karta.element.not-found.body
          - ui:Link:
              - text:karta.element.not-found-whole-map.link
  partial-failure:
    panel:
      - layout:stack gap=sm:
          - layout:stack gap=xs:
              - ui:IconButton action=navigate:
                  - icon:arrow-left
                  - text:app.shell.back-to-list.aria
              - layout:row justify=between align=center gap=sm:
                  - text:karta.element.kind.caption
                  - layout:row align=center gap=2xs:
                      - ui:Button level=tertiary action=comment:
                          - icon:messages
                          - text:karta.element.comment.action
                      - ui:Menu:
                          - ui:Menu.Trigger:
                              - ui:IconButton:
                                  - icon:dots
                                  - text:karta.pravka-karty.sign-menu.tooltip
                          - ui:Menu.Content:
                              - ui:Menu.Item action=connect:
                                  - text:karta.pravka-karty.sign-connect.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.sign-move.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-up.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-down.action
                              - ui:Menu.Separator
                              - ui:Menu.Item action=remove:
                                  - text:karta.pravka-karty.sign-remove.action
              - layout:row align=start gap=sm:
                  - data:element-karty
                  - ui:Field:
                      - ui:Field.Label:
                          - text:karta.pravka-karty.point-name.label
                          - text:karta.pravka-karty.trigger-question.label
                          - text:karta.pravka-karty.event-name.label
                          - text:karta.pravka-karty.lane-name.label
                      - ui:Textarea value=data:element-karty
              - ui:Textarea value=data:dorozhka.note:
                  - text:karta.pravka-karty.lane-note.placeholder
              - layout:row justify=between align=center gap=sm:
                  - ui:Tooltip:
                      - ui:Tooltip.Trigger:
                          - ui:Button level=tertiary action=open:
                              - data:dorozhka.name
                      - ui:Tooltip.Content:
                          - text:karta.podrobnosti-elementa.open-lane.tooltip
                  - ui:Toolbar:
                      - ui:IconButton action=navigate:
                          - icon:route
                          - text:karta.podrobnosti-elementa.properties-jump.tooltip
          - layout:stack gap=2xs:
              - ui:Button level=tertiary action=navigate:
                  - data:nakhodka.severity
                  - data:nakhodka.title
              - ui:Button level=tertiary action=navigate:
                  - data:metka.kind
                  - data:metka.why
          - ui:ScrollArea:
              - layout:stack:
                  - ui:Alert:
                      - text:karta.element.partial-failure.inline-message
                      - ui:Button level=tertiary:
                          - text:karta.element.partial-retry.action
                  - block:blok-pod-tochkoj
                  - block:podrobnosti-elementa
                  - block:svyazi-s-metodami
                  - block:metki
                  - ui:Accordion:
                      - ui:Accordion.Item:
                          - ui:Accordion.Trigger:
                              - text:karta.podrobnosti-elementa.findings.section-title
                          - ui:Accordion.Content:
                              - ui:Alert:
                                  - layout:row align=center gap=xs:
                                      - data:nakhodka.severity
                                      - data:nakhodka.audit
                                      - ui:Badge value=data:nakhodka.state
                                  - data:nakhodka.title
                                  - data:nakhodka.risk
                                  - data:nakhodka.suggestion
                                  - data:nakhodka.evidence
                              - data:nakhodka.decided
                              - ui:Link action=open:
                                  - text:karta.podrobnosti-elementa.to-findings.link
                              - ui:EmptyState:
                                  - text:karta.nakhodki-i-probely.empty-first-run.empty
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  offline:
    status: —
    canvas:
      - ui:Alert:
          - text:karta.element.offline.inline-message
          - text:karta.element.offline-view.inline-message
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=sm:
          - layout:stack gap=xs:
              - ui:IconButton action=navigate:
                  - icon:arrow-left
                  - text:app.shell.back-to-list.aria
              - layout:row justify=between align=center gap=sm:
                  - text:karta.element.kind.caption
                  - layout:row align=center gap=2xs:
                      - ui:Button level=tertiary action=comment:
                          - icon:messages
                          - text:karta.element.comment.action
              - layout:row align=start gap=sm:
                  - data:element-karty
                  - ui:Field:
                      - ui:Field.Label:
                          - text:karta.pravka-karty.point-name.label
                          - text:karta.pravka-karty.trigger-question.label
                          - text:karta.pravka-karty.event-name.label
                          - text:karta.pravka-karty.lane-name.label
                      - ui:Textarea value=data:element-karty
              - ui:Textarea value=data:dorozhka.note:
                  - text:karta.pravka-karty.lane-note.placeholder
              - layout:row justify=between align=center gap=sm:
                  - ui:Tooltip:
                      - ui:Tooltip.Trigger:
                          - ui:Button level=tertiary action=open:
                              - data:dorozhka.name
                      - ui:Tooltip.Content:
                          - text:karta.podrobnosti-elementa.open-lane.tooltip
                  - ui:Toolbar:
                      - ui:IconButton action=navigate:
                          - icon:route
                          - text:karta.podrobnosti-elementa.properties-jump.tooltip
          - layout:stack gap=2xs:
              - ui:Button level=tertiary action=navigate:
                  - data:nakhodka.severity
                  - data:nakhodka.title
              - ui:Button level=tertiary action=navigate:
                  - data:metka.kind
                  - data:metka.why
          - ui:ScrollArea:
              - layout:stack:
                  - block:blok-pod-tochkoj
                  - block:podrobnosti-elementa
                  - block:svyazi-s-metodami
                  - block:metki
                  - ui:Accordion:
                      - ui:Accordion.Item:
                          - ui:Accordion.Trigger:
                              - text:karta.podrobnosti-elementa.findings.section-title
                          - ui:Accordion.Content:
                              - ui:Alert:
                                  - layout:row align=center gap=xs:
                                      - data:nakhodka.severity
                                      - data:nakhodka.audit
                                      - ui:Badge value=data:nakhodka.state
                                  - data:nakhodka.title
                                  - data:nakhodka.risk
                                  - data:nakhodka.suggestion
                                  - data:nakhodka.evidence
                              - data:nakhodka.decided
                              - ui:Link action=open:
                                  - text:karta.podrobnosti-elementa.to-findings.link
                              - ui:EmptyState:
                                  - text:karta.nakhodki-i-probely.empty-first-run.empty
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  empty-first-run:
    panel:
      - layout:stack gap=sm:
          - layout:stack gap=xs:
              - ui:IconButton action=navigate:
                  - icon:arrow-left
                  - text:app.shell.back-to-list.aria
              - layout:row justify=between align=center gap=sm:
                  - text:karta.element.kind.caption
                  - layout:row align=center gap=2xs:
                      - ui:Button level=tertiary action=comment:
                          - icon:messages
                          - text:karta.element.comment.action
                      - ui:Menu:
                          - ui:Menu.Trigger:
                              - ui:IconButton:
                                  - icon:dots
                                  - text:karta.pravka-karty.sign-menu.tooltip
                          - ui:Menu.Content:
                              - ui:Menu.Item action=connect:
                                  - text:karta.pravka-karty.sign-connect.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.sign-move.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-up.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-down.action
                              - ui:Menu.Separator
                              - ui:Menu.Item action=remove:
                                  - text:karta.pravka-karty.sign-remove.action
              - layout:row align=start gap=sm:
                  - data:element-karty
                  - ui:Field:
                      - ui:Field.Label:
                          - text:karta.pravka-karty.point-name.label
                          - text:karta.pravka-karty.trigger-question.label
                          - text:karta.pravka-karty.event-name.label
                          - text:karta.pravka-karty.lane-name.label
                      - ui:Textarea value=data:element-karty
              - ui:Textarea value=data:dorozhka.note:
                  - text:karta.pravka-karty.lane-note.placeholder
              - layout:row justify=between align=center gap=sm:
                  - ui:Tooltip:
                      - ui:Tooltip.Trigger:
                          - ui:Button level=tertiary action=open:
                              - data:dorozhka.name
                      - ui:Tooltip.Content:
                          - text:karta.podrobnosti-elementa.open-lane.tooltip
                  - ui:Toolbar:
                      - ui:IconButton action=navigate:
                          - icon:route
                          - text:karta.podrobnosti-elementa.properties-jump.tooltip
          - layout:stack gap=2xs:
              - ui:Button level=tertiary action=navigate:
                  - data:nakhodka.severity
                  - data:nakhodka.title
              - ui:Button level=tertiary action=navigate:
                  - data:metka.kind
                  - data:metka.why
          - ui:ScrollArea:
              - layout:stack:
                  - block:blok-pod-tochkoj
                  - block:podrobnosti-elementa
                  - block:svyazi-s-metodami
                  - ui:EmptyState:
                      - text:karta.element.no-links.empty
                  - block:metki
                  - ui:Accordion:
                      - ui:Accordion.Item:
                          - ui:Accordion.Trigger:
                              - text:karta.podrobnosti-elementa.findings.section-title
                          - ui:Accordion.Content:
                              - ui:Alert:
                                  - layout:row align=center gap=xs:
                                      - data:nakhodka.severity
                                      - data:nakhodka.audit
                                      - ui:Badge value=data:nakhodka.state
                                  - data:nakhodka.title
                                  - data:nakhodka.risk
                                  - data:nakhodka.suggestion
                                  - data:nakhodka.evidence
                              - data:nakhodka.decided
                              - ui:Link action=open:
                                  - text:karta.podrobnosti-elementa.to-findings.link
                              - ui:EmptyState:
                                  - text:karta.nakhodki-i-probely.empty-first-run.empty
                  - block:kommentarii-elementa
                  - ui:EmptyState:
                      - text:karta.element.no-comments.empty
                  - block:istoriya-pravok
  partial-few: 'не применимо: одна-три линии, точки, связи или комментария идут теми же списками — раскладка панели не меняется'
  empty-filtered: 'не применимо: у списков панели — линий, точек дорожки, барьеров, связей и комментариев — нет поиска и отбора'
  overflow-many: 'не применимо: длинные списки прокручиваются вместе с панелью, число записей — в заголовке раздела; раскладка не меняется'
  loading-refresh:
    panel:
      - layout:stack gap=sm:
          - layout:stack gap=xs:
              - ui:IconButton action=navigate:
                  - icon:arrow-left
                  - text:app.shell.back-to-list.aria
              - layout:row justify=between align=center gap=sm:
                  - text:karta.element.kind.caption
                  - layout:row align=center gap=2xs:
                      - ui:Button level=tertiary action=comment:
                          - icon:messages
                          - text:karta.element.comment.action
                      - ui:Menu:
                          - ui:Menu.Trigger:
                              - ui:IconButton:
                                  - icon:dots
                                  - text:karta.pravka-karty.sign-menu.tooltip
                          - ui:Menu.Content:
                              - ui:Menu.Item action=connect:
                                  - text:karta.pravka-karty.sign-connect.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.sign-move.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-up.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-down.action
                              - ui:Menu.Separator
                              - ui:Menu.Item action=remove:
                                  - text:karta.pravka-karty.sign-remove.action
              - layout:row align=start gap=sm:
                  - data:element-karty
                  - ui:Field:
                      - ui:Field.Label:
                          - text:karta.pravka-karty.point-name.label
                          - text:karta.pravka-karty.trigger-question.label
                          - text:karta.pravka-karty.event-name.label
                          - text:karta.pravka-karty.lane-name.label
                      - ui:Textarea value=data:element-karty
              - ui:Textarea value=data:dorozhka.note:
                  - text:karta.pravka-karty.lane-note.placeholder
              - layout:row justify=between align=center gap=sm:
                  - ui:Tooltip:
                      - ui:Tooltip.Trigger:
                          - ui:Button level=tertiary action=open:
                              - data:dorozhka.name
                      - ui:Tooltip.Content:
                          - text:karta.podrobnosti-elementa.open-lane.tooltip
                  - ui:Toolbar:
                      - ui:IconButton action=navigate:
                          - icon:route
                          - text:karta.podrobnosti-elementa.properties-jump.tooltip
          - layout:stack gap=2xs:
              - ui:Button level=tertiary action=navigate:
                  - data:nakhodka.severity
                  - data:nakhodka.title
              - ui:Button level=tertiary action=navigate:
                  - data:metka.kind
                  - data:metka.why
          - ui:ScrollArea:
              - layout:stack:
                  - ui:Spinner:
                      - text:karta.element.loading-refresh.status
                  - block:blok-pod-tochkoj
                  - block:podrobnosti-elementa
                  - block:svyazi-s-metodami
                  - block:metki
                  - ui:Accordion:
                      - ui:Accordion.Item:
                          - ui:Accordion.Trigger:
                              - text:karta.podrobnosti-elementa.findings.section-title
                          - ui:Accordion.Content:
                              - ui:Alert:
                                  - layout:row align=center gap=xs:
                                      - data:nakhodka.severity
                                      - data:nakhodka.audit
                                      - ui:Badge value=data:nakhodka.state
                                  - data:nakhodka.title
                                  - data:nakhodka.risk
                                  - data:nakhodka.suggestion
                                  - data:nakhodka.evidence
                              - data:nakhodka.decided
                              - ui:Link action=open:
                                  - text:karta.podrobnosti-elementa.to-findings.link
                              - ui:EmptyState:
                                  - text:karta.nakhodki-i-probely.empty-first-run.empty
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  saving:
    status:
      - ui:Spinner:
          - text:karta.element.writing.status
  error-action:
    status:
      - text:karta.element.not-written.status
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:layer:
              - ui:Alert:
                  - text:karta.element.error-action.inline-message
                  - layout:row gap=sm:
                      - ui:Button level=secondary:
                          - text:karta.element.write-retry.action
                      - ui:Button level=tertiary action=undo:
                          - text:karta.element.write-undo.action
              - block:stolknovenie-pravok
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=sm:
          - layout:stack gap=xs:
              - ui:IconButton action=navigate:
                  - icon:arrow-left
                  - text:app.shell.back-to-list.aria
              - layout:row justify=between align=center gap=sm:
                  - text:karta.element.kind.caption
                  - layout:row align=center gap=2xs:
                      - ui:Button level=tertiary action=comment:
                          - icon:messages
                          - text:karta.element.comment.action
                      - ui:Menu:
                          - ui:Menu.Trigger:
                              - ui:IconButton:
                                  - icon:dots
                                  - text:karta.pravka-karty.sign-menu.tooltip
                          - ui:Menu.Content:
                              - ui:Menu.Item action=connect:
                                  - text:karta.pravka-karty.sign-connect.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.sign-move.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-up.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-down.action
                              - ui:Menu.Separator
                              - ui:Menu.Item action=remove:
                                  - text:karta.pravka-karty.sign-remove.action
              - layout:row align=start gap=sm:
                  - data:element-karty
                  - ui:Field:
                      - ui:Field.Label:
                          - text:karta.pravka-karty.point-name.label
                          - text:karta.pravka-karty.trigger-question.label
                          - text:karta.pravka-karty.event-name.label
                          - text:karta.pravka-karty.lane-name.label
                      - ui:Textarea value=data:element-karty
              - ui:Textarea value=data:dorozhka.note:
                  - text:karta.pravka-karty.lane-note.placeholder
              - layout:row justify=between align=center gap=sm:
                  - ui:Tooltip:
                      - ui:Tooltip.Trigger:
                          - ui:Button level=tertiary action=open:
                              - data:dorozhka.name
                      - ui:Tooltip.Content:
                          - text:karta.podrobnosti-elementa.open-lane.tooltip
                  - ui:Toolbar:
                      - ui:IconButton action=navigate:
                          - icon:route
                          - text:karta.podrobnosti-elementa.properties-jump.tooltip
          - layout:stack gap=2xs:
              - ui:Button level=tertiary action=navigate:
                  - data:nakhodka.severity
                  - data:nakhodka.title
              - ui:Button level=tertiary action=navigate:
                  - data:metka.kind
                  - data:metka.why
          - ui:ScrollArea:
              - layout:stack:
                  - ui:Alert:
                      - text:karta.element.error-action-panel.inline-message
                      - ui:Button level=secondary:
                          - text:karta.element.panel-retry.action
                  - block:stolknovenie-pravok
                  - block:blok-pod-tochkoj
                  - block:podrobnosti-elementa
                  - block:svyazi-s-metodami
                  - block:metki
                  - ui:Accordion:
                      - ui:Accordion.Item:
                          - ui:Accordion.Trigger:
                              - text:karta.podrobnosti-elementa.findings.section-title
                          - ui:Accordion.Content:
                              - ui:Alert:
                                  - layout:row align=center gap=xs:
                                      - data:nakhodka.severity
                                      - data:nakhodka.audit
                                      - ui:Badge value=data:nakhodka.state
                                  - data:nakhodka.title
                                  - data:nakhodka.risk
                                  - data:nakhodka.suggestion
                                  - data:nakhodka.evidence
                              - data:nakhodka.decided
                              - ui:Link action=open:
                                  - text:karta.podrobnosti-elementa.to-findings.link
                              - ui:EmptyState:
                                  - text:karta.nakhodki-i-probely.empty-first-run.empty
                  - layout:stack gap=xs:
                      - ui:Alert:
                          - text:karta.element.comment-restore-failed.inline-message
                      - block:kommentarii-elementa
                  - block:istoriya-pravok
  locked:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:layer:
              - ui:Alert:
                  - text:karta.element.locked.inline-message
                  - ui:Link action=open:
                      - text:karta.element.locked-open.link
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=sm:
          - layout:stack gap=xs:
              - ui:IconButton action=navigate:
                  - icon:arrow-left
                  - text:app.shell.back-to-list.aria
              - layout:row justify=between align=center gap=sm:
                  - text:karta.element.kind.caption
                  - layout:row align=center gap=2xs:
                      - ui:Button level=tertiary action=comment:
                          - icon:messages
                          - text:karta.element.comment.action
                      - ui:Menu:
                          - ui:Menu.Trigger:
                              - ui:IconButton:
                                  - icon:dots
                                  - text:karta.pravka-karty.sign-menu.tooltip
                          - ui:Menu.Content:
                              - ui:Menu.Item action=connect:
                                  - text:karta.pravka-karty.sign-connect.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.sign-move.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-up.action
                              - ui:Menu.Item action=move:
                                  - text:karta.pravka-karty.lane-down.action
                              - ui:Menu.Separator
                              - ui:Menu.Item action=remove:
                                  - text:karta.pravka-karty.sign-remove.action
              - layout:row align=start gap=sm:
                  - data:element-karty
                  - ui:Field:
                      - ui:Field.Label:
                          - text:karta.pravka-karty.point-name.label
                          - text:karta.pravka-karty.trigger-question.label
                          - text:karta.pravka-karty.event-name.label
                          - text:karta.pravka-karty.lane-name.label
                      - ui:Textarea value=data:element-karty
              - ui:Textarea value=data:dorozhka.note:
                  - text:karta.pravka-karty.lane-note.placeholder
              - layout:row justify=between align=center gap=sm:
                  - ui:Tooltip:
                      - ui:Tooltip.Trigger:
                          - ui:Button level=tertiary action=open:
                              - data:dorozhka.name
                      - ui:Tooltip.Content:
                          - text:karta.podrobnosti-elementa.open-lane.tooltip
                  - ui:Toolbar:
                      - ui:IconButton action=navigate:
                          - icon:route
                          - text:karta.podrobnosti-elementa.properties-jump.tooltip
          - layout:stack gap=2xs:
              - ui:Button level=tertiary action=navigate:
                  - data:nakhodka.severity
                  - data:nakhodka.title
              - ui:Button level=tertiary action=navigate:
                  - data:metka.kind
                  - data:metka.why
          - ui:ScrollArea:
              - layout:stack:
                  - ui:Alert:
                      - text:karta.element.locked-panel.inline-message
                      - ui:Link action=open:
                          - text:karta.element.locked-panel-open.link
                  - block:blok-pod-tochkoj
                  - block:podrobnosti-elementa
                  - block:svyazi-s-metodami
                  - block:metki
                  - ui:Accordion:
                      - ui:Accordion.Item:
                          - ui:Accordion.Trigger:
                              - text:karta.podrobnosti-elementa.findings.section-title
                          - ui:Accordion.Content:
                              - ui:Alert:
                                  - layout:row align=center gap=xs:
                                      - data:nakhodka.severity
                                      - data:nakhodka.audit
                                      - ui:Badge value=data:nakhodka.state
                                  - data:nakhodka.title
                                  - data:nakhodka.risk
                                  - data:nakhodka.suggestion
                                  - data:nakhodka.evidence
                              - data:nakhodka.decided
                              - ui:Link action=open:
                                  - text:karta.podrobnosti-elementa.to-findings.link
                              - ui:EmptyState:
                                  - text:karta.nakhodki-i-probely.empty-first-run.empty
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  read-only:
    status: —
    canvas:
      - ui:Alert:
          - text:karta.element.read-only-stable.inline-message
          - ui:Link action=open:
              - text:karta.element.read-only-version.link
      - ui:Alert:
          - text:karta.element.read-only-archived.inline-message
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=sm:
          - layout:stack gap=xs:
              - ui:IconButton action=navigate:
                  - icon:arrow-left
                  - text:app.shell.back-to-list.aria
              - layout:row justify=between align=center gap=sm:
                  - text:karta.element.kind.caption
                  - layout:row align=center gap=2xs:
                      - ui:Button level=tertiary action=comment:
                          - icon:messages
                          - text:karta.element.comment.action
              - layout:row align=start gap=sm:
                  - data:element-karty
                  - ui:Field:
                      - ui:Field.Label:
                          - text:karta.pravka-karty.point-name.label
                          - text:karta.pravka-karty.trigger-question.label
                          - text:karta.pravka-karty.event-name.label
                          - text:karta.pravka-karty.lane-name.label
                      - ui:Textarea value=data:element-karty
              - ui:Textarea value=data:dorozhka.note:
                  - text:karta.pravka-karty.lane-note.placeholder
              - layout:row justify=between align=center gap=sm:
                  - ui:Tooltip:
                      - ui:Tooltip.Trigger:
                          - ui:Button level=tertiary action=open:
                              - data:dorozhka.name
                      - ui:Tooltip.Content:
                          - text:karta.podrobnosti-elementa.open-lane.tooltip
                  - ui:Toolbar:
                      - ui:IconButton action=navigate:
                          - icon:route
                          - text:karta.podrobnosti-elementa.properties-jump.tooltip
          - layout:stack gap=2xs:
              - ui:Button level=tertiary action=navigate:
                  - data:nakhodka.severity
                  - data:nakhodka.title
              - ui:Button level=tertiary action=navigate:
                  - data:metka.kind
                  - data:metka.why
          - ui:ScrollArea:
              - layout:stack:
                  - block:blok-pod-tochkoj
                  - block:podrobnosti-elementa
                  - block:svyazi-s-metodami
                  - block:metki
                  - ui:Accordion:
                      - ui:Accordion.Item:
                          - ui:Accordion.Trigger:
                              - text:karta.podrobnosti-elementa.findings.section-title
                          - ui:Accordion.Content:
                              - ui:Alert:
                                  - layout:row align=center gap=xs:
                                      - data:nakhodka.severity
                                      - data:nakhodka.audit
                                      - ui:Badge value=data:nakhodka.state
                                  - data:nakhodka.title
                                  - data:nakhodka.risk
                                  - data:nakhodka.suggestion
                                  - data:nakhodka.evidence
                              - data:nakhodka.decided
                              - ui:Link action=open:
                                  - text:karta.podrobnosti-elementa.to-findings.link
                              - ui:EmptyState:
                                  - text:karta.nakhodki-i-probely.empty-first-run.empty
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  stale:
    canvas:
      - ui:Banner:
          - text:karta.element.stale.banner
          - ui:Button level=tertiary:
              - text:karta.element.stale-retry.action
      - ui:Alert:
          - text:karta.element.files-changed.inline-message
          - ui:Link action=open:
              - text:karta.element.files-changed-version.link
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  success:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Toast:
              - text:karta.element.element-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.element-removed-undo.action
          - ui:Toast:
              - text:karta.element.link-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.link-removed-undo.action
          - ui:Toast:
              - text:karta.element.comment-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.comment-removed-undo.action
          - ui:Toast:
              - text:karta.element.collision-kept.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.collision-kept-undo.action
          - ui:Toast:
              - text:karta.element.mark-added.toast
          - ui:Toast:
              - text:karta.element.mark-removed.toast
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  no-permission: 'не применимо: пользователь кабинета один, права полные, ролей нет (vision, Constraints; форма РИ-7.Р4)'
```

## Доступность

- Панель элемента — немодальная: фокус не захватывается. При открытии фокус переходит на имя элемента в шапке панели;
  Esc — один шаг на нажатие, изнутри наружу: меню, поле, строка списка, панель, выбор (конвенция `map.md`); после
  последнего шага фокус — на знаке (ux 08/02 §8.12).
- «Скрыть панель» справа вверху прячет панель и не снимает выбор; та же кнопка на том же месте возвращает панель,
  фокус — на имя элемента.
- Заголовки разделов — кнопки с `aria-expanded`; переход из шапки открывает раздел и ставит в него фокус.
  «К комментариям» открывает «Комментарии» и ставит фокус в поле комментария.
- Знаки не перетаскивают: «Соединить» и «Перенести» в «Ещё» и в меню знака (правая кнопка, Shift+F10), второй узел и
  место выбирают нажатием или стрелками и Enter (экран `holst`, раздел «Доступность»).
- Ширину панели меняют и с клавиатуры: край панели — остановка Tab, стрелки меняют ширину, имя для чтеца называет её.
