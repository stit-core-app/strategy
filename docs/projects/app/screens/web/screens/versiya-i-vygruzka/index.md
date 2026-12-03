---
slug: versiya-i-vygruzka
name: 'Версия карты'
description: 'Лист карты для фиксации версии в стратегии заказчика, сверки с её файлами и проверки полноты'
type: object
object: map
main-task: commit-version
key-action: commit
zone: karta
place: versiya-i-vygruzka
shell: osnovnoj
blocks: [versiya-karty, polnota-karty]
stories: [РИ-15, РИ-16]
carriers: [analitik]
route: /projects/:project/maps/:map/version
params: {project: project, map: map}
access: authenticated
url-state: —
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: 'ссылка «К карте»', keeps: 'участок и масштаб карты', back: 'ссылка «Версия карты» в описании карты'}
  - {to: spisok-pravok, trigger: 'ссылка «Неразобранные правки»', keeps: '—', back: 'ссылка «Версия карты» в сообщении «Все правки разобраны»'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта» у ненайденной карты', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# versiya-i-vygruzka

Лист одной карты: то, что делают с ней после встречи и разбора. Части листа идут сверху вниз: версия в стратегии
заказчика и сверка с её файлами (история `РИ-15`) и полнота — сделать карту устойчивой или вернуть в работу (`РИ-16`).
Главная кнопка — «Зафиксировать версию». Выгрузки тем, кто в кабинет не входит, — в файлах карты (экран
`fajly-karty`), там же строка о том, когда файлы карты записаны в стратегию. Сюда ведут «Версия карты» в описании
карты и у этой строки.

Рядом с заголовком — «К карте» и «Неразобранные правки»: версию фиксируют и с неразобранными правками, они уходят в
выгрузку допущениями (форма `РИ-15.Р9`). Что важно в состояниях:

- **`empty-first-run` — правок после версии нет.** Часть версии остаётся на месте: файлы могли изменить в обход
  кабинета, и разница с выбором «Перенести из файлов» или «Перезаписать файлы» видна и без своих правок (форма
  `РИ-15.Р10`). В части правок сказано одно из двух: после версии ничего не изменилось — фиксировать нечего; или правок
  нет, но изменились комментарии, метки или находки — версию можно зафиксировать: их файлы тоже входят в версию (канон
  общего контекста, «Выгрузка»). Карта, начатая файлами, приходит сюда разницей целиком.
- **`error-action` — три ошибки**, на экране та, что случилась: проверка карты нашла ошибки; кабинет не записал версию
  в стратегию — файлы целы, «Повторить»; кабинет не перенёс изменения из файлов — файлы и данные кабинета прежние,
  «Повторить». Сами находки и разница видны в листе.
- **`read-only`** — проект в архиве: лист читают, а фиксации, переноса, перезаписи и смены статуса нет.
- **`stale`** — папка проекта на этом устройстве закрыта для записи: файлы отстают, правки ждут в кабинете, и версию
  не зафиксировать, пока кабинет не запишет файлы, — над листом сообщение. Это не «только чтение»: PDF и картинка
  скачиваются как обычно.
  Устойчивую карту не читают «только»: её версию фиксируют, а вернуть в работу можно здесь же.
- **`success`** — «Версия зафиксирована» стоит в листе и говорит, что отправка дальше — отдельный шаг. Перезапись и
  перенос из файлов говорят о себе уведомлением, 6 с: часть с разницей уходит из листа, а перенесённое видно в правках
  после версии.

```yaml
slot-fills:
  main:
    - layout:stack gap=lg:
        - layout:row justify=between align=center gap=md:
            - text:karta.versiya-i-vygruzka.title.title
            - layout:row gap=sm:
                - ui:Link:
                    - text:karta.versiya-i-vygruzka.to-map.link
                - ui:Link action=open:
                    - text:karta.versiya-i-vygruzka.review-changes.link
        - block:versiya-karty
        - block:polnota-karty
  overlay: —

states:
  loading-initial:
    main:
      - layout:stack gap=md:
          - text:karta.versiya-i-vygruzka.title.title
          - ui:Skeleton:
              - text:karta.versiya-i-vygruzka.loading-initial.status
  error-load:
    main:
      - layout:stack gap=md:
          - text:karta.versiya-i-vygruzka.title.title
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.error-load.inline-message
              - ui:Button level=secondary:
                  - text:karta.versiya-i-vygruzka.retry.action
  not-found:
    main:
      - layout:stack align=center gap=md:
          - text:karta.versiya-i-vygruzka.not-found.title
          - text:karta.versiya-i-vygruzka.not-found.body
          - ui:Link:
              - text:karta.versiya-i-vygruzka.not-found-to-maps.link
  empty-first-run:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link action=open:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - block:versiya-karty
          - ui:EmptyState:
              - text:karta.versiya-i-vygruzka.nothing-changed.empty
              - text:karta.versiya-i-vygruzka.context-changed.empty
          - block:polnota-karty
  partial-few: 'не применимо: одна-три правки после версии идут тем же списком — раскладка листа не меняется'
  empty-filtered: 'не применимо: у списков листа — разницы с файлами, правок после версии, находок и контрольного списка — нет поиска и отбора'
  overflow-many: 'не применимо: длинные списки разницы с файлами и правок после версии прокручиваются в своих частях листа, число правок — в их заголовке; раскладка листа не меняется'
  loading-refresh:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link action=open:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Spinner:
              - text:karta.versiya-i-vygruzka.loading-refresh.status
          - block:versiya-karty
          - block:polnota-karty
  saving:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link action=open:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Spinner:
              - text:karta.versiya-i-vygruzka.committing.status
          - block:versiya-karty
          - block:polnota-karty
  error-action:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link action=open:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.version-refused.inline-message
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.version-not-written.inline-message
              - ui:Button level=secondary:
                  - text:karta.versiya-i-vygruzka.commit-retry.action
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.pull-failed.inline-message
              - ui:Button level=secondary:
                  - text:karta.versiya-i-vygruzka.pull-retry.action
          - block:versiya-karty
          - block:polnota-karty
  read-only:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link action=open:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.read-only.inline-message
          - block:versiya-karty
          - block:polnota-karty
  stale:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link action=open:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.read-only-folder.inline-message
          - block:versiya-karty
          - block:polnota-karty
  success:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link action=open:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.version-done.inline-message
              - text:karta.versiya-i-vygruzka.version-next.inline-message
          - ui:Toast:
              - text:karta.versiya-i-vygruzka.files-overwritten.toast
          - ui:Toast:
              - text:karta.versiya-i-vygruzka.pulled.toast
          - block:versiya-karty
          - block:polnota-karty
```
