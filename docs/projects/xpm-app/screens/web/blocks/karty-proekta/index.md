---
slug: karty-proekta
name: 'Карты проекта'
description: 'Карты процессов проекта в работе и в архиве, новая карта с чистого листа и удаление карты в архив'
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
  points: data:tochka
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
  # граница картирования, пара карты и точка, которую раскрывает подробная карта, — атрибутов у объекта «Карта» нет
  # (object.md): поля в дереве — без привязки к данным до /project-deep-dive xpm-app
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

Карты одного проекта вкладками «В работе» и «В архиве». В строке карты — название процесса, модальность, статус словом
и цель картирования; строка открывает карту на холсте, а ссылка ведёт к подготовке встречи. Подготовки у карты ещё нет
— вместо ссылки сказано, что её собирает агент (форма `РИ-3.Р1`).

Новую карту руками начинают окном «Добавить карту». В нём пять полей: название процесса, цель и граница картирования
(необязательные), модальность и «Пара или точка» — тоже необязательное. В нём выбирают карту или точку: карта —
пара, вторая модальность того же процесса; точка — новая карта раскроет её подробности (форма `РИ-22.Р4`). Новая карта
сразу открывается на холсте. Основной путь другой: карту заводит агент (форма `РИ-22.Р1`), об этом говорит пустое
состояние экрана.

«Удалить карту» — с подтверждением (обратимость `confirm`): карта и подготовки её встреч уходят в архив проекта.
«Вернуть из архива» стоит в меню карты на вкладке «В архиве» и на холсте архивной карты. Источник данных — общий с
экраном `karty-v-proekte`.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=md:
        - layout:stack gap=xs:
            - ui:Link:
                - text:proekty.karty-proekta.all-projects.link
            - text:proekty.karty-proekta.title.title
        - ui:Button level=primary action=add:
            - icon:plus
            - text:proekty.karty-proekta.add.action
  block-body:
    - ui:Tabs:
        - ui:Tabs.List:
            - ui:Tabs.Tab:
                - text:proekty.karty-proekta.active.tab
            - ui:Tabs.Tab:
                - text:proekty.karty-proekta.archived.tab
        - ui:Tabs.Panel:
            - ui:List items=data:karta:
                - ui:List.Item:
                    - data:karta.name
                    - data:karta.modality
                    - ui:Badge value=data:karta.status
                    - data:karta.purpose
                    - ui:Link:
                        - text:proekty.karty-proekta.prep.link
                    - text:proekty.karty-proekta.no-prep.caption
                    - ui:Menu:
                        - ui:Menu.Trigger:
                            - ui:IconButton:
                                - icon:dots
                                - text:proekty.karty-proekta.more.tooltip
                        - ui:Menu.Content:
                            - ui:Menu.Item action=remove-map:
                                - text:proekty.karty-proekta.remove.action
                            - ui:Menu.Item:
                                - text:proekty.karty-proekta.restore.action
    - ui:Modal:
        - ui:Modal.Header:
            - text:proekty.karty-proekta.add-dialog.title
        - ui:Modal.Body:
            - layout:stack gap=md:
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.karty-proekta.map-name.label
                    - ui:TextInput value=data:karta.name
                    - ui:Field.Error:
                        - text:proekty.karty-proekta.map-name.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.karty-proekta.purpose.label
                    - ui:Textarea value=data:karta.purpose
                    - ui:Field.Hint:
                        - text:proekty.karty-proekta.purpose.hint
                    - ui:Field.Error:
                        - text:proekty.karty-proekta.purpose.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.karty-proekta.boundary.label
                    - ui:TextInput
                    - ui:Field.Hint:
                        - text:proekty.karty-proekta.boundary.hint
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.karty-proekta.modality.label
                    - ui:RadioGroup value=data:karta.modality
                    - ui:Field.Error:
                        - text:proekty.karty-proekta.modality.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.karty-proekta.relation.label
                    - ui:Combobox items=data:karta:
                        - ui:Combobox.Option:
                            - data:tochka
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
            - text:proekty.karty-proekta.remove-restore.confirm-body
        - ui:ConfirmModal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:proekty.karty-proekta.remove-cancel.action
                - ui:Button level=primary action=remove-map:
                    - text:proekty.karty-proekta.remove-submit.action
```
