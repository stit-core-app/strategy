---
slug: podgotovka-k-vstreche
name: 'Подготовка к встрече'
description: 'Лист подготовки одной встречи по карте с правкой на месте, отметкой готовности и выгрузками ведущему и приглашённым'
type: edit
object: prep
main-task: prepare-meeting
key-action: edit
zone: podgotovka
place: podgotovka-k-vstreche
shell: osnovnoj
blocks: [podgotovka-vstrechi, vygruzki-podgotovki]
stories: [РИ-3, РИ-4]
carriers: [analitik]
route: /projects/:project/maps/:map/preps/:prep
params: {project: project, map: map, prep: prep}
access: authenticated
url-state: —
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: 'ссылка на карту встречи в шапке подготовки', keeps: 'введённое в поле правки', back: 'пункт «Файлы» левой панели и строка подготовки'}
  - {to: podgotovka-k-vstreche, trigger: 'выбор другой встречи этой карты в шапке подготовки', keeps: '—', back: 'назад в браузере — прежняя подготовка'}
  - {to: spisok-pravok, trigger: 'ссылка «Неразобранные правки» над листом или «Открыть правку» у части листа', keeps: 'введённое в поле правки', back: 'ссылка «Открыть подготовку» у правки или назад в браузере'}
  - {to: fajly-karty, trigger: '«Удалить подготовку» в меню шапки — файлы карты с уведомлением «Подготовка удалена»', keeps: '—', back: 'строка подготовки в файлах карты'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта» у ненайденной и архивной подготовки', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# podgotovka-k-vstreche

Лист подготовки одной встречи — его открывают из файлов карты, раздел «Файлы» левой панели (слово владельца: «в
разделе файлов просто „Подготовка к сессии“, „Вопросы к сессии“»); строка «Вопросы к встрече» открывает его сразу на
разделе вопросов. Последняя крошка — тема встречи. Лист лежит на столе по центру, не шире 1280, справа от него —
колонка выгрузок; при увеличении страницы до 400 % она встаёт под лист.
Подготовок у карты несколько, по одной на встречу: другую встречу выбирают в шапке листа (форма `РИ-3.Р6`). Ключевое
действие — изменение, главная кнопка — «Отметить готовой» (форма `РИ-3.Р7`).

Над листом — ссылка на неразобранные правки агента в подготовке и строка записи: «Записано в …», на её месте —
«Правка записывается» (`saving`) и «Правка не записана» (`error-action`). Правка агента приходит допущением, видна на
листе отметкой у части и разбирается в списке правок (сценарий «Подготовиться к встрече», ветвление на `РИ-9`).
«Удалить подготовку» в меню шапки уводит к файлам карты, а уведомление там держит «Отменить» (форма `РИ-3.Р8`).

Про состояния:

- **`empty-first-run`** — подготовка заведена, а людей и вопросов в ней ещё нет: их соберёт агент. Подготовок у карты
  нет совсем — этот экран не открыть, об этом говорят файлы карты.
- **`archived-deleted`** — карту встречи удалили, и подготовка ушла в архив вместе с ней: кто и когда, и «Вернуть
  карту из архива», которое возвращает и её подготовки (форма `РИ-23.Р1`).
- **`locked`** — место листа ждёт ответа на правку агента: его читают, а «Изменить» у этой части недоступно, причина и
  «Открыть правку» — над листом, фокус — на этой части. Остальной лист правится как обычно (канон общего контекста).
- **`error-action` — три ошибки**, на экране та, что случилась. Кабинет не записал правку — «Повторить» и «Отменить
  правку», введённое в поле. Правка столкнулась с другой — «Открыть правку» ведёт к выбору на листе правок, отбор
  «Столкновения». Не собралась выгрузка — у выгрузок сказано, какая из двух готова, подготовка остаётся как была
  (сценарий «Выгрузить подготовку»).
- **`stale`** — кабинет не получает новые правки агента: с какого времени, и «Повторить».
- **`read-only`** — проект в архиве: лист только читают, «Изменить», «Отметить готовой» и меню шапки недоступны, а
  выгрузки собирают — подготовку они не меняют.
- **`success`** — уведомления об удалении приглашённого, вопроса и пункта держат «Отменить» и живут до закрытия; та же
  отмена — «Отменить» в шапке листа. Готовая выгрузка — уведомление со ссылкой, 6 с, а постоянное место у неё — строка
  «Последняя выгрузка» в колонке выгрузок.

```yaml
slot-fills:
  crumb:
    - data:podgotovka.title
  main:
    - layout:stack gap=md:
        - layout:row justify=between align=center gap=md:
            - ui:Link action=open:
                - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
            - text:podgotovka.podgotovka-k-vstreche.written.status
        - layout:grid:
            areas:
              - [sheet, exports]
            fill:
              sheet: block:podgotovka-vstrechi
              exports: block:vygruzki-podgotovki
  overlay: —

states:
  loading-initial:
    main:
      - layout:stack gap=md:
          - text:podgotovka.podgotovka-k-vstreche.loading.title
          - ui:Skeleton:
              - text:podgotovka.podgotovka-k-vstreche.loading-initial.status
  error-load:
    main:
      - layout:stack gap=md:
          - text:podgotovka.podgotovka-k-vstreche.loading.title
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.error-load.inline-message
              - ui:Button level=secondary:
                  - text:podgotovka.podgotovka-k-vstreche.retry.action
  not-found:
    main:
      - layout:stack align=center gap=md:
          - text:podgotovka.podgotovka-k-vstreche.not-found.title
          - text:podgotovka.podgotovka-k-vstreche.not-found.body
          - ui:Link:
              - text:podgotovka.podgotovka-k-vstreche.not-found-to-maps.link
  archived-deleted:
    main:
      - layout:stack align=center gap=md:
          - text:podgotovka.podgotovka-k-vstreche.archived-deleted.title
          - text:podgotovka.podgotovka-k-vstreche.archived-deleted.body
          - ui:Button level=primary action=unarchive:
              - text:podgotovka.podgotovka-k-vstreche.restore-map.action
          - ui:Link:
              - text:podgotovka.podgotovka-k-vstreche.archived-to-maps.link
  empty-first-run:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.written.status
          - ui:EmptyState:
              - text:podgotovka.podgotovka-k-vstreche.empty-first-run.empty
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  partial-few: 'не применимо: один-три приглашённых или вопроса идут тем же листом — раскладка не меняется'
  empty-filtered: 'не применимо: у списков листа нет поиска и отбора'
  overflow-many: 'не применимо: длинные списки приглашённых, вопросов и материалов — тот же лист, он прокручивается, а части идут по порядку подготовки'
  loading-refresh:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - ui:Spinner:
                  - text:podgotovka.podgotovka-k-vstreche.loading-refresh.status
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  saving:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - ui:Spinner:
                  - text:podgotovka.podgotovka-k-vstreche.writing.status
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  error-action:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.not-written.status
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.error-action.inline-message
              - layout:row gap=sm:
                  - ui:Button level=secondary:
                      - text:podgotovka.podgotovka-k-vstreche.write-retry.action
                  - ui:Button level=tertiary action=undo:
                      - text:podgotovka.podgotovka-k-vstreche.write-undo.action
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.collision.inline-message
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.collision-open.link
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports:
                  - ui:Alert:
                      - text:podgotovka.podgotovka-k-vstreche.export-failed.inline-message
                      - text:podgotovka.podgotovka-k-vstreche.export-ready.inline-message
                      - ui:Button level=secondary:
                          - text:podgotovka.podgotovka-k-vstreche.export-retry.action
                  - block:vygruzki-podgotovki
  locked:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.written.status
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.locked.inline-message
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.locked-open.link
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  stale:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.written.status
          - ui:Banner:
              - text:podgotovka.podgotovka-k-vstreche.stale.banner
              - ui:Button level=tertiary:
                  - text:podgotovka.podgotovka-k-vstreche.stale-retry.action
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  read-only:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.read-only.inline-message
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  success:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link action=open:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.written.status
          - ui:Toast:
              - text:podgotovka.podgotovka-k-vstreche.attendee-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:podgotovka.podgotovka-k-vstreche.attendee-removed-undo.action
          - ui:Toast:
              - text:podgotovka.podgotovka-k-vstreche.question-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:podgotovka.podgotovka-k-vstreche.question-removed-undo.action
          - ui:Toast:
              - text:podgotovka.podgotovka-k-vstreche.item-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:podgotovka.podgotovka-k-vstreche.item-removed-undo.action
          - ui:Toast:
              - text:podgotovka.podgotovka-k-vstreche.export-done.toast
              - ui:Link:
                  - text:podgotovka.podgotovka-k-vstreche.export-done.link
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
```

## Доступность

- «Изменить» у части листа переводит фокус на её первое поле, «Закончить правку» возвращает фокус на «Изменить». При
  удалении приглашённого, вопроса или пункта фокус переходит на следующую строку, а если её нет — на заголовок части.
- Строка записи и уведомления объявляются вежливо (`role="status"`), ошибка записи — сразу (`role="alert"`).
