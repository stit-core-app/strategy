---
slug: podgotovka-k-vstreche
name: 'Подготовка к встрече'
description: 'Лист подготовки встречи по карте с правкой на месте и выгрузками ведущему и приглашённым'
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
  - {to: holst, trigger: 'ссылка на карту встречи в шапке подготовки', keeps: 'введённое в поле правки', back: 'пункт навигации «Подготовка к встрече»'}
  - {to: spisok-pravok, trigger: 'ссылка «Правки агента» над листом или «Разобрать правку» у части листа', keeps: 'введённое в поле правки', back: 'ссылка «Открыть подготовку» у правки или назад в браузере'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта» у ненайденной подготовки', keeps: '—', back: 'ссылка «Подготовка к встрече» у карты'}
status: draft
---

# podgotovka-k-vstreche

Раздел верхнего уровня «Подготовка к встрече» (слово владельца). Лист подготовки лежит на столе по центру, не шире
1280, справа от него — колонка выгрузок; при увеличении страницы до 400 % она встаёт под лист. Ключевое действие —
изменение, главная кнопка — «Отметить готовой».

Над листом — ссылка на неподтверждённые правки агента в подготовке и состояние сохранения: «Сохранено в …», на его
месте — «Сохраняется…» (`saving`) и «Не сохранено» с причиной и действием (`error-action`). Правка агента приходит
допущением и разбирается в списке правок (сценарий «Подготовиться к встрече», ветвление на `РИ-9`).

Про состояния:

- **`empty-first-run`** — подготовка заведена, а людей и вопросов в ней ещё нет: их соберёт агент. Подготовок у карты
  нет совсем — этот экран не открыть, об этом говорит список карт проекта.
- **`locked`** — часть листа ждёт разбора правки агента. Её можно читать, а «Изменить» недоступна; остальной лист
  правится как обычно (канон общего контекста).
- **`error-action` — две разные ошибки**: не сохранилась правка или не собралась выгрузка. На экране та, что
  случилась. У выгрузки сказано, какая из двух готова, подготовка остаётся как была (сценарий «Выгрузить подготовку»).

```yaml
slot-fills:
  main:
    - layout:stack gap=md:
        - layout:row justify=between align=center gap=md:
            - ui:Link:
                - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
            - text:podgotovka.podgotovka-k-vstreche.saved.status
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
      - ui:Skeleton:
          - text:podgotovka.podgotovka-k-vstreche.loading-initial.status
  error-load:
    main:
      - ui:Alert:
          - text:podgotovka.podgotovka-k-vstreche.error-load.inline-message
          - ui:Button level=secondary action=open:
              - text:podgotovka.podgotovka-k-vstreche.reopen.action
  not-found:
    main:
      - layout:stack align=center gap=md:
          - text:podgotovka.podgotovka-k-vstreche.not-found.title
          - text:podgotovka.podgotovka-k-vstreche.not-found.body
          - ui:Link:
              - text:podgotovka.podgotovka-k-vstreche.not-found-to-maps.link
  empty-first-run:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.saved.status
          - ui:EmptyState:
              - text:podgotovka.podgotovka-k-vstreche.empty-first-run.empty
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  partial-few: 'не применимо: один-три приглашённых или вопроса идут тем же листом — раскладка не меняется'
  empty-filtered: 'не применимо: у списков листа нет поиска и фильтров'
  overflow-many: 'не применимо: длинные списки приглашённых, вопросов и материалов — тот же лист, он прокручивается, а части идут по порядку подготовки'
  loading-refresh:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link:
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
              - ui:Link:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - ui:Spinner:
                  - text:podgotovka.podgotovka-k-vstreche.saving.status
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
              - ui:Link:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.saved.status
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.success.inline-message
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
  error-action:
    main:
      - layout:stack gap=md:
          - ui:Link:
              - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.error-action.inline-message
              - ui:Button level=secondary:
                  - text:podgotovka.podgotovka-k-vstreche.save-retry.action
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports:
                  - ui:Alert:
                      - text:podgotovka.podgotovka-k-vstreche.export-failed.inline-message
                      - text:podgotovka.podgotovka-k-vstreche.export-ready.inline-message
                  - block:vygruzki-podgotovki
  locked:
    main:
      - layout:stack gap=md:
          - layout:row justify=between align=center gap=md:
              - ui:Link:
                  - text:podgotovka.podgotovka-k-vstreche.agent-changes.link
              - text:podgotovka.podgotovka-k-vstreche.saved.status
          - ui:Alert:
              - text:podgotovka.podgotovka-k-vstreche.locked.inline-message
              - ui:Link:
                  - text:podgotovka.podgotovka-k-vstreche.locked-review.link
          - layout:grid:
              areas:
                - [sheet, exports]
              fill:
                sheet: block:podgotovka-vstrechi
                exports: block:vygruzki-podgotovki
```

## Доступность

- «Изменить» у части листа переводит фокус на её первое поле, «Закончить правку» возвращает фокус на «Изменить». При
  удалении приглашённого, вопроса или строки хода фокус переходит на следующую строку, а если её нет — на заголовок
  части.
