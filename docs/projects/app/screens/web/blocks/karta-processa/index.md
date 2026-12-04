---
slug: karta-processa
name: 'Карта процесса'
description: 'Полотно со знаками нотации, каналами под именем точки, табличкой и отметками работы у знаков; описание, открытые комментарии и легенда карты — виды панели справа'
ui-group: karta-processa
ui-blocks:
  - karta-celikom-info
  - legenda-info
  - pravka-na-karte-info
  - otkryt-element-komanda
  - otkrytye-kommentarii-spisok
  - opisanie-karty-info
data:
  map: data:karta
  changes: data:pravka
  comments: data:kommentariy
  findings: data:nakhodka
  marks: data:metka
  legend: data:legenda
source: screen
collection:
  task: find
  volume: —
  filters: —
  sort: {by: target, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [holst, element]
status: draft
---

# karta-processa

Сама карта. Над полотном ничего нет: имя и статус карты — в переключателе карты в шапке (каркас `polotno`). Полотно
`ui:MapCanvas` занимает окно до низа: этапы, дорожки, точки, триггеры, события, линии, серые зоны, коридоры и блоки под
точками с барьерами, а у левого нижнего угла самой карты — табличка с описанием карты и справа от неё легенда, в обоих
видах. Любой знак открывается в панели элемента, экран `element`, нажатием или Enter (`action=open` полотна, форма
`РИ-11.Р1`), а табличка — паспортом карты. Перетаскивание мышью с любого места окна двигает полотно, знаки на карте не
перетаскивают: переносят и соединяют их кликами и клавишами (блок `pravka-karty`). Окно полотна прокручивается и
полосами прокрутки по обеим осям — вид сдвигают одним указателем.

Колонка имён дорожек и ряд этапов — части карты: двигаются и масштабируются вместе с ней и к краю окна не прилипают.
Имя дорожки, ушедшее за край или ставшее мельче читаемого, повторяет ярлычок у левого края видимой части (слово
владельца, 30.11, 21:47: роль видно всегда). Нажатие на имя дорожки или ярлычок открывает дорожку в панели элемента.

**Каналы** (слово владельца; `MapChannel`). Под именем ключевой точки — строка плашек её каналов, в обоих видах:
значок и слово, полное имя — в подсказке плашки; ряды переносятся, видны все каналы. Раздела «Каналы» в блоке под
точкой на карте и в карточке общего вида нет; правят каналы в панели элемента — первой группой блока под точкой (блок
`blok-pod-tochkoj`). Плашки горят только при выборе точки — не при наведении и не в режиме правки — и гаснут вместе с
выбором:

- у выбранной точки — каналы её «Входа» и «Выхода»;
- у соседей по линии от точки A к точке B — каналы передачи: общие у выхода A и входа B, а если общих нет — каналы
  выхода A и входа B, которые есть среди каналов обеих точек (правило передачи — решение сессии КПО);
- горящая плашка ярче рамкой и фоном, вместо значка канала у неё «Вход», «Выход» или оба;
- канала нет в строке точки — временная плашка в конце строки.

Строка плашек скрыта от экранного чтеца: каналы называет описание знака точки — «Каналы: …», а пока точка выбрана или
соседствует с выбранной, ещё «Вход по каналам: …» и «Выход по каналам: …».

**Фильтр по каналам** (слово владельца) — вид, а не правка: узлы с выбранными каналами ярко, остальные бледнее, но не
прячутся; карта не меняется, в журнал правок выбор не идёт. Плашка «Каналы» — значок воронки и слово — стоит справа
сверху в видимой части окна карты, в ряду полосы этапов, левее того, что занимает правый край: открытой правой панели
или язычка спрятанной, с тем же просветом; при выборе рядом со словом — число выбранных. Плашку показываем, только
когда у карты два канала или больше: с одним каналом фильтровать нечего. Плашка открывает окно «Каналы карты»:

- каналы нарисованных узлов — строками с плашкой канала и числом узлов, в порядке списка каналов карты; нажатие на
  строку выбирает канал по «любому» направлению или снимает выбор. У выбранного канала, если доступно больше одного
  направления, под строкой открываются кнопки только доступных направлений — «вход», «выход», «любое»; недоступные
  направления не показываем;
- выбранное — плашками с крестиком вверху окна, «Сбросить» снимает весь выбор; выбора нет — на месте плашек подсказка,
  как выбрать;
- внизу — строка состояния для глаз и экранного чтеца: сколько узлов прошло из скольких или что ни один не подходит.

Узел проходит, если у него есть выбранный канал в выбранном направлении: вход — во «Входе», выход — в «Выходе», любое —
там или среди каналов узла; выбрано несколько — хватит одного. Не прошедшее бледнеет до 15 % непрозрачности — узел,
его отметки и подписи линий: прошедшее читается чисто, остальное только угадывается. Линии с прошедшим концом
остаются в полную силу. Выбранный знак ярок всегда, в режимах правки фильтр не
действует. Выбор у каждой карты свой и живёт, пока открыта вкладка браузера: подробности, масштаб и перезагрузка его не
сбрасывают. Печать и выгрузка — без фильтра. Плашка — кнопка: Enter и пробел открывают окно, фокус — на первую
доступную кнопку; Esc закрывает окно и возвращает фокус на плашку, выбор знака остаётся; клик мимо и уход фокуса тоже
закрывают окно.

Номеров точек и кодов событий и триггеров на карте нет: точку обсуждают по имени (слово владельца). Номер и код —
устойчивый id в данных, в адресе элемента (`#point=N`) и у агента. Имя знака для экранного чтеца —
`karta.karta-processa.node.aria`: вид и имя; знак в коде находят по data-атрибуту его адреса.

**Табличка и легенда на холсте.** Под последней дорожкой, от левого края карты, стоит табличка: имя процесса, цель
картирования, модальность, граница «начало → конец» и ссылка «Версия карты» (`karta.karta-processa.purpose.label`,
`modality.label`, `boundary.label`, `version.link`). Справа от неё — легенда: заголовок
`karta.karta-processa.legend.section-title` и стандартные знаки, которые есть на этой карте, со своими знаками карты,
теми же строками, что вид «Легенда» панели справа, в четыре колонки «знак — смысл»: так табличка с легендой невысокая.
Обе — часть листа (MapLegend): масштабируются с картой, кегль — печатный `0,9 d`, вдвое крупнее подписей блока; рамки
нет, строки делит тихая линия. Ширина — по содержимому, но не шире трети карты. Видны в обоих видах: общий вид сжимает
карту, а табличку и легенду оставляет под последней дорожкой. Нажатие на табличку открывает «Описание карты» видом
панели справа, на легенду — вид «Легенда» с «Клавишами»; кнопки на островке остаются.

**Общий вид** — карта без подробностей: кнопка «Подробности» на островке отжата, или Ctrl+Q и Alt+Q (блок
`dvizhenie-po-karte`). Остаются имена знаков, плашки каналов, дорожки, этапы, названия зон, подписи линий и
отметки у знаков; уходят уточнения, блоки под точками и тексты зон. Знаки, шрифты и их размеры те же, меняются
расстояния — высота дорожек и рядов и шаг столбцов; порядок дорожек и точек прежний, а точки, стоявшие на одной
вертикали, на ней и остаются. Карта сжимается одним плавным движением за 280 мс, при сокращённом движении — сразу:

- имя точки — тем же кеглем, в столбце шириной 4,8 d, до трёх строк; плашки каналов — под ним той же ширины;
- дорожка растёт на (рядов − 1) × 0,84 d по самой высокой строке плашек в ней, нижние дорожки сдвигаются; у точки без
  своих каналов, у которой есть канал входа или выхода, дорожка заранее держит место под ряд временной плашки —
  0,87 d, поэтому при выборе карта не прыгает;
- после сжатия в видимой части помещаются шесть дорожек, а у карты, где их меньше, — по высоте самой высокой (слово
  владельца, 30.11, 22:21); масштаб уменьшается ровно для этого, но имена не мельче 10 px — тогда видно не меньше
  четырёх дорожек. Вернули подробности — вернулись прежние масштаб и сдвиг;
- смена вида держит на месте знак, на который смотрят: выбранный, если он стоит в средней половине видимой части
  по ширине и по высоте, иначе — ближайший к её середине. Выбранный знак у края видимой части вид не держит;
- наведение или фокус на знаке показывают рядом карточку: заголовок — имя, ниже то, что было под знаком, теми же
  разделами — «Вход», «Действия», «Выход» и другими, с теми же номерами у «Действий», — а каналы в ней плашками
  полными именами, без раздела «Каналы». Карточка стоит, пока указатель на знаке, на его подписи или на самой
  карточке: на карточку указатель переводят, чтобы дочитать и прокрутить её. По пути от знака к карточке она не гаснет
  и не сменяется карточкой соседнего знака, даже если указатель прошёл над ним. Гаснет, когда указатель ушёл и со
  знака, и с карточки и не вернулся за 400 мс. Esc закрывает карточку, нажатие на знак открывает панель элемента.

**Первый вид.** Каждый вход на карту — из карт проекта, переключателем карты в шапке, по
ссылке или после перезагрузки страницы — открывает её общим видом: «Подробности» отжаты. Видно начало карты: у
левого края видимой части — колонка имён дорожек, сверху — ряд этапов и первая дорожка, над ними — подсказка у
начала карты, поле 24. Масштаб — по правилу общего вида от 75 %: не крупнее, а мельче ровно настолько, чтобы
поместились шесть дорожек с первой, и не мельче, чем держит имена в 10 px. Первое включение подробностей после входа
ставит 75 % и держит знак по правилу смены вида. Вход по адресу знака (`#point=N`) — тот же общий вид, а вид встаёт к
выбранному знаку (экран `element`).

**Подсказка у начала карты** — три короткие строки над началом карты, у первой дорожки: что даёт
наведение на точку (`karta.karta-processa.start-hint-point.hint`) и на линию
(`karta.karta-processa.start-hint-line.hint`) и клавиша подробностей (`karta.karta-processa.start-hint-key.hint`). Она —
часть листа, а не окно поверх карты (форма `РИ-5.Р3`): стоит в поле над левым верхним углом карты — нижний край в 12 над
картой, левый по краю колонки дорожек — и ездит с картой при прокрутке и масштабе, а размер у неё — интерфейса, как у
карточки. Знаков и подписей она не закрывает, фокус и Esc не забирает; первый вид оставляет над картой место под неё.
Закрывает её только крестик (`karta.karta-processa.start-hint-close.tooltip`): карта при этом не двигается, а закрытая
подсказка в этом браузере больше не показывается. На карте без знаков подсказки нет. Экранный чтец читает её заметкой
(`role="note"`) с тем же текстом.

**Виды панели справа**, которые даёт карта, — описание, открытые комментарии и легенда. На полотне их сначала нет:
каждый открывает своя кнопка на островке, закрывают та же кнопка, «Скрыть панель» и Esc, на экране — один вид за раз
(слово владельца: всё, что открывается с островка, — справа, без окон и поповеров над картой):

- **описание карты** — краткая сводка паспорта (форма `РИ-5.Р6`): строка версии — «Текущая — черновик» или «Текущая —
  устойчивая», «Другие версии» и ссылка «Версия карты», — ниже цель картирования, модальность и граница. Рядом с именем
  карты статуса нет. Полный паспорт остаётся табличкой на карте, нотацией автора. Пусто в поле паспорта — «Не указано»
  (конвенция `map.md`);
- **открытые комментарии карты**, свои и вопросы агента (форма `РИ-21.Р4`): разделы «Открытые» и «Решённые», список
  прокручивается в панели, по строке открывается элемент. Коллекция блока — эти комментарии, порядок — по элементам
  карты;
- **легенда** — знаки этой карты в размере интерфейса при любом масштабе (формы `РИ-7.Р1`, `РИ-7.Р2`), группами: узлы,
  каналы, линии, зоны и свои знаки (поле карты «Свои знаки»); у строки — образец и смысл, подсказка — та же, что у
  знака. Группа «Каналы» — образцы плашек: канал точки, горящие «вход», «выход», «вход и выход» и временная плашка.
  Под легендой — раздел «Клавиши»: клавиши холста, только те, что есть в кабинете, парами «клавиши — что делают».

Число неразобранного — правок агента без ответа, находок и серых зон — на кнопке «Что разобрать» островка.

У знаков — отметки работы. Их видно словом и формой, а в описании знака они повторены для экранного чтеца:

- **«Правка агента»** (`ChangeMark`) — правка агента, на которую ещё нет ответа, то есть допущение (форма `РИ-9.Р1`).
  У элемента, который агент удалил, отметка стоит на его прежнем месте, пока на правку нет ответа;
- **«Перепроверить»** (`RecheckMark`) — метка общего контекста приложений методов (`.claude/rules/method-layers.md`
  §4): то, на что элемент опирается, изменилось. Что изменилось и что проверить, кто и когда поставил метку, видно в
  панели элемента, там же её снимают («Снять метку»);
- **открытый комментарий** (`CommentMark`) — иконка и число, **находка проверки** (`FindingMark`, форма `РИ-14.Р2`) —
  иконка и слово тяжести;
- **«Не записано»** (`PendingMark`) — правка, которую кабинет не записал: введённое не пропало, запись повторяет
  аналитик (сценарий «Править карту руками»).

Источник данных общий с экраном: загрузку, ошибку и пустую карту описывают экраны полотна — `holst` и `element`.

```yaml
tree:
  block-body:
    - text:karta.karta-processa.title.title
    - ui:MapCanvas value=data:karta action=open:
        - ui:MapCanvas.Viewport
        - ui:MapStage
        - ui:MapLane
        - ui:MapPoint:
            - text:karta.karta-processa.node.aria
            - ui:MapChannel:
                - text:karta.karta-processa.node-channels.aria
                - text:karta.karta-processa.node-channels-in.aria
                - text:karta.karta-processa.node-channels-out.aria
                - ui:MapChannel.Chip:
                    - ui:MapChannel.Icon
                    - ui:MapChannel.Word value=data:tochka.channels
                    - text:karta.karta-processa.node-channel.tooltip
                - ui:MapChannel.Chip:
                    - ui:MapChannel.Io
                    - ui:MapChannel.Word value=data:tochka.channels
                    - text:karta.karta-processa.node-channel-in.tooltip
                    - text:karta.karta-processa.node-channel-out.tooltip
                - ui:MapChannel.Temp
        - ui:MapTrigger:
            - text:karta.karta-processa.node.aria
        - ui:MapEvent:
            - text:karta.karta-processa.node.aria
        - ui:MapLink
        - ui:MapZone
        - ui:MapCorridor
        - ui:MapBlock:
            - ui:MapBarrier
        - ui:MapLegend
        - ui:MapCanvas.ChangeMark value=data:pravka:
            - text:karta.karta-processa.change-mark.badge
        - ui:MapCanvas.RecheckMark value=data:metka:
            - text:karta.karta-processa.recheck-mark.badge
        - ui:MapCanvas.CommentMark value=data:kommentariy
        - ui:MapCanvas.FindingMark value=data:nakhodka
        - ui:MapCanvas.PendingMark:
            - text:karta.karta-processa.pending-mark.badge
        - ui:MapCanvas.StartHint:
            - text:karta.karta-processa.start-hint-point.hint
            - text:karta.karta-processa.start-hint-line.hint
            - text:karta.karta-processa.start-hint-key.hint
            - ui:IconButton:
                - icon:x
                - text:karta.karta-processa.start-hint-close.tooltip
    - ui:Popover:
        - ui:Popover.Trigger:
            - ui:Tooltip:
                - ui:Tooltip.Trigger:
                    - ui:Button level=secondary:
                        - icon:filter
                        - text:karta.karta-processa.channel-filter.action
                    - text:karta.karta-processa.channel-filter.aria
                    - text:karta.karta-processa.channel-filter-on.aria
                - ui:Tooltip.Content:
                    - text:karta.karta-processa.channel-filter.tooltip
        - ui:Popover.Content:
            - layout:stack gap=sm:
                - layout:row justify=between align=center gap=sm:
                    - text:karta.karta-processa.channel-filter.section-title
                    - ui:Button level=tertiary:
                        - text:karta.karta-processa.channel-filter-reset.action
                - layout:row wrap=true align=center gap=xs:
                    - text:karta.karta-processa.channel-filter-chosen.aria
                    - ui:MapChannel:
                        - ui:MapChannel.Chip:
                            - ui:MapChannel.Io
                            - ui:MapChannel.Word value=data:kanal.name
                            - ui:IconButton:
                                - icon:x
                                - text:karta.karta-processa.channel-filter-remove.aria
                - text:karta.karta-processa.channel-filter-empty.hint
                - ui:List items=data:kanal:
                    - ui:List.Item:
                        - ui:MapChannel:
                            - ui:MapChannel.Chip:
                                - ui:MapChannel.Icon
                                - ui:MapChannel.Word value=data:kanal.name
                        - layout:row gap=xs:
                            - ui:Tooltip:
                                - ui:Tooltip.Trigger:
                                    - ui:Chip:
                                        - text:karta.karta-processa.channel-filter-in.label
                                    - text:karta.karta-processa.channel-filter-in.aria
                                - ui:Tooltip.Content:
                                    - text:karta.karta-processa.channel-filter-in.tooltip
                            - ui:Tooltip:
                                - ui:Tooltip.Trigger:
                                    - ui:Chip:
                                        - text:karta.karta-processa.channel-filter-out.label
                                    - text:karta.karta-processa.channel-filter-out.aria
                                - ui:Tooltip.Content:
                                    - text:karta.karta-processa.channel-filter-out.tooltip
                            - ui:Tooltip:
                                - ui:Tooltip.Trigger:
                                    - ui:Chip:
                                        - text:karta.karta-processa.channel-filter-any.label
                                    - text:karta.karta-processa.channel-filter-any.aria
                                - ui:Tooltip.Content:
                                    - text:karta.karta-processa.channel-filter-any.tooltip
                - text:karta.karta-processa.channel-filter-shown.status
                - text:karta.karta-processa.channel-filter-none.status
  block-aside:
    - layout:stack gap=md:
        - layout:row align=center gap=sm:
            - text:karta.opisanie-karty.version.label
            - text:karta.opisanie-karty.version-current.caption
            - ui:Button level=tertiary:
                - text:karta.opisanie-karty.versions.action
            - ui:Link action=open:
                - text:karta.karta-processa.version.link
        - ui:DescriptionList:
            - ui:DescriptionList.Term:
                - text:karta.karta-processa.purpose.label
            - ui:DescriptionList.Details value=data:karta.purpose
            - ui:DescriptionList.Term:
                - text:karta.karta-processa.modality.label
            - ui:DescriptionList.Details value=data:karta.modality
            - ui:DescriptionList.Term:
                - text:karta.karta-processa.boundary.label
            - ui:DescriptionList.Details:
                - data:karta.boundary-start
                - data:karta.boundary-end
    - layout:stack gap=sm:
        - text:karta.kommentarii-karty.title.section-title
        - ui:Accordion:
            - ui:Accordion.Item:
                - ui:Accordion.Trigger:
                    - text:karta.kommentarii-karty.open.section-title
                - ui:Accordion.Content:
                    - ui:List items=data:kommentariy:
                        - ui:List.Item:
                            - data:kommentariy.target
                            - data:kommentariy.text
                            - data:kommentariy.author
                            - text:karta.kommentarii-karty.replies.caption
            - ui:Accordion.Item:
                - ui:Accordion.Trigger:
                    - text:karta.kommentarii-karty.done.section-title
                - ui:Accordion.Content:
                    - ui:List items=data:kommentariy:
                        - ui:List.Item:
                            - data:kommentariy.target
                            - data:kommentariy.text
                            - data:kommentariy.author
    - ui:MapCanvas.Legend:
        - text:karta.karta-processa.legend.section-title
        - ui:MapLegend:
            - ui:MapLegend.Group items=data:legenda:
                - ui:MapLegend.Sign
                - ui:MapLegend.Meaning
            - ui:MapLegend.Group:
                - ui:MapLegend.Channel:
                    - text:karta.karta-processa.legend-channel.label
                    - text:karta.karta-processa.legend-channel.tooltip
                - ui:MapLegend.Channel:
                    - text:karta.karta-processa.legend-channel-dir.label
                    - text:karta.karta-processa.legend-channel-dir.tooltip
                - ui:MapLegend.Channel:
                    - text:karta.karta-processa.legend-channel-in.label
                    - text:karta.karta-processa.legend-channel-lit.tooltip
                - ui:MapLegend.Channel:
                    - text:karta.karta-processa.legend-channel-out.label
                    - text:karta.karta-processa.legend-channel-lit.tooltip
                - ui:MapLegend.Channel:
                    - text:karta.karta-processa.legend-channel-both.label
                    - text:karta.karta-processa.legend-channel-lit.tooltip
                - ui:MapLegend.Channel:
                    - text:karta.karta-processa.legend-channel-tmp.label
                    - text:karta.karta-processa.legend-channel-lit.tooltip
            - ui:MapLegend.Keys:
                - text:karta.karta-processa.legend-keys.section-title
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-arrows.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-arrows.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-enter.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-enter.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-menu.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-menu.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-delete.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-delete.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-undo.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-undo.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-esc.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-esc.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-details.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-details.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-search.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-search.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-zoom.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-zoom.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-island.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-island.caption
                - ui:MapLegend.Key:
                    - text:karta.karta-processa.legend-key-lists.label
                - ui:MapLegend.KeyAction:
                    - text:karta.karta-processa.legend-key-lists.caption
```
