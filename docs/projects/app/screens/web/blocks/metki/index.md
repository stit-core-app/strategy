---
slug: metki
name: 'Метки «перепроверить»'
description: 'Метка «перепроверить» у открытого элемента — что изменилось и что проверить, кто и когда поставил — снятие и новая метка'
ui-group: metki
ui-blocks:
  - snyat-metku-komanda
data:
  mark: data:metka
source: screen
form:
  - field: data:metka.why
    control: Textarea
    required: true
    format: —
    validation: 'не пустое; проверка при «Добавить метку»'
    error: text:karta.metki.why.error
    default: 'нет: что изменилось и что проверить, пишет человек'
    autocomplete: 'нет: свободный текст'
used-by-screens: [element]
status: draft
---

# metki

Метка «перепроверить» у открытого элемента (история `РИ-31`) — отметка работы, а не содержание метода (канон общего
контекста, «Метка»): то, на что элемент опирается, изменилось — проверить, держится ли он. Метка одна на элементе: у неё
видны что изменилось и что проверить, кто и когда её поставил. Проверили — «Снять метку» (действие `recheck`): метка
уходит с панели и с карты, уведомление «Метка снята» — 6 с. Открытая метка не даёт сделать карту устойчивой, поэтому её
видно и на знаке карты — отметкой «Перепроверить» (блок `karta-processa`).

Метки нет — «Добавить метку»: поле «Что изменилось и что проверить» и кнопка с тем же именем (действие `add`). Вручную
метку ставят человек и агент (канон общего контекста); блока для этого на карте КРИ нет — долг в заметке экранов.
Метку снимают и ставят и на устойчивой карте: в журнал правок метки не идут и версию не двигают. В архивном проекте и без
связи (`read-only`, `offline` экрана) блок только читают. Сообщение о метке — `ui:Alert`, содержимое панели, а не
состояние блока.

```yaml
tree:
  block-header:
    - text:karta.metki.title.section-title
  block-body:
    - ui:Alert:
        - text:karta.metki.recheck.inline-message
        - data:metka.why
        - layout:row align=center gap=xs:
            - data:metka.by
            - data:metka.at
        - ui:Button level=tertiary action=recheck:
            - text:karta.metki.recheck.action
    - ui:Accordion:
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.metki.add.section-title
            - ui:Accordion.Content:
                - layout:stack gap=sm:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.metki.why.label
                        - ui:Textarea value=data:metka.why
                        - ui:Field.Error:
                            - text:karta.metki.why.error
                    - ui:Button level=secondary action=add:
                        - text:karta.metki.add.action
```
