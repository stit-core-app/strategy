---
slug: spisok-pravok
name: 'Неразобранные правки'
description: 'Лист неразобранных правок карты и её подготовок: отбор и список, разбор выбранной правки и её столкновение рядом'
type: master-detail
object: change
main-task: live-sync
key-action: confirm
zone: pravki
place: spisok-pravok
shell: osnovnoj
blocks: [pravki-agenta, stolknovenie-pravok]
stories: [РИ-9, РИ-10]
carriers: [analitik]
route: /projects/:project/maps/:map/changes
params: {project: project, map: map}
access: authenticated
url-state: [filters, panel]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: element, trigger: '«Открыть запись» или «Подтвердить и изменить» у правки элемента карты', keeps: 'отбор и выбранная правка — в адресе списка', back: 'назад в браузере — тот же отбор и та же правка'}
  - {to: podgotovka-k-vstreche, trigger: '«Открыть запись» или «Подтвердить и изменить» у правки подготовки', keeps: 'отбор и выбранная правка — в адресе списка', back: 'назад в браузере — тот же отбор и та же правка'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия карты» в сообщении «Все правки разобраны»', keeps: '—', back: 'назад в браузере'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта», если карты нет', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# spisok-pravok

Лист «Правки» (зона `pravki`) — по образцу «Неразобранных правок» Карты
реализации историй: список, разбор выбранной правки и её столкновение — три колонки рядом. Аналитик просматривает
правки агента и по каждой отвечает — подтверждает или отклоняет (способ истории `РИ-9`); на карте их видно отметкой
«Правка агента», а «Открыть запись» ведёт к месту правки. Пункта «Правки» в левой панели нет: правки агента
разбирают и на карте, в списке «Что разобрать» (слово владельца, 30.11, 20:46), а сюда ведут «Открыть правку» у места
правки и ссылки на правки с других экранов.

Тип — список и детали рядом, основной каркас: список и разбор — в листе (`main`), столкновение — в колонке справа
(`detail`), как велит канон для этого типа. Отбор «Все», «Допущения», «Столкновения» и выбранная правка — в адресе
(`filters`, `panel`): после перезагрузки разбор продолжается с того же места. Главная кнопка — «Подтвердить» у
выбранной правки. Список живой: новые правки приходят, пока он открыт (`stale`, «Решения» `map.md`). Что важно:

- **Пусто — три разных случая.** Правок агента нет совсем — `empty-first-run`. Все разобраны — `empty-cleared`: итог и
  путь к версии карты. Под отбором пусто, а правки есть, — `empty-filtered`: «Правок с таким статусом нет» и «Показать
  все правки», поэтому столкновение не пропадёт за «Все правки разобраны».
- **Колонка столкновения** видна, когда выбрано столкновение; у выбранной правки-допущения колонки нет, и разбор шире.
- **`offline` и `read-only`** — без связи и в проекте из архива на правки не отвечают: кнопок ответа нет, правки только
  читают.
- **`success`** — «Правка отклонена» и «Оставлена действующая, пришедшая отклонена» держат «Отменить» и живут до
  закрытия; то же отменяет «Отменить последний ответ» над списком и Ctrl+Z. Подтверждение говорит о себе сразу:
  правка ушла из списка, отметка — с карты.
- **Отмену ответа не приняли** — уведомление называет причину и гаснет само: ответ — не последняя своя правка или его
  уже отменили; элементы правки изменили после ответа. Ответ остаётся.

```yaml
slot-fills:
  main: block:pravki-agenta
  detail: block:stolknovenie-pravok
  overlay: —

states:
  loading-initial:
    main:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.loading.title
          - ui:Skeleton:
              - text:pravki.spisok-pravok.loading-initial.status
    detail: —
  loading-refresh:
    main:
      - ui:Spinner:
          - text:pravki.spisok-pravok.loading-refresh.status
      - block:pravki-agenta
  error-load:
    main:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.loading.title
          - ui:Alert:
              - text:pravki.spisok-pravok.error-load.inline-message
              - ui:Button level=secondary:
                  - text:pravki.spisok-pravok.retry.action
    detail: —
  not-found:
    main:
      - layout:stack align=center gap=md:
          - text:pravki.spisok-pravok.not-found.title
          - text:pravki.spisok-pravok.not-found.body
          - ui:Link:
              - text:pravki.spisok-pravok.not-found-to-maps.link
    detail: —
  empty-first-run:
    main:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.loading.title
          - ui:EmptyState:
              - text:pravki.spisok-pravok.empty-first-run.empty
    detail: —
  empty-cleared:
    main:
      - layout:stack gap=md:
          - text:pravki.spisok-pravok.loading.title
          - ui:EmptyState:
              - text:pravki.spisok-pravok.empty-cleared.empty
              - ui:Link:
                  - text:pravki.spisok-pravok.cleared-version.link
    detail: —
  empty-filtered:
    main:
      - block:pravki-agenta
      - ui:EmptyState:
          - text:pravki.spisok-pravok.empty-filtered.empty
          - ui:Button level=tertiary:
              - text:pravki.spisok-pravok.show-all.action
    detail: —
  partial-few: 'не применимо: одна-три правки идут тем же списком — раскладка листа не меняется'
  overflow-many: 'не применимо: длинный список прокручивается в своей колонке, общее число правок — в заголовке листа, отбор делит список на допущения и столкновения'
  partial-failure:
    main:
      - ui:Alert:
          - text:pravki.spisok-pravok.partial-failure.inline-message
          - ui:Button level=tertiary:
              - text:pravki.spisok-pravok.partial-retry.action
      - block:pravki-agenta
  error-action:
    main:
      - ui:Alert:
          - text:pravki.spisok-pravok.error-action.inline-message
          - ui:Button level=secondary:
              - text:pravki.spisok-pravok.answer-retry.action
      - block:pravki-agenta
      - layout:layer:
          - ui:Toast:
              - text:pravki.spisok-pravok.undo-unavailable.toast
          - ui:Toast:
              - text:pravki.spisok-pravok.undo-element-changed.toast
  success:
    main:
      - block:pravki-agenta
      - layout:layer:
          - ui:Toast:
              - text:pravki.spisok-pravok.rejected.toast
              - ui:Button level=tertiary action=undo:
                  - text:pravki.spisok-pravok.rejected-undo.action
          - ui:Toast:
              - text:pravki.spisok-pravok.collision-kept.toast
              - ui:Button level=tertiary action=undo:
                  - text:pravki.spisok-pravok.collision-kept-undo.action
  stale:
    main:
      - ui:Banner:
          - text:pravki.spisok-pravok.stale.banner
          - ui:Button level=tertiary:
              - text:pravki.spisok-pravok.stale-retry.action
      - block:pravki-agenta
  offline:
    main:
      - ui:Alert:
          - text:pravki.spisok-pravok.offline.inline-message
      - block:pravki-agenta
  read-only:
    main:
      - ui:Alert:
          - text:pravki.spisok-pravok.read-only.inline-message
      - block:pravki-agenta
```

## Доступность

- При смене маршрута фокус встаёт на заголовок листа. Колонка столкновения — область `complementary` с заголовком
  «Две правки в одном месте».
- Между строками списка ходят стрелками; выбор строки открывает её разбор, а фокус остаётся в списке. После ответа
  фокус переходит на следующую строку, а её разбор объявляется вежливо (`role="status"`).
- Esc делает первое подходящее, изнутри наружу (конвенция `map.md`): закрывает меню и снимает выбор правки.
- Отбор — одна группа «Все», «Допущения», «Столкновения»: выбранный пункт объявляется, число правок — в заголовке.
