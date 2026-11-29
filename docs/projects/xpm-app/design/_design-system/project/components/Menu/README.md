# Menu

Меню действий открывается кнопкой «Ещё» у элемента или карты: список команд и выбор одного из немногих значений.

## Тип и состояния

- Типы словаря: Menu.
- Части: Trigger, Content, Item, Group, Separator.
- Состояния: rest, hover, focus-visible, active, disabled, expanded (у кнопки-триггера).
- Необязательное: checked.

## Токены

- Лист:
  - `color-bg-surface-raised` — фон
  - `color-border-subtle` — граница
  - `elevation-overlay` — тень
  - `radius-lg` — радиус
  - `size-overlay-menu-min` — наименьшая ширина
  - `z-dropdown` — слой
- Пункт:
  - `size-row-menu-item` — высота
  - `radius-md` — радиус
  - `color-bg-surface-hover` — наведение
  - `color-bg-component-active` — нажатие
- Отмеченный:
  - `color-bg-selected` — фон
  - `color-icon-default` — галочка
- Недоступный:
  - `color-text-disabled` — текст
- Заголовок группы:
  - `type-caption-strong` — текст
  - `color-text-secondary` — цвет
- Фокус: кольцо 3 px внутрь.

## Движение

- Появление: прозрачность и сдвиг 4 px.
  - `motion-transition-popupEnter`
- Уход:
  - `motion-transition-popupExit`

## Клавиатура

- Enter и стрелка вниз открывают.
- Стрелки ходят по пунктам.
- Esc закрывает и возвращает фокус на кнопку.

## Нельзя

- Меню для навигации по разделам.
- Опасный пункт красным — «Удалить карту» выглядит как остальные, его защищает подтверждение.

## Тексты превью

- Образцы формы — из словаря объектов и действий продукта и примера шаблона стратегии (вымышленная клиника).
- Строки интерфейса утверждает владелец в реестре текстов экранов.
