---
slug: polnota-karty
name: 'Полнота карты'
description: 'Контрольный список полноты карты, решение сделать её устойчивой и возврат устойчивой карты в работу'
ui-group: polnota-karty
ui-blocks:
  - polnota-spisok
  - ustojchivaya-komanda
  - vernut-v-rabotu-komanda
data:
  map: data:karta
  checklist: data:instrukciya
source: screen
collection:
  task: act
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [versiya-i-vygruzka]
status: draft
---

# polnota-karty

Полнота карты (история `РИ-16`): контрольный список полноты из скилла метода и решение приостановить построение.
Сверяет карту со списком сам аналитик. Отметок «выполнено» у строк нет: своих проверок у кабинета нет (форма
`РИ-14.Р1`), а то, что проверяется машиной, показывают находки проверок слоя выше на листе. «Сделать устойчивой» — с
подтверждением (форма `РИ-16.Р1`): статус карты меняет только человек (форма `РИ-16.Р2`). Устойчивую карту дополняют и
дальше: появилась серая зона или поправка — аналитик своим решением возвращает её в работу (форма `РИ-16.Р3`). На
листе видна одна кнопка из двух — по статусу карты. Пока карта устойчивая, холст открывает её только для чтения. В
архивном проекте (`read-only` экрана) кнопок нет.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=md:
        - text:karta.polnota-karty.title.section-title
        - ui:Badge value=data:karta.status
  block-body:
    - ui:List items=data:instrukciya:
        - ui:List.Item:
            - data:instrukciya
  block-footer:
    - layout:row gap=sm:
        - ui:Button level=secondary action=promote:
            - text:karta.polnota-karty.promote.action
        - ui:Button level=tertiary action=reopen:
            - text:karta.polnota-karty.reopen.action
    - ui:ConfirmModal:
        - ui:ConfirmModal.Header:
            - text:karta.polnota-karty.promote-confirm.confirm-title
        - ui:ConfirmModal.Body:
            - text:karta.polnota-karty.promote-confirm.confirm-body
            - text:karta.polnota-karty.promote-back.confirm-body
        - ui:ConfirmModal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:karta.polnota-karty.promote-cancel.action
                - ui:Button level=primary action=promote:
                    - text:karta.polnota-karty.promote-submit.action
```
