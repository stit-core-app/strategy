---
slug: vygruzki-podgotovki
name: 'Выгрузки подготовки'
description: 'Две выгрузки из одной подготовки — ведущему и приглашённым — с тем, что в каждой'
ui-group: vygruzki-podgotovki
ui-blocks:
  - vygruzka-vedushchemu-komanda
  - vygruzka-uchastnikam-komanda
data:
  for-host: data:dokument-vedushchemu
  for-attendees: data:dokument-uchastnikam
source: screen
used-by-screens: [podgotovka-k-vstreche]
status: draft
---

# vygruzki-podgotovki

Две выгрузки из той же подготовки (история `РИ-4`): ведущему — рамка, люди, ход встречи по минутам, вопросы с
подсказками, что проверить, памятка и лист-заготовка карты с дорожками участников (форма `РИ-4.Р2`); приглашённым —
зачем встреча, кто за что отвечает, ход встречи и что подготовить и принести, без гипотез, вопросов с уточнениями и
памятки ведущему (форма `РИ-4.Р3`). Обе — те же, что собирает утилита скилла метода (форма `РИ-4.Р1`), и их собирает и
агент (форма `РИ-4.Р4`). Под кнопкой — что в выгрузке: аналитик видит это до действия. «Выгрузить обе» собирает их
одним заходом.

Готовой подготовку отмечает аналитик, и по готовой собирают выгрузки (форма `РИ-3.Р7`). Решение сессии: выгрузить
можно и подготовку в работе — тогда над кнопками сказано, что выгрузка возьмёт её как есть. О каждой собранной выгрузке
говорит уведомление со ссылкой, а постоянное место у неё — строка «Последняя выгрузка» под её кнопкой (реестр
противоречий ux, № 11). Не собралась — причина стоит на листе (состояние `error-action` экрана), там же сказано, какая
из двух готова: так виден частичный исход сценария «Выгрузить подготовку». Подготовку выгрузка не меняет.

```yaml
tree:
  block-header:
    - text:podgotovka.vygruzki-podgotovki.title.section-title
  block-body:
    - layout:stack gap=md:
        - text:podgotovka.vygruzki-podgotovki.not-ready.caption
        - layout:stack gap=xs:
            - ui:Button level=secondary action=export:
                - icon:file-export
                - text:podgotovka.vygruzki-podgotovki.host.action
            - text:podgotovka.vygruzki-podgotovki.host.caption
            - layout:row align=center gap=xs:
                - text:podgotovka.vygruzki-podgotovki.last-export.label
                - ui:Link:
                    - data:dokument-vedushchemu.file
        - layout:stack gap=xs:
            - ui:Button level=secondary action=export:
                - icon:file-export
                - text:podgotovka.vygruzki-podgotovki.attendees.action
            - text:podgotovka.vygruzki-podgotovki.attendees.caption
            - layout:row align=center gap=xs:
                - text:podgotovka.vygruzki-podgotovki.last-export.label
                - ui:Link:
                    - data:dokument-uchastnikam.file
        - ui:Button level=tertiary action=export:
            - text:podgotovka.vygruzki-podgotovki.both.action
```
