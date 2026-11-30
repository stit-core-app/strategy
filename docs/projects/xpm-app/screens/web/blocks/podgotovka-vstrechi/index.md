---
slug: podgotovka-vstrechi
name: 'Подготовка к встрече'
description: 'Лист подготовки одной встречи: встреча и рамка, бизнес, кто придёт, ход, вопросы, что принести, разговор и памятка'
ui-group: podgotovka-vstrechi
ui-blocks:
  - vybor-podgotovki-vybor
  - ramka-vvod
  - priglashennye-vvod
  - voprosy-vvod
  - podskazka-podgotovki-info
  - podgotovka-gotova-komanda
data:
  prep: data:podgotovka
  attendees: data:priglashennyj
  questions: data:vopros-k-vstreche
  materials: data:prosba-prinesti
  changes: data:pravka
  hint: data:instrukciya
source: screen
form:
  - field: data:podgotovka.title
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.meeting-title.error
    default: 'тема из подготовки, которую собрал агент'
    autocomplete: 'нет: тема встречи'
  - field: data:podgotovka.when
    control: TextInput
    required: —
    format: 'день и время словами — так их прочтут приглашённые'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: когда встреча, решает аналитик с заказчиком'
    autocomplete: 'нет: время встречи'
  - field: data:podgotovka.duration
    control: NumberInput
    required: —
    format: 'минуты числом'
    validation: 'целое число минут; проверка при уходе из поля'
    error: —
    default: 'нет: удачная встреча — около полутора часов, но длительность называет аналитик (prep.schema.json)'
    autocomplete: 'нет: число'
  - field: data:podgotovka.format
    control: RadioGroup
    required: —
    format: —
    validation: 'одно из двух; применяется при выборе'
    error: —
    default: 'нет: формат встречи решает аналитик с заказчиком'
    autocomplete: 'нет: выбор из двух'
  - field: data:podgotovka.facilitator
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: ведущего называет аналитик'
    autocomplete: 'нет: имя человека, а не данные того, кто вводит'
  - field: data:podgotovka.cartographer
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: картографа называет аналитик'
    autocomplete: 'нет: имя человека, а не данные того, кто вводит'
  - field: data:podgotovka.purpose
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'назначение из подготовки, которую собрал агент'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.lead
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: называет аналитик со слов заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.detail
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: называет аналитик со слов заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.depth
    control: RadioGroup
    required: —
    format: —
    validation: 'одна из двух; применяется при выборе'
    error: —
    default: 'нет: глубина — решение аналитика, без предвыбора'
    autocomplete: 'нет: выбор из двух'
  - field: data:podgotovka.modality
    control: RadioGroup
    required: —
    format: —
    validation: 'одна из трёх; применяется при выборе'
    error: —
    default: 'модальность карты встречи'
    autocomplete: 'нет: выбор из трёх'
  - field: data:podgotovka.position
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: называет аналитик со слов заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.system
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: называет аналитик со слов заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.perspective
    control: RadioGroup
    required: —
    format: —
    validation: 'одна из трёх; применяется при выборе'
    error: —
    default: 'нет: перспектива — решение аналитика, без предвыбора'
    autocomplete: 'нет: выбор из трёх'
  - field: data:podgotovka.boundary-start
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: называет аналитик со слов заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.boundary-end
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: называет аналитик со слов заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.business-summary
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'что известно о бизнесе из стратегии заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.business-facts
    control: Textarea
    required: —
    format: 'факт на строку, с материалом, из которого он'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: факты — из материалов заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.business-gaps
    control: Textarea
    required: —
    format: 'пункт на строку'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: чего не знаем, называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.onion
    control: Textarea
    required: —
    format: 'кольцо и кто в нём — строкой'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: луковицу заинтересованных лиц называет заказчик'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.hypotheses
    control: Textarea
    required: —
    format: 'что предполагаем и как проверить — строкой'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: гипотезы до встречи называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:priglashennyj.name
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: кого позвать, решают аналитик и заказчик'
    autocomplete: 'нет: имя приглашённого, а не данные того, кто вводит'
  - field: data:priglashennyj.role
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.attendee-role.error
    default: 'нет: роль в процессе называет заказчик'
    autocomplete: 'нет: роль в процессе'
  - field: data:priglashennyj.area
    control: Textarea
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.attendee-area.error
    default: 'нет: участок называет заказчик'
    autocomplete: 'нет: свободный текст'
  - field: data:priglashennyj.session-role
    control: RadioGroup
    required: —
    format: —
    validation: 'одна из четырёх или ничего; применяется при выборе'
    error: —
    default: 'нет: роль на встрече — выгодополучатель, эксперт, решающий или проектировщик — фактический вопрос, без предвыбора'
    autocomplete: 'нет: выбор из четырёх'
  - field: data:priglashennyj.lane
    control: Select
    required: —
    format: —
    validation: 'дорожка карты встречи; применяется при выборе'
    error: —
    default: 'нет: дорожку называет аналитик'
    autocomplete: 'нет: выбор из дорожек карты'
  - field: data:priglashennyj.stakeholder
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: кто он в бизнесе, говорит стратегия заказчика'
    autocomplete: 'нет: свободный текст'
  - field: data:priglashennyj.ask
    control: Textarea
    required: —
    format: 'вопрос на строку'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'вопросы из подготовки, которую собрал агент'
    autocomplete: 'нет: свободный текст'
  - field: data:priglashennyj.dig
    control: Textarea
    required: —
    format: 'направление на строку'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: куда копать, предлагает агент или аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.agenda
    control: TextInput
    required: —
    format: 'пункт плана: о чём; сколько минут и зачем — внутри пункта'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'план из подготовки, которую собрал агент'
    autocomplete: 'нет: свободный текст'
  - field: data:vopros-k-vstreche.text
    control: Textarea
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.question.error
    default: 'вопрос из подготовки, которую собрал агент'
    autocomplete: 'нет: свободный текст'
  - field: data:vopros-k-vstreche.probes
    control: Textarea
    required: —
    format: 'уточнение на строку'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: уточнения предлагает агент или аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:vopros-k-vstreche.why
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: что даст ответ, называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:vopros-k-vstreche.fills
    control: Listbox
    required: —
    format: —
    validation: 'части карты из закрытого списка; применяется при выборе'
    error: —
    default: 'нет: что закроет ответ, решает аналитик'
    autocomplete: 'нет: выбор из списка'
  - field: data:vopros-k-vstreche.block
    control: TextInput
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.group-title.error
    default: 'участок из подготовки, которую собрал агент'
    autocomplete: 'нет: свободный текст'
  - field: data:vopros-k-vstreche.for
    control: Listbox
    required: —
    format: —
    validation: 'приглашённые этой подготовки; применяется при выборе'
    error: —
    default: 'нет: кому вопросы, решает аналитик'
    autocomplete: 'нет: выбор из приглашённых'
  - field: data:prosba-prinesti
    control: TextInput
    required: —
    format: 'материал на пункт'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: что попросить заранее, решает аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.talk
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: без своего текста выгрузка приглашённым берёт стандартный абзац утилиты метода'
    autocomplete: 'нет: свободный текст'
  - field: data:podgotovka.memo
    control: Textarea
    required: —
    format: 'пункт на строку'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.limit.error
    default: 'нет: памятку ведущему пишет аналитик'
    autocomplete: 'нет: свободный текст'
