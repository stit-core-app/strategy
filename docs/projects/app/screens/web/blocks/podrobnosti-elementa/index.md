---
slug: podrobnosti-elementa
name: 'Подробности элемента'
description: 'Разделы «Линии», «Свойства» и «Точки» панели элемента: линии знака, поля по виду элемента, точки дорожки по этапам; паспорт карты'
ui-group: podrobnosti-elementa
ui-blocks:
  - podrobnosti-elementa-info
data:
  point: data:tochka
  trigger: data:trigger
  event: data:sobytie
  link: data:liniya
  lane: data:dorozhka
  corridor: data:koridor
  passport: data:karta
  source: data:material-zakazchika
source: screen
form:
  - field: data:karta.name
    control: TextInput
    required: true
    format: —
    validation: 'название процесса не пустое; проверка при уходе из поля'
    error: text:karta.podrobnosti-elementa.passport-name.error
    default: 'название, с которым карту завели'
    autocomplete: 'нет: название процесса'
  - field: data:karta.purpose
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.podrobnosti-elementa.passport-limit.error
    default: 'нет: цель картирования называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.system
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.podrobnosti-elementa.passport-limit.error
    default: 'нет: целевую систему называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.position
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.podrobnosti-elementa.passport-limit.error
    default: 'нет: позицию называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.perspective
    control: RadioGroup
    required: —
    format: —
    validation: 'одна из трёх; применяется при выборе'
    error: —
    default: 'нет: перспектива — решение аналитика, без предвыбора'
    autocomplete: 'нет: выбор из трёх'
  - field: data:karta.boundary-start
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.podrobnosti-elementa.passport-limit.error
    default: 'нет: начало процесса называют люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.boundary-end
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.podrobnosti-elementa.passport-limit.error
    default: 'нет: конец процесса называют люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.context
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.podrobnosti-elementa.passport-limit.error
    default: 'нет: контекст создания пишет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.authors
    control: TagInput
    required: —
    format: 'автор на тег'
    validation: '—'
    error: —
    default: 'нет: авторов называет аналитик'
    autocomplete: 'нет: имена людей, а не данные того, кто вводит'
  - field: data:karta.pair
    control: Combobox
    required: —
    format: —
    validation: 'карта этого проекта другой модальности; применяется при выборе'
    error: —
    default: 'пара, с которой карту завели'
    autocomplete: 'нет: выбор из карт проекта'
  - field: data:karta.legend
    control: Textarea
    required: —
    format: 'свой знак и его смысл — строкой'
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.podrobnosti-elementa.passport-limit.error
    default: 'нет: свои знаки заводит аналитик'
    autocomplete: 'нет: свободный текст'
collection:
  task: act
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [element]
status: draft
---

# podrobnosti-elementa

Разделы «Линии», «Свойства» и «Точки» панели элемента (форма `РИ-11.Р2`), как в демо принятого макета. «Линии» — у
точки, триггера и события, «Точки» — у дорожки, «Свойства» — у всех видов. Шапка панели и «Находки проверки» стоят на
экране `element`, остальные разделы — свои блоки; что как выглядит в разделах «Линии» и «Точки» — там же.

**Поля правятся на месте.** Короткое поле — строкой «подпись слева, поле справа», длинный текст — на всю ширину, поле
растёт с ним. Enter или уход из поля записывают, Esc возвращает прежнее; обязательное пустое поле — ошибка при уходе.
Зависимое поле видно, только когда записано то, от чего оно зависит. Пустые поля — одной строкой «Не заполнено» в
конце раздела: плашка с «+» открывает поле («Заполнить: …»), у переключателя — включает его («Включить: …»). Пустой
выбор — «Не указано». Карта только для чтения — подпись и значение текстом, без рамок; пустых полей там нет.

