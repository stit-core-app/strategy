---
slug: proekty-zakazchikov
name: 'Проекты заказчиков'
description: 'Список «Проекты»: встроенные проекты и проекты заказчиков; проект заказчика подключает агент, аналитик выбирает среди подключённых'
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

Стартовое содержимое кабинета — список «Проекты»: встроенные проекты и проекты заказчиков. Проект — стратегия
заказчика целиком (форма `РИ-1.Р4`). Подключает и отключает её агент, а аналитик выбирает среди подключённых (форма
`РИ-1.Р5`): окна подключения в кабинете нет. Первыми стоят встроенные проекты «stit-core» и «Сеть клиник», за ними —
подключённые проекты заказчиков по имени. Строка открывает карты проекта. Источник данных общий с экраном: загрузку,
пустоту и ошибку описывает экран `vse-proekty`.

Строку проекта не перегружаем (слово владельца). В ней имя, под ним описание одной строкой (`proekt.description`): у
встроенного проекта — из описи образа, у проекта заказчика — то, что агент передал при подключении; нет описания — нет
и строки. Ниже сведения через «·»: число карт или «Карт пока нет», «Последняя правка» и «Неразобранные правки» — две
последние части, только когда они есть (данные `maps`, `last_change`, `pending`). Организацию в строке не показываем.

Вкладки «В работе» и «В архиве» стоят, только когда в архиве есть проект; иначе — просто список. Последний проект ушёл
из архива, пока открыта вкладка «В архиве», — список возвращается к основному виду без вкладок. Меню проекта — архив и
возврат из него — блок `arkhiv-proekta` (история `РИ-32`), оно есть только у проектов заказчиков: встроенные в архив не
уходят. Архивный проект и его карты только читают.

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
                    - data:proekt.description
                    - layout:row wrap=true align=center gap=xs:
                        - text:proekty.proekty-zakazchikov.maps.caption
                        - text:proekty.proekty-zakazchikov.no-maps.caption
                        - text:proekty.proekty-zakazchikov.last-change.caption
                        - text:proekty.proekty-zakazchikov.changes.caption
```