collection:
  task: act
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [podgotovka-k-vstreche]
status: draft
---

# podgotovka-vstrechi

Лист подготовки одной встречи по карте (история `РИ-3`). Подготовок у карты несколько, по одной на встречу (возможность
`prepare-meeting`): в шапке — название встречи, статус словом — «в работе» или «готова», когда она, ссылка на её карту,
выбор другой встречи этой карты (форма `РИ-3.Р6`) и «Отметить готовой» (действие `ready`, форма `РИ-3.Р7`). Рядом —
«Отменить» последнюю свою правку подготовки и меню с «Удалить подготовку»: удаляет её аналитик сам (форма `РИ-3.Р8`), а
вернуть можно из уведомления. Подготовку собирает агент скиллом метода (форма `РИ-3.Р1`), а аналитик правит её словами
агенту и руками (формы `РИ-3.Р2`, `РИ-3.Р3`).

Части листа идут сверху вниз, их состав — по схеме подготовки скилла метода (`prep.schema.json`) и глоссарию:

- **встреча** — название, когда, сколько минут, очно или удалённо, кто ведущий и кто картограф;
- **рамка** — назначение встречи, ведущий участник, чей опыт подробно, глубина, модальность, позиция, система,
  перспектива и граница процесса;
- **бизнес и предположения** — что известно о бизнесе и с какими материалами, чего о нём не известно, луковица
  заинтересованных лиц и что предполагают до встречи;
- **кто придёт** — у каждого видно, за какой участок отвечает, роль на встрече, дорожку, кто он в бизнесе, что
  спросить именно его и куда с ним копать (форма `РИ-3.Р5`). Над списком назван тот, у кого вопросов ещё нет: это
  частичный исход сценария «Подготовиться к встрече»;
