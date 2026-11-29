---
slug: pravka-karty
name: 'Правка карты'
description: 'Правка карты руками: добавить, соединить, перенести и удалить элемент с отменой, имя и свойства у знака, меню знака'
ui-group: pravka-karty
ui-blocks:
  - popravka-vvod
  - dobavit-element-komanda
  - polya-elementa-vvod
  - soedinit-komanda
  - perenesti-komanda
  - udalit-element-komanda
  - otmenit-komanda
  - popravka-posle-vstrechi-vvod
data:
  point: data:tochka
  lane: data:dorozhka
  link: data:liniya
  event: data:sobytie
  barrier: data:barer
  zone: data:seraya-zona
source: screen
form:
  - field: data:tochka.name
    control: TextInput
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля — пустое имя не сохраняется, на знаке остаётся прежнее'
    error: text:karta.pravka-karty.point-name.error
    default: 'нет: точку называет аналитик со слов людей процесса'
    autocomplete: 'нет: имя элемента карты'
  - field: data:tochka.lane
    control: Select
    required: —
    format: —
    validation: 'дорожка этой карты; применяется при выборе — точка уходит на дорожку вместе с линиями'
    error: text:karta.pravka-karty.point-lane.error
    default: 'дорожка, на которой точку добавили'
    autocomplete: 'нет: выбор из дорожек карты'
  - field: data:tochka.control
    control: Switch
    required: —
    format: —
    validation: '—'
    error: —
    default: 'выключено: точка в контроле участника, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:tochka.optional
    control: Switch
    required: —
    format: —
    validation: '—'
    error: —
    default: 'выключено: точка обязательная, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:dorozhka.name
    control: TextInput
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.lane-name.error
    default: 'нет: роль участника называют люди процесса'
    autocomplete: 'нет: имя элемента карты'
  - field: data:dorozhka.kind
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из двух; новая дорожка сохраняется, когда названы роль и вид'
    error: text:karta.pravka-karty.lane-kind.error
    default: 'нет: актор или агент — фактический вопрос, без предвыбора'
    autocomplete: 'нет: выбор из двух'
  - field: data:dorozhka.form
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из двух; применяется при выборе'
    error: —
    default: 'человек — значение по умолчанию схемы карты (xpm-deep-dive, map.schema.json)'
    autocomplete: 'нет: выбор из двух'
  - field: data:dorozhka.external
    control: Switch
    required: —
    format: —
    validation: '—'
    error: —
    default: 'выключено: участник внутренний, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:liniya.type
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из двух; взаимодействие — только между точками разных дорожек; проверка при выборе'
    error: text:karta.pravka-karty.link-type.error
    default: 'линия тока, если узлы на одной дорожке; взаимодействие, если на разных'
    autocomplete: 'нет: выбор из двух'
  - field: data:liniya.label
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.link-label.error
    default: 'нет: подпись линии необязательна'
    autocomplete: 'нет: свободный текст'
  - field: data:liniya.gap
    control: Switch
    required: —
    format: —
    validation: '—'
    error: —
    default: 'выключено: переход обеспечен, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:sobytie.name
    control: TextInput
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.event-name.error
    default: 'нет: что произошло, называют люди процесса'
    autocomplete: 'нет: имя элемента карты'
  - field: data:sobytie.role
    control: Select
    required: —
    format: —
    validation: 'одно назначение из пяти; новое событие сохраняется, когда названы событие и назначение'
    error: text:karta.pravka-karty.event-role.error
    default: 'нет: назначение события — фактический вопрос, без предвыбора'
    autocomplete: 'нет: выбор из пяти'
  - field: data:barer.text
    control: Textarea
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.barrier-text.error
    default: 'нет: что мешает, говорит участник процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:seraya-zona.note
    control: Textarea
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.zone-note.error
    default: 'нет: что неясно, называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:seraya-zona.kind
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из двух; применяется при выборе'
    error: —
    default: 'серая зона: понимание мутное; белое пятно — когда понимания нет совсем'
    autocomplete: 'нет: выбор из двух'
  - field: data:seraya-zona.span
    control: TextInput
    required: —
    format: 'номер первой и последней точки участка через «–»'
    validation: 'обе точки есть на карте, первая не правее второй; проверка при уходе из поля'
    error: text:karta.pravka-karty.zone-span.error
    default: 'выделенный на полотне участок'
    autocomplete: 'нет: номера точек карты'
  # вопрос и дорожка триггера, имя этапа и точка, с которой он начинается, — объекты «Триггер» и «Этап» есть в
  # глоссарии, а объектов оперирования под них в карте interface нет: поля — после /interface-deep-dive xpm-app web
