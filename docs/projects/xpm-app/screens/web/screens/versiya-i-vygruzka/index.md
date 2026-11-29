---
slug: versiya-i-vygruzka
name: 'Версия и выгрузка'
description: 'Лист карты для фиксации версии в стратегии заказчика, проверки полноты и выгрузки для тех, кто без кабинета'
type: object
object: map
main-task: commit-version
key-action: commit
zone: karta
place: versiya-i-vygruzka
shell: osnovnoj
blocks: [versiya-karty, polnota-karty, vygruzki-karty]
stories: [РИ-15, РИ-16, РИ-17]
carriers: [analitik]
route: /projects/:project/maps/:map/version
params: {project: project, map: map}
access: authenticated
url-state: —
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: 'ссылка «К карте»', keeps: 'участок и масштаб карты', back: 'ссылка «Версия и выгрузка» в шапке карты'}
  - {to: spisok-pravok, trigger: 'ссылка «Разобрать правки агента»', keeps: '—', back: 'ссылка «Версия и выгрузка» в шапке карты'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта» у ненайденной карты', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# versiya-i-vygruzka

Лист одной карты: то, что делают с ней после встречи и разбора. Части листа идут сверху вниз: версия в стратегии
заказчика (история `РИ-15`), полнота — сделать карту устойчивой или вернуть в работу (`РИ-16`) — и выгрузка тем, кто в
кабинет не входит (`РИ-17`). Главная кнопка — «Зафиксировать версию».

Рядом с заголовком — «К карте» и «Разобрать правки агента»: версию фиксируют и с неразобранными правками, они уходят
в выгрузку допущениями (форма `РИ-15.Р9`). Правок после версии нет — `empty-first-run`: фиксировать нечего, а полнота
и выгрузка работают. Не прошли проверки или нашлись чужие изменения — `error-action` говорит, почему версия не
зафиксирована и что сделать, а сами находки и разница видны в листе.

```yaml
slot-fills:
  main:
    - layout:stack gap=lg:
        - layout:row justify=between align=center gap=md:
            - text:karta.versiya-i-vygruzka.title.title
            - layout:row gap=sm:
                - ui:Link:
                    - text:karta.versiya-i-vygruzka.to-map.link
                - ui:Link:
                    - text:karta.versiya-i-vygruzka.review-changes.link
        - block:versiya-karty
        - block:polnota-karty
        - block:vygruzki-karty
  overlay: —

states:
  loading-initial:
    main:
      - ui:Skeleton:
          - text:karta.versiya-i-vygruzka.loading-initial.status
  error-load:
    main:
      - ui:Alert:
          - text:karta.versiya-i-vygruzka.error-load.inline-message
          - ui:Button level=secondary action=open:
              - text:karta.versiya-i-vygruzka.reopen.action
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
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:EmptyState:
              - text:karta.versiya-i-vygruzka.empty-first-run.empty
          - block:polnota-karty
          - block:vygruzki-karty
  partial-few: 'не применимо: одна-три правки после версии идут тем же списком — раскладка листа не меняется'
  empty-filtered: 'не применимо: у списков листа — чужих изменений, правок после версии, находок и контрольного списка — нет поиска и фильтров'
  overflow-many: 'не применимо: длинные списки чужих изменений и правок после версии прокручиваются в своих частях листа, число правок — в их заголовке; раскладка листа не меняется'
  loading-refresh:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Spinner:
              - text:karta.versiya-i-vygruzka.loading-refresh.status
          - block:versiya-karty
          - block:polnota-karty
          - block:vygruzki-karty
  saving:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Spinner:
              - text:karta.versiya-i-vygruzka.saving.status
          - block:versiya-karty
          - block:polnota-karty
          - block:vygruzki-karty
  error-action:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.error-action.inline-message
          - block:versiya-karty
          - block:polnota-karty
          - block:vygruzki-karty
  success:
    main:
      - layout:stack gap=lg:
          - layout:row justify=between align=center gap=md:
              - text:karta.versiya-i-vygruzka.title.title
              - layout:row gap=sm:
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.to-map.link
                  - ui:Link:
                      - text:karta.versiya-i-vygruzka.review-changes.link
          - ui:Alert:
              - text:karta.versiya-i-vygruzka.success.inline-message
          - block:versiya-karty
          - block:polnota-karty
          - block:vygruzki-karty
```
