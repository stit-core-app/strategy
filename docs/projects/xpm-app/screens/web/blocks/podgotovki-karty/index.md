---
slug: podgotovki-karty
name: 'Подготовки встреч карты'
description: 'Подготовки встреч карты в её файлах и отдельной строкой у каждой — вопросы к встрече со ссылкой в их раздел'
ui-group: podgotovki-karty
ui-blocks:
  - podgotovki-karty-spisok
data:
  items: data:podgotovka
source: screen
collection:
  task: find
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [fajly-karty]
status: draft
---

# podgotovki-karty

Подготовки встреч одной карты в её файлах (форма `РИ-3.Р9`; слово владельца: «в разделе файлов просто „Подготовка к
сессии“, „Вопросы к сессии“»). Встречу картирования в кабинете зовут «встреча» — так названы подготовка и вопрос в
глоссарии продукта, поэтому и разделы — «Подготовка к встрече» и «Вопросы к встрече».

- **«Подготовка к встрече»** — строка на подготовку: тема встречи, когда она и статус словом — «в работе» или
  «готова». Строка открывает лист подготовки (экран `podgotovka-k-vstreche`), а на листе выбирают и другую встречу
  этой карты (форма `РИ-3.Р6`).
- **«Вопросы к встрече»** — на виду отдельной строкой у каждой подготовки: тема встречи и сколько в ней вопросов.
  Своего файла у вопросов нет — это раздел подготовки (`prep.yaml`, поле `questions`), поэтому строка открывает лист
  подготовки сразу на разделе вопросов.

Порядок — как в подготовках карты: свежая сверху. Подготовок у карты нет — экран говорит, что их собирает агент
(форма `РИ-3.Р1`, состояние `empty-first-run` экрана `fajly-karty`). Выгрузки подготовки ведущему и приглашённым
собирают на её листе (блок `vygruzki-podgotovki`): в файлах карты выгрузки — только PDF и картинка самой карты.

```yaml
tree:
  block-header:
    - text:fajly.podgotovki-karty.preps.section-title
  block-body:
    - ui:List items=data:podgotovka:
        - ui:List.Item:
            - icon:file-text
            - ui:Link action=open:
                - data:podgotovka.title
            - data:podgotovka.when
            - ui:Badge value=data:podgotovka.status
    - layout:stack gap=xs:
        - text:fajly.podgotovki-karty.questions.section-title
        - text:fajly.podgotovki-karty.questions.caption
        - ui:List items=data:podgotovka:
            - ui:List.Item:
                - icon:help-circle
                - ui:Link action=open:
                    - data:podgotovka.title
                - text:fajly.podgotovki-karty.questions-count.caption
```
