---
slug: kommentarii-elementa
name: 'Комментарии'
description: 'Ветки комментариев у элемента — вопрос и ответы по порядку, открыта ветка или решена — и поле нового комментария'
ui-group: kommentarii-elementa
ui-blocks:
  - kommentarii-spisok
  - zametka-vvod
  - reshit-komanda
  - otkryt-snova-komanda
  - udalit-kommentariy-komanda
data:
  comments: data:kommentariy
source: screen
form:
  - field: data:kommentariy.text
    control: Textarea
    required: —
    format: —
    validation: 'текст не пустой; проверка при «Прокомментировать»'
    error: text:karta.kommentarii-elementa.text.error
    default: 'нет: вопрос, сомнение или поправку пишет человек'
    autocomplete: 'нет: свободный текст'
collection:
  task: act
  volume: —
  filters: —
  sort: {by: status, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [element]
status: draft
---

# kommentarii-elementa

Ветки комментариев открытого элемента: вопрос, сомнение или поправка себе и преемнику — тому, кому передадут карту
(форма `РИ-20.Р1`). Ветка — записи по порядку: первая и ответы на неё, у каждой видно, кто и когда написал (канон
общего контекста). Автор и текст в дереве повторяются на каждую запись ветки; записей и времени в глоссарии нет —
долг в заметке экранов.

Сначала идут открытые ветки, потом решённые. Решённая остаётся у элемента и в выгрузке, её можно открыть снова (формы
`РИ-21.Р1`, `РИ-21.Р3`); ненужную ветку удаляют, а вернуть её можно из уведомления. Вопрос агента к элементу сразу
появляется здесь и в списке открытых комментариев карты (форма `РИ-21.Р4`).

Новый комментарий пишут в поле внизу. «Ответить» у ветки переводит в то же поле: подпись называет, кому ответ, а
запись встаёт в эту ветку. Ответы есть в каноне общего контекста, а блока ответа на карте КРИ нет — тоже долг.

```yaml
tree:
  block-header:
    - text:karta.kommentarii-elementa.title.section-title
  block-body:
    - ui:List items=data:kommentariy:
        - ui:List.Item:
            - ui:Badge value=data:kommentariy.status
            - layout:stack gap=2xs:
                - data:kommentariy.author
                - data:kommentariy.text
            - layout:row gap=sm:
                - ui:Button level=tertiary action=comment:
                    - text:karta.kommentarii-elementa.reply.action
                - ui:Button level=tertiary action=resolve:
                    - text:karta.kommentarii-elementa.resolve.action
                - ui:Button level=tertiary:
                    - text:karta.kommentarii-elementa.reopen.action
                - ui:IconButton action=remove:
                    - icon:trash
                    - text:karta.kommentarii-elementa.remove.tooltip
  block-footer:
    - layout:stack gap=sm:
        - ui:Field:
            - ui:Field.Label:
                - text:karta.kommentarii-elementa.text.label
            - ui:Textarea value=data:kommentariy.text
            - ui:Field.Hint:
                - text:karta.kommentarii-elementa.text.hint
            - ui:Field.Error:
                - text:karta.kommentarii-elementa.text.error
        - ui:Button level=secondary action=comment:
            - text:karta.kommentarii-elementa.comment.action
```
