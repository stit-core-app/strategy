---
slug: nakhodki-i-probely
name: 'Находки и пробелы'
description: 'Находки проверок метода и серые зоны карты на краю экрана и переход к следующей серой зоне'
ui-group: nakhodki-i-probely
ui-blocks:
  - nakhodki-spisok
  - probely-spisok
  - sleduyushchij-probel-komanda
data:
  findings: data:nakhodka
  gaps: data:seraya-zona
source: own
collection:
  task: act
  volume: —
  filters: —
  sort: {by: severity, direction: desc}
  bulk: —
  narrow: —
used-by-screens: [holst]
status: draft
---

# nakhodki-i-probely

Панель у правого края полотна: находки проверок метода словами — что нарушено, чем грозит, как исправить, без кодов
правил (формы `РИ-14.Р1`, `РИ-14.Р2`), и серые зоны карты — серые зоны и белые пятна с участком. Оба списка свёрнуты,
пока аналитик их не раскроет: за встречу кабинет не открывает окон поверх карты без действия человека (форма
`РИ-5.Р3`), а счётчики в заголовках видны всегда. «К следующей серой зоне» — на виду, а не в меню: история `РИ-14`
частая (`hours-daily`), её действие не прячется. По строке находки или серой зоны вид карты переходит к её элементу;
длинный список прокручивается в своей части панели. Находка — `ui:Alert`: слово тяжести, что нарушено и как
исправить, — так её рисует дизайн-система и здесь, и в панели элемента. Это содержимое, а не состояние блока.

Источник — свой: находки даёт проверка метода после каждой правки карты (форма `РИ-14.Р1`), отдельно от загрузки
самой карты. Не ответила проверка — карта работает, а панель говорит, что находок не видно, — отсюда свои состояния
блока. Порядок списка находок — по тяжести: сначала ошибки.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=sm:
        - text:karta.nakhodki-i-probely.title.section-title
        - ui:Button level=secondary action=navigate:
            - text:karta.nakhodki-i-probely.next-zone.action
  block-body:
    - ui:Accordion:
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.nakhodki-i-probely.findings.section-title
            - ui:Accordion.Content:
                - ui:ScrollArea:
                    - ui:List items=data:nakhodka:
                        - ui:List.Item:
                            - ui:Alert:
                                - data:nakhodka.severity
                                - data:nakhodka.message
                            - data:nakhodka.where
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.nakhodki-i-probely.zones.section-title
            - ui:Accordion.Content:
                - ui:ScrollArea:
                    - ui:List items=data:seraya-zona:
                        - ui:List.Item:
                            - data:seraya-zona.kind
                            - data:seraya-zona.note
                            - data:seraya-zona.span

states:
  loading-initial:
    block-body:
      - ui:Skeleton:
          - text:karta.nakhodki-i-probely.loading-initial.status
  error-load:
    block-body:
      - ui:Alert:
          - text:karta.nakhodki-i-probely.error-load.inline-message
          - ui:Button level=tertiary:
              - text:karta.nakhodki-i-probely.retry.action
  empty-first-run:
    block-body:
      - ui:EmptyState:
          - text:karta.nakhodki-i-probely.empty-first-run.empty
  empty-filtered: 'не применимо: у списков находок и серых зон нет поиска и фильтров'
  partial-few: 'не применимо: одна-три находки или серые зоны идут теми же списками — раскладка панели не меняется'
```
