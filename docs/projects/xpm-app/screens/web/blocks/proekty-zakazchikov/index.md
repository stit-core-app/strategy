---
slug: proekty-zakazchikov
name: 'Проекты заказчиков'
description: 'Список проектов заказчиков в работе и в архиве и подключение стратегии нового заказчика'
ui-group: proekty-zakazchikov
ui-blocks:
  - proekty-spisok
  - strategiya-podklyuchit-komanda
data:
  items: data:proekt
source: screen
form:
  - field: data:proekt.name
    control: TextInput
    required: —
    format: —
    validation: 'название не пустое и не повторяет название другого проекта; проверка при подключении'
    error: text:proekty.proekty-zakazchikov.name.error
    default: 'нет: проект называет аналитик — обычно именем заказчика'
    autocomplete: 'нет: название проекта, а не данные того, кто вводит'
  # путь к стратегии заказчика на этом устройстве — атрибута у объекта «Проект» нет (object.md): запись поля — после
  # /project-deep-dive xpm-app, поле в дереве — без привязки к данным
collection:
  task: find
  volume: —
  filters: —
  sort: {by: name, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [vse-proekty]
status: draft
---

# proekty-zakazchikov

Стартовое содержимое кабинета: проекты заказчиков вкладками «В работе» и «В архиве» и подключение стратегии нового
заказчика. Проект — подключённая стратегия заказчика целиком (форма `РИ-1.Р4`), поэтому команда называется
«Подключить стратегию», а окно спрашивает два поля: путь к стратегии на этом устройстве и название проекта. В строке —
название и карты проекта, строка открывает карты. Источник данных — общий с экраном: загрузку, пустоту и ошибку
описывает экран `vse-proekty`.

Архивный проект только читают — так же открываются и его карты. Как проект уходит в архив и возвращается, карта КРИ не
говорит — вопрос в заметке экранов, поэтому команд для этого в списке нет.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=md:
        - text:proekty.proekty-zakazchikov.title.title
        - ui:Button level=primary action=add:
            - icon:plus
            - text:proekty.proekty-zakazchikov.connect.action
  block-body:
    - ui:Tabs:
        - ui:Tabs.List:
            - ui:Tabs.Tab:
                - text:proekty.proekty-zakazchikov.active.tab
            - ui:Tabs.Tab:
                - text:proekty.proekty-zakazchikov.archived.tab
        - ui:Tabs.Panel:
            - ui:List items=data:proekt:
                - ui:List.Item:
                    - data:proekt.name
                    - data:proekt.maps
    - ui:Modal:
        - ui:Modal.Header:
            - text:proekty.proekty-zakazchikov.connect-dialog.title
        - ui:Modal.Body:
            - layout:stack gap=md:
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.proekty-zakazchikov.path.label
                    - ui:TextInput
                    - ui:Field.Hint:
                        - text:proekty.proekty-zakazchikov.path.hint
                    - ui:Field.Error:
                        - text:proekty.proekty-zakazchikov.path.error
                - ui:Field:
                    - ui:Field.Label:
                        - text:proekty.proekty-zakazchikov.name.label
                    - ui:TextInput value=data:proekt.name
                    - ui:Field.Hint:
                        - text:proekty.proekty-zakazchikov.name.hint
                    - ui:Field.Error:
                        - text:proekty.proekty-zakazchikov.name.error
        - ui:Modal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:proekty.proekty-zakazchikov.cancel.action
                - ui:Button level=primary action=add:
                    - text:proekty.proekty-zakazchikov.connect-submit.action
```
