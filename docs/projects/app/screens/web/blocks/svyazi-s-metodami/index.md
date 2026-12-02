---
slug: svyazi-s-metodami
name: 'Связи с методами'
description: 'Связи элемента с другими методами и частями стратегии — имя записи, род, пояснение и его статус — и новая связь руками'
ui-group: svyazi-s-metodami
ui-blocks:
  - svyazi-spisok
  - svyaz-adres-vvod
  - rod-svyazi-vybor
  - poyasnenie-svyazi-vvod
  - svyaz-postavit-komanda
  - sosednee-prilozhenie-komanda
data:
  links: data:svyaz-s-metodom
source: screen
form:
  - field: data:svyaz-s-metodom.ref
    control: TextInput
    required: true
    format: 'адрес записи по канону слоёв методов: <код>:<вид>:<карта>/<id> или <часть стратегии>:<вид>:<slug>'
    validation: 'адрес по форме, запись по нему есть в стратегии заказчика и стоит выше по потоку — связь с записью ниже по потоку ставят с её стороны (канон слоёв методов §2); проверка при «Связать»'
    error: text:karta.svyazi-s-metodami.address.error
    default: 'нет: запись называет аналитик'
    autocomplete: 'нет: адрес записи'
  - field: data:svyaz-s-metodom.rel
    control: Select
    required: true
    format: —
    validation: 'один из пяти родов карты: источник, раскрывает, соответствует, служит, возвращает; проверка при «Связать»'
    error: text:karta.svyazi-s-metodami.rel.error
    default: 'нет: род связи — решение аналитика'
    autocomplete: 'нет: выбор из пяти'
  - field: data:svyaz-s-metodom.why
    control: Textarea
    required: —
    format: —
    validation: 'может быть пустым: на встрече связь ставят сразу, а пока пояснения нет, проверка показывает находку и устойчивой карту не сделать (канон слоёв методов §2)'
    error: —
    default: 'нет: почему связаны, говорит аналитик'
    autocomplete: 'нет: свободный текст'
collection:
  task: find
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [element]
status: draft
---

# svyazi-s-metodami

Связи открытого элемента с другими методами — Картой гипотез, Картой реализации историй, LinkedSWOT — и с частями
стратегии (формы `РИ-19.Р1`, `РИ-19.Р3`). У каждой связи видны имя записи, род, пояснение и его статус: «Допущение»
или «Подтверждено», кем и когда (канон слоёв методов §3). Агент ставит связь допущением (форма `РИ-25.Р2`), а
«Подтвердить пояснение» снимает допущение (действие `confirm`).

**Где живёт связь.** Связь хранит запись ниже по потоку — та, что опирается на другую (канон слоёв методов §2). Свои
связи держат карта, дорожка, канал, точка, триггер, событие и участник совместной точки: они ведут к бизнесу, AJTBD и
Карте гипотез, и их ставят, меняют и удаляют здесь. Связи КРИ и проектирования с картой живут у них: они видны с
пометкой «в соседнем методе» и только для чтения. У барьера, линии, этапа, серой зоны и коридора своих связей нет — у
них видны только такие, входящие.

**Записи нет.** Вместо имени — «Запись не найдена» и имя метода, без кода: по строкам видно, какие связи целы. Тогда
«Прокомментировать» у связи переводит к полю комментария элемента (отказ `not-found` истории `РИ-19`). По ссылке открывается
приложение соседнего метода (форма `РИ-19.Р2`). Если оно не запущено, род и пояснение видны здесь, а запись читают в
стратегии заказчика (отказ `offline` истории `РИ-19`, состояние экрана).

**Новая связь** — руками: адрес, род из пяти и пояснение (форма `РИ-25.Р1`), — или словами агенту. Форма свёрнута,
чтобы не мешать чтению. «Изменить связь» открывает род и пояснение на месте, а другой адрес — это другая связь.
«Удалить связь» убирает связь сразу, с «Отменить» в уведомлении. Когда экран только для чтения (`read-only`,
`offline`), кнопок правки и новой связи нет, а ссылки на соседей остаются.

**Соседнее приложение не запущено** — у связи сказано, что запись читают в стратегии заказчика, а род и пояснение
видны здесь (отказ `offline` истории `РИ-19`).

```yaml
tree:
  block-header:
    - text:karta.svyazi-s-metodami.title.section-title
  block-body:
    - ui:List items=data:svyaz-s-metodom:
        - ui:List.Item:
            - layout:stack gap=2xs:
                - data:svyaz-s-metodom.name
                - text:karta.svyazi-s-metodami.missing.caption
                - text:karta.svyazi-s-metodami.neighbour-off.caption
                - layout:row align=center gap=xs:
                    - data:svyaz-s-metodom.rel
                    - data:svyaz-s-metodom.side
                    - ui:Badge value=data:svyaz-s-metodom.claim-state
                - data:svyaz-s-metodom.why
                - data:svyaz-s-metodom.claim-by
                - data:svyaz-s-metodom.claim-at
            - layout:row wrap=true gap=sm:
                - ui:Link action=open:
                    - text:karta.svyazi-s-metodami.open-neighbour.link
                - ui:Button level=tertiary action=confirm:
                    - text:karta.svyazi-s-metodami.why-confirm.action
                - ui:Button level=tertiary action=edit:
                    - text:karta.svyazi-s-metodami.edit.action
                - ui:Button level=tertiary action=comment:
                    - text:karta.svyazi-s-metodami.ask.action
                - ui:IconButton action=remove:
                    - icon:trash
                    - text:karta.svyazi-s-metodami.remove.tooltip
  block-footer:
    - ui:Accordion:
        - ui:Accordion.Item:
            - ui:Accordion.Trigger:
                - text:karta.svyazi-s-metodami.new.section-title
            - ui:Accordion.Content:
                - layout:stack gap=md:
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.svyazi-s-metodami.address.label
                        - ui:TextInput value=data:svyaz-s-metodom.ref
                        - ui:Field.Hint:
                            - text:karta.svyazi-s-metodami.address.hint
                        - ui:Field.Error:
                            - text:karta.svyazi-s-metodami.address.error
                            - text:karta.svyazi-s-metodami.address-direction.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.svyazi-s-metodami.rel.label
                        - ui:Select value=data:svyaz-s-metodom.rel
                        - ui:Field.Error:
                            - text:karta.svyazi-s-metodami.rel.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.svyazi-s-metodami.why.label
                        - ui:Textarea value=data:svyaz-s-metodom.why
                        - ui:Field.Hint:
                            - text:karta.svyazi-s-metodami.why.hint
                    - ui:Button level=secondary action=relate:
                        - text:karta.svyazi-s-metodami.relate.action
```
