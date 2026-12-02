---
slug: element
name: 'Элемент карты'
description: 'Карта с открытым элементом: в панели справа одной прокруткой — подробности, метка, блок под точкой, связи, комментарии и история правок'
type: object
object: —
main-task: inspect-element
key-action: edit
zone: karta
place: element
shell: polotno
blocks: [karta-processa, dvizhenie-po-karte, pravka-karty, podrobnosti-elementa, metki, blok-pod-tochkoj, svyazi-s-metodami, kommentarii-elementa, istoriya-pravok, stolknovenie-pravok]
stories: [РИ-5, РИ-6, РИ-7, РИ-8, РИ-9, РИ-10, РИ-11, РИ-12, РИ-13, РИ-19, РИ-20, РИ-21, РИ-25, РИ-27, РИ-29, РИ-31]
carriers: [analitik, uchastnik]
route: /projects/:project/maps/:map/elements/:element
params: {project: project, map: map, element: text}
access: authenticated
url-state: [view]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: holst, trigger: 'Esc или «Закрыть» в шапке панели', keeps: 'участок и масштаб карты', back: 'нажатие на знак — панель открывается снова'}
  - {to: holst, trigger: '«К находкам» у находки элемента — панель находок открыта на этой находке', keeps: 'участок и масштаб карты', back: 'нажатие на знак — панель элемента открывается снова'}
  - {to: holst, trigger: 'ссылка на вложенную карту в подробностях точки', keeps: '—', back: 'назад в браузере — элемент открыт, карта на прежнем месте'}
  - {to: spisok-pravok, trigger: '«Открыть правку» у места с правкой агента — лист правок открыт на ней', keeps: 'участок и масштаб карты — в адресе элемента', back: 'назад в браузере — элемент открыт, карта на прежнем месте'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия карты» в описании карты или «Открыть версию» в сообщении о файлах', keeps: 'участок и масштаб карты', back: 'назад в браузере — элемент открыт'}
status: draft
---

# element

Тот же холст, а справа над полотном — немодальная панель открытого элемента (история `РИ-11`). Карта под ней рабочая:
выбрали другой знак — в панели его содержимое, закрыли панель — фокус возвращается на знак. Описание карты над
полотном — то же, что на холсте; последняя крошка в шапке — открытый элемент, его вид и имя.

**Шапка панели** — вид элемента, его имя, «Закрыть», «Изменить» и «Прокомментировать». Она стоит на экране, а не в
блоке, потому что её действия зависят от состояния экрана. Под шапкой — одна прокрутка без вкладок: подробности,
метка «перепроверить», у точки — блок под ней, связи с методами, комментарии и история правок, свёрнутая до счётчика
(истории `РИ-31`, `РИ-29`). Всё об элементе видно подряд, и на встрече участник читает его
вместе с аналитиком (форма `РИ-11.Р2`). Сначала панель только читают; «Изменить» включает правку по виду элемента
(таблица блока `podrobnosti-elementa`), «Прокомментировать» переводит к полю комментария. Участок и масштаб карты — в
адресе (`view`), поэтому ссылку на элемент можно переслать и открыть снова. Табличка карты открывается тут же паспортом
карты (адрес элемента — `map`).

У экрана нет одного объекта глоссария: открыть можно любой элемент карты (форма `РИ-11.Р1`). Схема «Виды элемента
карты» interface называет пять видов: дорожку, точку, линию, барьер и событие. Триггер, этап, серая зона, коридор и
табличка — тоже знаки полотна, и они открываются так же; свести схему с ними — долг в заметке экранов. Решение «без
объекта» — в «Решениях» `map.md`. Ключевое действие — изменение, а главная кнопка экрана остаётся «Добавить» на панели
правки над полотном. Строка записи — та же, что на холсте.

Набор состояний складывается из строки карточки объекта (`loading-initial`, `error-load`, `error-action`, `success`),
параметра маршрута (`not-found`), отказов историй (`partial-failure` у `РИ-11`, `offline` у `РИ-19`), коллекций
(`empty-first-run`, `partial-few`) и того же, что у холста: `saving`, `locked`, `read-only`, `stale`. Свои состояния у
истории правок — у неё свой источник (блок `istoriya-pravok`). Что важно:

- **Карта.** Не загрузилась, не найдена или лежит в архиве — состояния холста. Здесь `error-load` значит, что не
  загрузился элемент: карта на месте, знак выбран.
- **`not-found` — элемента на карте нет.** Его удалили, а комментарии к нему остались — панель называет его удалённым
  и показывает только комментарии: в них отвечают и их решают, пока не решат все (канон общего контекста). Комментариев
  нет или элемента по адресу не было — «Элемента нет на карте» и «Вся карта».
- **`offline` — две причины, у каждой своё место.** Нет связи с кабинетом — сообщение вверху окна полотна, как на
  холсте; карта и панель только для чтения, а введённое остаётся в своём поле до повтора (канон слоёв методов §4,
  «Версия»). Приложение соседнего метода
  не запущено — это видно у самой связи (отказ `offline` истории `РИ-19`, блок `svyazi-s-metodami`): род и пояснение
  видны здесь, а запись читают в стратегии заказчика.
- **`locked` — про одно место**, как на холсте: место правки агента без ответа — поле элемента или элемент целиком.
  Остальное в панели правится; у запертого поля — причина и «Открыть правку».
- **`read-only`.** На устойчивой карте элемент читают и комментируют, отвечают на его находки и снимают метку: в журнал
  правок это не идёт и версию не двигает (канон общего контекста). «Изменить» в шапке нет, а у блоков панели нет кнопок
  правки. В архивном проекте элемент только читают — ни «Изменить», ни «Прокомментировать».
- **`error-action` — две ошибки, как на холсте.** Правка у знака — сообщение у знака, правка в панели — вверху панели,
  фокус — на её поле. Введённое остаётся в поле.
- **Связи и комментарии пусты отдельно.** Каждое `empty-first-run` стоит у своего блока, а форма блока остаётся на
  месте. Записи по адресу связи нет — это видно у самой связи (блок `svyazi-s-metodami`).
- **`success`** — уведомления об удалении элемента, связи и комментария и об оставленной правке держат «Отменить» и
  живут до закрытия; та же отмена — «Отменить» на панели правки и Ctrl+Z. Уведомления о метке — без действия, 6 с.

```yaml
slot-fills:
  crumb:
    - data:element-karty
  canvas:
    - block:karta-processa
    - layout:layer:
        - layout:row justify=center align=center gap=sm:
            - block:pravka-karty
            - text:karta.element.written.status
        - block:dvizhenie-po-karte
  panel:
    - layout:stack gap=md:
        - layout:row justify=between align=start gap=sm:
            - layout:stack gap=2xs:
                - text:karta.element.kind.caption
                - data:element-karty
            - ui:IconButton:
                - icon:x
                - text:karta.element.close.tooltip
        - layout:row gap=sm:
            - ui:Button level=secondary action=edit:
                - text:karta.element.edit.action
            - ui:Button level=tertiary action=comment:
                - text:karta.element.comment.action
        - ui:ScrollArea:
            - layout:stack gap=lg:
                - block:podrobnosti-elementa
                - block:metki
                - block:blok-pod-tochkoj
                - block:svyazi-s-metodami
                - block:kommentarii-elementa
                - block:istoriya-pravok
  overlay: —

states:
  loading-initial:
    canvas:
      - layout:stack gap=md:
          - text:karta.element.loading.title
          - ui:Skeleton:
              - text:karta.element.loading-initial.status
    panel:
      - layout:stack gap=md:
          - text:karta.element.panel.section-title
          - ui:Skeleton:
              - text:karta.element.loading-element.status
  error-load:
    panel:
      - layout:stack gap=md:
          - text:karta.element.panel.section-title
          - ui:Alert:
              - text:karta.element.error-load.inline-message
              - ui:Button level=secondary:
                  - text:karta.element.retry.action
  not-found:
    panel:
      - layout:stack gap=md:
          - text:karta.element.removed.section-title
          - text:karta.element.removed.body
          - block:kommentarii-elementa
          - text:karta.element.not-found.section-title
          - text:karta.element.not-found.body
          - ui:Link:
              - text:karta.element.not-found-whole-map.link
  partial-failure:
    panel:
      - layout:stack gap=md:
          - layout:row justify=between align=start gap=sm:
              - layout:stack gap=2xs:
                  - text:karta.element.kind.caption
                  - data:element-karty
              - ui:IconButton:
                  - icon:x
                  - text:karta.element.close.tooltip
          - layout:row gap=sm:
              - ui:Button level=secondary action=edit:
                  - text:karta.element.edit.action
              - ui:Button level=tertiary action=comment:
                  - text:karta.element.comment.action
          - ui:ScrollArea:
              - layout:stack gap=lg:
                  - ui:Alert:
                      - text:karta.element.partial-failure.inline-message
                      - ui:Button level=tertiary:
                          - text:karta.element.partial-retry.action
                  - block:podrobnosti-elementa
                  - block:metki
                  - block:blok-pod-tochkoj
                  - block:svyazi-s-metodami
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  offline:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.element.offline.inline-message
              - text:karta.element.offline-view.inline-message
          - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=md:
          - layout:row justify=between align=start gap=sm:
              - layout:stack gap=2xs:
                  - text:karta.element.kind.caption
                  - data:element-karty
              - ui:IconButton:
                  - icon:x
                  - text:karta.element.close.tooltip
          - ui:ScrollArea:
              - layout:stack gap=lg:
                  - block:podrobnosti-elementa
                  - block:metki
                  - block:blok-pod-tochkoj
                  - block:svyazi-s-metodami
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  empty-first-run:
    panel:
      - layout:stack gap=md:
          - layout:row justify=between align=start gap=sm:
              - layout:stack gap=2xs:
                  - text:karta.element.kind.caption
                  - data:element-karty
              - ui:IconButton:
                  - icon:x
                  - text:karta.element.close.tooltip
          - layout:row gap=sm:
              - ui:Button level=secondary action=edit:
                  - text:karta.element.edit.action
              - ui:Button level=tertiary action=comment:
                  - text:karta.element.comment.action
          - ui:ScrollArea:
              - layout:stack gap=lg:
                  - block:podrobnosti-elementa
                  - block:metki
                  - block:blok-pod-tochkoj
                  - block:svyazi-s-metodami
                  - ui:EmptyState:
                      - text:karta.element.no-links.empty
                  - block:kommentarii-elementa
                  - ui:EmptyState:
                      - text:karta.element.no-comments.empty
                  - block:istoriya-pravok
  partial-few: 'не применимо: одна-три связи или комментария идут теми же списками — раскладка панели не меняется'
  empty-filtered: 'не применимо: у списков панели и карты — барьеров, связей, комментариев, открытых комментариев карты — нет поиска и отбора'
  overflow-many: 'не применимо: длинные списки барьеров, связей и комментариев прокручиваются вместе с панелью, открытые комментарии карты — в своей части, число записей — в заголовке; раскладка не меняется'
  loading-refresh:
    panel:
      - layout:stack gap=md:
          - layout:row justify=between align=start gap=sm:
              - layout:stack gap=2xs:
                  - text:karta.element.kind.caption
                  - data:element-karty
              - ui:IconButton:
                  - icon:x
                  - text:karta.element.close.tooltip
          - layout:row gap=sm:
              - ui:Button level=secondary action=edit:
                  - text:karta.element.edit.action
              - ui:Button level=tertiary action=comment:
                  - text:karta.element.comment.action
          - ui:ScrollArea:
              - layout:stack gap=lg:
                  - ui:Spinner:
                      - text:karta.element.loading-refresh.status
                  - block:podrobnosti-elementa
                  - block:metki
                  - block:blok-pod-tochkoj
                  - block:svyazi-s-metodami
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  saving:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Spinner:
                  - text:karta.element.writing.status
          - block:dvizhenie-po-karte
  error-action:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.element.not-written.status
          - layout:layer:
              - ui:Alert:
                  - text:karta.element.error-action.inline-message
                  - layout:row gap=sm:
                      - ui:Button level=secondary:
                          - text:karta.element.write-retry.action
                      - ui:Button level=tertiary action=undo:
                          - text:karta.element.write-undo.action
              - block:stolknovenie-pravok
          - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=md:
          - layout:row justify=between align=start gap=sm:
              - layout:stack gap=2xs:
                  - text:karta.element.kind.caption
                  - data:element-karty
              - ui:IconButton:
                  - icon:x
                  - text:karta.element.close.tooltip
          - layout:row gap=sm:
              - ui:Button level=secondary action=edit:
                  - text:karta.element.edit.action
              - ui:Button level=tertiary action=comment:
                  - text:karta.element.comment.action
          - ui:ScrollArea:
              - layout:stack gap=lg:
                  - ui:Alert:
                      - text:karta.element.error-action-panel.inline-message
                      - ui:Button level=secondary:
                          - text:karta.element.panel-retry.action
                  - block:stolknovenie-pravok
                  - block:podrobnosti-elementa
                  - block:metki
                  - block:blok-pod-tochkoj
                  - block:svyazi-s-metodami
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  locked:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.element.written.status
          - layout:layer:
              - ui:Alert:
                  - text:karta.element.locked.inline-message
                  - ui:Link action=open:
                      - text:karta.element.locked-open.link
          - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=md:
          - layout:row justify=between align=start gap=sm:
              - layout:stack gap=2xs:
                  - text:karta.element.kind.caption
                  - data:element-karty
              - ui:IconButton:
                  - icon:x
                  - text:karta.element.close.tooltip
          - layout:row gap=sm:
              - ui:Button level=secondary action=edit:
                  - text:karta.element.edit.action
              - ui:Button level=tertiary action=comment:
                  - text:karta.element.comment.action
          - ui:ScrollArea:
              - layout:stack gap=lg:
                  - ui:Alert:
                      - text:karta.element.locked-panel.inline-message
                      - ui:Link action=open:
                          - text:karta.element.locked-panel-open.link
                  - block:podrobnosti-elementa
                  - block:metki
                  - block:blok-pod-tochkoj
                  - block:svyazi-s-metodami
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  read-only:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.element.read-only-stable.inline-message
              - ui:Link action=open:
                  - text:karta.element.read-only-version.link
          - ui:Alert:
              - text:karta.element.read-only-archived.inline-message
          - block:dvizhenie-po-karte
    panel:
      - layout:stack gap=md:
          - layout:row justify=between align=start gap=sm:
              - layout:stack gap=2xs:
                  - text:karta.element.kind.caption
                  - data:element-karty
              - ui:IconButton:
                  - icon:x
                  - text:karta.element.close.tooltip
          - layout:row gap=sm:
              - ui:Button level=tertiary action=comment:
                  - text:karta.element.comment.action
          - ui:ScrollArea:
              - layout:stack gap=lg:
                  - block:podrobnosti-elementa
                  - block:metki
                  - block:blok-pod-tochkoj
                  - block:svyazi-s-metodami
                  - block:kommentarii-elementa
                  - block:istoriya-pravok
  stale:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Banner:
              - text:karta.element.stale.banner
              - ui:Button level=tertiary:
                  - text:karta.element.stale-retry.action
          - ui:Alert:
              - text:karta.element.files-changed.inline-message
              - ui:Link action=open:
                  - text:karta.element.files-changed-version.link
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.element.written.status
          - block:dvizhenie-po-karte
  success:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.element.written.status
          - ui:Toast:
              - text:karta.element.element-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.element-removed-undo.action
          - ui:Toast:
              - text:karta.element.link-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.link-removed-undo.action
          - ui:Toast:
              - text:karta.element.comment-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.comment-removed-undo.action
          - ui:Toast:
              - text:karta.element.collision-kept.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.element.collision-kept-undo.action
          - ui:Toast:
              - text:karta.element.mark-added.toast
          - ui:Toast:
              - text:karta.element.mark-removed.toast
          - block:dvizhenie-po-karte
  no-permission: 'не применимо: пользователь кабинета один, права полные, ролей нет (vision, Constraints; форма РИ-7.Р4)'
```

## Доступность

- Панель элемента — немодальная: фокус не захватывается. При открытии фокус переходит на имя элемента в шапке панели;
  Esc и «Закрыть» закрывают её и возвращают фокус на знак (ux 08/02 §8.12). Esc сначала закрывает меню, возвращает
  записанное значение в поле и выходит из правки — порядок Esc в конвенциях `map.md`.
- «Изменить» переводит фокус на имя элемента у знака на карте, у точки — на первое поле блока под точкой; «Закончить
  правку» возвращает фокус на «Изменить». «Прокомментировать» переводит фокус в поле комментария.
- Перетаскивание вида и узла заменяется так же, как на холсте (экран `holst`, раздел «Доступность»).
