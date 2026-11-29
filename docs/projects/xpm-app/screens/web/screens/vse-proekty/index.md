---
slug: vse-proekty
name: 'Проекты заказчиков'
description: 'Стартовый экран: проекты заказчиков в работе и в архиве и подключение стратегии нового заказчика'
type: list
object: project
main-task: manage-projects
key-action: add
zone: proekty
place: vse-proekty
shell: osnovnoj
blocks: [proekty-zakazchikov]
stories: [РИ-1]
carriers: [analitik]
route: /
params: —
access: authenticated
url-state: [tab, page]
indexed: false
viewport: desktop
entrypoint: true
transitions-to-screen:
  - {to: karty-v-proekte, trigger: 'выбор проекта в списке', keeps: 'вкладка списка проектов', back: 'ссылка «Все проекты» или пункт навигации «Проекты»'}
  - {to: obuchenie-i-baza, trigger: 'ссылка «Обучение и тестовая карта» при первом входе', keeps: '—', back: 'пункт навигации «Проекты»'}
status: draft
---

# vse-proekty

Стартовый экран аналитика (узел `vse-proekty`, `entry: true`): работа начинается с проекта заказчика (история
`РИ-1`). На нём список проектов вкладками «В работе» и «В архиве» и главная кнопка «Подключить стратегию». При первом
входе проектов нет: пустое состояние указывает на эту кнопку и ведёт к обучению с тестовой картой (заметка узла
`vse-proekty`, приёмка сценария «Узнать метод»).

На вкладке пусто, а на другой проекты есть — `empty-filtered` говорит, где они, и открывает ту вкладку; из двух
сообщений дельты на экране одно. Проектов намного больше обычного — `overflow-many` показывает порцию, сколько
проектов всего, и страницы; номер страницы — в адресе (`page`). Когда такой список нужен, решит объём коллекции: его
назовёт владелец.

```yaml
slot-fills:
  main: block:proekty-zakazchikov
  overlay: —

states:
  loading-initial:
    main:
      - ui:Skeleton:
          - text:proekty.vse-proekty.loading-initial.status
  loading-refresh:
    main:
      - ui:Spinner:
          - text:proekty.vse-proekty.loading-refresh.status
      - block:proekty-zakazchikov
  error-load:
    main:
      - ui:Alert:
          - text:proekty.vse-proekty.error-load.inline-message
          - ui:Button level=secondary action=open:
              - text:proekty.vse-proekty.reopen.action
  empty-first-run:
    main:
      - block:proekty-zakazchikov
      - ui:EmptyState:
          - text:proekty.vse-proekty.empty-first-run.empty
          - ui:Link:
              - text:proekty.vse-proekty.to-learning.link
  empty-filtered:
    main:
      - block:proekty-zakazchikov
      - ui:EmptyState:
          - text:proekty.vse-proekty.no-active.empty
          - ui:Button level=tertiary:
              - text:proekty.vse-proekty.show-archived.action
      - ui:EmptyState:
          - text:proekty.vse-proekty.no-archived.empty
          - ui:Button level=tertiary:
              - text:proekty.vse-proekty.show-active.action
  partial-few: 'не применимо: один-три проекта идут тем же списком — раскладка не меняется'
  overflow-many:
    main:
      - block:proekty-zakazchikov
      - text:proekty.vse-proekty.overflow-many.status
      - ui:Pagination
```
