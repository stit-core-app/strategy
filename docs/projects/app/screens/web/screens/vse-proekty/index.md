---
slug: vse-proekty
name: 'Проекты заказчиков'
description: 'Стартовый экран: проекты заказчиков в работе и в архиве — вход в карты проекта, архив и возврат из него'
type: list
object: project
main-task: manage-projects
key-action: open
zone: proekty
place: vse-proekty
shell: osnovnoj
blocks: [proekty-zakazchikov, arkhiv-proekta]
stories: [РИ-1, РИ-32]
carriers: [analitik]
route: /
params: —
access: authenticated
url-state: [tab, page]
indexed: false
viewport: desktop
entrypoint: true
transitions-to-screen:
  - {to: karty-v-proekte, trigger: open, keeps: 'вкладка списка проектов', back: 'пункт «Проекты» в меню переключателя карты'}
  - {to: obuchenie-i-baza, trigger: 'ссылка «База знаний и тестовая карта» при первом входе', keeps: '—', back: 'пункт «Проекты» в меню переключателя карты'}
status: draft
---

# vse-proekty

Стартовый экран аналитика (узел `vse-proekty`, `entry: true`): работа начинается с проекта заказчика (история
`РИ-1`). В левой панели пункта проектов нет: сюда ведёт пункт «Проекты» в меню переключателя карты в шапке.
Проекта здесь не выбрано, поэтому переключателя карты в шапке нет. На экране список проектов вкладками «В работе» и «В архиве». Проект
подключает агент (форма `РИ-1.Р5`), поэтому кнопки подключения на экране нет, а ключевое действие — открыть проект:
строка ведёт к его картам. При первом входе проектов нет: пустое состояние говорит, что стратегию заказчика
подключает агент, и ведёт в базу знаний с тестовой картой (заметка узла `vse-proekty`, приёмка сценария «Узнать
метод»).

На вкладке пусто, а на другой проекты есть — `empty-filtered` говорит, где они, и открывает ту вкладку; из двух
сообщений дельты на экране одно. Проектов намного больше обычного — `overflow-many` показывает порцию, сколько
проектов всего, и страницы; номер страницы — в адресе (`page`). Когда такой список нужен, решит объём коллекции: его
назовёт владелец.

Архив и возврат — в меню проекта в его строке (история `РИ-32`, блок `arkhiv-proekta`). Уведомление «Проект в архиве» держит «Вернуть из архива»
и живёт до закрытия, а постоянное место того же возврата — меню проекта на вкладке «В архиве». Возврат говорит о себе
уведомлением без действия, 6 с. Кабинет не записал архив или возврат — сообщение над списком с «Повторить»
(`error-action`), проект остаётся на своей вкладке.

```yaml
slot-fills:
  main:
    - block:proekty-zakazchikov
    - block:arkhiv-proekta
  overlay: —

states:
  loading-initial:
    main:
      - layout:stack gap=md:
          - text:proekty.vse-proekty.loading.title
          - ui:Skeleton:
              - text:proekty.vse-proekty.loading-initial.status
  loading-refresh:
    main:
      - ui:Spinner:
          - text:proekty.vse-proekty.loading-refresh.status
      - block:proekty-zakazchikov
      - block:arkhiv-proekta
  error-load:
    main:
      - layout:stack gap=md:
          - text:proekty.vse-proekty.loading.title
          - ui:Alert:
              - text:proekty.vse-proekty.error-load.inline-message
              - ui:Button level=secondary:
                  - text:proekty.vse-proekty.retry.action
  empty-first-run:
    main:
      - block:proekty-zakazchikov
      - block:arkhiv-proekta
      - ui:EmptyState:
          - text:proekty.vse-proekty.empty-first-run.empty
          - ui:Link:
              - text:proekty.vse-proekty.to-learning.link
  empty-filtered:
    main:
      - block:proekty-zakazchikov
      - block:arkhiv-proekta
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
      - block:arkhiv-proekta
      - text:proekty.vse-proekty.overflow-many.status
      - ui:Pagination
  error-action:
    main:
      - ui:Alert:
          - text:proekty.vse-proekty.error-action.inline-message
          - ui:Button level=secondary:
              - text:proekty.vse-proekty.action-retry.action
      - block:proekty-zakazchikov
      - block:arkhiv-proekta
  success:
    main:
      - block:proekty-zakazchikov
      - block:arkhiv-proekta
      - ui:Toast:
          - text:proekty.vse-proekty.archived.toast
          - ui:Button level=tertiary action=unarchive:
              - text:proekty.vse-proekty.archived-return.action
      - ui:Toast:
          - text:proekty.vse-proekty.unarchived.toast
```
