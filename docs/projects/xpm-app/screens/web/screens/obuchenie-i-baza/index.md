---
slug: obuchenie-i-baza
name: 'Обучение и база знаний'
description: 'Короткое обучение методу и работе с агентом, статьи о методе и вход в тестовую карту'
type: list
object: hint
main-task: learn-method
key-action: open
zone: obuchenie
place: obuchenie-i-baza
shell: osnovnoj
blocks: [obuchenie-metodu]
stories: [РИ-2]
carriers: [analitik]
route: /learning
params: —
access: authenticated
url-state: [panel]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: open, keeps: 'открытый урок или статья обучения', back: 'назад в браузере или пункт навигации «Обучение»'}
status: draft
---

# obuchenie-i-baza

Раздел «Обучение» (узел `obuchenie-i-baza`): короткое обучение картированию и работе с агентом, статьи о методе и
тестовая карта на холсте (история `РИ-2`). Открытый урок или статья — в адресе (`panel`): ссылку на статью можно
переслать. Объект экрана — подсказка метода: урок — подсказка вида «шаг обучения» (глоссарий, `hint`). Ключевое
действие — открытие тестовой карты.

`error-load` — две разные ошибки, на экране та, что случилась. Не открылось само обучение — вместо него причина и
«Повторить». Не открылась тестовая карта — аналитик остаётся здесь: обучение доступно и без неё, а над ним причина и
«Повторить» (сценарий «Узнать метод»). В какой проект входит тестовая карта и можно ли её править, карта КРИ не
говорит — вопрос в заметке экранов.

```yaml
slot-fills:
  main: block:obuchenie-metodu
  overlay: —

states:
  loading-initial:
    main:
      - layout:stack gap=md:
          - text:obuchenie.obuchenie-i-baza.loading.title
          - ui:Skeleton:
              - text:obuchenie.obuchenie-i-baza.loading-initial.status
  loading-refresh:
    main:
      - ui:Spinner:
          - text:obuchenie.obuchenie-i-baza.loading-refresh.status
      - block:obuchenie-metodu
  error-load:
    main:
      - text:obuchenie.obuchenie-i-baza.loading.title
      - ui:Alert:
          - text:obuchenie.obuchenie-i-baza.error-load.inline-message
          - ui:Button level=secondary:
              - text:obuchenie.obuchenie-i-baza.retry.action
      - ui:Alert:
          - text:obuchenie.obuchenie-i-baza.test-map-failed.inline-message
          - ui:Button level=secondary:
              - text:obuchenie.obuchenie-i-baza.test-map-retry.action
      - block:obuchenie-metodu
  empty-first-run: 'не применимо: уроки и статьи приходят из скилла метода — пустого обучения не бывает'
  empty-filtered: 'не применимо: у уроков и статей нет поиска и отбора'
  partial-few: 'не применимо: число уроков и статей задаёт скилл метода, раскладка от него не меняется'
  overflow-many: 'не применимо: список уроков и статей задаёт скилл метода — он не растёт от работы в кабинете'
```
