---
slug: karta-processa
name: 'Карта процесса'
description: 'Полотно карты со знаками нотации, табличкой и легендой, отметками работы у знаков и открытыми комментариями карты'
ui-group: karta-processa
ui-blocks:
  - karta-celikom-info
  - legenda-info
  - pravka-na-karte-info
  - otkryt-element-komanda
  - otkrytye-kommentarii-spisok
data:
  map: data:karta
  changes: data:pravka
  comments: data:kommentariy
  findings: data:nakhodka
source: screen
collection:
  task: find
  volume: —
  filters: —
  sort: {by: target, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [holst, element, spisok-pravok]
status: draft
---

# karta-processa

Сама карта. В шапке — название процесса, модальность и статус словом, ссылки на неподтверждённые правки и на версию с
выгрузкой. Ниже — полотно `ui:MapCanvas` во всё окно: этапы, дорожки, точки, триггеры, события, линии, серые зоны,
коридоры и блоки под точками с барьерами; в левом нижнем углу карты — табличка и легенда. Любой знак открывается в
панели элемента, экран `element`, нажатием или Enter (`action=open` полотна, форма `РИ-11.Р1`), а табличка — паспортом
карты.

У знаков — отметки работы, они различаются формой и словом:

- **правка агента — «допущение»** (`ChangeMark`, форма `РИ-9.Р1`): видна сразу, а у элемента, который агент удалил, —
  на его прежнем месте, пока правку не разобрали;
- **метка «перепроверить»** (`RecheckMark`) — общий контекст приложений методов (`.claude/rules/method-layers.md`
  §4): то, на что элемент опирается, изменилось. Шага с меткой и её объекта на карте КРИ и в глоссарии нет, поэтому
  отметка стоит без привязки к данным — долг в заметке экранов;
- **открытый комментарий** (`CommentMark`) и **находка проверки** (`FindingMark`, форма `РИ-14.Р2`);
- **«не сохранено»** (`PendingMark`) — правка, которую кабинет ещё не сохранил: сценарий «Править карту руками»
  требует, чтобы она была видна.

Открытые комментарии карты — свои и вопросы агента (форма `РИ-21.Р4`) — списком в боковой дорожке блока. Она плавает у
края полотна и свёрнута до счётчика, пока её не раскроет человек; по строке открывается элемент. В поповер список не
поставить: после встречи он длинный, а поповеры не прокручивают (ux 04/07 §4.2). Коллекция блока — эти комментарии,
порядок — по элементам карты. Источник данных общий с экраном: загрузку, ошибку и пустую карту описывают экраны
полотна — `holst`, `element` и `spisok-pravok`.

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=md:
        - layout:row align=center gap=sm:
            - text:karta.karta-processa.title.title
            - data:karta.modality
            - ui:Badge value=data:karta.status
        - layout:row align=center gap=sm:
            - ui:Link:
                - text:karta.karta-processa.changes.link
            - ui:Link:
                - text:karta.karta-processa.version.link
  block-aside:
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
        - ui:MapCanvas.ChangeMark value=data:pravka
        - ui:MapCanvas.RecheckMark
        - ui:MapCanvas.CommentMark value=data:kommentariy
        - ui:MapCanvas.FindingMark value=data:nakhodka
        - ui:MapCanvas.PendingMark
```
