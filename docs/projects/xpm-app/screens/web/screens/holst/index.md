---
slug: holst
name: 'Холст карты'
description: 'Карта процесса на полотне во всё окно: показ на встрече, движение по карте, правка руками и находки у края'
type: canvas
object: map
main-task: open-map
key-action: add
zone: karta
place: holst
shell: polotno
blocks: [karta-processa, dvizhenie-po-karte, pravka-karty, nakhodki-i-probely, otvet-na-nakhodku, stolknovenie-pravok]
stories: [РИ-5, РИ-6, РИ-7, РИ-8, РИ-9, РИ-10, РИ-11, РИ-12, РИ-14, РИ-21, РИ-27, РИ-30]
carriers: [analitik, uchastnik]
route: /projects/:project/maps/:map
params: {project: project, map: map}
access: authenticated
url-state: [view]
indexed: false
viewport: desktop
entrypoint: false
transitions-to-screen:
  - {to: element, trigger: open, keeps: 'участок и масштаб карты', back: 'Esc или «Закрыть» в панели элемента — карта на прежнем месте'}
  - {to: spisok-pravok, trigger: '«Открыть правку» у места с правкой агента — лист правок открыт на ней', keeps: 'участок и масштаб карты — в адресе холста', back: 'назад в браузере или «Открыть запись» у правки — карта на прежнем месте'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия карты» в описании карты или «Открыть версию» в сообщении о файлах', keeps: 'участок и масштаб карты', back: 'ссылка «К карте»'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта», если карта не открылась, не найдена или в архиве', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# holst

Главный экран кабинета — редактор и полотно: карта во всё окно под шапкой, правее левой панели разделов. На встрече
аналитик показывает её участникам демонстрацией экрана (форма `РИ-5.Р2`). Над полотном — описание карты: процесс, цель
картирования, модальность, граница и статус; оно сворачивается до строки с названием и статусом и убирается (форма
`РИ-5.Р6`, блок `karta-processa`). Крошка карты в шапке — последняя: экран и есть сама карта. Участник находит свою дорожку и точки по легенде, не
спрашивая, что значат знаки (история `РИ-7`): легенда и имена дорожек видны при любом масштабе, и на «Вся карта» тоже
(блок `karta-processa`). Карта открывается и читается и при остановленном агенте (форма `РИ-5.Р4`).

**Места частей** — по каркасу `polotno`. Вверху по центру окна полотна — панель правки и строка записи, внизу по
центру — панель вида, уведомления — над ней, у правого края — панель находок и серых зон. Панель плавает над полотном;
её сворачивают кнопкой «Свернуть панель», а свёрнутую открывает кнопка «Находки и серые зоны» у правого края. Разделы
панели свёрнуты до счётчиков: за встречу кабинет не открывает окон поверх карты без действия человека (форма
`РИ-5.Р3`). Выбранная находка открывает под списком ответ на неё — «Нужна правка», «Так задумано» или «Находка ложная»
(история `РИ-30`, блок `otvet-na-nakhodku`). Сообщение о карте целиком стоит вверху окна полотна. Сообщение о знаке стоит у самого знака: в дельтах это
вложенный слой (`layout:layer`), который кабинет ставит рядом с выбранным знаком. Нажатие на знак открывает его в
панели элемента — экран `element`.

**Главная кнопка** — «Добавить» на панели правки: добавить точку и линию — частая работа на встрече (постура аналитика,
`user.md`). Правка записывается по ходу работы. Строка записи у панели правки видна везде, где карту правят: «Записано
в …», «Правка записывается» (`saving`) или «Правка не записана» (`error-action`). Незаписанная правка остаётся на карте
с отметкой «Не записано», введённое — в поле у знака; аналитик повторяет запись или отменяет правку.

Набор состояний — позиция базы знаний для редактора и полотна до пилота (`kb/common/CONTRADICTIONS.md`, «Состояния
редактора и полотна»): обязательны `loading-initial`, `error-load` и `saving`, по типу — `offline`, `locked`,
`read-only`, `no-permission` и `archived-deleted`. К ним добавлены состояния из других источников:

- `not-found` — в маршруте есть параметр объекта;
- `error-action` и `partial-failure` — отказы историй экрана;
- `empty-first-run` и `partial-few` — на экране есть коллекции;
- `stale` — правки агента приходят на открытую карту («Решения» `map.md`);
- `success` — уведомления с отменой.

Чего позиции не хватает, записано в бэклог шаблона. Что важно в состояниях:

- **`locked` — про одно место.** Правка агента без ответа держит то, что изменила: поле элемента, а если она добавила
  или удалила элемент, — элемент целиком (канон общего контекста сводит правки по паре `ref` и `field`). Аналитик
  пробует изменить это место — у знака появляются причина и «Открыть правку». Остальное в элементе и на карте
  правится как обычно. На листе правок «Подтвердить и изменить» подтверждает правку и сразу открывает это место для
  правки руками.
- **`error-action` — две ошибки, обе у знака.** Кабинет не записал правку — причина, «Повторить» и «Отменить правку».
  Правка столкнулась с другой — выбор одной из двух (блок `stolknovenie-pravok`). В дельте они стоят рядом, на экране —
  та, что случилась.
- **`offline` — без связи карта только для чтения.** Панели правки нет. Сообщение вверху окна полотна говорит, что
  правки не записываются, что видно — карта на время последнего обновления — и что введённое не пропадёт. Правки без
  связи не копятся и сами не уходят: открытое поле у знака хранит введённое, у знака — отметка «Не записано», а запись
  повторяет аналитик, когда связь вернётся (канон слоёв методов §4, «Версия»; голос продукта, принцип «О записи —
  ровно то, что есть»).
- **`read-only` — карта устойчивая или её проект в архиве**, на экране — одно из двух сообщений. У устойчивой карты не
  правят знаки и паспорт, а комментарии, ответы на находки и снятие меток остаются: в журнал правок они не идут и
  версию не двигают (канон общего контекста). В проекте из архива только читают.
- **`stale` — две причины.** Кабинет перестал получать правки агента — с какого времени, и «Повторить». Или файлы
  карты в стратегии изменили в обход кабинета: перед работой он сверяет их с тем, что записал последним (форма
  `РИ-15.Р2`), и ведёт к листу версии, где разница и выбор — перенести из файлов или перезаписать файлы. Карту правят
  и дальше: запись несёт версию, на которой аналитик видел карту, поэтому молча ничего не затирается (канон общего
  контекста, «Версия»).
- **`archived-deleted`** — карта в архиве: кто и когда её удалил, «Вернуть из архива» и путь к картам проекта.
- **`success`** — уведомления «Элемент удалён» и «Оставлена действующая, пришедшая отклонена». У обоих «Отменить», и
  живут они до закрытия; та же отмена всегда есть на панели правки — «Отменить» и Ctrl+Z (реестр противоречий ux,
  № 11, № 12).

```yaml
slot-fills:
  canvas:
    - block:karta-processa
    - layout:layer:
        - layout:row justify=center align=center gap=sm:
            - block:pravka-karty
            - text:karta.holst.written.status
        - ui:Button level=secondary:
            - icon:layout-sidebar-right-expand
            - text:karta.holst.findings-open.action
        - block:dvizhenie-po-karte
  panel:
    - layout:stack gap=md:
        - block:nakhodki-i-probely
        - block:otvet-na-nakhodku
  overlay: —

states:
  loading-initial:
    canvas:
      - layout:stack gap=md:
          - text:karta.holst.loading.title
          - ui:Skeleton:
              - text:karta.holst.loading-initial.status
    panel: —
  error-load:
    canvas:
      - layout:stack gap=md:
          - text:karta.holst.loading.title
          - ui:Alert:
              - text:karta.holst.error-load.inline-message
              - layout:row align=center gap=sm:
                  - ui:Button level=secondary:
                      - text:karta.holst.retry.action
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
          - ui:Button level=primary action=unarchive:
              - text:karta.holst.restore.action
          - ui:Link:
              - text:karta.holst.archived-to-maps.link
    panel: —
  empty-first-run:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.holst.written.status
          - ui:EmptyState:
              - text:karta.holst.empty-first-run.empty
          - block:dvizhenie-po-karte
  partial-few: 'не применимо: карта из одной-трёх точек лежит на том же полотне — раскладка от числа знаков не меняется, а пустые столбцы под знаки не резервируются'
  empty-filtered: 'не применимо: у списков холста — открытых комментариев карты, находок и серых зон — нет поиска и отбора'
  overflow-many: 'не применимо: большая карта — то же полотно, оно прокручивается и масштабируется в своём окне, а списки комментариев, находок и серых зон прокручиваются в своих частях, число записей — в их заголовках; сколько точек и дорожек бывает на карте, — открытый пробел карты interface (bolshaya-karta)'
  loading-refresh:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Spinner:
              - text:karta.holst.loading-refresh.status
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.holst.written.status
          - block:dvizhenie-po-karte
  partial-failure:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.holst.partial-failure.inline-message
              - ui:Button level=tertiary:
                  - text:karta.holst.partial-retry.action
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.holst.written.status
          - block:dvizhenie-po-karte
  saving:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Spinner:
                  - text:karta.holst.writing.status
          - block:dvizhenie-po-karte
  error-action:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.holst.not-written.status
          - layout:layer:
              - ui:Alert:
                  - text:karta.holst.error-action.inline-message
                  - layout:row gap=sm:
                      - ui:Button level=secondary:
                          - text:karta.holst.write-retry.action
                      - ui:Button level=tertiary action=undo:
                          - text:karta.holst.write-undo.action
              - block:stolknovenie-pravok
          - block:dvizhenie-po-karte
  offline:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.holst.offline.inline-message
              - text:karta.holst.offline-view.inline-message
          - block:dvizhenie-po-karte
  stale:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Banner:
              - text:karta.holst.stale.banner
              - ui:Button level=tertiary:
                  - text:karta.holst.stale-retry.action
          - ui:Alert:
              - text:karta.holst.files-changed.inline-message
              - ui:Link action=open:
                  - text:karta.holst.files-changed-version.link
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.holst.written.status
          - block:dvizhenie-po-karte
  locked:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.holst.written.status
          - layout:layer:
              - ui:Alert:
                  - text:karta.holst.locked.inline-message
                  - ui:Link action=open:
                      - text:karta.holst.locked-open.link
          - block:dvizhenie-po-karte
  read-only:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Alert:
              - text:karta.holst.read-only-stable.inline-message
              - ui:Link action=open:
                  - text:karta.holst.read-only-version.link
          - ui:Alert:
              - text:karta.holst.read-only-archived.inline-message
          - block:dvizhenie-po-karte
  success:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - text:karta.holst.written.status
          - ui:Toast:
              - text:karta.holst.element-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.holst.element-removed-undo.action
          - ui:Toast:
              - text:karta.holst.collision-kept.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.holst.collision-kept-undo.action
          - block:dvizhenie-po-karte
  no-permission: 'не применимо: пользователь кабинета один, права полные, ролей нет (vision, Constraints; форма РИ-7.Р4)'
```

## Доступность

- Полотно — одна остановка Tab, между знаками ходят стрелками; клавиатурный контракт полотна и знаков — расширения
  `MapCanvas` и `Map*` карты решений ДС (`design/system.yaml`).
- Вид сдвигают одним указателем без перетаскивания: полосы прокрутки окна полотна; масштаб — «Отдалить», «Приблизить»
  и «Вся карта» на панели вида; с клавиатуры — Shift+стрелки (WCAG 2.5.7).
- Узел переносят и без перетаскивания: «Перенести» на панели правки или в меню знака, дорожку и столбец выбирают
  нажатием или стрелками и Enter. Соединяют кнопкой «Соединить» и вторым узлом — нажатием или стрелками и Enter.
- Порядок табуляции: шапка кабинета → левая панель → описание карты → открытые комментарии → панель правки → полотно →
  панель вида → панель находок. Открытие элемента переводит фокус в его панель, закрытие возвращает фокус на знак.
- Знак в фокусе и поле у него не уходят под панели и уведомления: вид сдвигается, чтобы их было видно (WCAG 2.4.11).
- Строка записи и уведомления объявляются вежливо (`role="status"`), чтобы на встрече не перебивать аналитика. Ошибка
  записи объявляется сразу (`role="alert"`).
