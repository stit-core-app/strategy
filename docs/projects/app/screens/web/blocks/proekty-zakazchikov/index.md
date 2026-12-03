---
slug: proekty-zakazchikov
name: 'Проекты заказчиков'
description: 'Плитки «Проекты»: встроенные проекты и проекты заказчиков со снимком карты и картами ссылками; проект заказчика подключает агент, аналитик выбирает среди подключённых'
ui-group: proekty-zakazchikov
ui-blocks:
  - proekty-spisok
data:
  items: data:proekt
  maps: data:karta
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

Стартовое содержимое кабинета — плитки «Проекты»: встроенные проекты и проекты заказчиков. Проект — стратегия
заказчика целиком (форма `РИ-1.Р4`). Подключает и отключает её агент, а аналитик выбирает среди подключённых (форма
`РИ-1.Р5`): окна подключения в кабинете нет. Первыми стоят встроенные проекты «stit-core» и «Сеть клиник», за ними —
подключённые проекты заказчиков по имени. Плитка открывает карты проекта. Источник данных общий с экраном: загрузку,
пустоту и ошибку описывает экран `vse-proekty`.

Плитки делят всю ширину листа, как карточки карт проекта (MapCard, «Плитка проекта»): выбор виден сразу — по снимку
карты и самим картам. Строку проекта по-прежнему не перегружаем: в плитке только то, по чему выбирают. Сверху вниз:

- имя и описание до двух строк (`proekt.description`): у встроенного проекта — из описи образа, у проекта заказчика —
  то, что агент передал при подключении; нет описания — нет и строки;
- снимок карты проекта, правленной последней, — тот же, что у этой карты на экране `karty-v-proekte`; это украшение,
  текст для чтеца пустой. Карт нет — на месте снимка «Карт пока нет», пока снимок готовится — пустой лист;
- до трёх карт ссылками, последняя правленная — первой: ссылка открывает карту сразу, минуя карты проекта; карт больше
  трёх — ещё ссылка «Все карты: N» на карты проекта;
- внизу сведения через «·»: число карт, «Последняя правка» и «Неразобранные правки» — две последние части, только когда
  они есть (данные `maps`, `last_change`, `pending`).

Вся плитка ведёт к картам проекта; ссылки карт и меню проекта лежат над ней. Карты и снимок берутся тем же запросом, что
на экране `karty-v-proekte`, по плиткам в видимой части. Организацию в плитке не показываем.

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
            - layout:grid gap=md:
                - ui:Card items=data:proekt action=open:
                    - ui:Card.Header:
                        - data:proekt.name
                        - data:proekt.description
                    - ui:Card.Body:
                        - ui:Image value=data:karta
                        - text:proekty.proekty-zakazchikov.no-maps.caption
                        - ui:List items=data:karta:
                            - text:proekty.proekty-zakazchikov.maps-list.aria
                            - ui:List.Item:
                                - ui:Link action=open:
                                    - data:karta.name
                        - ui:Link action=open:
                            - text:proekty.proekty-zakazchikov.more-maps.link
                    - ui:Card.Footer:
                        - layout:row wrap=true align=center gap=xs:
                            - text:proekty.proekty-zakazchikov.maps.caption
                            - text:proekty.proekty-zakazchikov.last-change.caption
                            - text:proekty.proekty-zakazchikov.changes.caption
```
