---
slug: pravki-agenta
name: 'Правки агента'
description: 'Неразобранные правки агента в карте и подготовках: список, что изменилось в выбранной — было и стало, кто и когда — и ответ'
ui-group: pravki-agenta
ui-blocks:
  - nepodtverzhdennye-spisok
  - pravka-info
  - podtverdit-komanda
  - otklonit-komanda
data:
  items: data:pravka
  signature: data:podpis
source: screen
collection:
  task: act
  volume: —
  filters: —
  sort: {by: at, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [spisok-pravok]
status: draft
---

# pravki-agenta

Список неразобранных правок — и карты, и подготовок её встреч (форма `РИ-9.Р2`) — в панели над картой, двумя
вкладками: «Правки агента» — допущения, «Столкновения» — правки, которые столкнулись с другими (канон общего контекста,
статусы `допущение` и `столкновение`). Строка коротко говорит, что изменено — элемент карты или подготовка, — кто и
когда. Порядок — по времени: сначала давние.

Выбрали правку — карта показывает её элемент, а под списком открываются подробности: «Допущение», кто и когда, и все
элементы правки — у каждого что было и что стало, только то, что поменялось (форма `РИ-9.Р3`; ux 05/05 §4.5). Удалённое
агентом остаётся на карте с отметкой «Правка агента», пока на правку нет ответа: «Подтвердить» убирает его с карты,
«Отклонить» оставляет (форма `РИ-9.Р5`). У правки подготовки элемента на карте нет — вместо «Открыть элемент» стоит
«Открыть подготовку».

**Ответ** — над кнопками видно, чьей подписью он ляжет: «Подтверждаете как …» (канон общего контекста, «Кто»).

- «Подтвердить» — формулировки правки становятся подтверждёнными, в правке остаются кто и когда. После ответа
  выбирается следующая правка, и карта переходит к её элементу: разбор идёт подряд;
- «Подтвердить и изменить» — то же подтверждение, но выбор остаётся на этой правке, а у её элемента открывается правка
  руками: так на встрече поправку вносят сразу (истории `РИ-8`, `РИ-9`; канон общего контекста — подтвердить,
  отклонить или подтвердить и поправить);
- «Отклонить» — все элементы правки возвращаются к виду до неё, в истории остаются кто и когда (форма `РИ-9.Р4`).
  Уведомление «Правка отклонена» держит «Отменить», а постоянное место той же отмены — «Отменить» в шапке панели и
  Ctrl+Z: они отменяют последний свой ответ (действие `undo`).

У столкновения вместо этих кнопок — «Подтвердить действующую» и «Подтвердить пришедшую», как у знака на карте (блок
`stolknovenie-pravok`). Подтвердить всё разом нельзя: фактом на карте становится только то, что подтвердил человек
(цель истории `РИ-9`). Когда экран только для чтения (`read-only`, `offline`), кнопок ответа нет: правки читают.

```yaml
tree:
  block-header:
    - layout:row justify=between align=start gap=sm:
        - text:pravki.pravki-agenta.title.section-title
        - layout:row align=center gap=xs:
            - ui:IconButton action=undo:
                - icon:arrow-back-up
                - text:pravki.pravki-agenta.undo.tooltip
            - ui:IconButton:
                - icon:x
                - text:pravki.pravki-agenta.close.tooltip
  block-body:
    - ui:Tabs:
        - ui:Tabs.List:
            - ui:Tabs.Tab:
                - text:pravki.pravki-agenta.assumed.tab
            - ui:Tabs.Tab:
                - text:pravki.pravki-agenta.collisions.tab
        - ui:Tabs.Panel:
            - ui:ScrollArea:
                - ui:List items=data:pravka:
                    - ui:List.Item:
                        - data:pravka.items
                        - data:pravka.by
                        - data:pravka.at
                        - ui:Badge value=data:pravka.state
    - layout:stack gap=sm:
        - text:pravki.pravki-agenta.details.section-title
        - layout:row align=center gap=sm:
            - ui:Badge value=data:pravka.state
            - data:pravka.by
            - data:pravka.at
        - ui:List items=data:pravka.items:
            - ui:List.Item:
                - data:pravka.items
                - ui:DescriptionList:
                    - ui:DescriptionList.Term:
                        - text:pravki.pravki-agenta.before.label
                    - ui:DescriptionList.Details:
                        - data:pravka.items
                    - ui:DescriptionList.Term:
                        - text:pravki.pravki-agenta.after.label
                    - ui:DescriptionList.Details:
                        - data:pravka.items
        - ui:Link action=open:
            - text:pravki.pravki-agenta.to-element.link
        - ui:Link action=open:
            - text:pravki.pravki-agenta.to-prep.link
  block-footer:
    - layout:stack gap=sm:
        - layout:row align=center gap=xs:
            - text:pravki.pravki-agenta.signed-as.caption
            - data:podpis.name
        - layout:row wrap=true justify=end gap=sm:
            - ui:Button level=secondary action=reject:
                - text:pravki.pravki-agenta.reject.action
            - ui:Button level=secondary action=confirm:
                - text:pravki.pravki-agenta.confirm-edit.action
            - ui:Button level=primary action=confirm:
                - text:pravki.pravki-agenta.confirm.action
        - text:pravki.pravki-agenta.collision.hint
        - layout:row wrap=true justify=end gap=sm:
            - ui:Button level=secondary action=reject:
                - text:pravki.pravki-agenta.keep-current.action
            - ui:Button level=secondary action=confirm:
                - text:pravki.pravki-agenta.take-incoming.action
```
