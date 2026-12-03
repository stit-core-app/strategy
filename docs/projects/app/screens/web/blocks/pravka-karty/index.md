---
slug: pravka-karty
name: 'Правка карты'
description: 'Правка карты руками: добавить, соединить, перенести и удалить элемент с отменой, поля у знака, свойства и меню знака'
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
  trigger: data:trigger
  stage: data:etap
  corridor: data:koridor
source: screen
form:
  - field: data:tochka.name
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля — пустое имя не записывается, на знаке остаётся прежнее'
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
  - field: data:tochka.basis
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из трёх; применяется при выборе'
    error: —
    default: 'нет: основание точки — решение, изменение или контакт — называют люди процесса'
    autocomplete: 'нет: выбор из трёх'
  - field: data:tochka.control
    control: Switch
    required: —
    format: —
    validation: —
    error: —
    default: 'выключено: точка в контроле участника, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:tochka.control-reason
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: почему вне контроля, говорят люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:tochka.optional
    control: Switch
    required: —
    format: —
    validation: —
    error: —
    default: 'выключено: точка обязательная, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:tochka.condition
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: когда бывает опциональная точка, говорят люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:tochka.wip
    control: Switch
    required: —
    format: —
    validation: —
    error: —
    default: 'выключено: точка не в разработке, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:tochka.edge
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из двух или ничего; применяется при выборе'
    error: —
    default: 'нет: граница карты — решение аналитика'
    autocomplete: 'нет: выбор из двух'
  - field: data:tochka.note
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: уточнение под именем пишет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:dorozhka.name
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.lane-name.error
    default: 'нет: роль участника называют люди процесса'
    autocomplete: 'нет: имя элемента карты'
  - field: data:dorozhka.kind
    control: RadioGroup
    required: true
    format: —
    validation: 'одно из двух; новая дорожка записывается, когда названы роль и вид'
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
    validation: —
    error: —
    default: 'выключено: участник внутренний, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:dorozhka.rows
    control: TagInput
    required: —
    format: 'ряд на тег: имя ряда — ветки или канала'
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: без рядов дорожка — один ряд'
    autocomplete: 'нет: свободный текст'
  - field: data:dorozhka.note
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: уточнение пишет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:sobytie.name
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.event-name.error
    default: 'нет: что произошло, называют люди процесса'
    autocomplete: 'нет: имя элемента карты'
  - field: data:sobytie.role
    control: Select
    required: —
    format: —
    validation: 'одно назначение из пяти или ничего; применяется при выборе'
    error: —
    default: 'нет: назначение события — фактический вопрос, без предвыбора'
    autocomplete: 'нет: выбор из пяти'
  - field: data:sobytie.lane
    control: Select
    required: —
    format: —
    validation: 'дорожка этой карты; применяется при выборе'
    error: —
    default: 'дорожка, на которой событие добавили'
    autocomplete: 'нет: выбор из дорожек карты'
  - field: data:sobytie.attach
    control: Select
    required: —
    format: —
    validation: 'точка этой карты; применяется при выборе, есть у вехи'
    error: —
    default: 'нет: точку вехи выбирает аналитик'
    autocomplete: 'нет: выбор из точек карты'
  - field: data:sobytie.source
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: систему-источник внешнего сигнала называют люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:sobytie.code
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: код статуса называет система-источник'
    autocomplete: 'нет: свободный текст'
  - field: data:sobytie.note
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: уточнение пишет аналитик'
    autocomplete: 'нет: свободный текст'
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
    validation: —
    error: —
    default: 'выключено: переход обеспечен — линия сплошная, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:liniya.back
    control: Switch
    required: —
    format: —
    validation: —
    error: —
    default: 'выключено: линия идёт вперёд, пока не сказано иное'
    autocomplete: 'нет: переключатель'
  - field: data:liniya.direction
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из двух; есть у взаимодействия; применяется при выборе'
    error: —
    default: 'направленное — значение по умолчанию схемы карты'
    autocomplete: 'нет: выбор из двух'
  - field: data:liniya.channel
    control: Select
    required: —
    format: —
    validation: 'канал этой карты; применяется при выборе'
    error: —
    default: 'нет: канал называют люди процесса'
    autocomplete: 'нет: выбор из каналов карты'
  - field: data:liniya.delay-time
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: сколько длится задержка, говорят люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:liniya.delay-reason
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: почему задержка, говорят люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:trigger.question
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.trigger-question.error
    default: 'нет: вопрос триггера называют люди процесса'
    autocomplete: 'нет: имя элемента карты'
  - field: data:trigger.lane
    control: Select
    required: —
    format: —
    validation: 'дорожка этой карты; применяется при выборе'
    error: —
    default: 'дорожка, на которой триггер добавили'
    autocomplete: 'нет: выбор из дорожек карты'
  - field: data:trigger.note
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: уточнение пишет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:etap.name
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.stage-name.error
    default: 'нет: этап называют люди процесса'
    autocomplete: 'нет: имя элемента карты'
  - field: data:etap.from
    control: Select
    required: —
    format: —
    validation: 'точка, триггер или событие этой карты; применяется при выборе'
    error: text:karta.pravka-karty.stage-from.error
    default: 'узел, выбранный при добавлении этапа'
    autocomplete: 'нет: выбор из узлов карты'
  - field: data:koridor.event
    control: Select
    required: true
    format: —
    validation: 'событие этой карты, кроме начала и конца коридора; проверка при уходе из поля'
    error: text:karta.pravka-karty.corridor-event.error
    default: 'нет: событие внутри коридора выбирает человек'
    autocomplete: 'нет: выбор из событий карты'
  - field: data:koridor.from
    control: Select
    required: true
    format: —
    validation: 'событие этой карты, кроме события внутри; если начало не левее конца, конец очищается той же правкой; применяется при выборе'
    error: text:karta.pravka-karty.corridor-from.error
    default: 'событие, выбранное при добавлении коридора'
    autocomplete: 'нет: выбор из событий карты'
  - field: data:koridor.to
    control: Select
    required: —
    format: —
    validation: 'событие этой карты правее начала, кроме события внутри, или ничего — тогда коридор открыт; применяется при выборе'
    error: —
    default: 'нет: без конца коридор открыт'
    autocomplete: 'нет: выбор из событий карты'
  - field: data:koridor.note
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
    default: 'нет: уточнение пишет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:barer.text
    control: Textarea
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.pravka-karty.barrier-text.error
    default: 'нет: что мешает, говорит участник процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:seraya-zona.span
    control: Button
    required: true
    format: 'от первой до последней точки участка — по именам точек'
    validation: 'первую и последнюю точку выбирают на карте; последнюю левее первой кабинет ставит местами сам'
    error: —
    default: 'выделенный на полотне участок'
    autocomplete: 'нет: участок выбирают на карте'
  - field: data:seraya-zona.note
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:karta.pravka-karty.limit.error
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
  - field: data:seraya-zona.lanes
    control: Listbox
    required: —
    format: —
    validation: 'дорожки этой карты; применяется при выборе'
    error: —
    default: 'дорожки выделенного участка'
    autocomplete: 'нет: выбор из дорожек карты'
