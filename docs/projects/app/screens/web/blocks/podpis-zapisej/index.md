---
slug: podpis-zapisej
name: 'Подпись'
description: 'Подпись — имя или роль, которой подписаны правки, комментарии, метки, подтверждения и ответы; поле окна «Задать подпись»'
ui-group: podpis-zapisej
ui-blocks:
  - podpis-vvod
data:
  signature: data:podpis
source: own
form:
  - field: data:podpis.name
    control: TextInput
    required: true
    format: 'имя или роль словами, например «аналитик студии»'
    validation: 'не пустое и не длиннее предела атрибута; проверка при «Задать подпись»'
    error: text:podpis.podpis-zapisej.name.error
    default: 'подпись, заданная раньше; её нет — поле пустое'
    autocomplete: 'нет: подпись — строка настроек кабинета, а не данные учётной записи'
used-by-screens: []
status: draft
---

# podpis-zapisej

Подпись (история `РИ-28`, узел `nastrojka-podpisi`) — имя или роль, которой подписаны правки, комментарии, метки,
подтверждения и ответы; учётной записи за ней нет (канон общего контекста, «Кто»). Блок — содержимое окна «Задать
подпись» в обоих каркасах: окно открывает пункт «Подпись» меню кабинета из любого раздела, и то же окно кабинет
открывает перед первой записью, когда подписи нет. Своего экрана и адреса у узла нет: подпись задают поверх того, что
открыто, и введённое в поле правки остаётся на месте.

Над полем сказано, зачем подпись: перед первой записью — что без неё правку не записать, из меню — где она стоит. Кнопки
окна — «Закрыть» и «Задать подпись» (действие `set`) — в каркасе. Задали подпись перед первой записью — окно
закрывается, и правка записывается; из меню — окно говорит «Подпись задана». Подпись живёт только в базе кабинета: в
выгрузку она не идёт. Источник — свой, отсюда состояния блока.

```yaml
tree:
  block-body:
    - layout:stack gap=md:
        - text:podpis.podpis-zapisej.why.body
        - ui:Field:
            - ui:Field.Label:
                - text:podpis.podpis-zapisej.name.label
            - ui:TextInput value=data:podpis.name
            - ui:Field.Hint:
                - text:podpis.podpis-zapisej.name.hint
            - ui:Field.Error:
                - text:podpis.podpis-zapisej.name.error

states:
  loading-initial:
    block-body:
      - ui:Skeleton:
          - text:podpis.podpis-zapisej.loading-initial.status
  error-load:
    block-body:
      - ui:Alert:
          - text:podpis.podpis-zapisej.error-load.inline-message
          - ui:Button level=tertiary:
              - text:podpis.podpis-zapisej.retry.action
  error-action:
    block-body:
      - layout:stack gap=md:
          - ui:Alert:
              - text:podpis.podpis-zapisej.error-action.inline-message
          - ui:Field:
              - ui:Field.Label:
                  - text:podpis.podpis-zapisej.name.label
              - ui:TextInput value=data:podpis.name
  success:
    block-body:
      - layout:stack gap=md:
          - ui:Field:
              - ui:Field.Label:
                  - text:podpis.podpis-zapisej.name.label
              - ui:TextInput value=data:podpis.name
          - text:podpis.podpis-zapisej.set.status
```
