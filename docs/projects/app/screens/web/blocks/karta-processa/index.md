---
slug: karta-processa
name: 'Карта процесса'
description: 'Описание карты над ней, полотно со знаками нотации, табличкой и легендой, отметками работы у знаков и открытыми комментариями карты'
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

Сама карта. Над ней — **описание карты** (форма `РИ-5.Р6`): в первой строке название процесса, статус словом и ссылка
«Версия карты», под ней — цель картирования, модальность и граница: с чего процесс начинается и чем кончается.
Описание — краткая сводка паспорта: полный паспорт остаётся табличкой у левого нижнего угла самой карты, нотацией
автора. Описание сворачивается до одной строки — названия и статуса — и убирается совсем; убранное возвращает кнопка
«Показать описание карты» у левого верхнего угла окна полотна. Свёрнуто, убрано или открыто — помнит браузер (раздел
«Переход» `map.md`), по умолчанию описание открыто. Пусто в поле паспорта — «Не указано» (конвенция `map.md`).

Под описанием — открытые комментарии карты, свои и вопросы агента (форма `РИ-21.Р4`): раздел свёрнут до счётчика,
пока его не раскроет человек, а раскрытый идёт в поток между описанием и окном полотна, со своей прокруткой. Так он
ничего не закрывает, а длинный список после встречи прокручивается (поповер прокручиваться не должен, ux 04/07 §4.2).
По строке открывается элемент. Коллекция блока — эти комментарии, порядок — по элементам карты. Число неразобранных
правок карты — счётчик пункта «Правки» левой панели.

Ниже — полотно `ui:MapCanvas` до низа окна: этапы, дорожки, точки, триггеры, события, линии, серые зоны, коридоры и
блоки под точками с барьерами, а у левого нижнего угла самой карты — табличка с паспортом. Любой знак открывается в
панели элемента, экран `element`, нажатием или Enter (`action=open` полотна, форма `РИ-11.Р1`), а табличка — паспортом
карты. Окно полотна прокручивается полосами прокрутки по обеим осям: вид сдвигают и одним указателем, без
перетаскивания.

**Легенда и имена дорожек видны при любом масштабе** (формы `РИ-7.Р1`, `РИ-7.Р2`). Легенда — в левом нижнем углу окна
полотна, а не только у самой карты: знаки этой карты и их смысл в размере интерфейса, и на общем виде, и вблизи
любого участка; свои знаки карты (поле карты «Свои знаки») стоят в ней после стандартных. Она свёртывается до кнопки
«Легенда» и разворачивается ею же. Имена и пиктограммы дорожек стоят в
колонке заголовков у левого края окна, тоже в размере интерфейса: на общем виде карты в окне 1280 и 1440 масштаб ниже
порога, с которого рисуются подписи знаков, а имя дорожки видно (`DESIGN.md`, «Два масштаба»).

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
  block-header:
    - layout:stack gap=xs:
        - layout:row justify=between align=center gap=md:
            - layout:row align=center gap=sm:
                - text:karta.karta-processa.title.title
                - ui:Badge value=data:karta.status
            - layout:row align=center gap=xs:
                - ui:Link action=open:
                    - text:karta.karta-processa.version.link
                - ui:IconButton:
                    - icon:chevron-up
                    - text:karta.karta-processa.summary-toggle.tooltip
                - ui:IconButton:
                    - icon:x
                    - text:karta.karta-processa.summary-hide.tooltip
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
        - ui:Accordion:
            - ui:Accordion.Item:
                - ui:Accordion.Trigger:
                    - text:karta.karta-processa.open-comments.section-title
                - ui:Accordion.Content:
                    - ui:ScrollArea:
                        - ui:List items=data:kommentariy:
                            - ui:List.Item:
                                - data:kommentariy.target
                                - data:kommentariy.text
                                - data:kommentariy.author
  block-body:
    - ui:IconButton:
        - icon:info-circle
        - text:karta.karta-processa.summary-show.tooltip
    - ui:MapCanvas value=data:karta action=open:
        - ui:MapCanvas.Viewport
        - ui:MapStage
        - ui:MapLane
        - ui:MapPoint
        - ui:MapTrigger
        - ui:MapEvent
        - ui:MapLink
        - ui:MapZone
        - ui:MapCorridor
        - ui:MapBlock:
            - ui:MapBarrier
        - ui:MapLegend
        - ui:MapCanvas.Legend:
            - text:karta.karta-processa.legend.section-title
            - data:legenda
            - ui:IconButton:
                - icon:chevron-down
                - text:karta.karta-processa.legend-toggle.tooltip
        - ui:MapCanvas.ChangeMark value=data:pravka:
            - text:karta.karta-processa.change-mark.badge
        - ui:MapCanvas.RecheckMark value=data:metka:
            - text:karta.karta-processa.recheck-mark.badge
        - ui:MapCanvas.CommentMark value=data:kommentariy
        - ui:MapCanvas.FindingMark value=data:nakhodka
        - ui:MapCanvas.PendingMark:
            - text:karta.karta-processa.pending-mark.badge
```
