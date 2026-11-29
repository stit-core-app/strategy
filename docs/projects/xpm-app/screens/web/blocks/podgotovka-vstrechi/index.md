---
slug: podgotovka-vstrechi
name: 'Подготовка к встрече'
description: 'Лист подготовки встречи: встреча и рамка, кто придёт, ход по минутам, вопросы, что принести — чтение и правка на месте'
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
  materials: data:material-zakazchika
  lanes: data:dorozhka
  changes: data:pravka
  hint: data:instrukciya
source: screen
form:
  - field: data:podgotovka.title
    control: TextInput
    required: —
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
    error: text:podgotovka.podgotovka-vstrechi.when.error
    default: 'нет: когда встреча, решает аналитик с заказчиком'
    autocomplete: 'нет: время встречи'
  - field: data:priglashennyj.name
    control: TextInput
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.attendee-name.error
    default: 'нет: кого позвать, решают аналитик и заказчик'
    autocomplete: 'нет: имя приглашённого, а не данные того, кто вводит'
  - field: data:priglashennyj.role
    control: TextInput
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.attendee-role.error
    default: 'нет: роль в процессе называет заказчик'
    autocomplete: 'нет: роль в процессе'
  - field: data:priglashennyj.area
    control: Textarea
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.attendee-area.error
    default: 'нет: участок называет заказчик'
    autocomplete: 'нет: свободный текст'
  - field: data:priglashennyj.session-role
    control: RadioGroup
    required: —
    format: —
    validation: '—'
    error: —
    default: 'нет: роль на встрече — фактический вопрос, без предвыбора'
    autocomplete: 'нет: выбор из четырёх'
  - field: data:vopros-k-vstreche.text
    control: Textarea
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.question.error
    default: 'вопрос из подготовки, которую собрал агент'
    autocomplete: 'нет: свободный текст'
  - field: data:vopros-k-vstreche.probes
    control: Textarea
    required: —
    format: 'уточнение на строку'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:podgotovka.podgotovka-vstrechi.probes.error
    default: 'нет: уточнения предлагает агент или аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:vopros-k-vstreche.fills
    control: Listbox
    required: —
    format: —
    validation: '—'
    error: —
    default: 'нет: что закроет ответ, решает аналитик'
    autocomplete: 'нет: выбор из списка'
  # длительность, формат, ведущий и картограф; вся рамка; ход встречи по минутам; дорожка приглашённого, что спросить
  # и куда с ним копать; участок и адресаты вопросов, что ответ даст карте; что попросить принести; статус подготовки —
  # атрибутов у объектов «Подготовка к встрече», «Приглашённый» и «Вопрос к встрече» нет (object.md): поля в дереве
  # — без привязки к данным, их состав — по схеме prep.schema.json скилла xpm-deep-dive, до /project-deep-dive xpm-app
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

Лист подготовки одной встречи по карте (история `РИ-3`). В шапке — тема встречи, статус словом, когда она, ссылка на
её карту, выбор другой встречи этой карты (форма `РИ-3.Р6`) и «Отметить готовой» (форма `РИ-3.Р7`). Подготовку
собирает агент скиллом метода (форма `РИ-3.Р1`), а аналитик правит её словами агенту и руками (формы `РИ-3.Р2`,
`РИ-3.Р3`).

Части листа идут сверху вниз, их состав — по схеме подготовки скилла метода (`prep.schema.json`):

- **встреча** — тема, когда, сколько минут, очно или удалённо, кто ведущий и кто картограф;
- **рамка** — зачем карта, ведущий участник, чей опыт подробно, глубина, модальность, позиция, система, перспектива и
  граница процесса;
- **кто придёт** — у каждого видно, за какой участок отвечает, что спросить именно его и куда с ним копать (форма
  `РИ-3.Р5`). Над списком назван тот, у кого вопросов ещё нет: это частичный исход сценария «Подготовиться к встрече»;
- **ход встречи** — по минутам: о чём и зачем;
- **вопросы** — по участкам процесса. У участка — кому они адресованы, у вопроса — уточнения, что ответ даст карте и
  какие её части закроет;
- **что попросить принести** — материалы к встрече.