used-by-screens: [holst, element]
status: draft
---

# pravka-karty

Правка карты руками — та же работа, что агент делает со слов людей процесса (формы `РИ-12.Р1`, `РИ-8.Р2`,
`РИ-27.Р2`): поправку участника на встрече и после неё аналитик вносит теми же инструментами. Панель инструментов
плавает над полотном рядом с панелью вида: «Добавить» — меню видов элемента, «Соединить», «Перенести», «Удалить»,
«Отменить». Те же действия над выбранным знаком — в его меню: оно открывается кнопкой «Ещё» у знака, правой
кнопкой мыши или Shift+F10, и набор пунктов один при любом способе (ux 04/10 §2.3). У дорожки в меню есть «Перенести
выше» и «Перенести ниже».

**Новый элемент.** Узел встаёт на дорожку выбранного знака, в следующий столбец; ничего не выбрано — место показывают
нажатием на полотне или стрелками и Enter. Барьер добавляют к выбранной точке, этап начинается с неё, серая зона
занимает выбранный участок. Без выбора пункт недоступен, а причина стоит рядом с ним. У нового элемента сразу открыто
поле имени; Esc с пустым именем убирает элемент.

**Имя и свойства.** Имя правят на самом знаке, рядом с ним — то, без чего элемент не сохранить: у дорожки — актор или
агент, у события — назначение, у серой зоны — участок. Остальные свойства — в поповере «Свойства элемента»: у каждого
есть начальное значение, поэтому обязательных полей в поповере нет (ux 04/07 §4.2). У точки там дорожка, «вне
контроля» и «опциональная», у дорожки — человек или машина и внешний участник, у линии — вид, подпись и разрыв, у
серой зоны — вид. Дерево перечисляет поля всех видов; на экране — поля одного выбранного элемента.

Правка видна на карте сразу и сразу видна агенту (форма `РИ-12.Р5`), сохраняется по ходу работы: состояния `saving` и
`error-action` — у экранов. Элемент с неразобранной правкой агента правят только через разбор — состояние `locked`.

**Без перетаскивания.** «Соединить» и «Перенести» работают нажатиями: второй узел выбирают нажатием или стрелками и
Enter, дорожку и столбец — так же (WCAG 2.5.7, клавиатурный контракт знаков — `design/system.yaml`). «Удалить» уносит
элемент вместе с его линиями; вернуть его можно кнопкой «Отменить» — на панели или в уведомлении (форма `РИ-12.Р4`).

