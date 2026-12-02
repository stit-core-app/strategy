---
slug: karty-proekta
name: 'Карты проекта'
description: 'Выбор карт проекта: карточки карт в работе и в архиве, поиск по названию, новая карта с чистого листа и удаление карты в архив'
ui-group: karty-proekta
ui-blocks:
  - karty-proekta-spisok
  - pasport-karty-vvod
  - modalnost-vybor
  - nachat-kartu-komanda
  - udalit-kartu-komanda
  - vernut-kartu-komanda
  - para-ili-tochka-vybor
data:
  project: data:proekt
  items: data:karta
  changes: data:pravka
  points: data:tochka
  context: data:kontekst-karty
source: screen
form:
  - field: data:karta.name
    control: TextInput
    required: —
    format: —
    validation: 'название процесса не пустое; проверка при «Добавить»'
    error: text:proekty.karty-proekta.map-name.error
    default: 'нет: процесс называет аналитик'
    autocomplete: 'нет: название процесса'
  - field: data:karta.purpose
    control: Textarea
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе — счётчик знаков'
    error: text:proekty.karty-proekta.purpose.error
    default: 'нет: цель картирования называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.modality
    control: RadioGroup
    required: —
    format: —
    validation: 'выбрана одна модальность; проверка при «Добавить»'
    error: text:proekty.karty-proekta.modality.error
    default: 'нет: модальность — фактический вопрос без правильного ответа, без предвыбора (ux, реестр противоречий № 35)'
    autocomplete: 'нет: выбор из трёх'
  - field: data:karta.boundary-start
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:proekty.karty-proekta.boundary.error
    default: 'нет: начало процесса называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.boundary-end
    control: TextInput
    required: —
    format: —
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:proekty.karty-proekta.boundary.error
    default: 'нет: конец процесса называет аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:kontekst-karty
    control: Textarea
    required: —
    format: 'домен, цели процесса, как он идёт сейчас и что в нём мешает'
    validation: 'не длиннее предела атрибута; проверка при вводе'
    error: text:proekty.karty-proekta.context.error
    default: 'нет: контекст создания пишет аналитик или агент'
    autocomplete: 'нет: свободный текст'
  - field: data:karta.pair
    control: Combobox
    required: —
    format: 'карта этого проекта другой модальности — пара, или точка карты, которую новая карта раскроет'
    validation: 'карта или точка этого проекта; применяется при выборе'
    error: —
    default: 'нет: связь новой карты с другой — решение аналитика'
    autocomplete: 'нет: выбор из карт и точек проекта'
