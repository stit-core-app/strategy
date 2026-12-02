---
slug: vygruzki-karty
name: 'Выгрузка карты'
description: 'Папка «Выгрузки» в дереве файлов карты: PDF и картинки карты для тех, кто в кабинет не входит'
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
    validation: 'выбран один вид из двух — PDF или картинка; проверка при «Выгрузить карту»'
    error: text:karta.vygruzki-karty.kind.error
    default: 'PDF: его читают участник, заказчик и проектировщик без кабинета (форма РИ-17.Р1)'
    autocomplete: 'нет: выбор из двух'
used-by-screens: [fajly-karty]
status: draft
---

# vygruzki-karty

Папка «Выгрузки» внутри папки «Карта» в дереве файлов (доски `Fajly-*`): карта в том виде, в каком её прочтёт
получатель без кабинета (история `РИ-17`), — PDF и картинки, с легендой и подписями словами, без кодов (форма
`РИ-26.Р2`). PDF и картинки в git не идут — их собирают заново (форма `РИ-17.Р2`). Выгрузки — строки дерева папки
(файлы карты в папке «выгрузки», блок `fajly-v-strategii`): вид — PDF или картинка — и файл. Открывают их как обычный
файл: просмотр справа показывает PDF или картинку, «Открыть крупно» — в окне.

Кнопки выгрузки на листе нет: выгрузку делает агент по просьбе, и она ложится в эту папку (слово владельца 30.11,
22:52: «наверное, даже кнопка не нужна, можно же файлы просто найти»). Выгрузок нет — папка говорит, что их делает
агент. Вернуть ли кнопку с выбором PDF или картинки и где взять светлую версию для печати — открытые вопросы владельцу
в заметке экранов; поле вида выгрузки (`form`) — контракт на этот случай.

```yaml
tree:
  block-header:
    - icon:folder
    - text:karta.vygruzki-karty.title.section-title
  block-body:
    - data:vygruzka-karty.kind
    - data:vygruzka-karty.file
    - ui:EmptyState:
        - text:fajly.provodnik-karty.no-exports.empty
```
