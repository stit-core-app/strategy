---
slug: fajly-karty
name: 'Файлы карты'
description: 'Файлы одной карты: подготовки её встреч и вопросы к ним, выгрузки карты для людей и когда файлы карты записаны в стратегию'
type: object
object: map
main-task: export-map
key-action: export
zone: fajly
place: fajly-karty
shell: osnovnoj
blocks: [podgotovki-karty, vygruzki-karty]
stories: [РИ-3, РИ-17]
carriers: [analitik]
route: /projects/:project/maps/:map/files
params: {project: project, map: map}
access: authenticated
url-state: —
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: podgotovka-k-vstreche, trigger: 'строка подготовки в разделе «Подготовка к встрече»', keeps: '—', back: 'назад в браузере или пункт «Файлы» левой панели'}
  - {to: podgotovka-k-vstreche, trigger: 'строка в разделе «Вопросы к встрече» — лист открыт на разделе вопросов', keeps: '—', back: 'назад в браузере или пункт «Файлы» левой панели'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия карты» у строки о файлах карты или «Открыть версию» в сообщении о файлах', keeps: '—', back: 'назад в браузере или пункт «Файлы» левой панели'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта», если карты нет', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# fajly-karty

Раздел «Файлы» левой панели (слово владельца: «файлы, которые есть, типа сами экспортированные какие-то, или подготовка
к сессиям»; зона `fajly`). Лист одной — открытой — карты; последняя крошка — «Файлы». Сверху вниз:

- **строка о файлах карты в стратегии** — когда кабинет записал их последний раз и ссылка «Версия карты». Файлы слоя
  кабинет пишет в стратегию заказчика сам после каждой правки, это не выгрузка; версией их делает фиксация на листе
  версии (канон общего контекста, «Выгрузка»). Читаемый текст карты — тоже среди этих файлов (форма `РИ-17.Р3`);
- **«Подготовка к встрече» и «Вопросы к встрече»** — подготовки встреч этой карты и отдельной строкой вопросы к
  каждой (блок `podgotovki-karty`, форма `РИ-3.Р9`);
- **«Выгрузки»** — только файлы для людей: PDF и картинка карты, по запросу (блок `vygruzki-karty`, форма `РИ-17.Р3`).

Раздела «Транскрипты» нет: в стратегию кабинет пишет только файлы слоя и общий контекст, а расшифровку встречи
аналитик отдаёт агенту в его сессии — как это сделать, говорит статья Базы знаний. Тип — карточка объекта: это лист
карты, как и лист версии. Ключевое действие — «Выгрузить карту»; главной кнопки у листа нет — частое дело здесь
открыть подготовку, а выгрузку собирают по запросу. Что важно в состояниях:

- **`empty-first-run`** — подготовок у карты нет: их собирает агент, об этом и говорит пустое место; выгрузки и строка
  о файлах — на месте.
- **`error-action`** — кабинет не собрал выгрузку: причина и «Повторить» над выгрузками, карта не тронута.
- **`stale`** — файлы карты в стратегии изменили в обход кабинета: сообщение и «Открыть версию» — разница и выбор на
  листе версии.
- **`read-only`** — проект в архиве: файлы читают и выгружают — выгрузка данных не меняет.
- **`success`** — готовая выгрузка — уведомление со ссылкой на файл, 6 с, а постоянное место у неё — строка «Последняя
  выгрузка»; удалённая подготовка — «Подготовка удалена» с «Отменить», до закрытия.

```yaml
slot-fills:
  crumb:
    - text:fajly.fajly-karty.crumb.nav
  main:
    - layout:stack gap=lg:
        - text:fajly.fajly-karty.title.title
        - layout:stack gap=xs:
            - layout:row align=center gap=sm:
                - icon:folder
                - text:fajly.fajly-karty.files.section-title
                - text:fajly.fajly-karty.files-written.status
                - ui:Link action=open:
                    - text:fajly.fajly-karty.version.link
            - text:fajly.fajly-karty.files-written.caption
        - block:podgotovki-karty
        - block:vygruzki-karty
  overlay: —

states:
  loading-initial:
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
          - block:podgotovki-karty
          - block:vygruzki-karty
  error-load:
    main:
      - layout:stack gap=md:
          - text:fajly.fajly-karty.title.title
          - ui:Alert:
              - text:fajly.fajly-karty.error-load.inline-message
              - ui:Button level=secondary:
                  - text:fajly.fajly-karty.retry.action
  not-found:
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
          - layout:row align=center gap=sm:
              - icon:folder
              - text:fajly.fajly-karty.files.section-title
              - text:fajly.fajly-karty.files-written.status
              - ui:Link action=open:
                  - text:fajly.fajly-karty.version.link
          - text:fajly.podgotovki-karty.preps.section-title
          - ui:EmptyState:
              - text:fajly.fajly-karty.no-prep.empty
          - block:vygruzki-karty
  partial-few: 'не применимо: одна-три подготовки идут тем же списком — раскладка листа не меняется'
  empty-filtered: 'не применимо: у подготовок и выгрузок нет поиска и отбора'
  overflow-many: 'не применимо: подготовок у карты — по одной на встречу, длинный список прокручивается вместе с листом'
  error-action:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - block:podgotovki-karty
          - ui:Alert:
              - text:fajly.fajly-karty.export-failed.inline-message
              - ui:Button level=secondary:
                  - text:fajly.fajly-karty.export-retry.action
          - block:vygruzki-karty
  stale:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - ui:Alert:
              - text:fajly.fajly-karty.files-changed.inline-message
              - ui:Link action=open:
                  - text:fajly.fajly-karty.files-changed-version.link
          - block:podgotovki-karty
          - block:vygruzki-karty
  read-only:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - ui:Alert:
              - text:fajly.fajly-karty.read-only.inline-message
          - block:podgotovki-karty
          - block:vygruzki-karty
  success:
    main:
      - layout:stack gap=lg:
          - text:fajly.fajly-karty.title.title
          - block:podgotovki-karty
          - block:vygruzki-karty
      - layout:layer:
          - ui:Toast:
              - text:fajly.fajly-karty.export-done.toast
              - ui:Link:
                  - text:fajly.fajly-karty.export-done.link
          - ui:Toast:
              - text:fajly.fajly-karty.prep-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:fajly.fajly-karty.prep-removed-undo.action
```

## Доступность

- При смене маршрута фокус встаёт на заголовок листа.
- Строка о файлах карты — статус: новая запись файлов объявляется вежливо (`role="status"`).
- Строки подготовок и вопросов — ссылки; после «Вопросы к встрече» фокус встаёт на заголовок раздела вопросов листа
  подготовки.