used-by-screens: [holst, element]
status: draft
---

# pravka-karty

Правка карты руками — та же работа, что агент делает со слов людей процесса (формы `РИ-12.Р1`, `РИ-8.Р2`,
`РИ-27.Р2`): поправку участника на встрече и после неё аналитик вносит теми же инструментами. Группа правки — первая на
островке внизу по центру видимой части окна полотна (каркас `polotno`): «Добавить» с меню видов элемента и «Отменить»
(слово владельца 30.11: с островка уходят «Соединить», «Перенести» и «Удалить»). Действия над выбранным знаком — в его
меню: оно открывается кнопкой «Ещё» у знака и в шапке панели элемента, правой кнопкой мыши или Shift+F10, и набор
пунктов один при любом способе (ux 04/10 §2.3): «Соединить», «Перенести», «К комментариям» и «Удалить»; у дорожки —
«Перенести выше», «Перенести ниже» и «Удалить», у линии и коридора — «Удалить». Delete удаляет выбранный знак.

**Новый элемент.** Узел встаёт на дорожку выбранного знака, в следующий столбец; ничего не выбрано — включается выбор
места: строка режима просит указать место нажатием на полотне или стрелками и Enter. Барьер добавляют к выбранной
точке, этап начинается с выбранного узла — точки, триггера или события, — коридор — с выбранного события. Серая зона
занимает выбранный участок, а без него включается выбор участка: первая точка, потом последняя. Пункт, которому нужен
выбор или дорожка, без них недоступен, а причину называет подсказка у пункта: на пустой карте доступна только
«Дорожка» — без неё точке, триггеру и событию не на чем стоять. У нового элемента сразу открыто поле имени.

**Поля у знака** — то, без чего элемент не записать: имя точки, роль и вид дорожки, вопрос триггера, что произошло у
события, что мешает у барьера, участок и что неясно у серой зоны, имя этапа, событие коридора. Правку у знака
заканчивают Enter или уходом из поля — она записывается. Esc возвращает записанное значение, а новый элемент без имени
убирает (порядок Esc — конвенция `map.md`).

**Участок серой зоны** выбирают на карте. Поле «Участок» показывает его по именам точек — «от «…» до «…»», а «Изменить
участок» включает выбор на карте тем же режимом, что при создании зоны: первая точка, потом последняя. Последнюю точку
выбрали левее первой — кабинет сам ставит их местами. Поля серой зоны правят под заголовком «Свойства серой зоны» в
порядке демо — «Вид», «Участок», «Что неясно», «Дорожки»; в макете это разбор зоны в «Что разобрать» (блок
`nakhodki-i-probely`).

**Свойства** — раздел «Свойства» панели элемента (блок `podrobnosti-elementa`): поля правятся на месте, Enter или уход
из поля записывают, Esc возвращает прежнее. Ряд и столбец узла, участников совместной точки и таблицу решений правит
агент — в кабинете они только читаются.