Бизнес-справка, круг заинтересованных лиц, гипотезы, рассказ участникам и памятка ведущему тоже есть в схеме. Но на
карте КРИ их нет, хотя форма `РИ-3.Р1` обещает ту же подготовку, что лежит в стратегии, — вопрос в заметке экранов.

**Чтение и правка — на одном месте.** Лист читают текстом. «Изменить» у части, приглашённого или участка вопросов
превращает их в поля на том же месте, «Закончить правку» возвращает чтение. Правка сохраняется по ходу работы. В
дереве сначала идёт чтение, за ним правка, а на экране видно одно из двух. У частей — подсказка и наводящий вопрос из
базы знаний метода (форма `РИ-3.Р4`): это `ui:Alert` «К сведению», содержимое листа, а не состояние.

**Правка агента видна прямо на листе.** У части или строки, которую агент изменил, стоит «допущение» и ссылка
«Разобрать правку» — приёмка сценария: правка словами агенту видна допущением до разбора. Пока правку не разобрали,
«Изменить» у этой части или строки недоступна, а причину показывает состояние `locked` экрана.

```yaml
tree:
  block-header:
    - layout:row justify=between align=start gap=md:
        - layout:stack gap=xs:
            - text:podgotovka.podgotovka-vstrechi.title.title
            - layout:row align=center gap=sm:
                - ui:Badge value=data:podgotovka
                - data:podgotovka.when
                - ui:Link:
                    - text:podgotovka.podgotovka-vstrechi.map.link
        - layout:row align=center gap=sm:
            - ui:Select value=data:podgotovka:
                - text:podgotovka.podgotovka-vstrechi.other-meeting.placeholder
            - ui:Button level=primary:
                - text:podgotovka.podgotovka-vstrechi.ready.action
  block-body:
    - layout:stack gap=lg:
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.meeting.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka:
                        - text:podgotovka.podgotovka-vstrechi.assumption.badge
                    - ui:Link:
                        - text:podgotovka.podgotovka-vstrechi.review.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.meeting-edit.action
            - ui:Alert:
                - data:instrukciya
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
                        - text:podgotovka.podgotovka-vstrechi.when.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.duration.label
                    - ui:NumberInput
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.format.label
                    - ui:RadioGroup:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.format-onsite.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.format-remote.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.facilitator.label
                    - ui:TextInput
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.facilitator.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.cartographer.label
                    - ui:TextInput
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.cartographer.hint
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.frame.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka:
                        - text:podgotovka.podgotovka-vstrechi.assumption.badge
                    - ui:Link:
                        - text:podgotovka.podgotovka-vstrechi.review.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.frame-edit.action
            - ui:Alert:
                - data:instrukciya
            - ui:DescriptionList items=data:podgotovka
            - layout:stack gap=md:
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.purpose.label
                    - ui:Textarea
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.lead.label
                    - ui:TextInput
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.lead.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.detail.label
                    - ui:Textarea
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.detail.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.depth.label
                    - ui:RadioGroup:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.depth-overview.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.depth-detailed.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.modality.label
                    - ui:RadioGroup:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.modality-as-is.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.modality-to-be.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.modality-hybrid.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.position.label
                    - ui:TextInput
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.position.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.system.label
                    - ui:TextInput
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.system.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.perspective.label
                    - ui:RadioGroup:
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.perspective-path.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.perspective-value.label
                        - ui:RadioGroup.Item:
                            - text:podgotovka.podgotovka-vstrechi.perspective-cycle.label
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.boundary-start.label
                    - ui:TextInput
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.boundary-end.label
                    - ui:TextInput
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
                            - ui:Badge value=data:pravka:
                                - text:podgotovka.podgotovka-vstrechi.assumption.badge
                            - ui:Link:
                                - text:podgotovka.podgotovka-vstrechi.review.link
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
                            - ui:Field.Error:
                                - text:podgotovka.podgotovka-vstrechi.attendee-name.error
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
                                - text:podgotovka.podgotovka-vstrechi.attendee-lane.label
                            - ui:Select items=data:dorozhka
                            - ui:Field.Hint:
                                - text:podgotovka.podgotovka-vstrechi.attendee-lane.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.session-role.label
                            - ui:RadioGroup value=data:priglashennyj.session-role
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.ask.label
                            - ui:Textarea
                            - ui:Field.Hint:
                                - text:podgotovka.podgotovka-vstrechi.ask.hint
                        - ui:Field:
                            - ui:Field.Label:
                                - text:podgotovka.podgotovka-vstrechi.dig.label
                            - ui:Textarea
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
                    - ui:Badge value=data:pravka:
                        - text:podgotovka.podgotovka-vstrechi.assumption.badge
                    - ui:Link:
                        - text:podgotovka.podgotovka-vstrechi.review.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.agenda-edit.action
            - ui:Alert:
                - data:instrukciya
            - ui:DescriptionList items=data:podgotovka
            - layout:stack gap=sm:
                - layout:row align=start gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:podgotovka.podgotovka-vstrechi.agenda-minutes.label
                        - ui:NumberInput
                    - ui:Field:
                        - ui:Field.Label:
                            - text:podgotovka.podgotovka-vstrechi.agenda-topic.label
                        - ui:TextInput
                    - ui:Field:
                        - ui:Field.Label:
                            - text:podgotovka.podgotovka-vstrechi.agenda-goal.label
                        - ui:TextInput
                    - ui:Button level=tertiary:
                        - text:podgotovka.podgotovka-vstrechi.agenda-row-remove.action
                - ui:Button level=tertiary:
                    - icon:plus
                    - text:podgotovka.podgotovka-vstrechi.agenda-row-add.action
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
        - layout:stack gap=md:
            - text:podgotovka.podgotovka-vstrechi.questions.section-title
            - ui:Alert:
                - data:instrukciya
            - layout:stack gap=md:
                - layout:row justify=between align=start gap=md:
                    - text:podgotovka.podgotovka-vstrechi.question-group.section-title
                    - layout:row align=center gap=sm:
                        - ui:Badge value=data:pravka:
                            - text:podgotovka.podgotovka-vstrechi.assumption.badge
                        - ui:Link:
                            - text:podgotovka.podgotovka-vstrechi.review.link
                        - ui:Button level=tertiary action=edit:
                            - text:podgotovka.podgotovka-vstrechi.question-group-edit.action
                - ui:List items=data:vopros-k-vstreche:
                    - ui:List.Item:
                        - layout:stack gap=2xs:
                            - data:vopros-k-vstreche.text
                            - data:vopros-k-vstreche.probes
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
                                - ui:Field.Error:
                                    - text:podgotovka.podgotovka-vstrechi.probes.error
                            - ui:Field:
                                - ui:Field.Label:
                                    - text:podgotovka.podgotovka-vstrechi.why.label
                                - ui:TextInput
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
                        - ui:TextInput
                    - ui:Field:
                        - ui:Field.Label:
                            - text:podgotovka.podgotovka-vstrechi.group-for.label
                        - ui:Listbox items=data:priglashennyj
                    - layout:row gap=sm:
                        - ui:Button level=tertiary action=add:
                            - icon:plus
                            - text:podgotovka.podgotovka-vstrechi.question-add.action
                        - ui:Button level=secondary:
                            - text:podgotovka.podgotovka-vstrechi.done.action
            - ui:Button level=secondary:
                - icon:plus
                - text:podgotovka.podgotovka-vstrechi.group-add.action
        - layout:stack gap=md:
            - layout:row justify=between align=center gap=md:
                - text:podgotovka.podgotovka-vstrechi.bring.section-title
                - layout:row align=center gap=sm:
                    - ui:Badge value=data:pravka:
                        - text:podgotovka.podgotovka-vstrechi.assumption.badge
                    - ui:Link:
                        - text:podgotovka.podgotovka-vstrechi.review.link
                    - ui:Button level=tertiary action=edit:
                        - text:podgotovka.podgotovka-vstrechi.bring-edit.action
            - ui:Alert:
                - data:instrukciya
            - ui:List items=data:material-zakazchika:
                - ui:List.Item:
                    - data:material-zakazchika
            - layout:stack gap=sm:
                - ui:Field:
                    - ui:Field.Label:
                        - text:podgotovka.podgotovka-vstrechi.bring.label
                    - ui:Textarea
                    - ui:Field.Hint:
                        - text:podgotovka.podgotovka-vstrechi.bring.hint
                - ui:Button level=secondary:
                    - text:podgotovka.podgotovka-vstrechi.done.action
```
