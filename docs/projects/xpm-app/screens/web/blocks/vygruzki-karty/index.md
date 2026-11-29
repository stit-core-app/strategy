---
slug: vygruzki-karty
name: 'Выгрузка карты'
description: 'Выгрузка карты для тех, кто в кабинет не входит: PDF, картинка или читаемый текст'
ui-group: vygruzki-karty
ui-blocks:
  - vid-vygruzki-vybor
  - vygruzit-kartu-komanda
data:
  export: data:vygruzka-karty
source: screen
form:
  - field: data:vygruzka-karty.kind
    control: RadioGroup
    required: —
    format: —
    validation: 'выбран один вид из трёх для карты — PDF, картинка, читаемый текст; проверка при «Выгрузить карту»'
    error: text:karta.vygruzki-karty.kind.error
    default: 'PDF: его читают участник, заказчик и проектировщик без кабинета (форма РИ-17.Р1)'
    autocomplete: 'нет: выбор из трёх'
used-by-screens: [versiya-i-vygruzka]
status: draft
---

# vygruzki-karty

Выгрузка карты в том виде, в каком её прочтёт получатель без кабинета (история `РИ-17`): PDF, картинка или читаемый
текст (форма `РИ-17.Р1`), с легендой и подписями словами, без кодов (форма `РИ-26.Р2`). PDF и картинки в git не идут —
их собирают заново (форма `РИ-17.Р2`); файл слоя и читаемый текст в стратегии появляются фиксацией версии. Результат
выгрузки на экране не виден, о нём говорит уведомление со ссылкой на собранную выгрузку.

```yaml
tree:
  block-header:
    - text:karta.vygruzki-karty.title.section-title
  block-body:
    - ui:Field:
        - ui:Field.Label:
            - text:karta.vygruzki-karty.kind.label
        - ui:RadioGroup value=data:vygruzka-karty.kind
        - ui:Field.Hint:
            - text:karta.vygruzki-karty.kind.hint
        - ui:Field.Error:
            - text:karta.vygruzki-karty.kind.error
  block-footer:
    - ui:Button level=secondary action=export:
        - icon:file-export
        - text:karta.vygruzki-karty.export.action
```
