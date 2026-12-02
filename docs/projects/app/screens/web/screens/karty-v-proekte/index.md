---
slug: karty-v-proekte
name: 'Карты проекта'
description: 'Выбор карт проекта: карточки карт в работе и в архиве с превью, статусом, последней правкой и неразобранными правками, поиск и новая карта'
type: list
object: map
main-task: new-map
key-action: add
zone: karta
place: karty-v-proekte
shell: osnovnoj
blocks: [karty-proekta]
stories: [РИ-22, РИ-23]
carriers: [analitik]
route: /projects/:project
params: {project: project}
access: authenticated
url-state: [tab, page, filters]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: open, keeps: 'вкладка и поиск списка карт', back: 'назад в браузере или «Все карты проекта» в меню переключателя карты'}
  - {to: holst, trigger: add, keeps: '—', back: 'назад в браузере — список карт с новой картой'}
  - {to: spisok-pravok, trigger: 'ссылка «Неразобранные правки» в карточке карты', keeps: 'вкладка и поиск списка карт', back: 'назад в браузере'}
  - {to: versiya-i-vygruzka, trigger: 'карточка карты, начатой файлами', keeps: 'вкладка и поиск списка карт', back: 'назад в браузере'}
  - {to: vse-proekty, trigger: 'ссылка «К проектам заказчиков», когда проект не найден или в архиве', keeps: 'вкладка списка проектов', back: 'выбор проекта в списке'}
status: draft
---

# karty-v-proekte

Выбор карт проекта (узел `karty-v-proekte`, раздел «Карта» левой панели): карточки карт, поиск по названию и новая
карта. Сюда ведут «Все карты проекта» в меню переключателя карты, пункт «Карта», пока открытой карты нет, и выбор
КПО в шапке, если в этом проекте в нём ещё не были (форма `РИ-33.Р3`, допущение). Карта здесь не открыта, поэтому
переключатель в шапке называет проект — «Проект: …», а в его меню отмечен пункт «Все карты проекта».
Карточку открывают на холсте, а «Неразобранные правки» в ней ведут к правкам этой карты. Ключевое действие — добавить
карту: окно «Добавить карту», и новая карта сразу открывается на холсте пустой (история `РИ-22`). Удалённая карта
уходит на вкладку «В архиве», откуда её возвращают (история `РИ-23`). Вкладка, страница и строка поиска — в адресе
(`tab`, `page`, `filters`).

`overflow-many` устроен так же, как у экрана `vse-proekty`. Что ещё важно:

- **`empty-filtered`** — три случая: на вкладке «В работе» пусто, а карты есть в архиве; на вкладке «В архиве» пусто,
  а карты в работе есть; поиск ничего не нашёл — «Карт с таким названием нет» и «Сбросить поиск».

- **`read-only`** — проект в архиве: карты только читают, «Добавить карту» и пунктов меню у карт нет (канон общего
  контекста, «Проект заказчика»). Вернуть проект можно в списке проектов.
- **`error-action`** — кабинет не убрал карту в архив или не вернул её: сообщение над списком с «Повторить», карта на
  своей вкладке. Новую карту, которую кабинет не записал, окно «Добавить карту» держит открытой с введённым.
- **`success`** — уведомление «Карта удалена, она в архиве» держит «Вернуть из архива» и живёт до закрытия; постоянное
  место того же действия — меню карты на вкладке «В архиве».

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
      - ui:EmptyState:
          - text:proekty.karty-v-proekte.search-empty.empty
          - ui:Button level=tertiary:
              - text:proekty.karty-v-proekte.search-reset.action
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
```
