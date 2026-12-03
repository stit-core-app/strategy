---
slug: holst
name: 'Холст карты'
description: 'Карта процесса на полотне во всё окно: показ на встрече, движение по карте, правка руками, островок кнопок и виды панели справа'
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
  - {to: element, trigger: open, keeps: 'участок и масштаб карты', back: 'Esc до снятия выбора или нажатие на пустое место — карта на прежнем месте'}
  - {to: spisok-pravok, trigger: '«Открыть правку» у места с правкой агента — лист правок открыт на ней', keeps: 'участок и масштаб карты — в адресе холста', back: 'назад в браузере или «Открыть запись» у правки — карта на прежнем месте'}
  - {to: versiya-i-vygruzka, trigger: 'ссылка «Версия карты» в описании карты или «Открыть версию» в сообщении о файлах', keeps: 'участок и масштаб карты', back: 'ссылка «К карте»'}
  - {to: karty-v-proekte, trigger: 'ссылка «К картам проекта», если карта не открылась, не найдена или в архиве', keeps: '—', back: 'выбор карты в списке'}
status: draft
---

# holst

Главный экран кабинета — редактор и полотно: карта во всё окно под шапкой, правее левой панели разделов. На встрече
аналитик показывает её участникам демонстрацией экрана (форма `РИ-5.Р2`). Над полотном ничего нет: имя и статус карты —
в переключателе карты в шапке, а описание карты — процесс, цель картирования, модальность, граница, статус и версия —
открывается видом панели справа по кнопке на островке (форма `РИ-5.Р6`, блок `karta-processa`). Участник находит свою
дорожку и точки по легенде, не спрашивая, что значат знаки (история `РИ-7`): легенда — на листе под картой, справа от
таблички, и видом панели справа в размере интерфейса, а имя дорожки, ушедшее за край, повторяет ярлычок у левого края
(блок `karta-processa`). Карта открывается и читается и при остановленном агенте (форма `РИ-5.Р4`). Каждый вход на карту
— общим видом от её начала, с подсказкой над ней (блок `karta-processa`, «Первый вид»). При первом входе и когда браузер
не помнит последнего места кабинет открывается здесь, на карте «Как работать со stit-core» проекта «stit-core»
(«Переход» `map.md`).

**Места частей** — по каркасу `polotno`. Внизу по центру видимой части — островок кнопок, одни иконки: правка карты
(блок `pravka-karty`), сведения о карте — комментарии, «Что разобрать», описание и легенда — и движение по карте (блок
`dvizhenie-po-karte`). Справа — панель экрана: её виды открывают кнопки островка, на полотне их сначала нет — за
встречу кабинет не открывает окон поверх карты без действия человека (форма `РИ-5.Р3`); подсказка у начала карты —
не окно, а часть листа над картой. «Что разобрать» — находки и
серые зоны с числом на кнопке (блок `nakhodki-i-probely`); выбранная находка открывает ответ на неё — «Нужна правка»,
«Так задумано» или «Находка ложная» (история `РИ-30`, блок `otvet-na-nakhodku`). Сообщение о карте целиком — полосой
под шапкой. Сообщение о знаке стоит у самого знака: в дельтах это вложенный слой (`layout:layer`), который кабинет
ставит рядом с выбранным знаком. Нажатие на знак открывает его в панели элемента — экран `element`.

**Состав островка** зависит только от состояния карты, а не от того, встроенный ли проект (каркас `polotno`): правимая
карта — полный островок; карта только для чтения — доступ `read-only`, проект в архиве, нет связи — без группы правки;
устойчивая — без правки знаков, а комментарии и ответы на находки остаются. «Подробности» сжимают карту плавно, при
`prefers-reduced-motion` — без движения.

**Главная кнопка** — «Добавить» на островке: добавить точку и линию — частая работа на встрече (постура аналитика,
`user.md`). Правка записывается по ходу работы. Строка записи — справа в шапке, слотом `status`, и видна везде, где
карту правят: «Записано в …», «Правка записывается» (`saving`) или «Правка не записана» (`error-action`).
Незаписанная правка остаётся на карте с отметкой «Не записано», введённое — в поле у знака; аналитик повторяет запись
или отменяет правку.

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
- **`error-action` — ошибки записи.** Две — у знака: кабинет не записал правку — причина, «Повторить» и «Отменить
  правку»; правка столкнулась с другой — выбор одной из двух (блок `stolknovenie-pravok`). В дельте они стоят рядом, на
  экране — та, что случилась. Третья — на холсте новой карты, начатой из точки другой карты: карта записана, а связь
  точки с ней (вторая запись — правка карты точки) не прошла; уведомление называет точку и держит «Повторить».
