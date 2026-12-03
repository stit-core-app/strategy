---
slug: fajly-karty
name: 'Файлы карты'
description: 'Файлы открытой карты в стратегии — проводник: папки и файлы деревом в узкой колонке, справа просмотр выбранного файла и сведения о нём'
type: object
object: map
main-task: export-map
key-action: export
zone: fajly
place: fajly-karty
shell: osnovnoj
blocks: [fajly-v-strategii, podgotovki-karty, vygruzki-karty]
stories: [РИ-3, РИ-17, РИ-34]
carriers: [analitik]
route: /projects/:project/maps/:map/files
params: {project: project, map: map}
access: authenticated
url-state: —
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: podgotovka-k-vstreche, trigger: 'файл подготовки в папке «Подготовка к встрече» — лист подготовки открывают из его просмотра', keeps: '—', back: 'назад в браузере или пункт «Файлы» левой панели'}
  - {to: versiya-i-vygruzka, trigger: '«Открыть версию» в сообщении о файлах, изменённых в обход кабинета', keeps: '—', back: 'назад в браузере или пункт «Файлы» левой панели'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта», если карты нет', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# fajly-karty

Раздел «Файлы» левой панели (зона `fajly`): файлы открытой карты в стратегии заказчика — проводник, как на досках
`Fajly-*`. Слева — узкая колонка: папки и файлы одним деревом, файлы под своей папкой; освободившаяся ширина — просмотру
файла и сведениям о нём (блок `fajly-v-strategii`). Строка записи — справа в шапке, слотом `status`, на том же месте,
что и на карте: когда кабинет последний раз записал файлы карты в стратегию.

В дереве две папки. «Карта» — файлы слоя и общего контекста, которые кабинет пишет после каждой правки, и вложенная
папка «Выгрузки» — PDF и картинки карты (блок `vygruzki-karty`). «Подготовка к встрече» — подготовки встреч карты,
вопросы к встрече — раздел подготовки (блок `podgotovki-karty`). Подготовку открывают как обычный файл: просмотр
показывает её листом. Версией файлы делает фиксация на листе версии (канон общего контекста, «Выгрузка»).

Раздела «Транскрипты» нет: в стратегию кабинет пишет только файлы слоя и общий контекст, а расшифровку встречи
аналитик отдаёт агенту в его сессии — ссылка «Как отдать агенту расшифровку» у папки подготовки ведёт в статью Базы
знаний. Тип — карточка объекта: это лист карты, как и лист версии. Главной кнопки у листа нет: частое дело здесь —
найти файл, посмотреть его и отдать агенту полный путь. Что важно в состояниях:

- **`empty-first-run`** — подготовок у карты нет: папка «Подготовка к встрече» говорит, что их собирает агент; дерево
  карты и просмотр — на месте.
- **`partial-failure`** — дерево открылось, а выбранный файл — нет: причина и «Повторить» в просмотре, сведения о
  файле и дерево на месте.
- **`error-action`** — браузер не дал скопировать путь: сообщение у кнопки, полный путь выделяют и копируют сами.
- **`success`** — путь скопирован: «Скопировано» у кнопки.
- **`stale` — две причины**, на экране та, что случилась. Файлы карты в стратегии изменили в обход кабинета: сообщение
  и «Открыть версию» — разница и выбор на листе версии. Или папка проекта на этом устройстве закрыта для записи: файлы
  отстают — у них «Ждёт записи», правки ждут в кабинете, а сообщение над файлами говорит, что кабинету нужна запись в
  файлы; файлы догоняют сами, когда запись откроют.

```yaml
slot-fills:
  status:
    - text:fajly.fajly-karty.files-written.status
  main:
    - layout:stack gap=lg:
        - text:fajly.fajly-karty.title.title
        - block:fajly-v-strategii
        - block:podgotovki-karty
        - block:vygruzki-karty
  overlay: —

states:
  loading-initial:
    status: —
    main:
      - layout:stack gap=md:
          - text:fajly.fajly-karty.title.title
          - ui:Skeleton:
              - text:fajly.fajly-karty.loading-initial.status
  loading-refresh:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - ui:Spinner:
              - text:fajly.fajly-karty.loading-refresh.status
          - block:fajly-v-strategii
          - block:podgotovki-karty
          - block:vygruzki-karty
  error-load:
    status: —
    main:
      - layout:stack gap=md:
          - text:fajly.fajly-karty.title.title
          - ui:Alert:
              - text:fajly.fajly-karty.error-load.inline-message
              - ui:Button level=secondary:
                  - text:fajly.fajly-karty.retry.action
  not-found:
    status: —
    main:
      - layout:stack align=center gap=md:
          - text:fajly.fajly-karty.not-found.title
          - text:fajly.fajly-karty.not-found.body
          - ui:Link:
              - text:fajly.fajly-karty.not-found-to-maps.link
  empty-first-run:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - block:fajly-v-strategii
          - text:fajly.podgotovki-karty.preps.section-title
          - ui:EmptyState:
              - text:fajly.fajly-karty.no-prep.empty
          - block:vygruzki-karty
  partial-few: 'не применимо: одна-три подготовки или выгрузки лежат в своей папке тем же деревом — раскладка листа не меняется'
  empty-filtered: 'не применимо: у дерева файлов нет поиска и отбора'
  overflow-many: 'не применимо: дерево прокручивается в своей колонке, просмотр — в своей; раскладка не меняется'
  partial-failure:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - ui:Alert:
              - text:fajly.provodnik-karty.file-error.inline-message
              - ui:Button level=secondary:
                  - text:fajly.provodnik-karty.file-retry.action
          - block:fajly-v-strategii
          - block:podgotovki-karty
          - block:vygruzki-karty
  error-action:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - ui:Alert:
              - text:fajly.provodnik-karty.copy-path.inline-message
          - block:fajly-v-strategii
          - block:podgotovki-karty
          - block:vygruzki-karty
  stale:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - ui:Alert:
              - text:fajly.fajly-karty.files-changed.inline-message
              - ui:Link action=open:
                  - text:fajly.fajly-karty.files-changed-version.link
          - ui:Alert:
              - text:fajly.fajly-karty.read-only-folder.inline-message
          - block:fajly-v-strategii
          - block:podgotovki-karty
          - block:vygruzki-karty
  read-only: 'не применимо: файлы здесь только читают — у проекта в архиве лист тот же'
  success:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - text:fajly.provodnik-karty.copy-path.status
          - block:fajly-v-strategii
          - block:podgotovki-karty
          - block:vygruzki-karty
```

## Доступность

- При смене маршрута фокус встаёт на заголовок листа.
- Дерево — `role="tree"`: стрелки вверх и вниз ходят по строкам, вправо и влево раскрывают и сворачивают папку, Enter
  открывает файл в просмотре; фокус остаётся в дереве.
- Строка записи и «Скопировано» объявляются вежливо (`role="status"`).
- «Открыть крупно» открывает окно с фокусом на «Закрыть»; Esc и «Закрыть» возвращают фокус на кнопку.