| вид | поля по порядку | зависимые |
|---|---|---|
| ключевая точка | дорожка, ряд, «Ещё участвуют», основание (решение, изменение, контакт), вне контроля, опциональная, в разработке, граница (начало, продолжение), уточнение | «Почему вне контроля» — у точки вне контроля, «Когда бывает» — у опциональной; ряд и «Ещё участвуют» — текстом, когда есть |
| триггер | дорожка, ряд, уточнение; таблица решений — только чтение, её правит агент; свои разделы файла | ряд — когда есть |
| событие | назначение (старт, веха, управляющее, зарубка, внешний сигнал), дорожка, ряд, уточнение; свои разделы файла | «Точка вехи» — у вехи; «Система-источник» и «Код сигнала» — у внешнего сигнала |
| линия | откуда, куда, вид линии (линия тока, взаимодействие), канал, подпись линии | «Направление» — у взаимодействия; «Штриховая» и «Возврат» — у линии тока; задержка — сколько и почему — у взаимодействия или когда записана |
| дорожка | актор или агент с подсказкой, человек или машина, внешний участник, ряды | — |
| коридор | событие внутри коридора, начало — событие, конец — событие с подсказкой «Без конца коридор открыт», уточнение | событий нет — «Других событий на карте нет — сначала добавьте событие» |

Подписи — `karta.pravka-karty.<поле>.label`, ряд и «Ещё участвуют» — `karta.podrobnosti-elementa.row.label` и
`joint.label`, ошибки — `karta.pravka-karty.<поле>.error`. Значения выбора — слова закрытых списков схемы карты.
Откуда и куда у линии — знаки концов с именем и номером: нажатие открывает знак. Изменили дорожку знака — знак
переезжает на ближайшее свободное место в своём столбце. Ниже свойств точки — ссылка на вложенную карту и откуда факт:
материал заказчика, что это, вид, чей, когда создан, место внутри и ссылка на него; материал здесь только читают.

Описание карты — вид панели справа (блок `karta-processa`): название, статус, версия и поля паспорта текстом. Поля
паспорта ниже — правка паспорта (форма `РИ-12.Р7`): название процесса, цель, целевая система, позиция, перспектива,
граница, контекст создания, авторы, пара и свои знаки (форма `РИ-18.Р1`). В макете правки паспорта нет, её место —
открытый вопрос в заметке экранов.

