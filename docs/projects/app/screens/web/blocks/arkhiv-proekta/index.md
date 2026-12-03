---
slug: arkhiv-proekta
name: 'Архив проекта'
description: 'Меню проекта в строке списка: архивировать проект на этом устройстве и вернуть его из архива'
ui-group: arkhiv-proekta
ui-blocks:
  - arkhiv-proekta-komanda
  - vernut-proekt-komanda
data:
  project: data:proekt
source: screen
used-by-screens: [vse-proekty]
status: draft
---

# arkhiv-proekta

Архив проекта (история `РИ-32`): меню проекта в его строке списка проектов. На вкладке «В работе» в меню —
«Архивировать» (действие `archive`), на вкладке «В архиве» — «Вернуть из архива» (действие `unarchive`). Архив действует
только на этом устройстве: на новом проект подключается в работе (форма `РИ-1.Р5`). Проект из архива и его карты только
читают, возврат из архива остаётся (канон общего контекста, «Проект заказчика»). Меню есть только у проектов
заказчиков: встроенные проекты «stit-core» и «Сеть клиник» в архив не уходят (сервис отвечает 409 `PROJECT_BUILTIN`).

Блок стоит в строке каждого проекта заказчика: дерево экрана не вкладывает блок в строку другого блока, поэтому место
меню — правый край строки списка `proekty-zakazchikov` — задаёт эта проза. Уведомление «Проект в архиве» держит
«Вернуть из архива», а постоянное место того же возврата — это меню на вкладке «В архиве» (экран `vse-proekty`).
Источник данных общий с экраном.

```yaml
tree:
  block-body:
    - ui:Menu:
        - ui:Menu.Trigger:
            - ui:IconButton:
                - icon:dots
                - text:proekty.arkhiv-proekta.more.tooltip
        - ui:Menu.Content:
            - ui:Menu.Item action=archive:
                - text:proekty.arkhiv-proekta.archive.action
            - ui:Menu.Item action=unarchive:
                - text:proekty.arkhiv-proekta.unarchive.action
```
