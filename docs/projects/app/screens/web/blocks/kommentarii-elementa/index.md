---
slug: kommentarii-elementa
name: 'Комментарии'
description: 'Комментарии элемента — записи по порядку, кто и когда, открыт или решён — ответ, решение, повторное открытие и удаление'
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
    required: true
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

Комментарии открытого элемента: вопрос, сомнение или поправка себе и преемнику — тому, кому передадут карту (форма
`РИ-20.Р1`). Комментарий — записи по порядку: первая и ответы на неё, у каждой видно, кто и когда написал (канон общего
контекста). Комментарий об одном поле элемента называет это поле. Сначала идут открытые комментарии, потом решённые, у
решённого видно, кто и когда его решил.

Действия у комментария:

- «Прокомментировать» — ответ: он переводит в поле внизу, над полем видно, кому ответ, и запись встаёт в этот
  комментарий (форма `РИ-21.Р5`);
- «Решить комментарий» и «Открыть снова» для решённого (формы `РИ-21.Р1`, `РИ-21.Р3`): решённый остаётся у элемента и
  в выгрузке;
- «Удалить комментарий» — без окна. Уведомление «Комментарий удалён» держит «Отменить», а ещё отмена есть на панели
  правки и по Ctrl+Z (форма `РИ-21.Р5`).

Вопрос агента к элементу сразу виден здесь и в открытых комментариях карты (форма `РИ-21.Р4`). Новый комментарий
пишут в поле внизу, кнопка — тоже «Прокомментировать». У линии и барьера своего адреса нет, поэтому их комментарии
стоят у их точки (форма `РИ-20.Р3`): в панели линии или барьера этот блок показывает комментарии точки, и новый
ложится туда же. Элемент удалили — комментарий остаётся с его адресом, пока его не решат: панель удалённого элемента
показывает только комментарии (экран `element`, состояние `not-found`), в них отвечают и их решают, а новый к
удалённому элементу не начинают.

Кабинет не записал комментарий, ответ, решение или удаление — над полем комментария сообщение с «Повторить»,
введённое остаётся в поле.

На устойчивой карте комментарии пишут и решают как обычно: в журнал правок они не идут и версию не двигают (канон общего
контекста). В архивном проекте и без связи (`read-only`, `offline`) их только читают.

```yaml
tree:
  block-header:
    - text:karta.kommentarii-elementa.title.section-title
  block-body:
    - ui:List items=data:kommentariy:
        - ui:List.Item:
            - layout:row align=center gap=sm:
                - ui:Badge value=data:kommentariy.status
                - data:kommentariy.field
            - ui:List items=data:kommentariy.posts:
                - ui:List.Item:
                    - data:kommentariy.posts
            - data:kommentariy.resolved
            - layout:row wrap=true gap=sm:
                - ui:Button level=tertiary action=comment:
                    - text:karta.kommentarii-elementa.reply.action
                - ui:Button level=tertiary action=resolve:
                    - text:karta.kommentarii-elementa.resolve.action
                - ui:Button level=tertiary action=reopen-comment:
                    - text:karta.kommentarii-elementa.reopen.action
                - ui:IconButton action=remove:
                    - icon:trash
                    - text:karta.kommentarii-elementa.remove.tooltip
  block-footer:
    - layout:stack gap=sm:
        - ui:Alert:
            - text:karta.kommentarii-elementa.error-action.inline-message
            - ui:Button level=secondary:
                - text:karta.kommentarii-elementa.retry.action
        - text:karta.kommentarii-elementa.reply-to.caption
        - text:karta.kommentarii-elementa.at-point.caption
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
