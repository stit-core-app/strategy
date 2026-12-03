---
slug: otvet-na-nakhodku
name: 'Ответ на находку'
description: 'Ответ на выбранную находку: нужна правка, так задумано или находка ложная — у двух последних с причиной'
ui-group: otvet-na-nakhodku
ui-blocks:
  - otvet-na-nakhodku-vybor
data:
  finding: data:nakhodka
source: screen
form:
  - field: data:nakhodka.state
    control: RadioGroup
    required: true
    format: 'три ответа: «Нужна правка» — править, «Так задумано» — принята, «Находка ложная» — ложная'
    validation: 'выбран один ответ; проверка при «Ответить»'
    error: text:karta.otvet-na-nakhodku.answer-choice.error
    default: 'нет: ответ на находку — решение человека'
    autocomplete: 'нет: выбор из трёх'
  - field: data:nakhodka.decided
    control: Textarea
    required: —
    format: 'почему так задумано или почему находка ложная'
    validation: 'не пустое у «Так задумано» и «Находка ложная»; проверка при «Ответить»'
    error: text:karta.otvet-na-nakhodku.answer-why.error
    default: 'нет: причину называет человек'
    autocomplete: 'нет: свободный текст'
used-by-screens: [holst]
status: draft
---

# otvet-na-nakhodku

Ответ на находку (история `РИ-30`) — под списком находок в панели у правого края полотна. Выбранная в списке находка
открывает этот блок: в нём её строка и три ответа — «Нужна правка», «Так задумано» или «Находка ложная» (действие
`answer`). У двух последних нужна причина: без неё ответ не записать. Ответ видно и у самой находки в списке — какой,
кто, когда и почему (канон общего контекста, «Находка аудита»: решения `принята` и `ложная` не всплывают снова, пока
есть их элемент).

Ответ записан — на месте «Ответить» встаёт «Отменить» той же ширины: из любого ответа находка снова «открыта» и ждёт
ответа, введённое цело. У находки проверки карты «Так задумано» и «Находка ложная» — запись в файле находок, а «Нужна
правка» — метка кабинета, только в базе: в файл она не идёт, утилита показывает находку снова, пока карту не поправят,
но из открытых находка уходит. «Отменить» у такой находки убирает запись или метку.

Ошибку проверки карты ответом не закрыть: у неё вместо ответов сказано, что её исправляют. Ответить на находку можно и на
устойчивой карте — в журнал правок ответ не идёт и версию не двигает; в архивном проекте и без связи (`read-only`,
`offline` экрана) блока нет. Источник данных общий с экраном: находку даёт панель находок, без выбора блок не показан.

```yaml
tree:
  block-header:
    - text:karta.otvet-na-nakhodku.title.section-title
  block-body:
    - layout:stack gap=sm:
        - data:nakhodka.title
        - text:karta.otvet-na-nakhodku.error-not-answered.caption
        - ui:Field:
            - ui:Field.Label:
                - text:karta.otvet-na-nakhodku.answer-choice.label
            - ui:RadioGroup value=data:nakhodka.state:
                - ui:RadioGroup.Item:
                    - text:karta.otvet-na-nakhodku.answer-fix.label
                - ui:RadioGroup.Item:
                    - text:karta.otvet-na-nakhodku.answer-accepted.label
                - ui:RadioGroup.Item:
                    - text:karta.otvet-na-nakhodku.answer-false.label
            - ui:Field.Error:
                - text:karta.otvet-na-nakhodku.answer-choice.error
        - ui:Field:
            - ui:Field.Label:
                - text:karta.otvet-na-nakhodku.answer-why.label
            - ui:Textarea value=data:nakhodka.decided
            - ui:Field.Error:
                - text:karta.otvet-na-nakhodku.answer-why.error
  block-footer:
    - ui:Button level=secondary action=answer:
        - text:karta.otvet-na-nakhodku.answer.action
    - ui:Button level=secondary action=answer:
        - text:karta.otvet-na-nakhodku.answer-undo.action
```
