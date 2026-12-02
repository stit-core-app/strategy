---
slug: podgotovki-karty
name: 'Подготовки встреч карты'
description: 'Папка «Подготовка к встрече» в дереве файлов карты: подготовки встреч, вопросы к встрече — раздел подготовки'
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

Папка «Подготовка к встрече» в дереве файлов карты (форма `РИ-3.Р9`; доски `Fajly-*`): подготовки встреч одной карты,
файл на встречу — `prep.yaml`. Встречу картирования в кабинете зовут «встреча» — так названы подготовка и вопрос в
глоссарии продукта. Своего файла у вопросов нет: это раздел подготовки (`prep.yaml`, поле `questions`).

Подготовку открывают как обычный файл: просмотр справа показывает её листом — приглашённые, ход встречи и вопросы — или
кодом файла (блок `fajly-v-strategii`). Выбрана папка, а в ней есть подготовки, — под ней ссылка «Как отдать агенту
расшифровку» в статью Базы знаний: расшифровку встречи аналитик отдаёт агенту в его сессии. Порядок — как в
подготовках карты: свежая сверху. Подготовок у карты нет — папка говорит, что их собирает агент (форма `РИ-3.Р1`,
состояние `empty-first-run` экрана `fajly-karty`).

```yaml
tree:
  block-header:
    - icon:folder
    - text:fajly.podgotovki-karty.preps.section-title
  block-body:
    - ui:List items=data:podgotovka:
        - ui:List.Item:
            - icon:file
            - data:podgotovka.title
            - data:podgotovka.when
    - ui:Link action=open:
        - text:fajly.podgotovki-karty.after-meeting.link
```
