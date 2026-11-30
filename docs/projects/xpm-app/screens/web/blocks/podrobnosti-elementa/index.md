---
slug: podrobnosti-elementa
name: 'Подробности элемента'
description: 'Всё об открытом элементе по его виду: метка, находки, свойства или паспорт карты, вложенная карта и откуда факт'
ui-group: podrobnosti-elementa
ui-blocks:
  - podrobnosti-elementa-info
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
  mark: data:metka
  passport: data:karta
  findings: data:nakhodka
  source: data:material-zakazchika
source: screen
form:
  - field: data:metka.why
    control: Textarea
    required: true
    format: —
    validation: 'не пустое; проверка при «Добавить метку»'
    error: text:karta.podrobnosti-elementa.mark-why.error
    default: 'нет: что изменилось и что проверить, пишет человек'
    autocomplete: 'нет: свободный текст'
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
  sort: {by: severity, direction: desc}
  bulk: —
  narrow: —
used-by-screens: [element]
status: draft
---

# podrobnosti-elementa

Сведения об открытом элементе (форма `РИ-11.Р2`). Шапка панели — вид, имя и номер элемента, «Закрыть»,
«Изменить» и «Прокомментировать» — стоит на экране `element`: её действия зависят от состояния экрана. Здесь — то, что
под шапкой, сверху вниз:

- **метка «перепроверить»** — что изменилось и что проверить, кто и когда поставил, и «Снять метку» (действие
  `recheck`). Ниже — «Добавить метку»: поле «Что изменилось и что проверить» и кнопка с тем же именем (действие `add`).
  Метка на элементе одна (канон общего контекста);
- **находки проверки у элемента** — так же, как в панели находок холста: род, тяжесть, статус, у находки проверки карты
  её строка целиком, у находки смыслового аудита — что нарушено, чем грозит, как исправить и основание, у отвеченной —
  ответ. Ответить на находку можно в панели находок холста: «К находкам» закрывает панель элемента и открывает там эту
  находку;
- **свойства** по виду элемента, парами «подпись — значение» (таблица ниже), у точки — ссылка на вложенную карту;
- **откуда факт** — материал заказчика: что это, вид, чей, когда создан, место внутри и ссылка на него. Материал здесь
  только читают.

Открыта табличка карты — вместо свойств её паспорт: название процесса, модальность, статус, цель, целевая система,
позиция, перспектива, граница, контекст создания, авторы, пара и свои знаки (форма `РИ-18.Р1`; паспорт меняют так же,
как элемент, — возможность `edit-map`). Поля паспорта открывает «Изменить», «Закончить правку» возвращает чтение.
Истории и блока правки паспорта на карте КРИ нет — каскад interface.

| вид | свойства | «Изменить» | комментарий |
|---|---|---|---|
| ключевая точка | имя, номер, дорожка, признаки, когда бывает, основание; блок под точкой и вложенная карта | имя у знака, свойства — в поповере, блок под точкой — в панели | у самой точки |
| триггер | вопрос, номер, дорожка, таблица решений, уточнение | вопрос у знака, дорожка — в свойствах | у триггера |
| событие | что произошло, номер, назначение, дорожка, точка вехи, источник и код сигнала | у знака и в свойствах | у события |
| линия | откуда и куда, вид, подпись линии, штриховая, возврат, направление, канал, задержка | в свойствах | у точки, из которой линия выходит |
| дорожка | роль, актор или агент, человек или машина, внешний участник, ряды, уточнение | у заголовка и в свойствах | у дорожки |
| барьер | что мешает, основа, средства снятия с пометками | у знака и в блоке под точкой | у его точки |
| этап | имя, с какого узла | у подписи и в свойствах | у этапа |
| серая зона | вид, что неясно, участок, дорожки | у области и в свойствах | у зоны |
| коридор | событие внутри, начало, конец, уточнение | в свойствах | у коридора |
| табличка | паспорт карты | поля паспорта в панели | у карты |

У линии и барьера своего адреса нет, поэтому комментарий к ним пишут у их точки (форма `РИ-20.Р3`). Сообщения здесь —
содержимое панели, а не состояние блока.

**Только чтение.** На устойчивой карте полей паспорта и свойств нет, а метку снимают и добавляют: в журнал правок метки
не идут и версию не двигают (канон общего контекста). В архивном проекте и без связи (`read-only`, `offline`) блок
только читают.

```yaml
tree:
  block-body:
    - layout:stack gap=md:
        - ui:Alert:
            - text:karta.podrobnosti-elementa.recheck.inline-message
            - data:metka.why
            - data:metka.by
            - data:metka.at
            - ui:Button level=tertiary action=recheck:
                - text:karta.podrobnosti-elementa.recheck-done.action
        - ui:Accordion:
            - ui:Accordion.Item:
                - ui:Accordion.Trigger:
                    - text:karta.podrobnosti-elementa.mark-add.section-title
                - ui:Accordion.Content:
                    - layout:stack gap=sm:
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.podrobnosti-elementa.mark-why.label
                            - ui:Textarea value=data:metka.why
                            - ui:Field.Error:
                                - text:karta.podrobnosti-elementa.mark-why.error
                        - ui:Button level=secondary action=add:
                            - text:karta.podrobnosti-elementa.mark-add.action
        - layout:stack gap=xs:
            - text:karta.podrobnosti-elementa.findings.section-title
            - ui:List items=data:nakhodka:
                - ui:List.Item:
                    - ui:Alert:
                        - layout:row align=center gap=xs:
                            - data:nakhodka.severity
                            - data:nakhodka.audit
                            - ui:Badge value=data:nakhodka.state
                        - data:nakhodka.message
                        - data:nakhodka.risk
                        - data:nakhodka.suggestion
                        - data:nakhodka.evidence
                    - data:nakhodka.decided
                    - ui:Link:
                        - text:karta.podrobnosti-elementa.to-findings.link
        - ui:DescriptionList items=data:tochka
        - ui:DescriptionList items=data:dorozhka
        - ui:DescriptionList items=data:liniya
        - ui:DescriptionList items=data:sobytie
        - ui:DescriptionList items=data:barer
        - ui:DescriptionList items=data:seraya-zona
        - ui:DescriptionList items=data:trigger
        - ui:DescriptionList items=data:etap
        - ui:DescriptionList items=data:koridor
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
            - ui:DescriptionList items=data:karta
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
                - ui:Button level=secondary:
                    - text:karta.podrobnosti-elementa.passport-done.action
```
