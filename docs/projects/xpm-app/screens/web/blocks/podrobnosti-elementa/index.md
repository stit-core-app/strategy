---
slug: podrobnosti-elementa
name: 'Подробности элемента'
description: 'Шапка панели с «Изменить» и «Прокомментировать» и сведения об элементе: метка, находки, свойства, вложенная карта, источник'
ui-group: podrobnosti-elementa
ui-blocks:
  - podrobnosti-elementa-info
data:
  element: data:element-karty
  passport: data:kontekst-karty
  nested-map: data:karta
  source: data:material-zakazchika
  findings: data:nakhodka
source: screen
used-by-screens: [element]
status: draft
---

# podrobnosti-elementa

Шапка панели и сведения об открытом элементе (форма `РИ-11.Р2`). Вверху — вид, имя и номер элемента и «Закрыть
панель»: кнопка и Esc закрывают панель, фокус возвращается на знак, карта остаётся на прежнем месте. Под заголовком —
два действия:

- «Изменить» (`action=edit`) открывает правку элемента там, где он показан: имя и свойства — у знака на карте (блок
  `pravka-karty`), а у точки ещё и части блока под точкой — полями в панели (блок `blok-pod-tochkoj`). Пока не нажали
  «Изменить», панель только читают: её видят и участники встречи;
- «Прокомментировать» переводит к полю комментария внизу панели.

Ниже — сведения. Сначала то, что требует внимания: метка «перепроверить» с пояснением и «Снять метку», находки
проверки — что нарушено, чем грозит, как исправить. Потом свойства парами «подпись — значение», у точки — ссылка на
вложенную карту, а в конце — откуда пришёл факт: материал заказчика. Сообщения здесь — содержимое панели, а не
состояние блока.

Метка — запись общего контекста приложений методов (`.claude/rules/method-layers.md` §4). На карте КРИ шага с ней нет,
а в словаре продукта нет действия, поэтому текст метки стоит без привязки к данным, а «Снять метку» — без `action=`.
Это долг в заметке экранов.

Открыта табличка карты — в панели её паспорт: название процесса, цель, граница и контекст создания (форма
`РИ-18.Р1`). Ниже идут связи и комментарии самой карты (форма `РИ-19.Р1`).

```yaml
tree:
  block-header:
    - layout:stack gap=sm:
        - layout:row justify=between align=start gap=sm:
            - data:element-karty
            - ui:IconButton:
                - icon:x
                - text:karta.podrobnosti-elementa.close.tooltip
        - layout:row gap=sm:
            - ui:Button level=secondary action=edit:
                - text:karta.podrobnosti-elementa.edit.action
            - ui:Button level=tertiary action=comment:
                - text:karta.podrobnosti-elementa.comment.action
  block-body:
    - layout:stack gap=md:
        - ui:Alert:
            - text:karta.podrobnosti-elementa.recheck.inline-message
            - ui:Button level=tertiary:
                - text:karta.podrobnosti-elementa.recheck-done.action
        - ui:Alert:
            - data:nakhodka.severity
            - data:nakhodka.message
        - ui:DescriptionList items=data:element-karty
        - ui:DescriptionList items=data:kontekst-karty
        - layout:stack gap=xs:
            - text:karta.podrobnosti-elementa.nested-map.section-title
            - ui:Link action=open:
                - data:karta.name
        - layout:stack gap=xs:
            - text:karta.podrobnosti-elementa.source.section-title
            - data:material-zakazchika
```