- **ход встречи** — пунктами: сколько минут, о чём и зачем, всё внутри пункта;
- **вопросы** — по участкам процесса: у участка — кому вопросы, у вопроса — уточнения, что даст ответ и какие части
  карты он закроет;
- **что попросить принести** — материалы к встрече пунктами;
- **разговор и памятка** — как пройдёт разговор для приглашённых и памятка ведущему.

**Чтение и правка — на одном месте.** Лист читают текстом. «Изменить» у части, приглашённого или участка вопросов
превращает их в поля на том же месте, «Закончить правку» возвращает чтение. Правка записывается по ходу работы. В
дереве сначала идёт чтение, за ним правка, а на экране видно одно из двух. У частей — подсказка и наводящий вопрос из
базы знаний метода (форма `РИ-3.Р4`): это `ui:Alert` «К сведению», содержимое листа, а не состояние.

**Правка агента видна прямо на листе.** У части или строки, которую агент изменил, стоят «Допущение» и ссылка «Открыть
правку» — приёмка сценария: правка словами агенту видна допущением до ответа. Пока на правку нет ответа, «Изменить» у
этой части или строки недоступно, а причину показывает состояние `locked` экрана. В архивном проекте (`read-only`
экрана) лист только читают: кнопок правки, «Отметить готовой» и меню шапки нет.

