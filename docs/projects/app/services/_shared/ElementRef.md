---
id: _shared.ElementRef
kind: vo
context: _shared
name: ElementRef
status: stable
relations: []
emits: []
consumes: []
---

# ElementRef

> Элемент, на который указывает запись: адрес сущности карты или записи другого слоя и, когда запись об одном поле, —
> поле первого уровня. По элементу сводятся правки и видны столкновения.

## Properties

| name | type | required | brief |
|---|---|---|---|
| `Ref` | string | yes | адрес по канону слоёв методов: `<код>:<вид>:<карта>/<id>`, карта целиком — `<код>:map:<карта>`, подготовка — `<код>:prep:<карта>`, запись другого слоя — `<слой>:<вид>:<slug>` |
| `Field` | string | no | поле первого уровня по ключу схемы слоя |

### `Ref`

- **Constraints:** форма `^[a-z]+:[a-z][a-z0-9-]*(:\S+)?$`; без пробелов по краям
- **Default:** —
- **Source:** input

### `Field`

- **Constraints:** ключ схемы слоя латиницей; пусто — запись о всём элементе
- **Default:** пусто
- **Source:** input

## Invariants

1. **Адрес держит форму канона.** Гарантируется конструктором.
2. **Запись без поля касается элемента целиком.** Два адреса пересекаются, когда `Ref` равны и хотя бы у одного
   `Field` пусто или `Field` равны. Гарантируется методом `Overlaps`.
3. **Карта адреса — часть адреса.** `MapOf` даёт адрес карты `<код>:map:<карта>`, у адреса другого слоя карты нет.

## Constructor

```go
NewElementRef(ref, field string) (ElementRef, error)
```

- **params:** `ref`, `field`
- **returns:** `ElementRef` или `ErrInvalidElementRef`
- **preconditions:** см. Invariants
- **postconditions:** значение валидно; equality — by value; `Overlaps(other)`, `MapOf()` — чистые методы

## Consumed by

- [`journal.Journal`](../backend/domains/journal/Journal.md) — элементы правки, столкновение
- [`comment.Thread`](../backend/domains/comment/Thread.md) — элемент ветки
- [`mark.Mark`](../backend/domains/mark/Mark.md) — элемент метки
- [`finding.Finding`](../backend/domains/finding/Finding.md) — элемент находки
- [`xpm.Map`](../backend/domains/xpm/Map.md) — адреса частей карты

## Errors

| sentinel | when |
|---|---|
| `ErrInvalidElementRef` | адрес не по форме канона |

Где в коде живёт sentinel-ошибка, решает `<org>/backend` (его `docs/reference/domain-mapping.md`).

## Notes

- Есть ли элемент с таким адресом в карте, проверяет контекст метода: VO знает только форму.
