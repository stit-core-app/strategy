---
slug: element
name: 'Элемент карты'
description: 'Карта с открытым элементом: в панели справа одной прокруткой — подробности, блок под точкой, связи и комментарии'
type: object
object: —
main-task: inspect-element
key-action: edit
zone: karta
place: element
shell: polotno
blocks: [karta-processa, dvizhenie-po-karte, pravka-karty, podrobnosti-elementa, blok-pod-tochkoj, svyazi-s-metodami, kommentarii-elementa, stolknovenie-pravok]
stories: [РИ-5, РИ-6, РИ-7, РИ-8, РИ-9, РИ-10, РИ-11, РИ-12, РИ-13, РИ-19, РИ-20, РИ-21, РИ-25, РИ-27]
carriers: [analitik, uchastnik]
route: /projects/:project/maps/:map/elements/:element
params: {project: project, map: map, element: text}
access: authenticated
url-state: [view]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: 'Esc или «Закрыть панель»', keeps: 'участок и масштаб карты', back: 'нажатие на знак — панель открывается снова'}
  - {to: holst, trigger: 'ссылка на вложенную карту в подробностях точки', keeps: '—', back: 'назад в браузере — элемент открыт, карта на прежнем месте'}
  - {to: spisok-pravok, trigger: '«Разобрать правку» у элемента или ссылка «Неподтверждённые правки» в шапке карты', keeps: 'участок и масштаб карты', back: 'назад в браузере — элемент открыт, карта на прежнем месте'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия и выгрузка» в шапке карты', keeps: 'участок и масштаб карты', back: 'назад в браузере — элемент открыт'}
status: draft
---

# element

Тот же холст, а справа над полотном — немодальная панель открытого элемента (история `РИ-11`). Карта под ней рабочая:
выбрали другой знак — в панели его содержимое, закрыли панель — фокус возвращается на знак.

Панель — одна прокрутка без вкладок: подробности, у точки — блок под ней, связи с методами, комментарии. Всё об
элементе видно подряд, и на встрече участник читает его вместе с аналитиком (форма `РИ-11.Р2`). Сначала панель только
читают; «Изменить» включает правку, «Прокомментировать» переводит к полю комментария. Участок и масштаб карты — в
адресе (`view`), поэтому ссылку на элемент можно переслать и открыть снова. Табличка карты открывается тут же
паспортом карты (адрес элемента — `map`).

У экрана нет одного объекта глоссария: открыть можно любой элемент карты (форма `РИ-11.Р1`). Схема «Виды элемента
карты» interface называет пять видов: дорожку, точку, линию, барьер и событие. Триггер, этап, серая зона, коридор и
табличка — тоже знаки полотна, и они открываются так же; свести схему с ними — долг в заметке экранов. Решение «без
объекта» — в «Решениях» `map.md`. Ключевое действие — изменение, а главная кнопка экрана остаётся «Добавить» на
панели правки над полотном. Сохранение показывает то же место у шапки карты, что и на холсте.

Набор состояний складывается из строки карточки объекта (`loading-initial`, `error-load`, `error-action`, `success`),
параметра маршрута (`not-found`), отказов историй (`partial-failure` у `РИ-11`, `offline` у `РИ-19`), коллекций
(`empty-first-run`, `partial-few`) и того же, что у холста: `saving`, `locked`, `read-only`, `stale`. Что важно:

- **Карта.** Не загрузилась, не найдена или лежит в архиве — состояния холста. Здесь `error-load` значит, что не
  загрузился элемент: карта на месте, знак выбран. `not-found` — такого элемента на карте нет.
- **`offline` — две разные причины**, и у каждой своё место. Нет связи с кабинетом — сообщение над полотном, как на
  холсте. Не поднято приложение соседнего метода — сообщение у связей: род и пояснение видны здесь, а сущность читают
  в стратегии заказчика (сценарий «Пройти по связям элемента»).
- **`locked`** — у элемента неразобранная правка агента. Его можно читать и комментировать, а «Изменить» недоступна:
  причина и «Разобрать правку» стоят вверху панели.
- **`read-only`** — на устойчивой карте элемент читают и комментируют: комментарии версию не двигают (общий
  контекст). В архивном проекте его только читают, поле комментария недоступно.
- **`error-action` — две разные ошибки**, как на холсте; на экране та, что случилась. Текст, который не сохранился,
  остаётся в поле.
- **Связи и комментарии пусты отдельно.** Каждое `empty-first-run` стоит у своего блока, а форма блока остаётся на
  месте. Сущности по адресу связи нет — это видно у самой связи (блок `svyazi-s-metodami`).

```yaml
slot-fills:
  canvas:
    - block:karta-processa
    - layout:layer:
        - text:karta.element.saved.status
        - block:dvizhenie-po-karte
        - block:pravka-karty
  panel:
    - ui:ScrollArea:
        - layout:stack gap=lg:
            - block:podrobnosti-elementa
            - block:blok-pod-tochkoj
            - block:svyazi-s-metodami
            - block:kommentarii-elementa
  overlay: —

states:
  loading-initial:
    canvas:
      - ui:Skeleton:
          - text:karta.element.loading-initial.status
    panel:
      - ui:Skeleton:
          - text:karta.element.loading-element.status
  error-load:
    panel:
      - ui:Alert:
          - text:karta.element.error-load.inline-message
          - ui:Button level=secondary action=open:
              - text:karta.element.reopen.action
  not-found:
    panel:
      - layout:stack gap=md:
          - text:karta.element.not-found.section-title
          - text:karta.element.not-found.body
          - ui:Link:
              - text:karta.element.not-found-whole-map.link
  partial-failure:
    panel:
      - ui:ScrollArea:
          - layout:stack gap=lg:
              - ui:Alert:
                  - text:karta.element.partial-failure.inline-message
                  - ui:Button level=tertiary action=open:
                      - text:karta.element.partial-reopen.action
              - block:podrobnosti-elementa
              - block:blok-pod-tochkoj
              - block:svyazi-s-metodami
              - block:kommentarii-elementa
  offline:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.element.offline-view.inline-message
              - text:karta.element.offline-pending.inline-message
              - text:karta.element.offline-unavailable.inline-message
          - block:dvizhenie-po-karte
          - block:pravka-karty
    panel:
      - ui:ScrollArea:
          - layout:stack gap=lg:
              - block:podrobnosti-elementa
              - block:blok-pod-tochkoj
              - ui:Alert:
                  - text:karta.element.offline-neighbour.inline-message
              - block:svyazi-s-metodami
              - block:kommentarii-elementa
  empty-first-run:
    panel:
      - ui:ScrollArea:
          - layout:stack gap=lg:
              - block:podrobnosti-elementa
              - block:blok-pod-tochkoj
              - block:svyazi-s-metodami
              - ui:EmptyState:
                  - text:karta.element.no-links.empty
              - block:kommentarii-elementa
              - ui:EmptyState:
                  - text:karta.element.no-comments.empty
  partial-few: 'не применимо: одна-три связи или ветки комментариев идут теми же списками — раскладка панели не меняется'
  empty-filtered: 'не применимо: у списков панели и карты — барьеров, связей, веток комментариев, открытых комментариев карты — нет поиска и фильтров'
  overflow-many: 'не применимо: длинные списки барьеров, связей и веток прокручиваются вместе с панелью, открытые комментарии карты — в своей части, число записей — в заголовке; раскладка не меняется'
  loading-refresh:
    panel:
      - ui:ScrollArea:
          - layout:stack gap=lg:
              - ui:Spinner:
                  - text:karta.element.loading-refresh.status
              - block:podrobnosti-elementa
              - block:blok-pod-tochkoj
              - block:svyazi-s-metodami
              - block:kommentarii-elementa
  saving:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Spinner:
              - text:karta.element.saving.status
          - block:dvizhenie-po-karte
          - block:pravka-karty
  error-action:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.element.error-action.inline-message
              - layout:row gap=sm:
                  - ui:Button level=secondary:
                      - text:karta.element.save-retry.action
                  - ui:Button level=tertiary:
                      - text:karta.element.save-undo.action
          - block:stolknovenie-pravok
          - block:dvizhenie-po-karte
          - block:pravka-karty
  success: 'не применимо: правка видна на карте и в панели сразу — результат на экране, сообщения не нужно (ux 04/08 §2.2, строка 3)'
  locked:
    panel:
      - ui:ScrollArea:
          - layout:stack gap=lg:
              - ui:Alert:
                  - text:karta.element.locked.inline-message
                  - ui:Link:
                      - text:karta.element.locked-review.link
              - block:podrobnosti-elementa
              - block:blok-pod-tochkoj
              - block:svyazi-s-metodami
              - block:kommentarii-elementa
  read-only:
    canvas:
      - block:karta-processa
      - layout:layer:
          - block:dvizhenie-po-karte
    panel:
      - ui:ScrollArea:
          - layout:stack gap=lg:
              - ui:Alert:
                  - text:karta.element.read-only.inline-message
              - block:podrobnosti-elementa
              - block:blok-pod-tochkoj
              - block:svyazi-s-metodami
              - block:kommentarii-elementa
  stale:
    canvas:
      - ui:Banner:
          - text:karta.element.stale.banner
          - ui:Button level=tertiary action=open:
              - text:karta.element.stale-reopen.action
      - block:karta-processa
      - layout:layer:
          - text:karta.element.saved.status
          - block:dvizhenie-po-karte
          - block:pravka-karty
```

## Доступность

- Панель элемента — немодальная: фокус не захватывается. При открытии фокус переходит на заголовок панели; Esc и
  «Закрыть панель» закрывают её и возвращают фокус на знак (ux 08/02 §8.12).
- «Изменить» переводит фокус на имя элемента у знака на карте, у точки — на первое поле блока под точкой; «Закончить
  правку» возвращает фокус на «Изменить». «Прокомментировать» и «Оставить вопрос» переводят фокус в поле комментария.
- Перетаскивание вида и узла заменяется так же, как на холсте (экран `holst`, раздел «Доступность»).