collection:
  task: find
  volume: —
  filters: —
  sort: {by: name, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [karty-v-proekte]
status: draft
---

# karty-proekta

Выбор карт проекта (слово владельца: «сама карта, выбор карт») — карточки карт вкладками «В работе» и «В архиве» и
поиск по названию процесса над ними. В карточке — название процесса, превью карты, модальность, статус словом, когда
была последняя правка и ссылка «Неразобранные правки» с их числом, пока они есть. Карточка открывает карту на холсте,
ссылка — лист неразобранных правок этой карты. Превью — уменьшенная карта целиком: украшение карточки, имя карты уже в
её заголовке, поэтому у картинки пустой текст для экранного чтеца. Подготовки встреч карты — в её файлах (раздел
«Файлы» левой панели), в карточке их нет. Карта есть в файлах стратегии, а в кабинете её нет — она начата файлами:
карточка говорит об этом и ведёт на лист версии, где «Перенести из файлов» ставит её в кабинет одной правкой (канон
общего контекста, «Выгрузка»). Поиск ищет по названию процесса на открытой вкладке; ничего не нашлось — «Карт с таким
названием нет» и «Сбросить поиск» (состояние `empty-filtered` экрана).

Новую карту руками начинают окном «Добавить карту» (форма `РИ-22.Р2`). На виду — то, без чего карту не начать:
название процесса и модальность. Необязательное собрано в свёрнутый раздел с «необязательно» в заголовке: цель
картирования, с чего процесс начинается и чем кончается, контекст создания и «Пара или точка» (конвенция `map.md`). Так
в окне на виду два поля, а не семь (ux 04/07 §1.2). В «Пара или точка» выбирают карту или точку: карта — пара, вторая
модальность того же процесса; точка — новая карта раскроет её подробности (форма `РИ-22.Р4`). Новая карта сразу
открывается на холсте, остальное в паспорте правят потом. Основной путь другой: карту заводит агент (форма `РИ-22.Р1`),
об этом говорит пустое состояние экрана.

Нашла «Добавить» ошибки — вверху окна их сводка, фокус — на первом поле с ошибкой (конвенция `map.md`). Не записал
кабинет новую карту — окно остаётся открытым с введённым, а вверху окна сказано, что повторить. Сообщение — содержимое
окна, а не состояние блока.

«Удалить карту» — с подтверждением (обратимость `confirm`): карта и подготовки её встреч уходят в архив проекта.
«Вернуть из архива» стоит в меню карты на вкладке «В архиве» и на холсте архивной карты. В архивном проекте
(`read-only` экрана) нет «Добавить карту» и пунктов меню: карты только читают. Источник данных — общий с экраном
`karty-v-proekte`.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=md:
        - text:proekty.karty-proekta.title.title
        - ui:Button level=primary action=add:
            - icon:plus
            - text:proekty.karty-proekta.add.action
    - ui:SearchInput:
        - icon:search
        - text:proekty.karty-proekta.search.placeholder
  block-body:
    - ui:Tabs:
        - ui:Tabs.List:
            - ui:Tabs.Tab:
                - text:proekty.karty-proekta.active.tab
            - ui:Tabs.Tab:
                - text:proekty.karty-proekta.archived.tab
        - ui:Tabs.Panel:
            - layout:grid gap=md:
                - ui:Card items=data:karta action=open:
                    - ui:Card.Header:
                        - data:karta.name
                        - ui:Menu:
                            - ui:Menu.Trigger:
                                - ui:IconButton:
                                    - icon:dots
                                    - text:proekty.karty-proekta.more.tooltip
                            - ui:Menu.Content:
                                - ui:Menu.Item action=remove-map:
                                    - text:proekty.karty-proekta.remove.action
                                - ui:Menu.Item action=unarchive:
                                    - text:proekty.karty-proekta.restore.action
                    - ui:Card.Body:
                        - ui:Image value=data:karta
                        - text:proekty.karty-proekta.files-only.caption
                    - ui:Card.Footer:
                        - layout:row wrap=true align=center gap=sm:
                            - ui:Badge value=data:karta.status
                            - data:karta.modality
                            - text:proekty.karty-proekta.last-change.caption
                        - ui:Link action=open:
                            - text:proekty.karty-proekta.changes.link
    - ui:Modal:
        - ui:Modal.Header:
            - text:proekty.karty-proekta.add-dialog.title
        - ui:Modal.Body:
            - layout:stack gap=md:
                - ui:Alert:
                    - text:proekty.karty-proekta.error-summary.inline-message
                    - text:proekty.karty-proekta.add-failed.inline-message
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.karty-proekta.map-name.label
                    - ui:TextInput value=data:karta.name
                    - ui:Field.Error:
                        - text:proekty.karty-proekta.map-name.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.karty-proekta.modality.label
                    - ui:RadioGroup value=data:karta.modality:
                        - ui:RadioGroup.Item:
                            - text:proekty.karty-proekta.modality-as-is.label
                        - ui:RadioGroup.Item:
                            - text:proekty.karty-proekta.modality-to-be.label
                        - ui:RadioGroup.Item:
                            - text:proekty.karty-proekta.modality-hybrid.label
                    - ui:Field.Error:
                        - text:proekty.karty-proekta.modality.error
                - ui:Accordion:
                    - ui:Accordion.Item:
                        - ui:Accordion.Trigger:
                            - text:proekty.karty-proekta.optional.section-title
                        - ui:Accordion.Content:
                            - layout:stack gap=md:
                                - ui:Field:
                                    - ui:Field.Label:
                                        - text:proekty.karty-proekta.purpose.label
                                    - ui:Textarea value=data:karta.purpose
                                    - ui:Field.Hint:
                                        - text:proekty.karty-proekta.purpose.hint
                                    - ui:Field.Error:
                                        - text:proekty.karty-proekta.purpose.error
                                - layout:row align=start gap=sm:
                                    - ui:Field:
                                        - ui:Field.Label:
                                            - text:proekty.karty-proekta.boundary-start.label
                                        - ui:TextInput value=data:karta.boundary-start
                                        - ui:Field.Error:
                                            - text:proekty.karty-proekta.boundary.error
                                    - ui:Field:
                                        - ui:Field.Label:
                                            - text:proekty.karty-proekta.boundary-end.label
                                        - ui:TextInput value=data:karta.boundary-end
                                        - ui:Field.Error:
                                            - text:proekty.karty-proekta.boundary.error
                                - ui:Field:
                                    - ui:Field.Label:
                                        - text:proekty.karty-proekta.context.label
                                    - ui:Textarea value=data:kontekst-karty
                                    - ui:Field.Hint:
                                        - text:proekty.karty-proekta.context.hint
                                    - ui:Field.Error:
                                        - text:proekty.karty-proekta.context.error
                                - ui:Field:
                                    - ui:Field.Label:
                                        - text:proekty.karty-proekta.relation.label
                                    - ui:Combobox value=data:karta.pair:
                                        - ui:Combobox.Option:
                                            - data:karta.name
                                        - ui:Combobox.Option:
                                            - data:tochka.name
                                    - ui:Field.Hint:
                                        - text:proekty.karty-proekta.relation.hint
        - ui:Modal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:proekty.karty-proekta.cancel.action
                - ui:Button level=primary action=add:
                    - text:proekty.karty-proekta.add-submit.action
    - ui:ConfirmModal:
        - ui:ConfirmModal.Header:
            - text:proekty.karty-proekta.remove-confirm.confirm-title
        - ui:ConfirmModal.Body:
            - text:proekty.karty-proekta.remove-confirm.confirm-body
        - ui:ConfirmModal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:proekty.karty-proekta.remove-cancel.action
                - ui:Button level=primary action=remove-map:
                    - text:proekty.karty-proekta.remove-submit.action
```
