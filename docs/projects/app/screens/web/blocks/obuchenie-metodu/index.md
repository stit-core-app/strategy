---
slug: obuchenie-metodu
name: 'База знаний'
description: 'Оглавление базы знаний по разделам с отметками пройденного, открытая статья со временем чтения и тестовая карта'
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

База знаний (история `РИ-2`; слово владельца: «как разобраться, как пользоваться этим всем… обучалки там, не знаю,
текста, статьи, вот или целая книга, которая тебя ведёт»). Слева — оглавление, справа — открытая статья. Разделы
оглавления — по заданию пилота общей оболочки:

- **«Начать за 15 минут»** — что за метод, как читать карту, как пользоваться кабинетом, как работать с правками
  агента: короткое обучение при первом входе (форма `РИ-2.Р2`). Вторая статья раздела — «Как пользоваться
  кабинетом»: общий вид, карточка точки и каналы, фильтр, зоны, как понять, что карта верна, движение по карте
  и где что. Минуты в названии — сумма времени чтения статей раздела, а не обещание строкой;
- **«Метод»** — суть метода по автору и легенда нотации;
- **«Встреча»** — как готовиться к встрече и вести её, вопросы к встрече. Встречу картирования в кабинете зовут
  «встреча» — так в глоссарии продукта;
- **«Агент»** — как агент вносит правки и как их подтверждать, как отдать агенту расшифровку встречи — путь скилла
  метода, шаг «Отдайте расшифровку»;
- **«Словарь»** — слова метода и кабинета.

Тексты статей — те же, что у пути «как работать, не читая книгу» в скилле метода, и его база знаний (формы `РИ-2.Р1`,
`РИ-2.Р4`): кабинет их не пишет, свои у него только подписи вокруг. Исключение — «Как пользоваться кабинетом»: это
текст о самом кабинете, его в скилле нет, текст утвердил владелец. Порядок статей в разделе — порядок скилла метода.
У статьи — название, время чтения и «Дальше» к следующей статье. Урок — подсказка вида «шаг обучения»; своего вида у
статей базы знаний в глоссарии нет — долг продукта в заметке экранов.

У пройденной статьи раздела «Начать за 15 минут» стоит «Пройден», над разделом — сколько пройдено: если обучение прошли
не до конца, видно, что пройдено (частичный исход сценария «Узнать метод»). Статья пройдена, когда с неё нажали
«Дальше». Отметки хранит браузер: такой записи нет ни в общем контексте, ни в глоссарии — раздел «Переход» `map.md`.

«Открыть тестовую карту» открывает на холсте карту, реально построенную по методу (форма `РИ-2.Р3`), — «Как работать
со stit-core» встроенного проекта «stit-core»; она правится. Установка без встроенных проектов — у неё нет и
тестовой карты: тогда кнопки нет совсем — ни отказа, ни пустого места. Есть ли тестовая карта, кабинет узнаёт по
списку проектов: в нём есть проект «stit-core» с картой «Как работать со stit-core». «Помощь» в шапке открывает статью о том экране, где
человек сейчас.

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
            - text:obuchenie.obuchenie-metodu.start.section-title
            - text:obuchenie.obuchenie-metodu.course-progress.caption
            - ui:List items=data:instrukciya:
                - ui:List.Item:
                    - data:instrukciya
                    - ui:Badge:
                        - text:obuchenie.obuchenie-metodu.lesson-done.badge
        - layout:stack gap=xs:
            - text:obuchenie.obuchenie-metodu.method.section-title
            - ui:List items=data:instrukciya:
                - ui:List.Item:
                    - data:instrukciya
        - layout:stack gap=xs:
            - text:obuchenie.obuchenie-metodu.meeting.section-title
            - ui:List items=data:instrukciya:
                - ui:List.Item:
                    - data:instrukciya
        - layout:stack gap=xs:
            - text:obuchenie.obuchenie-metodu.agent.section-title
            - ui:List items=data:instrukciya:
                - ui:List.Item:
                    - data:instrukciya
        - layout:stack gap=xs:
            - text:obuchenie.obuchenie-metodu.glossary.section-title
            - ui:List items=data:instrukciya:
                - ui:List.Item:
                    - data:instrukciya
  block-body:
    - layout:stack gap=md:
        - data:instrukciya
        - text:obuchenie.obuchenie-metodu.read-time.caption
        - data:instrukciya
        - ui:Link:
            - text:obuchenie.obuchenie-metodu.next.link
```
