---
slug: obuchenie-metodu
name: 'Обучение методу'
description: 'Короткое обучение картированию и работе с агентом с отметками пройденного, статьи о методе и тестовая карта'
ui-group: obuchenie-metodu
ui-blocks:
  - obuchenie-info
  - testovaya-karta-komanda
  - baza-znanij-spisok
data:
  lessons: data:instrukciya
  test-map: data:karta
source: screen
collection:
  task: find
  volume: —
  filters: —
  sort: —
  bulk: —
  narrow: —
used-by-screens: [obuchenie-i-baza]
status: draft
---

# obuchenie-metodu

Обучение методу (история `РИ-2`): слева — уроки короткого обучения и статьи о методе, справа — открытый урок или
статья. Текст тот же, что у пути «как работать, не читая книгу» в скилле метода (форма `РИ-2.Р1`): как устроен процесс
картирования, как подготовиться к встрече и как работать с агентом (форма `РИ-2.Р2`). Статьи — база знаний метода
(форма `РИ-2.Р4`). Порядок уроков и статей — порядок скилла метода. Урок — подсказка вида «шаг обучения»; своего вида
у статей базы знаний в глоссарии нет — долг продукта в заметке экранов.

У пройденного урока стоит «Пройден», над уроками — сколько пройдено: если обучение прошли не до конца, видно, что
пройдено (частичный исход сценария «Узнать метод»). Урок пройден, когда с него нажали «Дальше». Отметки хранит
браузер: такой записи нет ни в общем контексте, ни в глоссарии — раздел «Переход» `map.md`.

«Открыть тестовую карту» открывает на холсте карту, реально построенную по методу (форма `РИ-2.Р3`).

```yaml
tree:
  block-header:
    - layout:row justify=between align=center gap=md:
        - text:obuchenie.obuchenie-metodu.title.title
        - ui:Button level=primary action=open:
            - text:obuchenie.obuchenie-metodu.test-map.action
  block-aside:
    - layout:stack gap=md:
        - layout:stack gap=xs:
            - text:obuchenie.obuchenie-metodu.course.section-title
            - text:obuchenie.obuchenie-metodu.course-progress.caption
            - ui:List items=data:instrukciya:
                - ui:List.Item:
                    - data:instrukciya
                    - ui:Badge:
                        - text:obuchenie.obuchenie-metodu.lesson-done.badge
        - layout:stack gap=xs:
            - text:obuchenie.obuchenie-metodu.articles.section-title
            - ui:List items=data:instrukciya:
                - ui:List.Item:
                    - data:instrukciya
  block-body:
    - layout:stack gap=md:
        - data:instrukciya
        - ui:Link:
            - text:obuchenie.obuchenie-metodu.next.link
```
