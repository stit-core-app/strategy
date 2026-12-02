---
slug: blok-pod-tochkoj
name: 'Блок под точкой'
description: 'Разделы блока под точкой по стандарту карты — чтение и правка на одном месте, с подсказкой метода у раздела'
ui-group: blok-pod-tochkoj
ui-blocks:
  - razdely-bloka-vvod
  - podskazka-razdela-info
data:
  point: data:tochka
  barriers: data:barer
  hint: data:instrukciya
source: screen
form:
  - field: data:tochka.channels
    control: TagInput
    required: —
    format: 'канал на тег; новый канал заводится вводом имени'
    validation: '—'
    error: —
    default: 'нет: каналы точки называют люди процесса'
    autocomplete: 'нет: каналы карты'
  - field: data:tochka.in
    control: TextInput
    required: —
    format: 'пункт списка: что есть у участника до точки; канал пункта — выбором внутри пункта'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.item-limit.error
    default: 'выход точки своей дорожки, которая стоит перед ней по линии тока, — показ «Выход точки N», пока вход не записан'
    autocomplete: 'нет: свободный текст'
  - field: data:tochka.actions
    control: Textarea
    required: —
    format: 'действие на строку'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.item-limit.error
    default: 'нет: действия называют люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:barer.text
    control: Textarea
    required: true
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.barrier-text.error
    default: 'нет: что мешает, говорит участник процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:barer.basis
    control: RadioGroup
    required: —
    format: —
    validation: 'одна из трёх; применяется при выборе'
    error: —
    default: 'нет: на чём держится барьер, говорит аналитик'
    autocomplete: 'нет: выбор из трёх'
  - field: data:barer.remedies
    control: TextInput
    required: —
    format: 'пункт списка: чем снять барьер; пометка «есть», «строим» или «кандидат» — выбором внутри пункта, без пометки — «кандидат»'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.item-limit.error
    default: 'нет: средства снятия называют люди процесса и аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:tochka.means
    control: TextInput
    required: —
    format: 'пункт списка: чем работает точка; пометка и канал — выбором внутри пункта'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.item-limit.error
    default: 'нет: средства называют люди процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:tochka.out
    control: TextInput
    required: —
    format: 'пункт списка: что получается в точке; канал пункта — выбором внутри пункта'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.item-limit.error
    default: 'нет: что рождается в точке, называют люди процесса'
    autocomplete: 'нет: свободный текст'
collection:
  task: act
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [element]
status: draft
---

# blok-pod-tochkoj

Блок под точкой в панели элемента — разделы в порядке стандарта карты: каналы, вход, действия, барьеры со средствами
снятия, средства, выход (форма `РИ-13.Р2`). Он есть только у точки: на карте тот же блок — знак `MapBlock` под её
подписью.

**Чтение и правка — на одном месте.** Сначала разделы читают: подпись раздела и что в нём. «Изменить» в шапке панели
превращает их в поля на тех же местах, «Закончить правку» возвращает чтение; правка записывается по ходу работы. В
дереве сначала идёт чтение, за ним правка, а на экране видно одно из двух. Когда экран только для чтения (`read-only`,
`offline`), правки нет.

**Пункты.** Вход, выход, средства и средства снятия — списки пунктов. Канал пункта и пометка средства — «есть»,
«строим» или «кандидат» — стоят внутри самого пункта: это его выбор, а не отдельное поле (глоссарий, атрибуты `in`,
`out`, `means`, `remedies`). Средство снятия без пометки — «кандидат». У барьера — что мешает и основа: исследование,
гипотеза или допущение. Пока вход не записан, в поле видно «Выход точки «…»» — выход предыдущей точки своей дорожки.
На карте КРИ вход с выходом и средства — объекты оперирования «Вход и выход точки» и «Средство»; поля блока держат их
теми атрибутами точки и барьера, которым они соответствуют (`tochka.in`, `tochka.out`, `tochka.means`,
`barer.remedies`).

У каждого раздела в правке — подсказка и наводящий вопрос из базы знаний метода (форма `РИ-13.Р1`): они помогают
вытянуть сведения из владельцев процесса и из самого аналитика. Подсказка к барьерам — `ui:Alert` «К сведению», то есть
содержимое раздела, а не состояние. Основной путь — подробности раскладывает агент со слов людей процесса, аналитик
дописывает руками (форма `РИ-13.Р3`). Коллекции блока — пункты разделов и барьеры, порядок — как на карте.

