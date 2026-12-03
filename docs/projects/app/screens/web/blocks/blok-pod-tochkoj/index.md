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

Раздел «Блок под точкой» панели точки — подразделы в порядке стандарта карты: каналы, вход, действия, таблица решений,
барьеры со средствами снятия, средства, выход, а за ними мысли, чувства, инсайты и идеи (форма `РИ-13.Р2`). Раздел
есть только у точки. На карте под точкой — её блок, знак `MapBlock`, без каналов: каналы стоят плашками под именем
точки (`MapChannel`, блок `karta-processa`), а в панели «Каналы» — первый подраздел блока.

**Правка на месте.** На карте, которую правят, подразделы — сразу поля: Enter или уход из поля записывают, Esc
возвращает прежнее, отмена — Ctrl+Z и «Отменить» на островке; кнопок «Изменить» и «Закончить правку» нет. «+» в
заголовке подраздела добавляет пункт: поле нового пункта открыто с курсором, пустое при уходе убирается без следа.
Пустые подразделы — одной строкой «Не заполнено» плашками с «+»; подраздел, к которому относится находка, остаётся на
виду с её отметкой. Таблицу решений, мысли, чувства, инсайты и идеи в кабинете только читают: их правит агент. На
карте только для чтения (`read-only`, `offline` экрана) подразделы — текстом, без полей и «+». В дереве сначала идёт
чтение, за ним правка; на экране видно одно из двух.

**Пункты.** Вход, действия, выход, средства и средства снятия — списки пунктов. Канал пункта и пометка средства —
«есть», «строим» или «кандидат» — стоят внутри самого пункта: это его выбор, а не отдельное поле (глоссарий, атрибуты
`in`, `out`, `means`, `remedies`). Средство снятия без пометки — «кандидат». Пункт входа или выхода, который вещь, а не
сведения, помечен словом «вещь». Пока вход не записан, в поле видно «Выход точки «…»» — выход предыдущей точки своей
дорожки. Каналы — плашками из каналов карты, новый канал заводится вводом имени. На карте КРИ вход с выходом и средства
— объекты оперирования «Вход и выход точки» и «Средство»; поля блока держат их теми атрибутами точки и барьера, которым
они соответствуют (`tochka.in`, `tochka.out`, `tochka.means`, `barer.remedies`). Пункты «Действий» идут с номерами «1.»,
«2.» — как на карте и в карточке точки (DESIGN.md, «Янтарь и в блоке под точкой»): в чтении и в правке, по порядку
пунктов; заголовки подразделов — тем же янтарём.

**Барьер** — «Что мешает», основа (исследование, гипотеза или допущение) и средства снятия с пометками, у барьера —
«Удалить барьер». Своей панели у барьера нет: «Барьер» на островке открывает выбранную точку на этом разделе с пустой
строкой «Что мешает» и курсором в ней.

**Таблица решений** — после «Действий», если она у точки есть: столбцы из файла карты, последний — «Вердикт»; узел, куда
ведёт строка, назван по имени.

