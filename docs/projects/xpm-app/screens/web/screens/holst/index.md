---
slug: holst
name: 'Холст карты'
description: 'Карта процесса на полотне во всё окно: показ на встрече, движение по карте, правка руками и находки на краю'
type: canvas
object: map
main-task: open-map
key-action: add
zone: karta
place: holst
shell: polotno
blocks: [karta-processa, dvizhenie-po-karte, pravka-karty, nakhodki-i-probely, stolknovenie-pravok]
stories: [РИ-5, РИ-6, РИ-7, РИ-8, РИ-9, РИ-10, РИ-11, РИ-12, РИ-14, РИ-21, РИ-27]
carriers: [analitik, uchastnik]
route: /projects/:project/maps/:map
params: {project: project, map: map}
access: authenticated
url-state: [view]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: element, trigger: open, keeps: 'участок и масштаб карты', back: 'Esc или «Закрыть панель» — карта на прежнем месте'}
  - {to: spisok-pravok, trigger: 'ссылка «Неподтверждённые правки» в шапке карты или «Разобрать правку» у элемента', keeps: 'участок и масштаб карты', back: 'Esc или «Закрыть список» — карта на прежнем месте'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия и выгрузка» в шапке карты', keeps: 'участок и масштаб карты', back: 'ссылка «К карте»'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта», если карта не открылась, не найдена или в архиве', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# holst

Главный экран кабинета — редактор и полотно: карта во всё окно под верхней панелью приложения. На встрече аналитик
показывает её участникам демонстрацией экрана (форма `РИ-5.Р2`). Участник находит свою дорожку и точки по легенде, не
спрашивая, что значат знаки (история `РИ-7`). Карта открывается и читается и при остановленном агенте (форма
`РИ-5.Р4`).

Над полотном плавают панель вида и панель правки, у правого края — находки проверок и серые зоны, свёрнутые до
счётчиков. За встречу кабинет не открывает окон поверх карты без действия человека (форма `РИ-5.Р3`). Нажатие на любой
знак открывает его в панели элемента — экран `element`.

Главная кнопка — «Добавить» на панели правки: добавить точку и линию — частая работа на встрече (постура аналитика,
`user.md`). Сохраняется всё по ходу работы, и у шапки карты всегда видно, в каком она состоянии: «Сохранено в …» —
когда всё сохранено, «Сохраняется…» — пока правка отправлена (`saving`), «Не сохранено» с причиной и действиями —
когда правка не прошла (`error-action`). Несохранённая правка остаётся на карте со своей отметкой (ux 05/05 §2.2).

Набор состояний — позиция базы знаний для редактора и полотна до пилота (`kb/common/CONTRADICTIONS.md`, «Состояния
редактора и полотна»): обязательны `loading-initial`, `error-load` и `saving`, по типу — `offline`, `locked`,
`read-only`, `no-permission` и `archived-deleted`. К ним добавлены состояния из других источников:

- `not-found` — в маршруте есть параметр объекта;
- `error-action` и `partial-failure` — отказы историй экрана;
- `empty-first-run` и `partial-few` — на экране есть коллекции;
- `stale` — правки агента приходят на открытую карту («Решения» `map.md`).

Чего позиции не хватает, записано в бэклог шаблона. Что важно в состояниях:

- **`locked` — про один элемент, а не про всю карту.** Другого человека в кабинете нет, но элемент с неразобранной
  правкой агента правят только через разбор (канон общего контекста). Аналитик пробует его изменить — у знака
  появляются причина и «Разобрать правку»; остальная карта правится как обычно.
- **`error-action` — две разные ошибки**: правка не сохранилась или столкнулась с правкой агента. На экране та, что
  случилась: сообщение с причиной или выбор между двумя правками. В списке дельты они стоят рядом.
- **`offline`** не повторяет баннер приложения «нет связи», а говорит об этой карте: что видно, сколько правок ждёт
  отправки и что без связи недоступно. Сами правки с отметкой «не сохранено» лежат в хранилище браузера, пока их не
  подтвердит база, поэтому перезагрузка их не теряет.
- **`read-only`** — карта устойчивая или её проект в архиве; на экране — одно из двух сообщений.
- **`archived-deleted`** — карта в архиве: кто и когда её удалил, «Вернуть из архива» и путь к картам проекта.

```yaml
slot-fills:
  canvas:
    - block:karta-processa
    - layout:layer:
        - text:karta.holst.saved.status
        - block:dvizhenie-po-karte
        - block:pravka-karty
  panel: block:nakhodki-i-probely
  overlay: —

states:
  loading-initial:
    canvas:
      - ui:Skeleton:
          - text:karta.holst.loading-initial.status
    panel: —
  error-load:
    canvas:
      - ui:Alert:
          - text:karta.holst.error-load.inline-message
          - layout:row align=center gap=sm:
              - ui:Button level=secondary action=open:
                  - text:karta.holst.reopen.action
              - ui:Link:
                  - text:karta.holst.error-to-maps.link
    panel: —
  not-found:
    canvas:
      - layout:stack align=center gap=md:
          - text:karta.holst.not-found.title
          - text:karta.holst.not-found.body
          - ui:Link:
              - text:karta.holst.not-found-to-maps.link
    panel: —
  archived-deleted:
    canvas:
      - layout:stack align=center gap=md:
          - text:karta.holst.archived-deleted.title
          - text:karta.holst.archived-deleted.body
          - ui:Button level=primary:
              - text:karta.holst.restore.action
          - ui:Link:
              - text:karta.holst.archived-to-maps.link
    panel: —
  empty-first-run:
    canvas:
      - block:karta-processa
      - ui:EmptyState:
          - text:karta.holst.empty-first-run.empty
      - layout:layer:
          - block:dvizhenie-po-karte
          - block:pravka-karty
  partial-few: 'не применимо: карта из одной-трёх точек лежит на том же полотне — раскладка от числа знаков не меняется, а пустые столбцы под знаки не резервируются'
  empty-filtered: 'не применимо: у списков холста — открытых комментариев карты, находок и серых зон — нет поиска и фильтров'
  overflow-many: 'не применимо: большая карта — то же полотно, оно прокручивается и масштабируется в своём окне, а списки комментариев, находок и серых зон прокручиваются в своих частях, число записей — в их заголовках; сколько точек и дорожек бывает на карте, — открытый пробел карты interface (bolshaya-karta)'
  loading-refresh:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Spinner:
              - text:karta.holst.loading-refresh.status
          - block:dvizhenie-po-karte
          - block:pravka-karty
  partial-failure:
    canvas:
      - ui:Alert:
          - text:karta.holst.partial-failure.inline-message
          - ui:Button level=tertiary action=open:
              - text:karta.holst.partial-reopen.action
      - block:karta-processa
      - layout:layer:
          - block:dvizhenie-po-karte
          - block:pravka-karty
  saving:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Spinner:
              - text:karta.holst.saving.status
          - block:dvizhenie-po-karte
          - block:pravka-karty
  error-action:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.holst.error-action.inline-message
              - layout:row gap=sm:
                  - ui:Button level=secondary:
                      - text:karta.holst.save-retry.action
                  - ui:Button level=tertiary:
                      - text:karta.holst.save-undo.action
          - block:stolknovenie-pravok
          - block:dvizhenie-po-karte
          - block:pravka-karty
  offline:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.holst.offline-view.inline-message
              - text:karta.holst.offline-pending.inline-message
              - text:karta.holst.offline-unavailable.inline-message
          - block:dvizhenie-po-karte
          - block:pravka-karty
  stale:
    canvas:
      - ui:Banner:
          - text:karta.holst.stale.banner
          - ui:Button level=tertiary action=open:
              - text:karta.holst.stale-reopen.action
      - block:karta-processa
      - layout:layer:
          - text:karta.holst.saved.status
          - block:dvizhenie-po-karte
          - block:pravka-karty
  locked:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.holst.locked.inline-message
              - ui:Link:
                  - text:karta.holst.locked-review.link
          - text:karta.holst.saved.status
          - block:dvizhenie-po-karte
          - block:pravka-karty
  read-only:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.holst.read-only-stable.inline-message
              - ui:Link:
                  - text:karta.holst.read-only-version.link
          - ui:Alert:
              - text:karta.holst.read-only-archived.inline-message
          - block:dvizhenie-po-karte
  no-permission: 'не применимо: пользователь кабинета один, права полные, ролей нет (vision, Constraints; форма РИ-7.Р4)'
```

## Доступность

- Полотно — одна остановка Tab, между знаками ходят стрелками; клавиатурный контракт полотна и знаков — расширения
  `MapCanvas` и `Map*` карты решений ДС (`design/system.yaml`).
- Перетаскивание вида, щипок и колесо заменяют одним указателем: «Отдалить», «Приблизить» и «Вся карта» на панели
  вида, Shift+стрелки на полотне (WCAG 2.5.7).
- Узел переносят и без перетаскивания: «Перенести» на панели правки или в меню знака, дорожку и столбец выбирают
  нажатием или стрелками и Enter. Соединяют кнопкой «Соединить» и вторым узлом — нажатием или стрелками и Enter.
- Порядок табуляции: верхняя панель приложения → шапка карты → открытые комментарии → полотно → панель вида → панель
  правки → панель находок. Открытие элемента переводит фокус в его панель, закрытие возвращает фокус на знак.
- Состояния `saving` и `stale` объявляются вежливо (`aria-live="polite"`), чтобы на встрече не перебивать аналитика.
  Ошибка сохранения объявляется сразу (`role="alert"`).
