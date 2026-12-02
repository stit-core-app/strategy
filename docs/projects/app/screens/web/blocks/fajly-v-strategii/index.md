---
slug: fajly-v-strategii
name: 'Файлы карты в стратегии'
description: 'Проводник файлов открытой карты: папки и файлы деревом в узкой колонке, справа просмотр выбранного файла, что это, где лежит и кто его пишет'
ui-group: fajly-v-strategii
ui-blocks:
  - fajly-karty-spisok
  - fajl-prosmotr-info
  - put-fajla-komanda
data:
  file: data:fajl-karty
  map: data:karta
source: screen
collection:
  task: find
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [fajly-karty]
status: draft
---

# fajly-v-strategii

Проводник файлов открытой карты в стратегии заказчика (история `РИ-34`), как на досках `Fajly-*`. Слева — узкая
колонка: папки и файлы одним деревом, файлы под своей папкой (форма `РИ-34.Р1`). Справа — просмотр выбранного файла и
сведения о нём (форма `РИ-34.Р2`). Файлы стратегии здесь только читают: их пишут кабинет и агент.

**Дерево** — по канону слоя карты: папка «Карта» — `map.yaml`, `map.md`, `map.comments.yaml`, `map.changes.yaml`,
`map.marks.yaml`, `map.findings.yaml` (файла нет, пока ему нечего держать) и вложенная папка «Выгрузки» (блок
`vygruzki-karty`); папка «Подготовка к встрече» — подготовки встреч карты (блок `podgotovki-karty`). Порядок файлов —
как в списке выше. Папку раскрывают и сворачивают; выбранный файл — `color-bg-selected` и полоса у края. Пустая
папка — «Здесь пока нет файлов».

**Просмотр** — заголовок — имя файла. «Как показать файл»: у `map.yaml` — «Карта» (картинка карты) и «Файл» (код), у
`prep.yaml` — «Подготовка» (лист подготовки словами) и «Файл», у `map.md` — «Текст» и «Файл»; у остальных — код
файла. «Открыть крупно» — тот же вид в окне почти во весь экран: у карты масштаб колесом или щипком, двойное нажатие —
вся карта. Ниже — что это за файл, «Где лежит» — путь от корня стратегии и «Скопировать полный путь» (копируется
полный путь; форма `РИ-34.Р3`), «Записан» — когда, «Кто записывает» — кабинет после каждой правки, кабинет вместе с
картой, кабинет после проверки и ваших ответов, агент. Файл не выбран — «Нажмите на файл, и он откроется здесь».

Свои состояния просмотра — у самого просмотра: файл открывается — строка статуса, не открылся — причина и «Повторить»,
дерево и сведения на месте. Скопировали путь — «Скопировано» у кнопки; браузер не дал скопировать — сообщение у кнопки:
выделить полный путь и скопировать самому.

```yaml
tree:
  block-body:
    - layout:row align=start gap=lg:
        - layout:stack gap=2xs:
            - text:fajly.provodnik-karty.tree.aria
            - ui:List items=data:fajl-karty:
                - ui:List.Item:
                    - ui:IconButton:
                        - icon:chevron-down
                        - text:fajly.provodnik-karty.folder-toggle.tooltip
                    - icon:folder
                    - text:fajly.provodnik-karty.folder-map.label
                    - ui:List items=data:fajl-karty:
                        - ui:List.Item:
                            - icon:file
                            - data:fajl-karty.name
            - ui:EmptyState:
                - text:fajly.provodnik-karty.folder-empty.empty
        - layout:stack gap=md:
            - text:fajly.provodnik-karty.preview.aria
            - layout:row justify=between align=center gap=sm:
                - data:fajl-karty.name
                - layout:row align=center gap=xs:
                    - ui:SegmentedControl:
                        - text:fajly.provodnik-karty.view.aria
                        - ui:SegmentedControl.Item:
                            - text:fajly.provodnik-karty.view-look.tab
                        - ui:SegmentedControl.Item:
                            - text:fajly.provodnik-karty.view-file.tab
                    - ui:IconButton:
                        - icon:arrows-maximize
                        - text:fajly.provodnik-karty.big.tooltip
            - data:fajl-karty.about
            - ui:DescriptionList:
                - ui:DescriptionList.Term:
                    - text:fajly.provodnik-karty.place.label
                - ui:DescriptionList.Details:
                    - data:fajl-karty.place
                    - ui:IconButton:
                        - icon:copy
                        - text:fajly.provodnik-karty.copy-path.tooltip
                    - text:fajly.provodnik-karty.copy-path.status
                    - text:fajly.provodnik-karty.copy-path.inline-message
                - ui:DescriptionList.Term:
                    - text:fajly.provodnik-karty.written.label
                - ui:DescriptionList.Details:
                    - data:fajl-karty.written-at
                - ui:DescriptionList.Term:
                    - text:fajly.provodnik-karty.written-by.label
                - ui:DescriptionList.Details:
                    - data:fajl-karty.written-by
            - layout:stack gap=sm:
                - text:fajly.provodnik-karty.map-picture.aria
                - data:fajl-karty
            - ui:EmptyState:
                - text:fajly.provodnik-karty.preview-empty.empty
            - ui:Spinner:
                - text:fajly.provodnik-karty.file-loading.status
            - ui:Alert:
                - text:fajly.provodnik-karty.file-error.inline-message
                - ui:Button level=secondary:
                    - text:fajly.provodnik-karty.file-retry.action
    - ui:Modal:
        - ui:Modal.Header:
            - data:fajl-karty.name
            - ui:IconButton:
                - icon:x
                - text:fajly.provodnik-karty.big-close.tooltip
        - ui:Modal.Body:
            - data:fajl-karty
            - ui:Toolbar:
                - ui:IconButton:
                    - icon:zoom-in
                    - text:fajly.provodnik-karty.zoom.tooltip
                - text:fajly.provodnik-karty.big-map.hint
```
