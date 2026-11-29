---
slug: blok-pod-tochkoj
name: 'Блок под точкой'
description: 'Части блока под точкой по стандарту карты — чтение текстом и правка полями на том же месте с подсказкой метода'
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
    control: Textarea
    required: —
    format: 'пункт на строку'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.in.error
    default: 'выход точки своей дорожки, которая стоит перед ней по линии тока, — показ «выход точки N», пока вход не записан'
    autocomplete: 'нет: свободный текст'
  - field: data:barer.text
    control: Textarea
    required: —
    format: —
    validation: 'не пустое; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.barrier-text.error
    default: 'нет: что мешает, говорит участник процесса'
    autocomplete: 'нет: свободный текст'
  - field: data:barer.remedies
    control: TextInput
    required: —
    format: 'средство на строку списка, у каждого — своя пометка'
    validation: 'не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.remedy.error
    default: 'нет: средства снятия называют люди процесса и аналитик'
    autocomplete: 'нет: свободный текст'
  - field: data:tochka.out
    control: Textarea
    required: —
    format: 'пункт на строку'
    validation: 'пункт не длиннее предела атрибута; проверка при уходе из поля'
    error: text:karta.blok-pod-tochkoj.out.error
    default: 'нет: что рождается в точке, называют люди процесса'
    autocomplete: 'нет: свободный текст'
  # действия и средства точки с их пометками, пометка средства снятия и основа барьера — атрибутов у объектов «Ключевая
  # точка» и «Барьер» нет (object.md): поля в дереве — без привязки к данным до /project-deep-dive xpm-app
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

Блок под точкой в панели элемента, по частям стандарта карты сверху вниз: каналы, вход, действия, барьеры со
средствами снятия, средства и выход (форма `РИ-13.Р2`). Он есть только у точки: на карте тот же блок — знак
`MapBlock` под её подписью.

**Чтение и правка — на одном месте.** Сначала части читают текстом. «Изменить» в шапке панели превращает их в поля на
тех же местах, «Закончить правку» возвращает чтение; правка сохраняется по ходу работы. В дереве сначала идёт
чтение, за ним правка, а на экране видно одно из двух.

У каждой части в правке — подсказка и наводящий вопрос из базы знаний метода (форма `РИ-13.Р1`): они помогают вытянуть
сведения из владельцев процесса и из самого аналитика. Подсказка к барьерам — `ui:Alert` «К сведению», содержимое
части, а не состояние. Основной путь — подробности раскладывает агент со слов людей процесса, аналитик дописывает
руками (форма `РИ-13.Р3`).

Поля следуют схеме карты (`xpm-deep-dive`, `map.schema.json`). У барьера — что мешает, основа (исследование, гипотеза
или допущение) и средства снятия. У каждого средства снятия и средства точки — своя пометка: «есть», «строим» или
«кандидат»; у средства снятия без пометки — «кандидат». Коллекция блока — барьеры, порядок — как на карте.

```yaml
tree:
  block-header:
    - text:karta.blok-pod-tochkoj.title.section-title
  block-body:
    - layout:stack gap=lg:
        - ui:DescriptionList items=data:tochka
        - layout:stack gap=xs:
            - text:karta.blok-pod-tochkoj.barriers.section-title
            - ui:List items=data:barer:
                - ui:List.Item:
                    - data:barer.text
                    - data:barer.remedies
    - layout:stack gap=lg:
        - ui:Field:
            - ui:Field.Label:
                - text:karta.blok-pod-tochkoj.channels.label
            - ui:TagInput value=data:tochka.channels
            - ui:Field.Hint:
                - data:instrukciya
        - ui:Field:
            - ui:Field.Label:
                - text:karta.blok-pod-tochkoj.in.label
            - ui:Textarea value=data:tochka.in
            - ui:Field.Hint:
                - data:instrukciya
            - ui:Field.Error:
                - text:karta.blok-pod-tochkoj.in.error
        - ui:Field:
            - ui:Field.Label:
                - text:karta.blok-pod-tochkoj.actions.label
            - ui:Textarea
            - ui:Field.Hint:
                - data:instrukciya
        - layout:stack gap=sm:
            - text:karta.blok-pod-tochkoj.barriers.section-title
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
                            - ui:RadioGroup:
                                - ui:RadioGroup.Item:
                                    - text:karta.blok-pod-tochkoj.basis-research.label
                                - ui:RadioGroup.Item:
                                    - text:karta.blok-pod-tochkoj.basis-hypothesis.label
                                - ui:RadioGroup.Item:
                                    - text:karta.blok-pod-tochkoj.basis-assumption.label
                        - layout:row align=start gap=xs:
                            - ui:Field:
                                - ui:Field.Label:
                                    - text:karta.blok-pod-tochkoj.remedy.label
                                - ui:TextInput value=data:barer.remedies
                                - ui:Field.Error:
                                    - text:karta.blok-pod-tochkoj.remedy.error
                            - ui:Field:
                                - ui:Field.Label:
                                    - text:karta.blok-pod-tochkoj.remedy-mark.label
                                - ui:RadioGroup:
                                    - ui:RadioGroup.Item:
                                        - text:karta.blok-pod-tochkoj.remedy-exists.label
                                    - ui:RadioGroup.Item:
                                        - text:karta.blok-pod-tochkoj.remedy-building.label
                                    - ui:RadioGroup.Item:
                                        - text:karta.blok-pod-tochkoj.remedy-candidate.label
                        - layout:row gap=sm:
                            - ui:Button level=tertiary:
                                - icon:plus
                                - text:karta.blok-pod-tochkoj.add-remedy.action
                            - ui:Button level=tertiary action=remove:
                                - text:karta.blok-pod-tochkoj.remove-barrier.action
            - ui:Button level=tertiary action=add:
                - icon:plus
                - text:karta.blok-pod-tochkoj.add-barrier.action
        - layout:stack gap=sm:
            - text:karta.blok-pod-tochkoj.means.section-title
            - ui:Alert:
                - data:instrukciya
            - layout:row align=start gap=xs:
                - ui:Field:
                    - ui:Field.Label:
                        - text:karta.blok-pod-tochkoj.means-item.label
                    - ui:TextInput
                - ui:Field:
                    - ui:Field.Label:
                        - text:karta.blok-pod-tochkoj.means-mark.label
                    - ui:RadioGroup:
                        - ui:RadioGroup.Item:
                            - text:karta.blok-pod-tochkoj.means-exists.label
                        - ui:RadioGroup.Item:
                            - text:karta.blok-pod-tochkoj.means-building.label
                        - ui:RadioGroup.Item:
                            - text:karta.blok-pod-tochkoj.means-candidate.label
            - ui:Button level=tertiary:
                - icon:plus
                - text:karta.blok-pod-tochkoj.add-means.action
        - ui:Field:
            - ui:Field.Label:
                - text:karta.blok-pod-tochkoj.out.label
            - ui:Textarea value=data:tochka.out
            - ui:Field.Hint:
                - data:instrukciya
            - ui:Field.Error:
                - text:karta.blok-pod-tochkoj.out.error
  block-footer:
    - ui:Button level=secondary:
        - text:karta.blok-pod-tochkoj.done.action
```
