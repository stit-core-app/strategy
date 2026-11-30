---
slug: dvizhenie-po-karte
name: 'Движение по карте'
description: 'Панель инструментов вида карты: уровень подробностей, масштаб, вся карта и переход к точке по номеру'
ui-group: dvizhenie-po-karte
ui-blocks:
  - masshtab-vybor
  - tochka-po-nomeru-vvod
  - vsya-karta-komanda
  - podrobnosti-pod-tochkoj-info
data:
  map: data:karta
  point: data:tochka
source: screen
used-by-screens: [holst, element, spisok-pravok]
status: draft
---

# dvizhenie-po-karte

Панель инструментов вида плавает внизу по центру окна полотна и его не сжимает; на `xs` она встаёт над окном
полотна в поток (каркас `polotno`). Переключатель «Общий вид» и «Подробности» — выбор
уровня (форма `РИ-6.Р2`): на общем виде — скелет из дорожек, точек и линий, в подробностях — ещё подписи и блоки под
точками (карточка ДС `MapScale`). Он же показывает, какой уровень на экране сейчас: сменили масштаб колесом или
кнопкой — переключатель сменился сам. «Подробности» приближают вид к выбранному знаку, а без выбора — к центру
экрана. На общем виде подсказка говорит, где искать блоки под точками.

«Отдалить» и «Приблизить» меняют масштаб шагом, между ними — его значение. «Вся карта» вписывает карту в окно, и
легенда с именами дорожек остаются видны (блок `karta-processa`). Поле «К точке» с кнопкой «Перейти» ведёт к точке по
номеру (форма `РИ-6.Р3`). Колесо, щипок и перетаскивание двигают вид напрямую. Без жестов — та же работа: одним
указателем вид сдвигают полосы прокрутки окна полотна, а масштаб меняют кнопки панели; с клавиатуры — Shift+стрелки и
«+», «−», 0 на полотне (WCAG 2.5.7).

Точки с введённым номером нет — вид карты прежний, а под полем причина: это отказ `not-found` истории `РИ-6`. Номер
вводят, чтобы перейти, атрибуты объекта он не меняет, поэтому контракта формы у блока нет.

```yaml
tree:
  block-body:
    - ui:Toolbar:
        - ui:SegmentedControl:
            - ui:SegmentedControl.Item:
                - text:karta.dvizhenie-po-karte.overview.tab
            - ui:SegmentedControl.Item:
                - text:karta.dvizhenie-po-karte.details.tab
        - ui:IconButton action=navigate:
            - icon:zoom-out
            - text:karta.dvizhenie-po-karte.zoom-out.tooltip
        - text:karta.dvizhenie-po-karte.scale.status
        - ui:IconButton action=navigate:
            - icon:zoom-in
            - text:karta.dvizhenie-po-karte.zoom-in.tooltip
        - ui:Button level=tertiary action=navigate:
            - icon:maximize
            - text:karta.dvizhenie-po-karte.whole-map.action
        - ui:Field:
            - ui:Field.Label:
                - text:karta.dvizhenie-po-karte.to-point.label
            - ui:TextInput value=data:tochka.number
            - ui:Field.Error:
                - text:karta.dvizhenie-po-karte.to-point.error
        - ui:Button level=tertiary action=navigate:
            - text:karta.dvizhenie-po-karte.to-point.action
        - text:karta.dvizhenie-po-karte.blocks-in-details.hint
```
