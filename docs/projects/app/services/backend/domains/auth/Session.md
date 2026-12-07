---
id: auth.Session
kind: aggregate
context: auth
name: Session
status: stable
relations: [user.User]
emits: []
consumes: []
---

# Session

> Сессия входа: человека в кабинете или агента через команду установки. В ней — кто вошёл, с какой меткой и до какого
> срока. По ней выдают пропуск и обновляют вход.

## Identity

- **ID type:** идентификатор сессии кита `authnkit/session` — один у всех её токенов обновления
- **Mutable:** yes — ротация токена обновления и закрытие
- **Visibility:** internal
- **Concurrency:** pessimistic-lock — ротацию и отзыв ведёт кит под замком строки

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ID` | string | yes | сессия |
| `UserID` | string | yes | кто вошёл (`user.User`) |
| `Agent` | bool | yes | метка входа агента: `true` — вход открыла команда установки |
| `RefreshToken` | string | yes | действующий токен обновления; в базе — только хэш |
| `ExpiresAt` | timestamp | yes | срок всей сессии от входа |

### `ID`

- **Constraints:** выдаёт кит
- **Default:** —
- **Source:** system
- **Description:** один и тот же на всю жизнь сессии

### `UserID`

- **Constraints:** пользователь, который может войти
- **Default:** —
- **Source:** derived — из адреса почты
- **Description:** чья сессия

### `Agent`

- **Constraints:** задаётся при входе и не меняется; хранится записью у сессии, а каждый пропуск сессии
  несёт её же
- **Default:** `false` — вход человека
- **Source:** input — флаг входа агента называет команда установки
- **Description:** метка входа: по ней записи подписаны `агент` или подписью человека. У
  агента, который вошёл как человек, метки нет

### `RefreshToken`

- **Constraints:** непрозрачная строка; одна действующая на сессию
- **Default:** —
- **Source:** system
- **Description:** уходит клиенту только в cookie

### `ExpiresAt`

- **Constraints:** ротация срок не продлевает
- **Default:** 30 дней от входа — дефолт кита; простой не дольше 7 дней. У входа агента так же
- **Source:** system
- **Description:** после срока — войти заново

## Methods

| name | brief |
|---|---|
| `Open` | открыть сессию при входе |
| `Rotate` | выдать новый токен обновления вместо предъявленного |
| `Close` | закрыть сессию |
| `CloseAll` | закрыть все сессии пользователя |

### `Open(user, agent, at) (Session, error)`

- **params:** пользователь, метка, время
- **returns:** сессия с токеном обновления
- **preconditions:** пароль проверен; пользователь может войти — перепроверено под замком его строки
- **postconditions:** сессия активна, метка записана вместе с ней
- **events emitted:** _нет_

### `Rotate(refreshToken) (Session, error)`

- **params:** предъявленный токен обновления
- **returns:** сессия с новым токеном или `ErrRefreshInvalid` · `ErrRefreshExpired` · `ErrRefreshReused`
- **preconditions:** вне чужой транзакции: отзыв при повторе не должен откатиться вместе с ней
- **postconditions:** прежний токен использован, метка и срок сессии прежние; повтор прежнего токена в течение
  30 секунд — повтор того же клиента, позже — сессия закрыта
- **events emitted:** _нет_

### `Close(refreshToken) error`

- **params:** токен обновления
- **returns:** —
- **preconditions:** —
- **postconditions:** сессия закрыта; токена нет или сессия уже закрыта — без изменений
- **events emitted:** _нет_

### `CloseAll(userID) error`

- **params:** пользователь
- **returns:** —
- **preconditions:** —
- **postconditions:** закрыты все сессии пользователя
- **events emitted:** _нет_

## Invariants

1. **Токен обновления используют один раз.** Повтор в течение 30 секунд — потерянный ответ, позже — вся сессия
   закрывается. Гарантируется китом `authnkit/session`.
2. **Срок сессии считают от входа.** Обновление его не продлевает. Гарантируется китом.
3. **Выданный пропуск не отзывается.** Он действует до 16 минут после выхода и смены пароля: срок 15 минут и допуск
   часов 60 секунд. Гарантируется сроком пропуска.
4. **Пропуск действует только в этом бэкенде.** Получатель пропуска — `backend`. Гарантируется
   проверкой пропуска в `platform/authgate`.
5. **Cookie входа — всегда с `Secure`, и на `http://localhost`.** Режима без него нет.
   Гарантируется настройкой cookie.
6. **Метка входа агента постоянна всю сессию, и каждый пропуск сессии несёт её же.** Гарантируется `Open` и `Rotate`:
   метка пишется вместе с сессией в транзакции входа, а при обновлении её читают у сессии.
7. **В базе нет токенов, только хэши.** Гарантируется китом.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `Open` | активна | пароль верный, пользователь может войти | выдан пропуск, запись аудита |
| активна | `Rotate` | активна | токен действует или повторён в течение 30 секунд | новый пропуск |
| активна | `Rotate` (повтор позже 30 секунд) | закрыта | токен уже использован | запись аудита |
| активна | `Close` | закрыта | — | запись аудита |
| активна | `CloseAll` | закрыта | сменён пароль или прошёл `user.EnsureAdmin` | — |
| активна | срок вышел | закрыта | — | очистка заданием кита |

Терминальное: закрыта.

## Boundary

- **Внутри:** root entity `Session`
- **Снаружи (только по ID):** `user.User`

## Contained Entities

- root: `Session` (этот файл)
- _нет child entities — aggregate-of-one_; цепочку токенов обновления ведёт кит

## Spanning Invariants

- _нет (aggregate-of-one)_

## Value Objects

- _нет_

## Events

### Emits

- _нет на старте_

### Consumes

- _нет_

## Relations

| target | cardinality | type | description |
|---|---|---|---|
| `user.User` | N..1 | reference (by ID) | чья сессия |

## Use Cases

- [`Login`](use-cases/Login.md)
- [`Refresh`](use-cases/Refresh.md)
- [`Logout`](use-cases/Logout.md)
- [`ChangePassword`](use-cases/ChangePassword.md)