- **`offline` — без связи карта только для чтения.** Группы правки на островке и строки записи нет. Полоса под шапкой
  говорит, что правки не записываются, что видно — карта на время последнего обновления — и что введённое не пропадёт.
  Правки без связи не копятся и сами не уходят: открытое поле у знака хранит введённое, у знака — отметка
  «Не записано», а запись повторяет аналитик, когда связь вернётся (канон слоёв методов §4, «Версия»; голос продукта,
  принцип «О записи — ровно то, что есть»).
- **`read-only` — карта устойчивая или её проект в архиве**, на экране — одно из двух сообщений. У устойчивой карты не
  правят знаки и паспорт, а комментарии, ответы на находки и снятие меток остаются: в журнал правок они не идут и
  версию не двигают (канон общего контекста). В проекте из архива только читают.
- **`stale` — три причины.** Кабинет перестал получать правки агента — с какого времени, и «Повторить». Или файлы
  карты в стратегии изменили в обход кабинета: перед работой он сверяет их с тем, что записал последним (форма
  `РИ-15.Р2`), и ведёт к листу версии, где разница и выбор — перенести из файлов или перезаписать файлы. Или папка
  проекта на этом устройстве закрыта для записи: правки ложатся в базу и ждут в кабинете, файлы отстают и догоняют
  сами, когда запись откроют, — сообщение над холстом правку не останавливает. Карту правят и дальше: запись несёт
  версию, на которой аналитик видел карту, поэтому молча ничего не затирается (канон общего контекста, «Версия»).
- **`archived-deleted`** — карта в архиве: кто и когда её удалил, «Вернуть из архива» и путь к картам проекта.
- **`success`** — уведомления «Элемент удалён» и «Оставлена действующая, пришедшая отклонена». У обоих «Отменить», и
  живут они до закрытия; та же отмена всегда есть на островке — «Отменить» и Ctrl+Z (реестр противоречий ux, № 11,
  № 12).