**Запись.** Правка видна на карте сразу и сразу видна агенту (форма `РИ-12.Р5`), записывается по ходу работы:
состояния `saving` и `error-action` — у экранов. Место с неразобранной правкой агента правят только через ответ на неё —
состояние `locked`. Без связи с сервисом кабинета карта только для чтения: команды панели недоступны, причина — в
сообщении над полотном (состояние `offline`).

**Без перетаскивания.** Знаки не перетаскивают: перетаскивание мышью двигает полотно. «Соединить» и «Перенести» работают
нажатиями. Строка режима называет, что выбрать: второй узел — нажатием или стрелками и Enter, дорожку и столбец — так же
(WCAG 2.5.7; README дизайн-системы, «Нотация карты»: соединение и перенос — кликами и клавишами, без
перетаскивания). «Отмена» в строке и Esc выходят из режима. «Удалить» уносит элемент вместе с его линиями.
«Отменить» и Ctrl+Z отменяют последнее своё действие на этой карте — правку руками, удаление элемента или комментария,
ответ на правку агента (действие `undo`); уведомление об удалении или отклонении держит ту же отмену. Удалённое агентом остаётся на карте с
отметкой «Правка агента», пока аналитик не подтвердит удаление (словарь действий, `remove`).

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
                    - ui:Tooltip:
                        - ui:Tooltip.Content:
                            - text:karta.pravka-karty.need-lane.tooltip
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-trigger.action
                    - ui:Tooltip:
                        - ui:Tooltip.Content:
                            - text:karta.pravka-karty.need-lane.tooltip
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-event.action
                    - ui:Tooltip:
                        - ui:Tooltip.Content:
                            - text:karta.pravka-karty.need-lane.tooltip
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-barrier.action
                    - ui:Tooltip:
                        - ui:Tooltip.Content:
                            - text:karta.pravka-karty.need-point.tooltip
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-stage.action
                    - ui:Tooltip:
                        - ui:Tooltip.Content:
                            - text:karta.pravka-karty.need-node.tooltip
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-zone.action
                    - ui:Tooltip:
                        - ui:Tooltip.Content:
                            - text:karta.pravka-karty.need-node.tooltip
                - ui:Menu.Item action=add:
                    - text:karta.pravka-karty.add-corridor.action
                    - ui:Tooltip:
                        - ui:Tooltip.Content:
                            - text:karta.pravka-karty.need-event.tooltip
        - ui:IconButton action=undo:
            - icon:arrow-back-up
            - text:karta.pravka-karty.undo.tooltip
  block-body:
    - layout:layer:
        - layout:row align=center gap=sm:
            - text:karta.pravka-karty.mode-connect.status
            - text:karta.pravka-karty.mode-move.status
            - text:karta.pravka-karty.mode-place.status
            - text:karta.pravka-karty.mode-zone.status
            - ui:Button level=tertiary:
                - text:karta.pravka-karty.mode-cancel.action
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
                - ui:Field.Hint:
                    - text:karta.pravka-karty.lane-kind.hint
                - ui:Field.Error:
                    - text:karta.pravka-karty.lane-kind.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.trigger-question.label
                - ui:TextInput value=data:trigger.question
                - ui:Field.Error:
                    - text:karta.pravka-karty.trigger-question.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.event-name.label
                - ui:TextInput value=data:sobytie.name
                - ui:Field.Error:
                    - text:karta.pravka-karty.event-name.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.barrier-text.label
                - ui:Textarea value=data:barer.text
                - ui:Field.Error:
                    - text:karta.pravka-karty.barrier-text.error
            - layout:stack gap=xs:
                - text:karta.pravka-karty.zone-properties.section-title
                - ui:Field:
                    - ui:Field.Label:
                        - text:karta.pravka-karty.zone-kind.label
                    - ui:RadioGroup value=data:seraya-zona.kind
                - ui:Field:
                    - ui:Field.Label:
                        - text:karta.pravka-karty.zone-span.label
                    - layout:row align=center gap=sm:
                        - text:karta.pravka-karty.zone-span.caption
                        - ui:Button level=tertiary:
                            - text:karta.pravka-karty.zone-span-change.action
                - ui:Field:
                    - ui:Field.Label:
                        - text:karta.pravka-karty.zone-note.label
                    - ui:Textarea value=data:seraya-zona.note
                - ui:Field:
                    - ui:Field.Label:
                        - text:karta.pravka-karty.zone-lanes.label
                    - ui:Listbox value=data:seraya-zona.lanes
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.stage-name.label
                - ui:TextInput value=data:etap.name
                - ui:Field.Error:
                    - text:karta.pravka-karty.stage-name.error
            - ui:Field:
                - ui:Field.Label:
                    - text:karta.pravka-karty.corridor-event.label
                - ui:Select value=data:koridor.event
                - ui:Field.Error:
                    - text:karta.pravka-karty.corridor-event.error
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
                - ui:Menu.Item action=comment:
                    - text:karta.pravka-karty.sign-comment.action
                - ui:Menu.Separator
                - ui:Menu.Item action=remove:
                    - text:karta.pravka-karty.sign-remove.action
```