```yaml
tree:
  block-header:
    - layout:row justify=between align=start gap=md:
        - layout:stack gap=xs:
            - text:podgotovka.podgotovka-vstrechi.title.title
            - layout:row align=center gap=sm:
                - ui:Badge value=data:podgotovka.status
                - data:podgotovka.when
                - ui:Link action=open:
                    - text:podgotovka.podgotovka-vstrechi.map.link
        - layout:row align=center gap=sm:
            - ui:Select value=data:podgotovka:
                - text:podgotovka.podgotovka-vstrechi.other-meeting.placeholder
            - ui:IconButton action=undo:
                - icon:arrow-back-up
                - text:podgotovka.podgotovka-vstrechi.undo.tooltip
            - ui:Menu:
                - ui:Menu.Trigger:
                    - ui:IconButton:
                        - icon:dots
                        - text:podgotovka.podgotovka-vstrechi.more.tooltip
                - ui:Menu.Content:
                    - ui:Menu.Item action=remove:
                        - text:podgotovka.podgotovka-vstrechi.prep-remove.action
            - ui:Button level=primary action=ready:
                - text:podgotovka.podgotovka-vstrechi.ready.action
  block-body:
    - layout:stack gap=lg:
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.meeting.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka.state
                    - ui:Link action=open:
                        - text:podgotovka.podgotovka-vstrechi.open-change.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.meeting-edit.action
            - ui:DescriptionList items=data:podgotovka
            - layout:stack gap=md:
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.meeting-title.label
                    - ui:TextInput value=data:podgotovka.title
                    - ui:Field.Error:
                        - text:podgotovka.podgotovka-vstrechi.meeting-title.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.when.label
                    - ui:TextInput value=data:podgotovka.when
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.when.hint
                    - ui:Field.Error:
                        - text:podgotovka.podgotovka-vstrechi.limit.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.duration.label
                    - ui:NumberInput value=data:podgotovka.duration
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.duration.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.format.label
                    - ui:RadioGroup value=data:podgotovka.format:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.format-onsite.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.format-remote.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.facilitator.label
                    - ui:TextInput value=data:podgotovka.facilitator
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.facilitator.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.cartographer.label
                    - ui:TextInput value=data:podgotovka.cartographer
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.cartographer.hint
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.frame.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka.state
                    - ui:Link action=open:
                        - text:podgotovka.podgotovka-vstrechi.open-change.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.frame-edit.action
            - ui:Alert:
                - data:instrukciya
            - ui:DescriptionList items=data:podgotovka
            - layout:stack gap=md:
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.purpose.label
                    - ui:Textarea value=data:podgotovka.purpose
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.lead.label
                    - ui:TextInput value=data:podgotovka.lead
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.lead.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.detail.label
                    - ui:Textarea value=data:podgotovka.detail
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.detail.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.depth.label
                    - ui:RadioGroup value=data:podgotovka.depth:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.depth-overview.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.depth-detailed.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.modality.label
                    - ui:RadioGroup value=data:podgotovka.modality:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.modality-as-is.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.modality-to-be.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.modality-hybrid.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.position.label
                    - ui:TextInput value=data:podgotovka.position
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.position.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.system.label
                    - ui:TextInput value=data:podgotovka.system
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.system.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.perspective.label
                    - ui:RadioGroup value=data:podgotovka.perspective:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.perspective-path.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.perspective-value.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.perspective-cycle.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.boundary-start.label
                    - ui:TextInput value=data:podgotovka.boundary-start
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.boundary-end.label
                    - ui:TextInput value=data:podgotovka.boundary-end
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.business.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka.state
                    - ui:Link action=open:
                        - text:podgotovka.podgotovka-vstrechi.open-change.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.business-edit.action
            - ui:Alert:
                - data:instrukciya
            - ui:DescriptionList items=data:podgotovka
            - layout:stack gap=md:
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.business-summary.label
                    - ui:Textarea value=data:podgotovka.business-summary
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.business-facts.label
                    - ui:Textarea value=data:podgotovka.business-facts
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.business-facts.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.business-gaps.label
                    - ui:Textarea value=data:podgotovka.business-gaps
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.business-gaps.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.onion.label
                    - ui:Textarea value=data:podgotovka.onion
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.onion.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.hypotheses.label
                    - ui:Textarea value=data:podgotovka.hypotheses
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.hypotheses.hint
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
        - layout:stack gap=md:
            - text:podgotovka.podgotovka-vstrechi.attendees.section-title
            - ui:Alert:
                - data:instrukciya
            - text:podgotovka.podgotovka-vstrechi.without-questions.caption
            - ui:List items=data:priglashennyj:
                - ui:List.Item:
                    - layout:row justify=between align=start gap=md:
                        - layout:stack gap=2xs:
                            - data:priglashennyj.name
                            - data:priglashennyj.role
                        - layout:row align=center gap=sm:
                            - ui:Badge value=data:pravka.state
                            - ui:Link action=open:
                                - text:podgotovka.podgotovka-vstrechi.open-change.link
                            - ui:Button level=tertiary action=edit:
                                - text:podgotovka.podgotovka-vstrechi.attendee-edit.action
                            - ui:Button level=tertiary action=remove:
                                - text:podgotovka.podgotovka-vstrechi.attendee-remove.action
                    - ui:DescriptionList items=data:priglashennyj
                    - layout:stack gap=sm:
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.attendee-name.label
                            - ui:TextInput value=data:priglashennyj.name
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.attendee-role.label
                            - ui:TextInput value=data:priglashennyj.role
                            - ui:Field.Error:
                                - text:podgotovka.podgotovka-vstrechi.attendee-role.error
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.attendee-area.label
                            - ui:Textarea value=data:priglashennyj.area
                            - ui:Field.Error:
                                - text:podgotovka.podgotovka-vstrechi.attendee-area.error
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.session-role.label
                            - ui:RadioGroup value=data:priglashennyj.session-role:
                                - ui:RadioGroup.Item:
                                    - text:podgotovka.podgotovka-vstrechi.session-role-beneficiary.label
                                - ui:RadioGroup.Item:
                                    - text:podgotovka.podgotovka-vstrechi.session-role-expert.label
                                - ui:RadioGroup.Item:
                                    - text:podgotovka.podgotovka-vstrechi.session-role-decider.label
                                - ui:RadioGroup.Item:
                                    - text:podgotovka.podgotovka-vstrechi.session-role-designer.label
                            - ui:Field.Hint:
                                - text:podgotovka.podgotovka-vstrechi.session-role.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.attendee-lane.label
                            - ui:Select value=data:priglashennyj.lane
                            - ui:Field.Hint:
                                - text:podgotovka.podgotovka-vstrechi.attendee-lane.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.stakeholder.label
                            - ui:TextInput value=data:priglashennyj.stakeholder
                            - ui:Field.Hint:
                                - text:podgotovka.podgotovka-vstrechi.stakeholder.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.ask.label
                            - ui:Textarea value=data:priglashennyj.ask
                            - ui:Field.Hint:
                                - text:podgotovka.podgotovka-vstrechi.ask.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.dig.label
                            - ui:Textarea value=data:priglashennyj.dig
                            - ui:Field.Hint:
                                - text:podgotovka.podgotovka-vstrechi.dig.hint
                        - ui:Button level=secondary:
                            - text:podgotovka.podgotovka-vstrechi.done.action
            - ui:Button level=secondary action=add:
                - icon:plus
                - text:podgotovka.podgotovka-vstrechi.attendee-add.action
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.agenda.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka.state
                    - ui:Link action=open:
                        - text:podgotovka.podgotovka-vstrechi.open-change.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.agenda-edit.action
            - ui:Alert:
                - data:instrukciya
            - ui:List items=data:podgotovka.agenda:
                - ui:List.Item:
                    - data:podgotovka.agenda
            - layout:stack gap=sm:
                - ui:List items=data:podgotovka.agenda:
                    - ui:List.Item:
                        - layout:row align=start gap=xs:
                            - ui:TextInput value=data:podgotovka.agenda
                            - ui:IconButton action=remove:
                                - icon:x
                                - text:podgotovka.podgotovka-vstrechi.item-remove.tooltip
                - ui:Button level=tertiary:
                    - icon:plus
                    - text:podgotovka.podgotovka-vstrechi.agenda-add.action
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
        - layout:stack gap=md:
            - text:podgotovka.podgotovka-vstrechi.questions.section-title
            - ui:Alert:
                - data:instrukciya
            - layout:stack gap=md:
                - layout:row justify=between align=start gap=md:
                    - layout:stack gap=2xs:
                        - data:vopros-k-vstreche.block
                        - data:vopros-k-vstreche.for
                    - layout:row align=center gap=sm:
                        - ui:Badge value=data:pravka.state
                        - ui:Link action=open:
                            - text:podgotovka.podgotovka-vstrechi.open-change.link
                        - ui:Button level=tertiary action=edit:
                            - text:podgotovka.podgotovka-vstrechi.question-group-edit.action
                - ui:List items=data:vopros-k-vstreche:
                    - ui:List.Item:
                        - layout:stack gap=2xs:
                            - data:vopros-k-vstreche.text
                            - data:vopros-k-vstreche.probes
                            - data:vopros-k-vstreche.why
                            - data:vopros-k-vstreche.fills
                        - layout:stack gap=sm:
                            - ui:Field:
                                - ui:Field.Label:
                                    - text:podgotovka.podgotovka-vstrechi.question.label
                                - ui:Textarea value=data:vopros-k-vstreche.text
                                - ui:Field.Error:
                                    - text:podgotovka.podgotovka-vstrechi.question.error
                            - ui:Field:
                                - ui:Field.Label:
                                    - text:podgotovka.podgotovka-vstrechi.probes.label
                                - ui:Textarea value=data:vopros-k-vstreche.probes
                                - ui:Field.Hint:
                                    - text:podgotovka.podgotovka-vstrechi.probes.hint
                            - ui:Field:
                                - ui:Field.Label:
                                    - text:podgotovka.podgotovka-vstrechi.why.label
                                - ui:TextInput value=data:vopros-k-vstreche.why
                            - ui:Field:
                                - ui:Field.Label:
                                    - text:podgotovka.podgotovka-vstrechi.fills.label
                                - ui:Listbox value=data:vopros-k-vstreche.fills
                            - ui:Button level=tertiary action=remove:
                                - text:podgotovka.podgotovka-vstrechi.question-remove.action
                - layout:stack gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:podgotovka.podgotovka-vstrechi.group-title.label
                        - ui:TextInput value=data:vopros-k-vstreche.block
                        - ui:Field.Error:
                            - text:podgotovka.podgotovka-vstrechi.group-title.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:podgotovka.podgotovka-vstrechi.group-for.label
                        - ui:Listbox value=data:vopros-k-vstreche.for
                    - layout:row gap=sm:
                        - ui:Button level=tertiary action=add:
                            - icon:plus
                            - text:podgotovka.podgotovka-vstrechi.question-add.action
                        - ui:Button level=secondary:
                            - text:podgotovka.podgotovka-vstrechi.done.action
            - ui:Button level=secondary action=add:
                - icon:plus
                - text:podgotovka.podgotovka-vstrechi.group-add.action
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.bring.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka.state
                    - ui:Link action=open:
                        - text:podgotovka.podgotovka-vstrechi.open-change.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.bring-edit.action
            - ui:Alert:
                - data:instrukciya
            - ui:List items=data:prosba-prinesti:
                - ui:List.Item:
                    - data:prosba-prinesti
            - layout:stack gap=sm:
                - ui:List items=data:prosba-prinesti:
                    - ui:List.Item:
                        - layout:row align=start gap=xs:
                            - ui:TextInput value=data:prosba-prinesti
                            - ui:IconButton action=remove:
                                - icon:x
                                - text:podgotovka.podgotovka-vstrechi.item-remove.tooltip
                - ui:Button level=tertiary:
                    - icon:plus
                    - text:podgotovka.podgotovka-vstrechi.bring-add.action
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.talk-memo.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka.state
                    - ui:Link action=open:
                        - text:podgotovka.podgotovka-vstrechi.open-change.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.talk-memo-edit.action
            - ui:DescriptionList items=data:podgotovka
            - layout:stack gap=md:
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.talk.label
                    - ui:Textarea value=data:podgotovka.talk
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.talk.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.memo.label
                    - ui:Textarea value=data:podgotovka.memo
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.memo.hint
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
```
