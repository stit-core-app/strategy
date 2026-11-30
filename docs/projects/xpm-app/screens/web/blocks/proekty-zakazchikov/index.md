---
slug: proekty-zakazchikov
name: 'Проекты заказчиков'
description: 'Список проектов заказчиков в работе и в архиве: проект подключает агент, аналитик выбирает среди подключённых'
ui-group: proekty-zakazchikov
ui-blocks:
  - proekty-spisok
data:
  items: data:proekt
source: screen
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

Стартовое содержимое кабинета: проекты заказчиков вкладками «В работе» и «В архиве». Проект — стратегия заказчика
целиком (форма `РИ-1.Р4`). Подключает и отключает её агент, а аналитик выбирает среди подключённых (форма `РИ-1.Р5`):
окна подключения в кабинете нет. В строке — имя заказчика, организация и карты проекта, строка открывает карты.
Источник данных общий с экраном: загрузку, пустоту и ошибку описывает экран `vse-proekty`.

У проекта в меню — «Архивировать» на вкладке «В работе» и «Вернуть из архива» на вкладке «В архиве» (действия
`archive` и `unarchive`; заготовка истории `РИ-32`). Архив действует только на этом устройстве: на новом проект
подключается в работе. Архивный проект и его карты только читают — возврат из архива остаётся.

```yaml
tree:
  block-header:
    - text:proekty.proekty-zakazchikov.title.title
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
                    - data:proekt.id
                    - data:proekt.maps
                    - ui:Menu:
                        - ui:Menu.Trigger:
                            - ui:IconButton:
                                - icon:dots
                                - text:proekty.proekty-zakazchikov.more.tooltip
                        - ui:Menu.Content:
                            - ui:Menu.Item action=archive:
                                - text:proekty.proekty-zakazchikov.archive.action
                            - ui:Menu.Item action=unarchive:
                                - text:proekty.proekty-zakazchikov.unarchive.action
```