У каждого подраздела в правке — подсказка и наводящий вопрос из базы знаний метода (форма `РИ-13.Р1`): они помогают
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
            - text:karta.blok-pod-tochkoj.item-thing.caption
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.actions.label
        - ui:DescriptionList.Details:
            - data:tochka.actions
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.table.label
        - ui:DescriptionList.Details:
            - data:tochka.table-columns
            - data:tochka.table-rows
            - text:karta.blok-pod-tochkoj.table-verdict.label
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
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.thoughts.label
        - ui:DescriptionList.Details:
            - data:tochka.thoughts
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.feelings.label
        - ui:DescriptionList.Details:
            - data:tochka.feelings
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.insights.label
        - ui:DescriptionList.Details:
            - data:tochka.insights
        - ui:DescriptionList.Term:
            - text:karta.blok-pod-tochkoj.ideas.label
        - ui:DescriptionList.Details:
            - data:tochka.ideas
    - layout:stack gap=lg:
        - layout:stack gap=xs:
            - layout:row justify=between align=center gap=xs:
                - text:karta.blok-pod-tochkoj.channels.label
                - ui:Button level=tertiary action=add:
                    - icon:plus
                    - text:karta.blok-pod-tochkoj.channels-add.action
            - ui:TagInput value=data:tochka.channels
            - data:instrukciya
        - layout:stack gap=xs:
            - layout:row justify=between align=center gap=xs:
                - text:karta.blok-pod-tochkoj.in.label
                - ui:Button level=tertiary action=add:
                    - icon:plus
                    - text:karta.blok-pod-tochkoj.in-add.action
            - data:instrukciya
            - ui:List items=data:tochka.in:
                - ui:List.Item:
                    - layout:row align=start gap=xs:
                        - ui:TextInput value=data:tochka.in:
                            - text:karta.blok-pod-tochkoj.in-default.placeholder
                        - text:karta.blok-pod-tochkoj.item-thing.caption
                        - ui:Select value=data:tochka.in:
                            - text:karta.blok-pod-tochkoj.item-channel.placeholder
                        - ui:IconButton action=remove:
                            - icon:x
                            - text:karta.blok-pod-tochkoj.item-remove.tooltip
                            - text:karta.blok-pod-tochkoj.item-remove.aria
        - layout:stack gap=xs:
            - layout:row justify=between align=center gap=xs:
                - text:karta.blok-pod-tochkoj.actions.label
                - ui:Button level=tertiary action=add:
                    - icon:plus
                    - text:karta.blok-pod-tochkoj.actions-add.action
            - data:instrukciya
            - ui:List items=data:tochka.actions:
                - ui:List.Item:
                    - layout:row align=start gap=xs:
                        - ui:Field:
                            - ui:TextInput value=data:tochka.actions
                            - ui:Field.Error:
                                - text:karta.blok-pod-tochkoj.item-limit.error
                        - ui:IconButton action=remove:
                            - icon:x
                            - text:karta.blok-pod-tochkoj.item-remove.tooltip
        - layout:stack gap=xs:
            - text:karta.blok-pod-tochkoj.table.label
            - data:tochka.table-columns
            - data:tochka.table-rows
            - text:karta.blok-pod-tochkoj.table-verdict.label
        - layout:stack gap=sm:
            - layout:row justify=between align=center gap=xs:
                - text:karta.blok-pod-tochkoj.barriers.label
                - ui:Button level=tertiary action=add:
                    - icon:plus
                    - text:karta.blok-pod-tochkoj.barrier-add.action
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
                                        - text:karta.blok-pod-tochkoj.item-mark.placeholder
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
                            - ui:Button level=tertiary action=add:
                                - icon:plus
                                - text:karta.blok-pod-tochkoj.remedy-add.action
                            - ui:Button level=tertiary action=remove:
                                - text:karta.blok-pod-tochkoj.barrier-remove.action
        - layout:stack gap=xs:
            - layout:row justify=between align=center gap=xs:
                - text:karta.blok-pod-tochkoj.means.label
                - ui:Button level=tertiary action=add:
                    - icon:plus
                    - text:karta.blok-pod-tochkoj.means-add.action
            - data:instrukciya
            - ui:List items=data:tochka.means:
                - ui:List.Item:
                    - layout:row align=start gap=xs:
                        - ui:TextInput value=data:tochka.means
                        - ui:Select value=data:tochka.means:
                            - text:karta.blok-pod-tochkoj.item-mark.placeholder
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
        - layout:stack gap=xs:
            - layout:row justify=between align=center gap=xs:
                - text:karta.blok-pod-tochkoj.out.label
                - ui:Button level=tertiary action=add:
                    - icon:plus
                    - text:karta.blok-pod-tochkoj.out-add.action
            - data:instrukciya
            - ui:List items=data:tochka.out:
                - ui:List.Item:
                    - layout:row align=start gap=xs:
                        - ui:TextInput value=data:tochka.out
                        - text:karta.blok-pod-tochkoj.item-thing.caption
                        - ui:Select value=data:tochka.out:
                            - text:karta.blok-pod-tochkoj.item-channel.placeholder
                        - ui:IconButton action=remove:
                            - icon:x
                            - text:karta.blok-pod-tochkoj.item-remove.tooltip
        - ui:DescriptionList:
            - ui:DescriptionList.Term:
                - text:karta.blok-pod-tochkoj.thoughts.label
            - ui:DescriptionList.Details:
                - data:tochka.thoughts
            - ui:DescriptionList.Term:
                - text:karta.blok-pod-tochkoj.feelings.label
            - ui:DescriptionList.Details:
                - data:tochka.feelings
            - ui:DescriptionList.Term:
                - text:karta.blok-pod-tochkoj.insights.label
            - ui:DescriptionList.Details:
                - data:tochka.insights
            - ui:DescriptionList.Term:
                - text:karta.blok-pod-tochkoj.ideas.label
            - ui:DescriptionList.Details:
                - data:tochka.ideas
        - layout:row wrap=true align=center gap=xs:
            - text:karta.podrobnosti-elementa.not-filled.caption
            - ui:Button level=tertiary action=add:
                - icon:plus
                - text:karta.blok-pod-tochkoj.channels-add.action
```
