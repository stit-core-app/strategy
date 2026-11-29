---
slug: versiya-karty
name: 'Версия карты'
description: 'Правки после последней версии, проверки слоя, чужие изменения разницей и фиксация версии карты'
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
  sort: —
  bulk: —
  narrow: —
used-by-screens: [versiya-i-vygruzka]
status: draft
---

# versiya-karty

Фиксация версии карты в стратегии заказчика (история `РИ-15`). Под заголовком сказано, когда и кем зафиксирована
последняя версия, — от неё считаются правки ниже. По порядку:

- **Чужие изменения.** Перед работой кабинет подтягивает свежую стратегию (форма `РИ-15.Р2`). Файлы карты разошлись с
  тем, что кабинет записал последним, — сообщение говорит об этом, а под ним видна разница: элемент, значение в
  кабинете и в стратегии. Аналитик переносит её в кабинет одной правкой или перезаписывает выгрузкой (форма
  `РИ-15.Р10`). Пока он не выбрал, версию не фиксируют: молча ничего не затирается. Перезапись стирает чужую работу,
  поэтому кнопка открывает подтверждение: что сотрётся и где это ещё можно найти. Расхождения нет — нет и этой части.
- **Правки после версии** — списком; он прокручивается в своей части листа, число правок — в её заголовке.
  Неразобранные правки агента фиксации не мешают: они уходят в выгрузку допущениями (форма `РИ-15.Р9`), это говорит
  подпись под кнопкой.
- **Проверки слоя** перед фиксацией — находками, как во всём кабинете (форма `РИ-15.Р8`). Нарушений нет — об этом
  сказано словами.

«Зафиксировать версию» — с подтверждением (обратимость `confirm`). Отправить версию в удалённый репозиторий — отдельное
решение человека, вне кабинета (форма `РИ-15.Р8`). Сообщения `ui:Alert` здесь — содержимое листа, а не состояние
блока: ход и итог фиксации показывает экран.

```yaml
tree:
  block-header:
    - layout:row justify=between align=start gap=md:
        - layout:stack gap=3xs:
            - text:karta.versiya-karty.title.section-title
            - text:karta.versiya-karty.last-version.caption
        - layout:stack gap=3xs:
            - ui:Button level=primary action=commit:
                - text:karta.versiya-karty.commit.action
            - text:karta.versiya-karty.commit.caption
  block-body:
    - layout:stack gap=lg:
        - layout:stack gap=sm:
            - ui:Alert:
                - text:karta.versiya-karty.foreign.inline-message
            - ui:ScrollArea:
                - ui:List items=data:pravka:
                    - ui:List.Item:
                        - data:pravka
            - layout:row gap=sm:
                - ui:Button level=secondary action=pull:
                    - text:karta.versiya-karty.pull.action
                - ui:Button level=tertiary:
                    - text:karta.versiya-karty.overwrite.action
        - layout:stack gap=sm:
            - text:karta.versiya-karty.changes.section-title
            - ui:ScrollArea:
                - ui:List items=data:pravka:
                    - ui:List.Item:
                        - data:pravka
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
            - text:karta.versiya-karty.commit-push.confirm-body
        - ui:ConfirmModal.Footer:
            - layout:row justify=end gap=sm:
                - ui:Button level=secondary:
                    - text:karta.versiya-karty.commit-cancel.action
                - ui:Button level=primary action=commit:
                    - text:karta.versiya-karty.commit-submit.action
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
                - ui:Button level=secondary:
                    - text:karta.versiya-karty.overwrite-submit.action
```
