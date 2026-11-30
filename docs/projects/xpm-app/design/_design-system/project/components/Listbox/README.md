# Listbox

Листбокс — видимый список выбора: дорожки серой зоны и другие наборы, где важен обзор вариантов.

## Тип и состояния

- Типы словаря: Listbox.
- Состояния: rest, hover, focus-visible, selected, disabled.

## Токены

- Рамка: `color-border-strong`, `radius-md`, фон `color-bg-component`, поля `space-2xs`
- Пункт — как у Menu: `size-row-menu-item` 28, `type-body`
- Выбрано: `color-bg-selected` и галочка `color-icon-default`
- Недоступно: `color-bg-subtle`, `color-text-disabled`, рамка `color-border-subtle`

## Что даёт потребитель

- Пункты и выбранные значения; один или несколько выбранных — `aria-multiselectable`.
- Доступное имя списка.

## Нельзя

- Выбор только фоном: галочка обязательна.

## Тексты превью

- Строки — из реестра текстов экранов кабинета (`screens/web/texts.md`, утверждены владельцем); содержание — пример
  «Запись к врачу» из шаблона стратегии (вымышленная клиника).
