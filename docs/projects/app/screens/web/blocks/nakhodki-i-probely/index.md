---
slug: nakhodki-i-probely
name: 'Что разобрать'
description: 'Вид «Что разобрать» панели справа: неразобранные правки агента, находки проверки и серые зоны с белыми пятнами, разбор строки и переход к следующей зоне'
ui-group: nakhodki-i-probely
ui-blocks:
  - nakhodki-spisok
  - probely-spisok
  - sleduyushchij-probel-komanda
data:
  changes: data:pravka
  findings: data:nakhodka
  gaps: data:seraya-zona
source: own
collection:
  task: find
  volume: —
  filters: —
  sort: {by: severity, direction: desc}
  bulk: —
  narrow: —
used-by-screens: [holst]
status: draft
---

# nakhodki-i-probely

Вид «Что разобрать» панели справа (каркас `polotno`): всё, что ждёт ответа аналитика, в одном месте (слово владельца
30.11, 20:46). Открывает его кнопка «Что разобрать» на островке, на ней — число того, что ещё без ответа; второе
нажатие закрывает вид. За встречу кабинет не открывает окон поверх карты без действия человека (форма `РИ-5.Р3`): вид
открывается только этой кнопкой. Разделы сворачиваются, у каждого в заголовке — сколько без ответа:

- **«Неразобранные правки»** — правки агента со `state` «допущение» или «столкновение»: что изменено, где, когда;
  столкновение — плашкой со значком встречных стрелок. Разбор правки — блок `pravki-agenta`.
- **«Находки проверки»** — находки двух родов (слово владельца, vision): проверка карты — утилита слоя, и смысловой
  аудит; род — плашкой, тяжесть и статус словом. Находку проверки карты показывает её строка целиком, находку
  смыслового аудита — по частям: что нарушено, чем грозит, как исправить и на чём основана (формы `РИ-14.Р1`,
  `РИ-14.Р2`; возможность `see-findings`). Находка — `ui:Alert`, как и в панели элемента. Ответ — блок
  `otvet-na-nakhodku` (история `РИ-30`): «Нужна правка», «Так задумано» или «Находка ложная», «Отменить» снимает
  любой из них. «Нужна правка» у находки проверки карты — метка кабинета: из открытых находка уходит, а утилита
  показывает её снова, пока карту не поправят.
- **«Серые зоны и белые пятна»** — вид, что неясно и участок словами.

**Разбор строки.** Нажатие на строку открывает её разбор в том же виде, список уходит, над разбором — «←» назад к
списку; карта едет к месту, только если его не видно целиком, а место обводится рамкой. Разбор зоны — что это, «Что
неясно», дорожки, «Кого спросить», «Что спросить» и «Как закрыть»; у зоны своей панели элемента нет, нажатие на зону на
карте открывает этот же разбор. Поля зоны правят здесь же, под заголовком «Свойства серой зоны» (блок `pravka-karty`).
«Открыть элемент» ведёт в панель элемента. «К следующей зоне» — над разбором, на виду, а не в меню: история `РИ-14`
частая (`hours-daily`); зон нет — кнопка недоступна, причина — в подсказке. Разбирать нечего — вид так и говорит.

Источник — свой: список находок карты, отдельно от загрузки самой карты. Кабинет перечитывает его после каждой
записанной правки, а итог проверки карты сервис считает при первом запросе списка после записи файлов (форма
`РИ-14.Р1`). Не ответила проверка — карта работает, а вид говорит, что находок не видно; отсюда свои состояния блока.
«Ещё не запускали» и «Находок нет» вид различает по данным сервиса: итога проверки нет — проверка карты ещё не
запускалась; прогонов смыслового аудита по лучам нет — аудит ещё не запускался. Порядок находок — по тяжести: сначала
ошибки.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=sm:
        - text:karta.nakhodki-i-probely.title.section-title
        - ui:Tooltip:
            - ui:Tooltip.Trigger:
                - ui:Button level=secondary action=navigate:
                    - text:karta.nakhodki-i-probely.next-zone.action
            - ui:Tooltip.Content:
                - text:karta.nakhodki-i-probely.no-zones.tooltip
  block-body:
    - ui:Accordion:
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.nakhodki-i-probely.changes.section-title
            - ui:Accordion.Content:
                - ui:List items=data:pravka:
                    - ui:List.Item:
                        - data:pravka.items
                        - data:pravka.at
                        - ui:Badge value=data:pravka.state
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.nakhodki-i-probely.findings.section-title
            - ui:Accordion.Content:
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
                            - data:nakhodka.title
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
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.nakhodki-i-probely.zones.section-title
            - ui:Accordion.Content:
                - ui:List items=data:seraya-zona:
                    - ui:List.Item:
                        - data:seraya-zona.kind
                        - data:seraya-zona.note
                        - data:seraya-zona.span
    - layout:stack gap=sm:
        - ui:IconButton action=navigate:
            - icon:arrow-left
            - text:app.shell.back-to-list.aria
        - text:karta.nakhodki-i-probely.zone-position.status
        - data:seraya-zona.kind
        - text:karta.nakhodki-i-probely.zone-span.caption
        - text:karta.nakhodki-i-probely.zone-point.caption
        - ui:Field:
            - ui:Field.Label:
                - text:karta.nakhodki-i-probely.ask-who.label
            - ui:TextInput value=data:seraya-zona.note
        - ui:Field:
            - ui:Field.Label:
                - text:karta.nakhodki-i-probely.ask-what.label
            - ui:Textarea value=data:seraya-zona.note
            - ui:Field.Hint:
                - text:karta.nakhodki-i-probely.ask-what.hint
        - ui:DescriptionList:
            - ui:DescriptionList.Term:
                - text:karta.nakhodki-i-probely.zone-close.label
            - ui:DescriptionList.Details:
                - text:karta.nakhodki-i-probely.zone-close.caption
        - ui:Button level=tertiary action=open:
            - text:karta.nakhodki-i-probely.open-element.action
        - layout:row align=center gap=xs:
            - text:karta.nakhodki-i-probely.spot-zone.caption
            - ui:IconButton:
                - icon:x
                - text:karta.nakhodki-i-probely.spot-off.tooltip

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
          - text:karta.nakhodki-i-probely.empty.empty
      - ui:EmptyState:
          - text:karta.nakhodki-i-probely.empty-first-run.empty
      - ui:EmptyState:
          - text:karta.nakhodki-i-probely.zones-empty.empty
      - text:karta.nakhodki-i-probely.not-run.caption
  empty-filtered: 'не применимо: у списков «Что разобрать» нет поиска и отбора'
  partial-few: 'не применимо: одна-три строки идут теми же списками — раскладка вида не меняется'
```
