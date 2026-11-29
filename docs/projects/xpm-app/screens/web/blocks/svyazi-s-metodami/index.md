---
slug: svyazi-s-metodami
name: 'Связи с методами'
description: 'Связи элемента с другими методами и слоями стратегии — адрес, род, пояснение и цела ли связь — и новая связь руками'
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
  - field: data:svyaz-s-metodom
    control: TextInput
    required: true
    format: 'адрес сущности по канону слоёв методов: <код>:<вид>:<карта>/<id> или <слой>:<вид>:<slug>'
    validation: 'адрес по форме, и сущность по нему есть в стратегии заказчика; проверка при «Связать с методом»'
    error: text:karta.svyazi-s-metodami.address.error
    default: 'нет: сущность называет аналитик'
    autocomplete: 'нет: адрес сущности'
  - field: data:svyaz-s-metodom
    control: Select
    required: true
    format: —
    validation: 'один из семи родов канона слоёв методов (§2); проверка при «Связать с методом»'
    error: text:karta.svyazi-s-metodami.rel.error
    default: 'нет: род связи — решение аналитика'
    autocomplete: 'нет: выбор из списка'
  - field: data:svyaz-s-metodom
    control: Textarea
    required: —
    format: —
    validation: 'может быть пустым: на встрече связь ставят сразу, а пока пояснения нет, проверка показывает находку (канон слоёв методов, §2)'
    error: —
    default: 'нет: почему связаны, говорит аналитик'
    autocomplete: 'нет: свободный текст'
  # у объекта «Связь с методом» нет атрибутов (object.md): адрес, род и пояснение ссылаются на объект целиком до
  # /project-deep-dive xpm-app (фаза objects)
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

Связи открытого элемента с другими методами — Картой гипотез, Картой реализации историй, LinkedSWOT — и со слоями
стратегии (формы `РИ-19.Р1`, `РИ-19.Р3`). У каждой видны адрес сущности, род и пояснение: почему связаны, что что
дополняет, откуда идёт. Неразобранная связь от агента помечена допущением. Куда ведёт связь:

- в другой метод — ссылка открывает его приложение (форма `РИ-19.Р2`); ведёт она к следующему элементу этой карты —
  он открывается здесь же;
- в слой стратегии — приложения у него нет, сущность читают по адресу в стратегии заказчика;
- приложение не поднято — род и пояснение видны здесь, а сущность читают в стратегии: это отказ `offline` истории
  `РИ-19`, состояние экрана;
- сущности по адресу больше нет — у связи метка «не найдена» и «Оставить вопрос»: кнопка переводит к полю комментария
  (отказ `not-found` истории `РИ-19`). По строкам видно, какие связи целы.

Новую связь ставят руками — адрес, род и пояснение (форма `РИ-25.Р1`) — или словами агенту: тогда она приходит
допущением и ждёт разбора (форма `РИ-25.Р2`). Форма свёрнута, чтобы не мешать чтению. Пояснение можно дописать
позже, но не в кабинете, а словами агенту: шага «изменить связь» и «удалить связь» на карте КРИ нет — долг в заметке
экранов.

```yaml
tree:
  block-header:
    - text:karta.svyazi-s-metodami.title.section-title
  block-body:
    - ui:List items=data:svyaz-s-metodom:
        - ui:List.Item:
            - layout:stack gap=2xs:
                - data:svyaz-s-metodom
                - ui:Badge:
                    - text:karta.svyazi-s-metodami.missing.badge
            - layout:row gap=sm:
                - ui:Link action=open:
                    - text:karta.svyazi-s-metodami.open-neighbour.link
                - ui:Button level=tertiary action=comment:
                    - text:karta.svyazi-s-metodami.ask.action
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
                        - ui:TextInput value=data:svyaz-s-metodom
                        - ui:Field.Hint:
                            - text:karta.svyazi-s-metodami.address.hint
                        - ui:Field.Error:
                            - text:karta.svyazi-s-metodami.address.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.svyazi-s-metodami.rel.label
                        - ui:Select value=data:svyaz-s-metodom
                        - ui:Field.Error:
                            - text:karta.svyazi-s-metodami.rel.error
                    - ui:Field:
                        - ui:Field.Label:
                            - text:karta.svyazi-s-metodami.why.label
                        - ui:Textarea value=data:svyaz-s-metodom
                        - ui:Field.Hint:
                            - text:karta.svyazi-s-metodami.why.hint
                    - ui:Button level=secondary action=relate:
                        - text:karta.svyazi-s-metodami.relate.action
```
