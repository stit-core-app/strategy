---
slug: obuchenie-i-baza
name: 'База знаний'
description: 'Оглавление базы знаний по разделам — от «Начать за 15 минут» до «Словаря» — и открытая статья со временем чтения; вход в тестовую карту'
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
  - {to: holst, trigger: open, keeps: 'открытая статья базы знаний', back: 'назад в браузере или пункт «База знаний» левой панели'}
status: draft
---

# obuchenie-i-baza

База знаний (узел `obuchenie-i-baza`): обучение картированию и работе с агентом — оглавление по
разделам «Начать за 15 минут», «Метод», «Встреча», «Агент», «Словарь» и открытая статья со временем чтения, — и
тестовая карта на холсте (история `РИ-2`). Открытая статья — в адресе (`panel`): ссылку на статью можно переслать, а
«Помощь» внизу левой панели открывает здесь статью о том экране, где человек был. Своего пункта в левой панели
у раздела нет — в статьи ведёт «Помощь», и на этом экране отмечена она (слово владельца, 1.12, 03:02). Проекта и
карты в адресе раздела нет, поэтому переключателя карты в шапке нет. Объект экрана — подсказка метода: статья — подсказка вида «шаг обучения» (глоссарий,
`hint`). Ключевое действие — открытие тестовой карты.

`error-load` — две разные ошибки, на экране та, что случилась. Не открылась сама база знаний — вместо неё причина и
«Повторить». Не открылась тестовая карта — аналитик остаётся здесь: база знаний доступна и без неё, а над ней причина и
«Повторить» (сценарий «Узнать метод»). Тестовая карта — «Как работать со stit-core» встроенного проекта «stit-core»,
она правится; действия «Вернуть к началу» у неё нет (слово владельца).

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
  empty-first-run: 'не применимо: статьи приходят из скилла метода — пустой базы знаний не бывает'
  empty-filtered: 'не применимо: у статей нет поиска и отбора'
  partial-few: 'не применимо: число статей задаёт скилл метода, раскладка от него не меняется'
  overflow-many: 'не применимо: список статей задаёт скилл метода — он не растёт от работы в кабинете'
```

## Доступность

- При смене маршрута фокус встаёт на заголовок раздела; открытие статьи из оглавления переводит фокус на её название.
- Оглавление — навигация внутри раздела: открытая статья в нём несёт `aria-current="page"`.
- «Дальше» переводит фокус на название следующей статьи.
