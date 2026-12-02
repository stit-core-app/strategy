---
slug: pravki-agenta
name: 'Правки агента'
description: 'Неразобранные правки карты и её подготовок: отбор, список и разбор выбранной — где, было и стало, кто и когда — с ответом'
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
  filters: [state]
  sort: {by: at, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [spisok-pravok]
status: draft
---

# pravki-agenta

Лист неразобранных правок по образцу Карты реализации историй (слово владельца: «отличный раздел… очень удобно»):
слева — список, правее — разбор выбранной правки, а столкновение выбранной стоит колонкой справа (блок
`stolknovenie-pravok`). Список один — и для карты, и для подготовок её встреч (форма `РИ-9.Р2`). Над ним — заголовок
с числом неразобранных, «Отменить последний ответ» и отбор: «Все», «Допущения» — правки агента без ответа,
«Столкновения» — правки, которые столкнулись с другими (канон общего контекста, статусы `допущение` и `столкновение`).
Слово «фильтр» в подписях не пишется (общие строки приложений методов). Строка списка — статус словом, когда, что и
где изменено — элемент карты или часть подготовки — и кто. Порядок — по времени: сначала давние.

**Разбор выбранной правки** — «Правка» с её номером в журнале и статусом, кто и когда, и таблица «где — было — стало»:
у каждого элемента правки только то, что поменялось (форма `РИ-9.Р3`; ux 05/05 §4.5). Удалённое агентом остаётся на
карте с отметкой «Правка агента», пока на правку нет ответа: «Подтвердить» убирает его с карты, «Отклонить» оставляет
(форма `РИ-9.Р5`). Над кнопками видно, чьей подписью ляжет ответ: «Подтверждаете как …» (канон общего контекста,
«Кто»). Ответы:

- «Подтвердить» — главная кнопка: формулировки правки становятся подтверждёнными, в правке остаются кто и когда. После
  ответа выбирается следующая правка — разбор идёт подряд;
- «Подтвердить и изменить» — то же подтверждение, а место правки открывается для правки руками: на карте — в панели
  элемента, у подготовки — на её листе (канон общего контекста — подтвердить, отклонить или подтвердить и поправить);
- «Отклонить» — все элементы правки возвращаются к виду до неё, в истории остаются кто и когда (форма `РИ-9.Р4`).
  Уведомление «Правка отклонена» держит «Отменить», а постоянное место той же отмены — «Отменить последний ответ» над
  списком и Ctrl+Z (действие `undo`);
- «Открыть запись» — ссылка к месту правки: элемент на карте или часть листа подготовки. Слово — из образца Карты
  реализации историй, одно на все методы.

У выбранного столкновения в разборе нет кнопок ответа: выбор стоит в колонке справа — «Подтвердить действующую» или
«Подтвердить пришедшую». Подтвердить всё разом нельзя: фактом на карте становится только то, что подтвердил человек
(цель истории `РИ-9`). Когда экран только для чтения (`read-only`, `offline`), кнопок ответа нет: правки читают.

```yaml
tree:
  block-header:
    - layout:stack gap=sm:
        - layout:row justify=between align=center gap=md:
            - text:pravki.pravki-agenta.title.title
            - ui:IconButton action=undo:
                - icon:arrow-back-up
                - text:pravki.pravki-agenta.undo.tooltip
        - ui:SegmentedControl:
            - ui:SegmentedControl.Item:
                - text:pravki.pravki-agenta.all.tab
            - ui:SegmentedControl.Item:
                - text:pravki.pravki-agenta.assumed.tab
            - ui:SegmentedControl.Item:
                - text:pravki.pravki-agenta.collisions.tab
  block-body:
    - ui:ScrollArea:
        - ui:List items=data:pravka:
            - ui:List.Item:
                - ui:Badge value=data:pravka.state
                - data:pravka.at
                - data:pravka.items
                - data:pravka.by
  block-aside:
    - layout:stack gap=md:
        - layout:row align=center gap=sm:
            - text:pravki.pravki-agenta.details.section-title
            - ui:Badge value=data:pravka.state
        - ui:DescriptionList:
            - ui:DescriptionList.Term:
                - text:pravki.pravki-agenta.who.label
            - ui:DescriptionList.Details value=data:pravka.by
            - ui:DescriptionList.Term:
                - text:pravki.pravki-agenta.when.label
            - ui:DescriptionList.Details value=data:pravka.at
        - ui:Table items=data:pravka.items:
            columns:
              - {field: data:pravka.items, label: text:pravki.pravki-agenta.where.column-header}
              - {field: data:pravka.items, label: text:pravki.pravki-agenta.before.column-header}
              - {field: data:pravka.items, label: text:pravki.pravki-agenta.after.column-header}
        - layout:row align=center gap=xs:
            - text:pravki.pravki-agenta.signed-as.caption
            - data:podpis.name
        - layout:row wrap=true align=center gap=sm:
            - ui:Button level=primary action=confirm:
                - text:pravki.pravki-agenta.confirm.action
            - ui:Button level=secondary action=confirm:
                - text:pravki.pravki-agenta.confirm-edit.action
            - ui:Button level=secondary action=reject:
                - text:pravki.pravki-agenta.reject.action
            - ui:Link action=open:
                - text:pravki.pravki-agenta.to-record.link
```
