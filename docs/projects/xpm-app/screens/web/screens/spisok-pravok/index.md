---
slug: spisok-pravok
name: 'Неразобранные правки'
description: 'Карта и панель неразобранных правок агента рядом: выбранная правка видна на карте, под списком — что в ней изменилось и ответ'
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
  - {to: holst, trigger: 'Esc или «Закрыть» в шапке панели', keeps: 'участок и масштаб карты', back: 'ссылка «Неразобранные правки» в шапке карты'}
  - {to: element, trigger: 'нажатие на знак или ссылка «Открыть элемент» у выбранной правки', keeps: 'участок и масштаб карты', back: 'назад в браузере — та же вкладка и та же правка'}
  - {to: podgotovka-k-vstreche, trigger: 'ссылка «Открыть подготовку» у правки подготовки', keeps: 'вкладка и выбранная правка списка', back: 'назад в браузере — та же вкладка и та же правка'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия и выгрузка» в шапке карты или в сообщении «Все правки разобраны»', keeps: 'участок и масштаб карты', back: 'назад в браузере'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта», если карты нет', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# spisok-pravok

Раздел «Правки агента» внутри карты (слово владельца, зона `pravki`). Аналитик просматривает правки агента на карте и
по каждой отвечает — подтверждает или отклоняет (способ истории `РИ-9`). Поэтому список не отдельный лист, а панель над
тем же полотном. Карта показывает элемент выбранной правки с отметкой «Правка агента», панель — список и подробности:
что изменилось, кто и когда. После ответа выбирается следующая правка, и карта переходит к ней.

Список один — и для карты, и для подготовок её встреч (форма `РИ-9.Р2`), вкладками «Правки агента» и «Столкновения».
Вкладка, выбранная правка, участок и масштаб карты — в адресе (`tab`, `panel`, `view`): после перезагрузки разбор
продолжается с того же места. Главная кнопка — «Подтвердить» у выбранной правки; панели правки карты здесь нет, чтобы
разбор не смешивался с правкой. Список живой: новые правки приходят, пока он открыт (`stale`, «Решения» `map.md`).

Тип — список и детали рядом: список и подробности стоят в одной панели, карта показывает саму правку. Если не
открылась сама карта или её нет, экран показывает состояния холста `error-load`, `not-found` и `archived-deleted`;
`not-found` повторён и здесь, потому что параметр карты есть и в этом маршруте. Что ещё важно:

- **Пусто — три разных случая.** Правок агента нет совсем — `empty-first-run`. Все разобраны — `empty-cleared`: итог и
  путь к версии. Пусто на одной вкладке, а на другой правки есть, — `empty-filtered`: «Правок с таким статусом нет» и
  кнопка на ту вкладку, поэтому столкновение не пропадёт за «Все правки разобраны».
- **`offline` и `read-only`** — без связи и в проекте из архива на правки не отвечают: кнопок ответа нет, правки
  только читают. Без связи сообщение стоит вверху окна полотна, как на холсте.
- **`success`** — «Правка отклонена» и «Оставлена действующая, пришедшая отклонена» держат «Отменить» и живут до
  закрытия; то же отменяет «Отменить» в шапке панели и Ctrl+Z. Подтверждение говорит о себе сразу: правка ушла из
  списка, отметка — с карты.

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
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.loading.title
          - ui:Skeleton:
              - text:pravki.spisok-pravok.loading-map.status
    panel:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.panel.section-title
          - ui:Skeleton:
              - text:pravki.spisok-pravok.loading-initial.status
  loading-refresh:
    panel:
      - ui:Spinner:
          - text:pravki.spisok-pravok.loading-refresh.status
      - block:pravki-agenta
  error-load:
    panel:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.panel.section-title
          - ui:Alert:
              - text:pravki.spisok-pravok.error-load.inline-message
              - ui:Button level=secondary:
                  - text:pravki.spisok-pravok.retry.action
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
              - text:pravki.spisok-pravok.show-assumed.action
          - ui:Button level=tertiary:
              - text:pravki.spisok-pravok.show-collisions.action
  partial-few: 'не применимо: одна-три правки идут тем же списком — раскладка панели не меняется'
  overflow-many: 'не применимо: длинный список прокручивается в своей части панели, общее число правок — в её заголовке, вкладки делят список на правки агента и столкновения'
  partial-failure:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:pravki.spisok-pravok.partial-failure.inline-message
              - ui:Button level=tertiary:
                  - text:pravki.spisok-pravok.partial-retry.action
          - block:dvizhenie-po-karte
  error-action:
    panel:
      - ui:Alert:
          - text:pravki.spisok-pravok.error-action.inline-message
          - ui:Button level=secondary:
              - text:pravki.spisok-pravok.answer-retry.action
      - block:pravki-agenta
  success:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Toast:
              - text:pravki.spisok-pravok.rejected.toast
              - ui:Button level=tertiary action=undo:
                  - text:pravki.spisok-pravok.rejected-undo.action
          - ui:Toast:
              - text:pravki.spisok-pravok.collision-kept.toast
              - ui:Button level=tertiary action=undo:
                  - text:pravki.spisok-pravok.collision-kept-undo.action
          - block:dvizhenie-po-karte
  stale:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Banner:
              - text:pravki.spisok-pravok.stale.banner
              - ui:Button level=tertiary:
                  - text:pravki.spisok-pravok.stale-retry.action
          - block:dvizhenie-po-karte
  offline:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:pravki.spisok-pravok.offline.inline-message
          - block:dvizhenie-po-karte
    panel: block:pravki-agenta
  read-only:
    panel:
      - ui:Alert:
          - text:pravki.spisok-pravok.read-only.inline-message
      - block:pravki-agenta
```

## Доступность

- Панель списка — немодальная: фокус не захватывается. При открытии фокус встаёт на её заголовок.
- Esc делает первое подходящее, изнутри наружу (конвенция `map.md`): закрывает меню, снимает выбор правки и только
  потом закрывает панель — фокус возвращается на шапку карты. «Закрыть» в шапке панели закрывает её сразу.
- Между строками списка ходят стрелками. Выбор строки показывает её элемент на карте, но фокус остаётся в списке.
  После ответа фокус переходит на следующую строку, а её элемент объявляется вежливо (`role="status"`).
- Перетаскивание вида заменяется так же, как на холсте (экран `holst`, раздел «Доступность»).