```yaml
slot-fills:
  status:
    - text:karta.holst.written.status
  canvas:
    - block:karta-processa
    - layout:layer:
        - layout:row justify=center align=center gap=sm:
            - block:pravka-karty
            - ui:Toolbar:
                - ui:IconButton:
                    - icon:messages
                    - text:karta.holst.comments-open.tooltip
                - ui:IconButton:
                    - icon:alert-triangle
                    - text:karta.holst.findings-open.tooltip
                - ui:IconButton:
                    - icon:info-circle
                    - text:karta.holst.summary-open.tooltip
                - ui:IconButton:
                    - icon:list-details
                    - text:karta.holst.legend-open.tooltip
            - block:dvizhenie-po-karte
  panel:
    - layout:stack gap=md:
        - block:nakhodki-i-probely
        - block:otvet-na-nakhodku
  overlay: —

states:
  loading-initial:
    status: —
    canvas:
      - layout:stack gap=md:
          - text:karta.holst.loading.title
          - ui:Skeleton:
              - text:karta.holst.loading-initial.status
    panel: —
  error-load:
    status: —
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
    status: —
    canvas:
      - layout:stack align=center gap=md:
          - text:karta.holst.not-found.title
          - text:karta.holst.not-found.body
          - ui:Link:
              - text:karta.holst.not-found-to-maps.link
    panel: —
  archived-deleted:
    status: —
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
          - ui:EmptyState:
              - text:karta.holst.empty-first-run.empty
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  partial-few: 'не применимо: карта из одной-трёх точек лежит на том же полотне — раскладка от числа знаков не меняется, а пустые столбцы под знаки не резервируются'
  empty-filtered: 'не применимо: у списков холста — комментариев карты, находок и серых зон — нет поиска и отбора; поиск по карте — свой вид панели, его «ничего не нашлось» — отказ истории РИ-6 в блоке dvizhenie-po-karte'
  overflow-many: 'не применимо: большая карта — то же полотно, оно прокручивается и масштабируется в своём окне, а списки комментариев, находок и серых зон прокручиваются в панели, число записей — в их заголовках; сколько точек и дорожек бывает на карте, — открытый пробел карты interface (bolshaya-karta)'
  loading-refresh:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Spinner:
              - text:karta.holst.loading-refresh.status
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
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
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  saving:
    status:
      - ui:Spinner:
          - text:karta.holst.writing.status
  error-action:
    status:
      - text:karta.holst.not-written.status
    canvas:
      - ui:Alert:
          - text:proekty.karty-proekta.relation-failed.inline-message
          - ui:Button level=secondary:
              - text:proekty.karty-proekta.relation-retry.action
      - block:karta-processa
      - layout:layer:
          - layout:layer:
              - ui:Alert:
                  - text:karta.holst.error-action.inline-message
                  - layout:row gap=sm:
                      - ui:Button level=secondary:
                          - text:karta.holst.write-retry.action
                      - ui:Button level=tertiary action=undo:
                          - text:karta.holst.write-undo.action
              - block:stolknovenie-pravok
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  offline:
    status: —
    canvas:
      - ui:Alert:
          - text:karta.holst.offline.inline-message
          - text:karta.holst.offline-view.inline-message
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  stale:
    canvas:
      - ui:Banner:
          - text:karta.holst.stale.banner
          - ui:Button level=tertiary:
              - text:karta.holst.stale-retry.action
      - ui:Alert:
          - text:karta.holst.files-changed.inline-message
          - ui:Link action=open:
              - text:karta.holst.files-changed-version.link
      - ui:Alert:
          - text:karta.holst.read-only-folder.inline-message
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  locked:
    canvas:
      - block:karta-processa
      - layout:layer:
          - layout:layer:
              - ui:Alert:
                  - text:karta.holst.locked.inline-message
                  - ui:Link action=open:
                      - text:karta.holst.locked-open.link
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  read-only:
    status: —
    canvas:
      - ui:Alert:
          - text:karta.holst.read-only-stable.inline-message
          - ui:Link action=open:
              - text:karta.holst.read-only-version.link
      - ui:Alert:
          - text:karta.holst.read-only-archived.inline-message
      - block:karta-processa
      - layout:layer:
          - layout:row justify=center align=center gap=sm:
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  success:
    canvas:
      - block:karta-processa
      - layout:layer:
          - ui:Toast:
              - text:karta.holst.element-removed.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.holst.element-removed-undo.action
          - ui:Toast:
              - text:karta.holst.collision-kept.toast
              - ui:Button level=tertiary action=undo:
                  - text:karta.holst.collision-kept-undo.action
          - layout:row justify=center align=center gap=sm:
              - block:pravka-karty
              - ui:Toolbar:
                  - ui:IconButton:
                      - icon:messages
                      - text:karta.holst.comments-open.tooltip
                  - ui:IconButton:
                      - icon:alert-triangle
                      - text:karta.holst.findings-open.tooltip
                  - ui:IconButton:
                      - icon:info-circle
                      - text:karta.holst.summary-open.tooltip
                  - ui:IconButton:
                      - icon:list-details
                      - text:karta.holst.legend-open.tooltip
              - block:dvizhenie-po-karte
  no-permission: 'не применимо: пользователь кабинета один, права полные, ролей нет (vision, Constraints; форма РИ-7.Р4)'
```

## Доступность

- Полотно — одна остановка Tab, между знаками ходят стрелками; клавиатурный контракт полотна и знаков — расширения
  `MapCanvas` и `Map*` карты решений ДС (`design/system.yaml`).
- Знаки на карте не перетаскивают: перетаскивание мышью двигает полотно. Вид сдвигают и одним указателем — полосами
  прокрутки окна полотна; с клавиатуры — Shift+стрелки (WCAG 2.5.7). Масштаб — Ctrl и колесо, щипок тачпада и клавиши
  «+» и «−»; «Вся карта» — кнопкой на островке и клавишей 0, не крупнее 100 %.
- Переносят и соединяют кликами и клавишами, без перетаскивания (ДС, `MapPoint`): у выбранного знака — «Удалить» и
  «Ещё» с «Соединить» и «Перенести», то же меню открывают правая кнопка и Shift+F10. Место переноса — дорожку и
  столбец — и второй узел линии выбирают нажатием или стрелками и Enter.
- Порядок табуляции: шапка кабинета → левая панель → полотно → островок → панель справа. Открытие элемента переводит
  фокус в его панель, закрытие возвращает фокус на знак.
- Esc — один шаг на нажатие, изнутри наружу: меню, карточка знака, режим правки, поле, строка списка, список, панель,
  выбор (конвенция `map.md`).
- Знак в фокусе и поле у него не уходят под панели и уведомления: вид сдвигается, чтобы их было видно (WCAG 2.4.11).
- Строка записи и уведомления объявляются вежливо (`role="status"`), чтобы на встрече не перебивать аналитика. Ошибка
  записи объявляется сразу (`role="alert"`).
