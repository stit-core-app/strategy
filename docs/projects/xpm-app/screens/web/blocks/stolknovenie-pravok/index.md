---
slug: stolknovenie-pravok
name: 'Столкновение правок'
description: 'Две правки в одном месте рядом — действующая и пришедшая, у каждой автор и время — и подтверждение одной из них'
ui-group: stolknovenie-pravok
ui-blocks:
  - vybor-pravki-vybor
data:
  change: data:pravka
source: screen
form:
  - field: data:pravka.state
    control: Button
    required: true
    format: 'выбор кнопкой у варианта: «Подтвердить действующую» отклоняет пришедшую правку, «Подтвердить пришедшую» ставит её на место действующей'
    validation: 'один выбор; пока его нет, пришедшая правка ждёт в списке неразобранных и на карту не встаёт'
    error: —
    default: 'нет: какую правку оставить, решает человек — молча ничего не затирается'
    autocomplete: 'нет: выбор из двух'
used-by-screens: [holst, element]
status: draft
---

# stolknovenie-pravok

Появляется у того места, где аналитик правит элемент, когда в нём сошлись две правки (история `РИ-10`). Кроме
человека и агента столкнуться некому (форма `РИ-10.Р2`). Окна поверх карты нет, выбор стоит у знака: на встрече
внимание — людям (принцип опыта vision), а диалог открывает человек, а не система (ux 04/07 §1.2).

Выбор — по канону общего контекста («Версия») и форме `РИ-10.Р4`. На карте остаётся действующая правка, а та, что
пришла со старой версией карты, на карту не встаёт и ждёт выбора. Пришедшей бывает и своя правка, и правка агента.
Обе видны рядом: у каждой — автор, время и что в ней поменялось. Кнопка стоит у своего варианта:

- «Подтвердить действующую» — пришедшая отклоняется (действие `reject`), сообщение — «Оставлена действующая, пришедшая
  отклонена»;
- «Подтвердить пришедшую» — она встаёт на место действующей (действие `confirm`).

Отдельного действия «выбрать» нет, и молча ничего не затирается. Столкновение, которое аналитик отложил, ждёт его во
вкладке «Столкновения» списка неразобранных правок (экран `spisok-pravok`). Блок стоит в состоянии `error-action`
экранов `holst` и `element`.

```yaml
tree:
  block-header:
    - text:karta.stolknovenie-pravok.title.section-title
  block-body:
    - layout:stack gap=sm:
        - text:karta.stolknovenie-pravok.choose.hint
        - layout:row align=start gap=md:
            - layout:stack gap=xs:
                - text:karta.stolknovenie-pravok.current.label
                - data:pravka.by
                - data:pravka.at
                - data:pravka.items
                - ui:Button level=secondary action=reject value=data:pravka.state:
                    - text:karta.stolknovenie-pravok.keep-current.action
            - layout:stack gap=xs:
                - text:karta.stolknovenie-pravok.incoming.label
                - data:pravka.by
                - data:pravka.at
                - data:pravka.items
                - ui:Button level=secondary action=confirm value=data:pravka.state:
                    - text:karta.stolknovenie-pravok.take-incoming.action
```
