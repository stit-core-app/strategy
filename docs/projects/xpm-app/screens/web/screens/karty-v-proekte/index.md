---
slug: karty-v-proekte
name: 'Карты проекта'
description: 'Карты процессов одного проекта в работе и в архиве, новая карта и путь к холсту и подготовкам встреч'
type: list
object: map
main-task: new-map
key-action: add
zone: proekty
place: karty-v-proekte
shell: osnovnoj
blocks: [karty-proekta]
stories: [РИ-22, РИ-23]
carriers: [analitik]
route: /projects/:project
params: {project: project}
access: authenticated
url-state: [tab, page]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: open, keeps: 'вкладка списка карт', back: 'назад в браузере или пункт навигации «Проекты» и проект'}
  - {to: holst, trigger: add, keeps: '—', back: 'назад в браузере — список карт с новой картой'}
  - {to: podgotovka-k-vstreche, trigger: 'ссылка «Подготовки встреч» у карты — последняя подготовка', keeps: 'вкладка списка карт', back: 'назад в браузере'}
  - {to: versiya-i-vygruzka, trigger: 'строка карты, начатой файлами', keeps: 'вкладка списка карт', back: 'назад в браузере'}
  - {to: vse-proekty, trigger: 'ссылка «Все проекты»', keeps: 'вкладка списка проектов', back: 'выбор проекта в списке'}
status: draft
---

# karty-v-proekte

Карты одного проекта (узел `karty-v-proekte`): отсюда карту открывают на холсте или переходят к подготовкам её встреч.
Ключевое действие — добавить карту: окно «Добавить карту», и новая карта сразу открывается на холсте пустой (история
`РИ-22`). Удалённая карта уходит на вкладку «В архиве», откуда её возвращают (история `РИ-23`).

`empty-filtered` и `overflow-many` устроены так же, как у экрана `vse-proekty`. Что ещё важно:

- **`read-only`** — проект в архиве: карты только читают, «Добавить карту» и пунктов меню у карт нет (канон общего
  контекста, «Проект заказчика»). Вернуть проект можно в списке проектов.
- **`error-action`** — кабинет не убрал карту в архив или не вернул её: сообщение над списком с «Повторить», карта на
  своей вкладке. Новую карту, которую кабинет не записал, окно «Добавить карту» держит открытой с введённым.
- **`success`** — уведомление «Карта удалена, она в архиве» держит «Вернуть из архива», а «Подготовка удалена» —
  «Отменить». Оба
  живут до закрытия; постоянные места тех же действий — меню карты на вкладке «В архиве» и «Отменить» на листе
  подготовки.

```yaml
slot-fills:
  main: block:karty-proekta
  overlay: —

states:
  loading-initial:
    main:
      - layout:stack gap=md:
          - text:proekty.karty-v-proekte.loading.title
          - ui:Skeleton:
              - text:proekty.karty-v-proekte.loading-initial.status
  loading-refresh:
    main:
      - ui:Spinner:
          - text:proekty.karty-v-proekte.loading-refresh.status
      - block:karty-proekta
  error-load:
    main:
      - layout:stack gap=md:
          - text:proekty.karty-v-proekte.loading.title
          - ui:Alert:
              - text:proekty.karty-v-proekte.error-load.inline-message
              - ui:Button level=secondary:
                  - text:proekty.karty-v-proekte.retry.action
  not-found:
    main:
      - layout:stack align=center gap=md:
          - text:proekty.karty-v-proekte.not-found.title
          - text:proekty.karty-v-proekte.not-found.body
          - ui:Link:
              - text:proekty.karty-v-proekte.not-found-to-projects.link
  empty-first-run:
    main:
      - block:karty-proekta
      - ui:EmptyState:
          - text:proekty.karty-v-proekte.empty-first-run.empty
  empty-filtered:
    main:
      - block:karty-proekta
      - ui:EmptyState:
          - text:proekty.karty-v-proekte.no-active.empty
          - ui:Button level=tertiary:
              - text:proekty.karty-v-proekte.show-archived.action
      - ui:EmptyState:
          - text:proekty.karty-v-proekte.no-archived.empty
          - ui:Button level=tertiary:
              - text:proekty.karty-v-proekte.show-active.action
  partial-few: 'не применимо: одна-три карты идут тем же списком — раскладка не меняется'
  overflow-many:
    main:
      - block:karty-proekta
      - text:proekty.karty-v-proekte.overflow-many.status
      - ui:Pagination
  read-only:
    main:
      - ui:Alert:
          - text:proekty.karty-v-proekte.read-only.inline-message
          - ui:Link:
              - text:proekty.karty-v-proekte.read-only-projects.link
      - block:karty-proekta
  error-action:
    main:
      - ui:Alert:
          - text:proekty.karty-v-proekte.error-action.inline-message
          - ui:Button level=secondary:
              - text:proekty.karty-v-proekte.action-retry.action
      - block:karty-proekta
  success:
    main:
      - block:karty-proekta
      - ui:Toast:
          - text:proekty.karty-v-proekte.map-archived.toast
          - ui:Button level=tertiary action=unarchive:
              - text:proekty.karty-v-proekte.map-archived-return.action
      - ui:Toast:
          - text:proekty.karty-v-proekte.prep-removed.toast
          - ui:Button level=tertiary action=undo:
              - text:proekty.karty-v-proekte.prep-removed-undo.action
```