```yaml
tree:
  block-header:
    - ui:Toolbar:
        - ui:Menu:
            - ui:Menu.Trigger:
                - ui:Button level=primary action=add:
                    - icon:plus
                    - text:karta.pravka-karty.add.action
            - ui:Menu.Content:
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-lane.action
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-point.action
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-trigger.action
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-event.action
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-barrier.action
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-stage.action
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-zone.action
        - ui:IconButton action=connect:
            - icon:line
            - text:karta.pravka-karty.connect.tooltip
        - ui:IconButton action=move:
            - icon:arrows-move
            - text:karta.pravka-karty.move.tooltip
        - ui:IconButton action=remove:
            - icon:trash
            - text:karta.pravka-karty.remove.tooltip
        - ui:IconButton:
            - icon:arrow-back-up
            - text:karta.pravka-karty.undo.tooltip
  block-body:
    - layout:layer:
        - layout:stack gap=xs:
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.point-name.label
                - ui:TextInput value=data:tochka.name
                - ui:Field.Error:
                    - text:karta.pravka-karty.point-name.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.lane-name.label
                - ui:TextInput value=data:dorozhka.name
                - ui:Field.Error:
                    - text:karta.pravka-karty.lane-name.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.lane-kind.label
                - ui:RadioGroup value=data:dorozhka.kind
                - ui:Field.Error:
                    - text:karta.pravka-karty.lane-kind.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.event-name.label
                - ui:TextInput value=data:sobytie.name
                - ui:Field.Error:
                    - text:karta.pravka-karty.event-name.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.event-role.label
                - ui:Select value=data:sobytie.role
                - ui:Field.Error:
                    - text:karta.pravka-karty.event-role.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.barrier-text.label
                - ui:Textarea value=data:barer.text
                - ui:Field.Error:
                    - text:karta.pravka-karty.barrier-text.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.zone-note.label
                - ui:Textarea value=data:seraya-zona.note
                - ui:Field.Error:
                    - text:karta.pravka-karty.zone-note.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.zone-span.label
                - ui:TextInput value=data:seraya-zona.span
                - ui:Field.Hint:
                    - text:karta.pravka-karty.zone-span.hint
                - ui:Field.Error:
                    - text:karta.pravka-karty.zone-span.error
        - ui:Popover:
            - ui:Popover.Trigger:
                - ui:IconButton:
                    - icon:adjustments
                    - text:karta.pravka-karty.properties.tooltip
            - ui:Popover.Content:
                - layout:stack gap=md:
                    - layout:stack gap=sm:
                        - text:karta.pravka-karty.point-properties.section-title
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.pravka-karty.point-lane.label
                            - ui:Select value=data:tochka.lane
                            - ui:Field.Error:
                                - text:karta.pravka-karty.point-lane.error
                        - ui:Switch value=data:tochka.control:
                            - text:karta.pravka-karty.point-control.label
                        - ui:Switch value=data:tochka.optional:
                            - text:karta.pravka-karty.point-optional.label
                    - layout:stack gap=sm:
                        - text:karta.pravka-karty.lane-properties.section-title
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.pravka-karty.lane-form.label
                            - ui:RadioGroup value=data:dorozhka.form
                        - ui:Switch value=data:dorozhka.external:
                            - text:karta.pravka-karty.lane-external.label
                    - layout:stack gap=sm:
                        - text:karta.pravka-karty.link-properties.section-title
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.pravka-karty.link-type.label
                            - ui:RadioGroup value=data:liniya.type
                            - ui:Field.Error:
                                - text:karta.pravka-karty.link-type.error
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.pravka-karty.link-label.label
                            - ui:TextInput value=data:liniya.label
                            - ui:Field.Error:
                                - text:karta.pravka-karty.link-label.error
                        - ui:Switch value=data:liniya.gap:
                            - text:karta.pravka-karty.link-gap.label
                    - layout:stack gap=sm:
                        - text:karta.pravka-karty.zone-properties.section-title
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.pravka-karty.zone-kind.label
                            - ui:RadioGroup value=data:seraya-zona.kind
        - ui:Menu:
            - ui:Menu.Trigger:
                - ui:IconButton:
                    - icon:dots
                    - text:karta.pravka-karty.sign-menu.tooltip
            - ui:Menu.Content:
                - ui:Menu.Item action=edit:
                    - text:karta.pravka-karty.sign-edit.action
                - ui:Menu.Item action=connect:
                    - text:karta.pravka-karty.sign-connect.action
                - ui:Menu.Item action=move:
                    - text:karta.pravka-karty.sign-move.action
                - ui:Menu.Item action=move:
                    - text:karta.pravka-karty.lane-up.action
                - ui:Menu.Item action=move:
                    - text:karta.pravka-karty.lane-down.action
                - ui:Menu.Item action=comment:
                    - text:karta.pravka-karty.sign-comment.action
                - ui:Menu.Separator
                - ui:Menu.Item action=remove:
                    - text:karta.pravka-karty.sign-remove.action
```
