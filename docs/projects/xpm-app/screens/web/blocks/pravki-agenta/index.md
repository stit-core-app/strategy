---
slug: pravki-agenta
name: 'Правки агента'
description: 'Неподтверждённые правки агента в карте и подготовках одним списком, подробности выбранной и решение по ней'
ui-group: pravki-agenta
ui-blocks:
  - nepodtverzhdennye-spisok
  - pravka-info
  - podtverdit-komanda
  - otklonit-komanda
data:
  items: data:pravka
source: screen
collection:
  task: act
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [spisok-pravok]
status: draft
---

# pravki-agenta

Список неподтверждённых правок — и карты, и подготовок её встреч (форма `РИ-9.Р2`) — в панели над картой. Строка
коротко говорит, какой элемент агент изменил, что сделал и когда. Выбрали правку — карта показывает её элемент,
удалённый — на его прежнем месте, а под списком открываются подробности: было и стало, только то, что поменялось, кто
и когда (форма `РИ-9.Р3`).

Решение — одно на выбранную правку:

- «Подтвердить» — формулировки становятся подтверждёнными, в правке остаются кто и когда;
- «Отклонить» — элемент возвращается к виду до правки, в истории остаются кто и когда (форма `РИ-9.Р4`); вернуть
  правку можно из уведомления кнопкой «Отменить».

После решения выбирается следующая правка, и карта переходит к её элементу: разбор идёт подряд, без возвратов к
списку. Подтвердить всё разом нельзя: фактом на карте становится только то, что подтвердил человек (цель истории
`РИ-9`).

Столкновение стоит в том же списке (канон общего контекста: статусы «допущение» и «столкновение»). У него видны оба
значения: «Подтвердить» ставит пришедшее, «Отклонить» оставляет то, что на карте, — это и говорит пояснение над
кнопками. У правки подготовки элемента на карте нет: вместо «Открыть элемент» стоит «Открыть подготовку».

«Подтвердить и поправить» из канона — два шага: подтвердить правку здесь и изменить элемент на карте. Отдельного
действия в словаре продукта нет — долг в заметке экранов.

```yaml
tree:
  block-header:
    - layout:row justify=between align=start gap=sm:
        - text:pravki.pravki-agenta.title.section-title
        - ui:IconButton:
            - icon:x
            - text:pravki.pravki-agenta.close.tooltip
  block-body:
    - ui:Tabs:
        - ui:Tabs.List:
            - ui:Tabs.Tab:
                - text:pravki.pravki-agenta.all.tab
            - ui:Tabs.Tab:
                - text:pravki.pravki-agenta.map.tab
            - ui:Tabs.Tab:
                - text:pravki.pravki-agenta.preps.tab
        - ui:Tabs.Panel:
            - ui:ScrollArea:
                - ui:List items=data:pravka:
                    - ui:List.Item:
                        - data:pravka
                        - ui:Badge:
                            - text:pravki.pravki-agenta.collision.badge
    - layout:stack gap=sm:
        - text:pravki.pravki-agenta.details.section-title
        - ui:DescriptionList items=data:pravka
        - ui:Link:
            - text:pravki.pravki-agenta.to-element.link
        - ui:Link:
            - text:pravki.pravki-agenta.to-prep.link
  block-footer:
    - layout:stack gap=sm:
        - text:pravki.pravki-agenta.collision.body
        - layout:row justify=end gap=sm:
            - ui:Button level=secondary action=reject:
                - text:pravki.pravki-agenta.reject.action
            - ui:Button level=primary action=confirm:
                - text:pravki.pravki-agenta.confirm.action
```