```yaml
tree:
  block-header:
    - text:karta.blok-pod-tochkoj.title.section-title
  block-body:
    - ui:DescriptionList:
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.channels.label
        - ui:DescriptionList.Details:
            - data:tochka.channels
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.in.label
        - ui:DescriptionList.Details:
            - data:tochka.in
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.actions.label
        - ui:DescriptionList.Details:
            - data:tochka.actions
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.barriers.label
        - ui:DescriptionList.Details:
            - ui:List items=data:barer:
                - ui:List.Item:
                    - data:barer.text
                    - data:barer.basis
                    - data:barer.remedies
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.means.label
        - ui:DescriptionList.Details:
            - data:tochka.means
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.out.label
        - ui:DescriptionList.Details:
            - data:tochka.out
    - layout:stack gap=lg:
        - ui:Field:
            - ui:Field.Label:
                - text:karta.blok-pod-tochkoj.channels.label
            - ui:TagInput value=data:tochka.channels
            - ui:Field.Hint:
                - data:instrukciya
        - layout:stack gap=xs:
            - text:karta.blok-pod-tochkoj.in.label
            - data:instrukciya
            - ui:List items=data:tochka.in:
                - ui:List.Item:
                    - layout:row align=start gap=xs:
                        - ui:TextInput value=data:tochka.in:
                            - text:karta.blok-pod-tochkoj.in-default.placeholder
                        - ui:Select value=data:tochka.in:
                            - text:karta.blok-pod-tochkoj.item-channel.placeholder
                        - ui:IconButton action=remove:
                            - icon:x
                            - text:karta.blok-pod-tochkoj.item-remove.tooltip
            - ui:Button level=tertiary:
                - icon:plus
                - text:karta.blok-pod-tochkoj.in-add.action
        - ui:Field:
            - ui:Field.Label:
                - text:karta.blok-pod-tochkoj.actions.label
            - ui:Textarea value=data:tochka.actions
            - ui:Field.Hint:
                - data:instrukciya
            - ui:Field.Error:
                - text:karta.blok-pod-tochkoj.item-limit.error
        - layout:stack gap=sm:
            - text:karta.blok-pod-tochkoj.barriers.label
            - ui:Alert:
                - data:instrukciya
            - ui:List items=data:barer:
                - ui:List.Item:
                    - layout:stack gap=xs:
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.blok-pod-tochkoj.barrier-text.label
                            - ui:Textarea value=data:barer.text
                            - ui:Field.Error:
                                - text:karta.blok-pod-tochkoj.barrier-text.error
                        - ui:Field:
                            - ui:Field.Label:
                                - text:karta.blok-pod-tochkoj.barrier-basis.label
                            - ui:RadioGroup value=data:barer.basis:
                                - ui:RadioGroup.Item:
                                    - text:karta.blok-pod-tochkoj.basis-research.label
                                - ui:RadioGroup.Item:
                                    - text:karta.blok-pod-tochkoj.basis-hypothesis.label
                                - ui:RadioGroup.Item:
                                    - text:karta.blok-pod-tochkoj.basis-assumption.label
                        - text:karta.blok-pod-tochkoj.remedies.label
                        - ui:List items=data:barer.remedies:
                            - ui:List.Item:
                                - layout:row align=start gap=xs:
                                    - ui:TextInput value=data:barer.remedies
                                    - ui:Select value=data:barer.remedies:
                                        - ui:Select.Option:
                                            - text:karta.blok-pod-tochkoj.mark-exists.label
                                        - ui:Select.Option:
                                            - text:karta.blok-pod-tochkoj.mark-building.label
                                        - ui:Select.Option:
                                            - text:karta.blok-pod-tochkoj.mark-candidate.label
                                    - ui:IconButton action=remove:
                                        - icon:x
                                        - text:karta.blok-pod-tochkoj.item-remove.tooltip
                        - layout:row gap=sm:
                            - ui:Button level=tertiary:
                                - icon:plus
                                - text:karta.blok-pod-tochkoj.remedy-add.action
                            - ui:Button level=tertiary action=remove:
                                - text:karta.blok-pod-tochkoj.barrier-remove.action
            - ui:Button level=tertiary action=add:
                - icon:plus
                - text:karta.blok-pod-tochkoj.barrier-add.action
        - layout:stack gap=xs:
            - text:karta.blok-pod-tochkoj.means.label
            - data:instrukciya
            - ui:List items=data:tochka.means:
                - ui:List.Item:
                    - layout:row align=start gap=xs:
                        - ui:TextInput value=data:tochka.means
                        - ui:Select value=data:tochka.means:
                            - ui:Select.Option:
                                - text:karta.blok-pod-tochkoj.mark-exists.label
                            - ui:Select.Option:
                                - text:karta.blok-pod-tochkoj.mark-building.label
                            - ui:Select.Option:
                                - text:karta.blok-pod-tochkoj.mark-candidate.label
                        - ui:Select value=data:tochka.means:
                            - text:karta.blok-pod-tochkoj.item-channel.placeholder
                        - ui:IconButton action=remove:
                            - icon:x
                            - text:karta.blok-pod-tochkoj.item-remove.tooltip
            - ui:Button level=tertiary:
                - icon:plus
                - text:karta.blok-pod-tochkoj.means-add.action
        - layout:stack gap=xs:
            - text:karta.blok-pod-tochkoj.out.label
            - data:instrukciya
            - ui:List items=data:tochka.out:
                - ui:List.Item:
                    - layout:row align=start gap=xs:
                        - ui:TextInput value=data:tochka.out
                        - ui:Select value=data:tochka.out:
                            - text:karta.blok-pod-tochkoj.item-channel.placeholder
                        - ui:IconButton action=remove:
                            - icon:x
                            - text:karta.blok-pod-tochkoj.item-remove.tooltip
            - ui:Button level=tertiary:
                - icon:plus
                - text:karta.blok-pod-tochkoj.out-add.action
  block-footer:
    - ui:Button level=secondary:
        - text:karta.blok-pod-tochkoj.done.action
```
