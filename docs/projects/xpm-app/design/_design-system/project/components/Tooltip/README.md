# Tooltip

Подсказка — короткая подпись к интерактивному элементу по наведению и фокусу: имя иконочной кнопки.

## Тип и состояния

- Типы словаря: Tooltip.
- Части: Trigger, Content.
- Состояния: rest.

## Токены

- Подсказка:
  - `color-bg-surface-raised` — бумага
  - `color-border-subtle` — граница
  - `elevation-overlay` — тень
  - `radius-sm` — радиус
  - `space-2xs` × `space-sm` — поля
  - `size-overlay-tooltip-max` — наибольшая ширина
  - `type-caption` — текст, 12/20
  - `z-tooltip` — слой
- Две строки — ровными по длине (`text-wrap: balance`).

## Движение

- Появление:
  - `motion-transition-popupEnter`
- Уход:
  - `motion-transition-popupExit`
- По фокусу — так же, как по наведению.

## Нельзя

- Важное только в подсказке — на сенсорном экране её нет.
- Ошибку и критичное — для них Alert.
- Тёмный блок подсказки — у системы одна бумага.
