---
id: journal.Journal
kind: aggregate
context: journal
name: Journal
status: draft
relations: []
emits: [journal.ChangeRecorded]
consumes: []
---

# Journal

> Журнал одной карты: каждое действие человека или агента над картой или её подготовкой — правка с номером. Номер
> последней правки — версия карты. Правки агента ждут разбора человеком, столкнувшиеся — его выбора.

## Identity

- **ID type:** composite — `ProjectID` + адрес карты (`<код>:map:<карта>`)
- **Mutable:** yes — только дописывается
- **Visibility:** published
- **Concurrency:** pessimistic-lock — строка журнала под `FOR UPDATE` на всю транзакцию записи: номер, столкновение
  и сборку карты считают по одному состоянию

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ProjectID` | ProjectID | yes | проект |
| `Map` | ElementRef (`_shared`) | yes | адрес карты целиком |
| `Changes` | []Change | yes | правки по порядку `n` |
| `Version` | int | yes | `n` последней правки; 0 — правок нет |
| `Deferred` | DeferredTransfer | no | перенос из файлов последней загрузки, ещё не записанный в журнал |

### `Changes`

- **Constraints:** `n` по порядку с 1 без пропусков
- **Default:** пусто
- **Source:** input
- **Description:** история карты; в выгрузке — файл правок целиком

### `Version`

- **Constraints:** равна `n` последней правки
- **Default:** 0
- **Source:** derived
- **Description:** версия карты, с которой сверяют запись

### `Deferred`

- **Constraints:** есть только после загрузки, которая дала перенос; уходит в журнал первой следующей записью
- **Default:** —
- **Source:** system
- **Description:** чем файлы отличаются от итога журнала, с отметкой загрузки

## Methods

| name | brief |
|---|---|
| `Record` | записать правку или дописать её в неразобранную |
| `Decide` | разобрать неразобранную правку |
| `Restore` | восстановить журнал из файлов и отложить перенос |
| `Effective` | действующие правки на нужную версию — для сборки карты |
| `Pending` | неразобранные правки |
| `Locked` | элементы неразобранных правок |

### `Record(draft ChangeDraft, expected int, at time) (Change, error)`

- **params:** действие, элементы, автор (подпись человека или `агент`), ожидаемая версия, время; `before` элемента —
  значение, которое видел пишущий
- **returns:** записанная правка, неразобранная правка с дописанными элементами или sentinel
- **preconditions:** элементов не меньше одного; действие названо; ожидаемая версия не больше версии журнала
- **postconditions:** шаги идут по порядку, срабатывает первый подходящий из 2–4: (1) отложенный перенос, если он есть,
  лёг перед правкой; (2) элемент правки изменён после ожидаемой версии (`ElementCollision`) — вся правка легла
  `столкновением` и в действующие не входит; (3) элемент держит неразобранная правка — человеку `ErrElementLocked`,
  элементы агента дописаны в конец её `items`, номера и новой правки нет; (4) новая правка: у человека без статуса, у
  агента — `допущение`. `Version = n` последней правки
- **events emitted:** `journal.ChangeRecorded`

### `Decide(n int, decision, by, at) (Change, error)`

- **params:** номер правки, `confirm` или `reject`, подпись человека, время
- **returns:** правка разбора или sentinel
- **preconditions:** правка `n` неразобранная; разбирает человек
- **postconditions:** записана правка `confirm` или `reject` с автором-человеком. `confirm` правки агента ставит её
  формулировкам `подтверждено` с подписью и временем, `origin` прежний; `confirm` столкновения ставит пришедшее значение
  на место действующего: `before` — действующее, `after` — пришедшее. `reject` возвращает элементы правки агента к
  `before`, у столкновения карту не меняет. У правки `n` — `подтверждено` или `отклонено` и `decided: {by, at, n}`
- **events emitted:** `journal.ChangeRecorded`

### `Restore(changes []Change, deferred DeferredTransfer) error`

- **params:** журнал из файла правок, перенос, посчитанный загрузкой
- **returns:** `ErrJournalDiverged`, если в файлах нет правки базы или порядок другой
- **preconditions:** все правки базы, кроме переносов, есть в журнале файлов в том же порядке: правку узнают по `at`,
  `by` и `action`, одинаковые — по порядку; номера после слияния другие
- **postconditions:** журнал продолжается с последнего `n` файлов; `Deferred` — перенос загрузки или пусто
- **events emitted:** _нет_

### `Effective(at int) []Change`

- **params:** версия, на которую смотрят; последняя — для самой карты, ожидаемая — для вида того, кто пишет
- **returns:** правки, которые действовали на этой версии, по порядку
- **preconditions:** `at` не больше версии журнала
- **postconditions:** не действуют столкновение, отклонённая правка и неподтверждённое удаление агента — карта такая,
  будто отклонённой правки не было; разбор, сделанный после `at`, не учтён; перенос той же загрузки, записанный первым
  после `at`, входит: его значения в виде уже были
- **events emitted:** _нет_

### `Pending() []Change`

- **params:** —
- **returns:** правки со статусом `допущение` или `столкновение`
- **preconditions:** —
- **postconditions:** —
- **events emitted:** _нет_

### `Locked() []ElementRef`

- **params:** —
- **returns:** элементы неразобранных правок
- **preconditions:** —
- **postconditions:** —
- **events emitted:** _нет_

## Invariants

1. **Номера по порядку с 1, без пропусков и повторов.** Номер выдаёт база. Гарантируется `Record` и уникальностью
   пары карта — `n`.
2. **Записанные `at`, `by` и `action` не меняются.** По ним правку узнают при сверке. Гарантируется `Record`: правка
   только дописывается.
3. **Версия карты — `n` последней правки.** Гарантируется `Record`.
4. **Правка агента приходит допущением.** Её формулировки — тоже: `claim.state` — `допущение`, `origin` — откуда
   формулировка. У правки человека статуса нет, пока она не столкнулась. Гарантируется `Record`; формулировки — методом,
   который собирает черновик правки.
5. **Разбирает только человек — своей правкой.** Гарантируется `Decide`.
6. **Элемент неразобранной правки меняет только её разбор.** Запись с устаревшей версии ложится столкновением;
   иначе человеку — `ErrElementLocked`, а правка агента дописывается в неразобранную. Гарантируется `Record`.
7. **Столкновение на карту не встаёт и ничего молча не затирает.** Гарантируется `Record` и `Effective`.
8. **Перенос ложится в журнал одной правкой `pull` без статуса прямо перед следующей записью.** Его `by` и `at` — из
   отметки загрузки; перенос той же загрузки столкновения не даёт. Гарантируется `Record`.
9. **Удаление агента действует только после подтверждения.** Отклонённое удаление оставляет элемент. Гарантируется
   `Effective`.
10. **Комментарии, метки и находки в журнал не идут и версию не двигают.** Гарантируется границей контекста.
11. **Один запрос — одна запись.** Гарантируется `RecordChange` и уникальностью ключа запроса в базе.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `Record` (элемент изменён после ожидаемой версии) | `столкновение` | — | `ChangeRecorded` |
| ∅ | `Record` (человек) | `—` (без статуса) | столкновения нет, элементы свободны | `ChangeRecorded` |
| ∅ | `Record` (агент) | `допущение` | столкновения нет, элементы свободны | `ChangeRecorded` |
| `допущение` | `Record` (агент, тот же элемент) | `допущение` | столкновения нет | элементы дописаны в конец `items`, `ChangeRecorded` |
| `допущение` · `столкновение` | `Decide` → `confirm` | `подтверждено` | разбирает человек | правка `confirm`, `ChangeRecorded` |
| `допущение` · `столкновение` | `Decide` → `reject` | `отклонено` | разбирает человек | правка `reject`, `ChangeRecorded` |

Терминальные: правка человека без статуса, `подтверждено`, `отклонено`.

## Boundary

- **Внутри:** root entity `Journal`, child entity `Change`, VO `ChangeItem`, `ChangeDraft`, `Decision`, `DeferredTransfer`
- **Снаружи (только по ID):** карта — по адресу `Map`; проект — по `ProjectID`

## Contained Entities

- root: `Journal` (этот файл)
- `Change` — правка: `n`, `at`, `by`, `action`, `items`, `state`, `decided`; только в базе — ключи запросов, которые её
  записали или дополнили. Снаружи журнала — по `n` в пределах карты, своего репозитория нет

## Spanning Invariants

- Номер `n` правки разбора больше номера разобранной правки, `decided.n` указывает на правку `confirm` или `reject`
  этого журнала.
- Неразобранная правка держит свои элементы: у одного элемента не бывает двух правок `допущение`. Столкновение
  может лежать рядом — оно на карту не встало.

## Value Objects

### `ChangeItem`

- **Properties:** `ref: ElementRef` (`_shared`), `op: добавление | изменение | удаление | перестановка`, `before`, `after`
  — значение поля или сущность целиком по схеме слоя; у перестановки — id соседа слева, пусто — первое место
- **Invariants:** у добавления только `after`; у удаления только `before`; у изменения и перестановки — оба.
  Правка поля: было пусто — добавление, очистили — удаление, иначе изменение
- **Equality:** structural
- **Constructor:** `NewChangeItem(ref ElementRef, op string, before, after Value) (ChangeItem, error)`

### `ChangeDraft`

- **Properties:** `action: string` — slug словаря действий продукта или общий `confirm` · `reject` · `pull`; `by: string`;
  `items: []ChangeItem`
- **Invariants:** элементов не меньше одного — так требует формат журнала; `by` — подпись или `агент`
- **Equality:** structural
- **Constructor:** `NewChangeDraft(action, by string, items []ChangeItem) (ChangeDraft, error)`

### `Decision`

- **Properties:** `by: string`, `at: timestamp`, `n: int`
- **Invariants:** `n` — номер правки `confirm` или `reject`
- **Equality:** by value
- **Constructor:** `NewDecision(by string, at time.Time, n int) (Decision, error)`

### `DeferredTransfer`

- **Properties:** `items: []ChangeItem` — удаления, добавления в порядке файла, изменения полей, перестановки;
  `stamp: LoadStamp`
- **Invariants:** элементы не пусты
- **Equality:** structural
- **Constructor:** `NewDeferredTransfer(items []ChangeItem, stamp LoadStamp) (DeferredTransfer, error)`

## Events

### Emits

- [`journal.ChangeRecorded`](events/ChangeRecorded.md) — после каждой записанной правки и разбора

### Consumes

- _нет_

## Relations

- _нет_ — карта и проект — по адресу и ключу

## Use Cases

- [`RecordChange`](use-cases/RecordChange.md)
- [`DecideChange`](use-cases/DecideChange.md)
- [`RestoreJournal`](use-cases/RestoreJournal.md)