```yaml
tree:
  block-body:
    - ui:Accordion:
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.podrobnosti-elementa.lines.section-title
            - ui:Accordion.Content:
                - layout:stack gap=sm:
                    - text:karta.podrobnosti-elementa.lines-from.label
                    - text:karta.podrobnosti-elementa.lines-to.label
                    - text:karta.podrobnosti-elementa.lines-contact.label
                    - ui:List items=data:liniya:
                        - ui:List.Item:
                            - ui:Button level=tertiary action=open:
                                - data:liniya.type
                                - data:element-karty
                                - data:liniya.label
                                - data:liniya.channel
                                - data:liniya.delay-time
                    - ui:EmptyState:
                        - text:karta.podrobnosti-elementa.no-lines.empty
                    - ui:EmptyState:
                        - text:karta.podrobnosti-elementa.no-lines-read.empty
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.podrobnosti-elementa.properties.section-title
            - ui:Accordion.Content:
                - layout:stack gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.point-lane.label
                        - ui:Select value=data:tochka.lane
                        - ui:Field.Error:
                            - text:karta.pravka-karty.point-lane.error
                    - ui:DescriptionList:
                        - ui:DescriptionList.Term:
                            - text:karta.podrobnosti-elementa.row.label
                        - ui:DescriptionList.Details:
                            - data:tochka.row
                        - ui:DescriptionList.Term:
                            - text:karta.podrobnosti-elementa.joint.label
                        - ui:DescriptionList.Details:
                            - data:tochka.joint
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.point-basis.label
                        - ui:Select value=data:tochka.basis:
                            - ui:Select.Option:
                                - text:karta.pravka-karty.not-set.label
                    - ui:Switch value=data:tochka.control:
                        - text:karta.pravka-karty.point-control.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.point-control-reason.label
                        - ui:Textarea value=data:tochka.control-reason
                    - ui:Switch value=data:tochka.optional:
                        - text:karta.pravka-karty.point-optional.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.point-condition.label
                        - ui:Textarea value=data:tochka.condition
                    - ui:Switch value=data:tochka.wip:
                        - text:karta.pravka-karty.point-wip.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.point-edge.label
                        - ui:Select value=data:tochka.edge:
                            - ui:Select.Option:
                                - text:karta.pravka-karty.not-set.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.point-note.label
                        - ui:Textarea value=data:tochka.note
                    - layout:stack gap=xs:
                        - text:karta.podrobnosti-elementa.nested-map.section-title
                        - ui:Link action=open:
                            - data:tochka.map
                    - layout:stack gap=xs:
                        - text:karta.podrobnosti-elementa.source.section-title
                        - ui:DescriptionList items=data:material-zakazchika
                        - ui:Link:
                            - data:material-zakazchika.uri
                - layout:stack gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.trigger-lane.label
                        - ui:Select value=data:trigger.lane
                    - ui:DescriptionList:
                        - ui:DescriptionList.Term:
                            - text:karta.podrobnosti-elementa.row.label
                        - ui:DescriptionList.Details:
                            - data:trigger.row
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.trigger-note.label
                        - ui:Textarea value=data:trigger.note
                    - layout:stack gap=xs:
                        - text:karta.blok-pod-tochkoj.table.label
                        - data:trigger.table-columns
                        - ui:List items=data:trigger.table-rows:
                            - ui:List.Item:
                                - data:trigger.table-rows
                - layout:stack gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.event-role.label
                        - ui:Select value=data:sobytie.role:
                            - ui:Select.Option:
                                - text:karta.pravka-karty.not-set.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.event-lane.label
                        - ui:Select value=data:sobytie.lane
                    - ui:DescriptionList:
                        - ui:DescriptionList.Term:
                            - text:karta.podrobnosti-elementa.row.label
                        - ui:DescriptionList.Details:
                            - data:sobytie.row
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.event-attach.label
                        - ui:Select value=data:sobytie.attach
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.event-source.label
                        - ui:TextInput value=data:sobytie.source
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.event-code.label
                        - ui:TextInput value=data:sobytie.code
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.event-note.label
                        - ui:Textarea value=data:sobytie.note
                - layout:stack gap=sm:
                    - ui:DescriptionList:
                        - ui:DescriptionList.Term:
                            - text:karta.podrobnosti-elementa.lines-from.label
                        - ui:DescriptionList.Details:
                            - ui:Button level=tertiary action=open:
                                - data:liniya.from
                        - ui:DescriptionList.Term:
                            - text:karta.podrobnosti-elementa.lines-to.label
                        - ui:DescriptionList.Details:
                            - ui:Button level=tertiary action=open:
                                - data:liniya.to
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.link-type.label
                        - ui:SegmentedControl value=data:liniya.type
                        - ui:Field.Error:
                            - text:karta.pravka-karty.link-type.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.link-direction.label
                        - ui:SegmentedControl value=data:liniya.direction
                    - ui:Switch value=data:liniya.gap:
                        - text:karta.pravka-karty.link-gap.label
                    - ui:Switch value=data:liniya.back:
                        - text:karta.pravka-karty.link-back.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.link-channel.label
                        - ui:Select value=data:liniya.channel:
                            - ui:Select.Option:
                                - text:karta.pravka-karty.not-set.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.link-label.label
                        - ui:Textarea value=data:liniya.label
                        - ui:Field.Error:
                            - text:karta.pravka-karty.link-label.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.link-delay-time.label
                        - ui:TextInput value=data:liniya.delay-time
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.link-delay-reason.label
                        - ui:Textarea value=data:liniya.delay-reason
                - layout:stack gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.lane-kind.label
                        - ui:SegmentedControl value=data:dorozhka.kind
                        - ui:Field.Hint:
                            - text:karta.pravka-karty.lane-kind.hint
                        - ui:Field.Error:
                            - text:karta.pravka-karty.lane-kind.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.lane-form.label
                        - ui:SegmentedControl value=data:dorozhka.form
                    - ui:Switch value=data:dorozhka.external:
                        - text:karta.pravka-karty.lane-external.label
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.lane-rows.label
                        - ui:TagInput value=data:dorozhka.rows
                        - ui:Field.Hint:
                            - text:karta.pravka-karty.lane-rows.hint
                - layout:stack gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.corridor-event.label
                        - ui:Select value=data:koridor.event
                        - ui:Field.Error:
                            - text:karta.pravka-karty.corridor-event.error
                    - ui:EmptyState:
                        - text:karta.pravka-karty.corridor-event.empty
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.corridor-from.label
                        - ui:Select value=data:koridor.from
                        - ui:Field.Error:
                            - text:karta.pravka-karty.corridor-from.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.corridor-to.label
                        - ui:Select value=data:koridor.to:
                            - ui:Select.Option:
                                - text:karta.pravka-karty.not-set.label
                        - ui:Field.Hint:
                            - text:karta.pravka-karty.corridor-to.hint
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.pravka-karty.corridor-note.label
                        - ui:Textarea value=data:koridor.note
                - layout:row wrap=true align=center gap=xs:
                    - text:karta.podrobnosti-elementa.not-filled.caption
                    - ui:Tooltip:
                        - ui:Tooltip.Trigger:
                            - ui:Button level=tertiary action=add:
                                - icon:plus
                                - data:element-karty
                        - ui:Tooltip.Content:
                            - text:karta.podrobnosti-elementa.fill.tooltip
                            - text:karta.podrobnosti-elementa.switch-on.tooltip
                - layout:stack gap=sm:
                    - layout:stack gap=md:
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-name.label
                            - ui:TextInput value=data:karta.name
                            - ui:Field.Error:
                                - text:karta.podrobnosti-elementa.passport-name.error
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-purpose.label
                            - ui:Textarea value=data:karta.purpose
                            - ui:Field.Error:
                                - text:karta.podrobnosti-elementa.passport-limit.error
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-system.label
                            - ui:TextInput value=data:karta.system
                            - ui:Field.Hint:
                                - text:karta.podrobnosti-elementa.passport-system.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-position.label
                            - ui:TextInput value=data:karta.position
                            - ui:Field.Hint:
                                - text:karta.podrobnosti-elementa.passport-position.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-perspective.label
                            - ui:RadioGroup value=data:karta.perspective
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-start.label
                            - ui:TextInput value=data:karta.boundary-start
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-end.label
                            - ui:TextInput value=data:karta.boundary-end
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-context.label
                            - ui:Textarea value=data:karta.context
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-authors.label
                            - ui:TagInput value=data:karta.authors
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-pair.label
                            - ui:Combobox value=data:karta.pair
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.passport-legend.label
                            - ui:Textarea value=data:karta.legend
                            - ui:Field.Hint:
                                - text:karta.podrobnosti-elementa.passport-legend.hint
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.podrobnosti-elementa.lane-points.section-title
            - ui:Accordion.Content:
                - layout:stack gap=sm:
                    - ui:List items=data:etap:
                        - ui:List.Item:
                            - data:etap.name
                            - ui:List items=data:tochka:
                                - ui:List.Item:
                                    - ui:Button level=tertiary action=open:
                                        - data:tochka.name
                                        - data:tochka.number
                                        - data:tochka.barriers
                    - text:karta.podrobnosti-elementa.lines-contact.label
                    - ui:List items=data:liniya:
                        - ui:List.Item:
                            - data:liniya.from
                            - data:liniya.to
                            - data:liniya.channel
```
