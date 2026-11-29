---
slug: stolknovenie-pravok
name: 'Столкновение правок'
description: 'Две правки одного элемента рядом — своя и агента — и выбор той, которая останется на карте'
ui-group: stolknovenie-pravok
ui-blocks:
  - vybor-pravki-vybor
data:
  change: data:pravka
source: screen
form:
  - field: data:pravka
    control: RadioGroup
    required: true
    format: —
    validation: 'выбрана одна из двух правок; проверка при «Подтвердить выбранную»'
    error: text:karta.stolknovenie-pravok.choice.error
    default: 'нет: какую правку оставить, решает человек — молча ничего не затирается'
    autocomplete: 'нет: выбор из двух'
used-by-screens: [holst, element]
status: draft
---

# stolknovenie-pravok

Появляется у того места, где аналитик правит элемент, когда в этом элементе сошлись его правка и правка агента
(история `РИ-10`). Видны обе: под каждым вариантом — что в нём поменялось, и аналитик выбирает одну. Кроме человека и
агента столкнуться некому (форма `РИ-10.Р2`). Окна поверх карты нет, выбор стоит у редактора: на встрече внимание —
людям (принцип опыта vision), а диалог открывает человек, не система (ux 04/07 §1.2).

Выбор исполняется по канону общего контекста («Версия»). На карте остаётся действующая правка, а та, что пришла со
старой версией карты, ждёт решения со статусом «столкновение». Пришедшей бывает и своя правка, и правка агента.
Выбрали пришедшую — `confirm` ставит её на место действующей, выбрали действующую — пришедшая уходит `reject`.
Отдельного действия «выбрать» нет. Столкновение, которое аналитик отложил, ждёт его в списке неподтверждённых правок
(экран `spisok-pravok`). Блок стоит в состоянии `error-action` экранов `holst` и `element`.

```yaml
tree:
  block-header:
    - text:karta.stolknovenie-pravok.title.section-title
  block-body:
    - ui:Field:
        - ui:Field.Label:
            - text:karta.stolknovenie-pravok.choice.label
        - ui:RadioGroup value=data:pravka:
            - ui:RadioGroup.Item:
                - text:karta.stolknovenie-pravok.mine.label
                - data:pravka
            - ui:RadioGroup.Item:
                - text:karta.stolknovenie-pravok.agent.label
                - data:pravka
        - ui:Field.Error:
            - text:karta.stolknovenie-pravok.choice.error
  block-footer:
    - layout:row justify=end gap=sm:
        - ui:Button level=secondary action=confirm:
            - text:karta.stolknovenie-pravok.confirm.action
```
