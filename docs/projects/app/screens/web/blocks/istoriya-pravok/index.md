---
slug: istoriya-pravok
name: 'История правок'
description: 'История правок открытого элемента, у таблички — всей карты: кто, когда, каким действием, что было и что стало, ответ по правке агента'
ui-group: istoriya-pravok
ui-blocks:
  - istoriya-pravok-spisok
data:
  changes: data:pravka
source: own
collection:
  task: find
  volume: —
  filters: —
  sort: {by: n, direction: desc}
  bulk: —
  narrow: —
used-by-screens: [element]
status: draft
---

# istoriya-pravok

История правок открытого элемента (история `РИ-29`, возможность `open-history`): кто, когда и каким действием его
менял, что было и что стало — только то, что поменялось. У правки агента видно её состояние — «Допущение»,
«Подтверждено» или «Отклонено» — и ответ по ней: кто и когда ответил (канон общего контекста, «Правка»). Табличка карты
открывает историю всей карты. Сначала — последние правки; раздел свёрнут до счётчика, пока его не раскроют, а длинная
история прокручивается в своей части панели.

История только читается: подтвердить или отклонить правку агента можно в списке неразобранных правок (экран
`spisok-pravok`), а отменить последнее своё действие — «Отменить» на панели правки. Источник — свой: журнал правок
приходит отдельно от элемента, и не ответил журнал — панель работает, а у истории сказано, что её не видно.

```yaml
tree:
  block-body:
    - ui:Accordion:
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.istoriya-pravok.title.section-title
            - ui:Accordion.Content:
                - ui:ScrollArea:
                    - ui:List items=data:pravka:
                        - ui:List.Item:
                            - layout:row align=center gap=xs:
                                - data:pravka.action
                                - data:pravka.by
                                - data:pravka.at
                                - ui:Badge value=data:pravka.state
                            - ui:List items=data:pravka.items:
                                - ui:List.Item:
                                    - ui:DescriptionList:
                                        - ui:DescriptionList.Term:
                                            - text:karta.istoriya-pravok.before.label
                                        - ui:DescriptionList.Details:
                                            - data:pravka.items
                                        - ui:DescriptionList.Term:
                                            - text:karta.istoriya-pravok.after.label
                                        - ui:DescriptionList.Details:
                                            - data:pravka.items
                            - layout:row align=center gap=xs:
                                - text:karta.istoriya-pravok.decided.label
                                - data:pravka.decided

states:
  loading-initial:
    block-body:
      - ui:Skeleton:
          - text:karta.istoriya-pravok.loading-initial.status
  error-load:
    block-body:
      - ui:Alert:
          - text:karta.istoriya-pravok.error-load.inline-message
          - ui:Button level=tertiary:
              - text:karta.istoriya-pravok.retry.action
  empty-first-run:
    block-body:
      - ui:EmptyState:
          - text:karta.istoriya-pravok.empty-first-run.empty
  empty-filtered: 'не применимо: у истории правок нет поиска и отбора'
  partial-few: 'не применимо: одна-три правки идут тем же списком — раскладка не меняется'
```
