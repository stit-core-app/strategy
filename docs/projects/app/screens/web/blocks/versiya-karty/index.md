---
slug: versiya-karty
name: 'Версия карты'
description: 'Последняя версия, файлы карты, изменённые в обход кабинета, правки после версии, проверка карты и фиксация версии'
ui-group: versiya-karty
ui-blocks:
  - pravki-posle-versii-info
  - proverki-sloya-info
  - zafiksirovat-komanda
  - chuzhie-izmeneniya-vybor
data:
  map: data:karta
  changes: data:pravka
  findings: data:nakhodka
source: screen
collection:
  task: compare
  volume: —
  filters: —
  sort: {by: n, direction: asc}
  bulk: —
  narrow: —
used-by-screens: [versiya-i-vygruzka]
status: draft
---

# versiya-karty

Фиксация версии карты в стратегии заказчика (история `РИ-15`). Файлы карты в стратегии кабинет пишет после каждой
правки, а фиксация делает из них версию — коммит выгрузки (канон общего контекста, «Выгрузка» и «Версия»). Под
заголовком — когда зафиксирована последняя версия, а у карты, которую ни разу не фиксировали, сказано и это. Дальше по
порядку:

- **Файлы изменили в обход кабинета.** Перед работой кабинет сверяет файлы карты в стратегии с тем, что записал
  последним (форма `РИ-15.Р2`). Разошлись — сообщение говорит об этом, а под ним видна разница: элемент, значение в
  кабинете и в стратегии. Аналитик выбирает: «Перенести из файлов» — разница встаёт в кабинет одной правкой (действие
  `pull`), «Перезаписать файлы» — в файлы встаёт то, что записал кабинет (действие `overwrite`, форма `РИ-15.Р10`).
  Перезапись стирает чужое изменение, поэтому у неё окно подтверждения: что уйдёт и что вернуть можно только из истории
  стратегии. У переноса тоже окно (обратимость `confirm`): перенос — одна правка, допущения файлов остаются допущениями. Пока выбора нет, версию не фиксируют: молча ничего не затирается. Карта, начатая файлами, приходит той
  же разницей целиком. Расхождения нет — нет и этой части;
- **Правки после прошлой версии** — списком со своей прокруткой, число — в заголовке;
- **Проверка карты перед фиксацией** — находками, как во всём кабинете (форма `РИ-15.Р8`). С ошибками проверки версию
  не фиксируют: кнопка недоступна, а причина стоит рядом с ней. Предупреждения и сведения фиксации не мешают (словарь
  действий, `commit`).

«Зафиксировать версию» — с подтверждением (обратимость `confirm`). Неразобранные правки агента фиксации не мешают:
допущения войдут в файлы карты допущениями (форма `РИ-15.Р9`), а столкновения на карту не встанут, пока аналитик не
выберет правку, — об этом говорят строки под кнопкой. Отправка версии дальше — отдельный шаг человека, вне кабинета
(форма `РИ-15.Р8`). Сообщения `ui:Alert` здесь — содержимое листа, а не состояние блока: ход и итог фиксации показывает
экран. В архивном проекте (`read-only` экрана) кнопок фиксации, переноса и перезаписи нет.

```yaml
tree:
  block-header:
    - layout:row justify=between align=start gap=md:
        - layout:stack gap=3xs:
            - text:karta.versiya-karty.title.section-title
            - layout:row align=center gap=xs:
                - text:karta.versiya-karty.last-version.label
                - data:karta.updated-at
            - text:karta.versiya-karty.no-version.caption
        - layout:stack gap=3xs:
            - ui:Button level=primary action=commit:
                - text:karta.versiya-karty.commit.action
            - text:karta.versiya-karty.commit-blocked.caption
            - text:karta.versiya-karty.unanswered.caption
            - text:karta.versiya-karty.collisions.caption
  block-body:
    - layout:stack gap=lg:
        - layout:stack gap=sm:
            - ui:Alert:
                - text:karta.versiya-karty.files-changed.inline-message
            - text:karta.versiya-karty.diff.section-title
            - ui:ScrollArea:
                - ui:List items=data:pravka:
                    - ui:List.Item:
                        - data:pravka.items
                        - ui:DescriptionList:
                            - ui:DescriptionList.Term:
                                - text:karta.versiya-karty.in-cabinet.label
                            - ui:DescriptionList.Details:
                                - data:pravka.items
                            - ui:DescriptionList.Term:
                                - text:karta.versiya-karty.in-strategy.label
                            - ui:DescriptionList.Details:
                                - data:pravka.items
            - text:karta.versiya-karty.files-choice.hint
            - layout:row gap=sm:
                - ui:Button level=secondary action=pull:
                    - text:karta.versiya-karty.pull.action
                - ui:Button level=secondary action=overwrite:
                    - text:karta.versiya-karty.overwrite.action
        - layout:stack gap=sm:
            - text:karta.versiya-karty.changes.section-title
            - ui:ScrollArea:
                - ui:List items=data:pravka:
                    - ui:List.Item:
                        - data:pravka.items
                        - data:pravka.by
                        - data:pravka.at
        - layout:stack gap=sm:
            - text:karta.versiya-karty.checks.section-title
            - text:karta.versiya-karty.checks-passed.body
            - ui:List items=data:nakhodka:
                - ui:List.Item:
                    - ui:Alert:
                        - data:nakhodka.severity
                        - data:nakhodka.message
                    - data:nakhodka.where
    - ui:ConfirmModal:
        - ui:ConfirmModal.Header:
            - text:karta.versiya-karty.commit-confirm.confirm-title
        - ui:ConfirmModal.Body:
            - text:karta.versiya-karty.commit-confirm.confirm-body
        - ui:ConfirmModal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:karta.versiya-karty.commit-cancel.action
                - ui:Button level=primary action=commit:
                    - text:karta.versiya-karty.commit-submit.action
    - ui:ConfirmModal:
        - ui:ConfirmModal.Header:
            - text:karta.versiya-karty.pull-confirm.confirm-title
        - ui:ConfirmModal.Body:
            - text:karta.versiya-karty.pull-confirm.confirm-body
        - ui:ConfirmModal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:karta.versiya-karty.pull-cancel.action
                - ui:Button level=primary action=pull:
                    - text:karta.versiya-karty.pull-submit.action
    - ui:ConfirmModal:
        - ui:ConfirmModal.Header:
            - text:karta.versiya-karty.overwrite-confirm.confirm-title
        - ui:ConfirmModal.Body:
            - text:karta.versiya-karty.overwrite-confirm.confirm-body
            - text:karta.versiya-karty.overwrite-restore.confirm-body
        - ui:ConfirmModal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:karta.versiya-karty.overwrite-cancel.action
                - ui:Button level=secondary action=overwrite:
                    - text:karta.versiya-karty.overwrite-submit.action
```
