---
slug: nakhodki-i-probely
name: 'Находки и серые зоны'
description: 'Панель у края полотна: находки проверки карты и смыслового аудита с ответом на них, серые зоны и переход к следующей'
ui-group: nakhodki-i-probely
ui-blocks:
  - nakhodki-spisok
  - probely-spisok
  - sleduyushchij-probel-komanda
data:
  findings: data:nakhodka
  gaps: data:seraya-zona
source: own
form:
  - field: data:nakhodka.state
    control: RadioGroup
    required: true
    format: 'три ответа: «Нужна правка» — править, «Так задумано» — принята, «Находка ложная» — ложная'
    validation: 'выбран один ответ; проверка при «Ответить»'
    error: text:karta.nakhodki-i-probely.answer-choice.error
    default: 'нет: ответ на находку — решение человека'
    autocomplete: 'нет: выбор из трёх'
  - field: data:nakhodka.decided
    control: Textarea
    required: —
    format: 'почему так задумано или почему находка ложная'
    validation: 'не пустое у «Так задумано» и «Находка ложная»; проверка при «Ответить»'
    error: text:karta.nakhodki-i-probely.answer-why.error
    default: 'нет: причину называет человек'
    autocomplete: 'нет: свободный текст'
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

Панель у правого края полотна: находки проверки — что нарушено, чем грозит, как исправить, без кодов правил (формы
`РИ-14.Р1`, `РИ-14.Р2`), — и серые зоны карты: серые зоны и белые пятна с участком. Оба раздела свёрнуты до счётчиков,
пока аналитик их не раскроет: за встречу кабинет не открывает окон поверх карты без действия человека (форма
`РИ-5.Р3`). Панель сворачивают кнопкой «Свернуть панель», а открывает её снова кнопка «Находки и серые зоны» у правого
края полотна (экран `holst`). При увеличении до 400 % панель закрыта и открывается только этой кнопкой, поэтому полотно
ею не закрыто.

«К следующей зоне» — на виду, а не в меню: история `РИ-14` частая (`hours-daily`), её действие не прячется. Кнопка
переходит к следующей серой зоне или белому пятну. По строке находки или зоны вид карты переходит к её элементу; длинный
список прокручивается в своей части панели.

**Находка.** Находки двух родов (слово владельца, vision): проверка карты — утилита слоя, и смысловой аудит. У каждой
видны род, тяжесть словом и статус. Находку проверки карты показывает её строка целиком, а находку смыслового аудита —
по частям: что нарушено, чем грозит, как исправить и на чём основана (возможность `see-findings`). Находка — `ui:Alert`:
так её рисует дизайн-система и здесь, и в панели элемента. Это содержимое панели, а не состояние блока.

**Ответ на находку** — «Нужна правка», «Так задумано» или «Находка ложная»; у двух последних нужна причина (действие
`answer`). Ответ видно у находки — кто, когда и почему. Ошибку проверки карты ответом не закрыть: вместо ответа у неё
сказано, что её исправляют. На устойчивой карте на находки отвечают как обычно, в архивном проекте и без связи — нет. Истории и блока ответа на карте КРИ нет — каскад interface.

Источник — свой: находки даёт проверка карты после каждой правки (форма `РИ-14.Р1`), отдельно от загрузки самой карты.
Не ответила проверка — карта работает, а панель говорит, что находок не видно; отсюда свои состояния блока. Порядок
находок — по тяжести: сначала ошибки.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=sm:
        - text:karta.nakhodki-i-probely.title.section-title
        - layout:row align=center gap=xs:
            - ui:Button level=secondary action=navigate:
                - text:karta.nakhodki-i-probely.next-zone.action
            - ui:IconButton:
                - icon:layout-sidebar-right-collapse
                - text:karta.nakhodki-i-probely.collapse.tooltip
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
                                - layout:row align=center gap=xs:
                                    - data:nakhodka.severity
                                    - ui:Badge:
                                        - text:karta.nakhodki-i-probely.kind-check.badge
                                    - ui:Badge:
                                        - text:karta.nakhodki-i-probely.kind-audit.badge
                                    - ui:Badge value=data:nakhodka.state
                                - data:nakhodka.message
                                - ui:DescriptionList:
                                    - ui:DescriptionList.Term:
                                        - text:karta.nakhodki-i-probely.risk.label
                                    - ui:DescriptionList.Details:
                                        - data:nakhodka.risk
                                    - ui:DescriptionList.Term:
                                        - text:karta.nakhodki-i-probely.suggestion.label
                                    - ui:DescriptionList.Details:
                                        - data:nakhodka.suggestion
                                    - ui:DescriptionList.Term:
                                        - text:karta.nakhodki-i-probely.evidence.label
                                    - ui:DescriptionList.Details:
                                        - data:nakhodka.evidence
                            - data:nakhodka.where
                            - data:nakhodka.decided
                            - text:karta.nakhodki-i-probely.error-not-answered.caption
                            - layout:stack gap=xs:
                                - ui:Field:
                                    - ui:Field.Label:
                                        - text:karta.nakhodki-i-probely.answer-choice.label
                                    - ui:RadioGroup value=data:nakhodka.state:
                                        - ui:RadioGroup.Item:
                                            - text:karta.nakhodki-i-probely.answer-fix.label
                                        - ui:RadioGroup.Item:
                                            - text:karta.nakhodki-i-probely.answer-accepted.label
                                        - ui:RadioGroup.Item:
                                            - text:karta.nakhodki-i-probely.answer-false.label
                                    - ui:Field.Error:
                                        - text:karta.nakhodki-i-probely.answer-choice.error
                                - ui:Field:
                                    - ui:Field.Label:
                                        - text:karta.nakhodki-i-probely.answer-why.label
                                    - ui:Textarea value=data:nakhodka.decided
                                    - ui:Field.Error:
                                        - text:karta.nakhodki-i-probely.answer-why.error
                                - ui:Button level=secondary action=answer:
                                    - text:karta.nakhodki-i-probely.answer.action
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
      - text:karta.nakhodki-i-probely.not-run.caption
  empty-filtered: 'не применимо: у списков находок и серых зон нет поиска и отбора'
  partial-few: 'не применимо: одна-три находки или серые зоны идут теми же списками — раскладка панели не меняется'
```
