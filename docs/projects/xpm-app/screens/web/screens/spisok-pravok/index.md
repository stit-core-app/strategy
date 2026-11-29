---
slug: spisok-pravok
name: 'Неподтверждённые правки'
description: 'Карта и панель неподтверждённых правок рядом: выбранная правка видна на карте, под списком — её подробности и решение'
type: master-detail
object: change
main-task: live-sync
key-action: confirm
zone: pravki
place: spisok-pravok
shell: polotno
blocks: [karta-processa, dvizhenie-po-karte, pravki-agenta]
stories: [РИ-5, РИ-6, РИ-7, РИ-9, РИ-11, РИ-21]
carriers: [analitik, uchastnik]
route: /projects/:project/maps/:map/changes
params: {project: project, map: map}
access: authenticated
url-state: [tab, panel, view]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: 'Esc или «Закрыть список»', keeps: 'участок и масштаб карты', back: 'ссылка «Неподтверждённые правки» в шапке карты'}
  - {to: element, trigger: 'нажатие на знак или ссылка «Открыть элемент» у выбранной правки', keeps: 'участок и масштаб карты', back: 'назад в браузере — та же вкладка и та же правка'}
  - {to: podgotovka-k-vstreche, trigger: 'ссылка «Открыть подготовку» у правки подготовки', keeps: 'вкладка и выбранная правка списка', back: 'назад в браузере — та же вкладка и та же правка'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия и выгрузка» в шапке карты или «К фиксации версии», когда всё разобрано', keeps: 'участок и масштаб карты', back: 'назад в браузере'}
status: draft
---

# spisok-pravok

Раздел «Правки агента» внутри карты (слово владельца, зона `pravki`). Аналитик просматривает правки агента на карте и
по каждой решает, подтвердить или отклонить (способ истории `РИ-9`). Поэтому список не отдельный лист, а панель над
тем же полотном. Слева карта показывает элемент выбранной правки с отметкой «допущение», справа — список и
подробности: что поменялось, кто и когда. После решения выбирается следующая правка, и карта переходит к ней.

Список один — и для карты, и для подготовок её встреч (форма `РИ-9.Р2`). Вкладка («Все», «Карта», «Подготовки»),
выбранная правка, участок и масштаб карты — в адресе (`tab`, `panel`, `view`): после перезагрузки разбор
продолжается с того же места. Главная кнопка — «Подтвердить» у выбранной правки; панели правки карты здесь нет, чтобы
разбор не смешивался с правкой. Список живой: новые правки приходят, пока он открыт (`stale`, «Решения» `map.md`).

Тип — список и детали рядом: список и подробности стоят в одной панели, карта показывает саму правку. Если не
загрузилась сама карта или её нет, экран показывает состояния холста `error-load`, `not-found` и `archived-deleted`;
`not-found` повторён и здесь, потому что параметр карты есть и в этом маршруте.

```yaml
slot-fills:
  canvas:
    - block:karta-processa
    - layout:layer:
        - block:dvizhenie-po-karte
  panel: block:pravki-agenta
  overlay: —

states:
  loading-initial:
    canvas:
      - ui:Skeleton:
          - text:pravki.spisok-pravok.loading-map.status
    panel:
      - ui:Skeleton:
          - text:pravki.spisok-pravok.loading-initial.status
  loading-refresh:
    panel:
      - ui:Spinner:
          - text:pravki.spisok-pravok.loading-refresh.status
      - block:pravki-agenta
  error-load:
    panel:
      - ui:Alert:
          - text:pravki.spisok-pravok.error-load.inline-message
          - ui:Button level=secondary action=open:
              - text:pravki.spisok-pravok.reopen.action
  not-found:
    canvas:
      - layout:stack align=center gap=md:
          - text:pravki.spisok-pravok.not-found.title
          - text:pravki.spisok-pravok.not-found.body
          - ui:Link:
              - text:pravki.spisok-pravok.not-found-to-maps.link
    panel: —
  empty-first-run:
    panel:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.panel.section-title
          - ui:EmptyState:
              - text:pravki.spisok-pravok.empty-first-run.empty
  empty-cleared:
    panel:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.panel.section-title
          - ui:EmptyState:
              - text:pravki.spisok-pravok.empty-cleared.empty
              - ui:Link:
                  - text:pravki.spisok-pravok.cleared-version.link
  empty-filtered:
    panel:
      - block:pravki-agenta
      - ui:EmptyState:
          - text:pravki.spisok-pravok.empty-filtered.empty
          - ui:Button level=tertiary:
              - text:pravki.spisok-pravok.show-all.action
  partial-few: 'не применимо: одна-три правки идут тем же списком — раскладка панели не меняется'
  overflow-many: 'не применимо: длинный список прокручивается в своей части панели, общее число правок — в её заголовке, вкладки сужают список до карты или подготовок'
  partial-failure:
    canvas:
      - ui:Alert:
          - text:pravki.spisok-pravok.partial-failure.inline-message
          - ui:Button level=tertiary action=open:
              - text:pravki.spisok-pravok.partial-reopen.action
      - block:karta-processa
      - layout:layer:
          - block:dvizhenie-po-karte
  error-action:
    panel:
      - ui:Alert:
          - text:pravki.spisok-pravok.error-action.inline-message
      - block:pravki-agenta
  success: 'не применимо: результат решения виден сразу — правка ушла из списка, а отметка «допущение» — с карты (ux 04/08 §2.2, строка 3)'
  stale:
    canvas:
      - ui:Banner:
          - text:pravki.spisok-pravok.stale.banner
          - ui:Button level=tertiary action=open:
              - text:pravki.spisok-pravok.stale-reopen.action
      - block:karta-processa
      - layout:layer:
          - block:dvizhenie-po-karte
```

## Доступность

- Панель списка — немодальная: фокус не захватывается. При открытии фокус встаёт на её заголовок, Esc и «Закрыть
  список» закрывают панель и возвращают фокус на шапку карты.
- Между строками списка ходят стрелками. Выбор строки показывает её элемент на карте, но фокус остаётся в списке.
  После решения фокус переходит на следующую строку, а её элемент объявляется вежливо (`aria-live="polite"`).
- Перетаскивание вида заменяется так же, как на холсте (экран `holst`, раздел «Доступность»).
