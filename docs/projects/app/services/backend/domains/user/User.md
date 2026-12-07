---
id: user.User
kind: aggregate
context: user
name: User
status: stable
relations: []
emits: []
consumes: []
---

# User

> Единственный пользователь установки: адрес почты, хэш пароля и имя. Подпись его записей — отдельно, в
> `project.Signature`.

## Identity

- **ID type:** UUID — выдаёт база
- **Mutable:** yes
- **Visibility:** published
- **Concurrency:** optimistic-lock (version)

## Properties

| name | type | required | brief |
|---|---|---|---|
| `ID` | string | yes | пользователь |
| `Email` | string | yes | адрес почты — им входят |
| `PasswordHash` | string | yes | хэш пароля Argon2id |
| `Name` | string | yes | имя |
| `Status` | enum | yes | `active` |
| `Role` | enum | yes | `admin` — значение кода шаблона, имени роли в продукте нет |
| `Version` | int | yes | версия записи |

### `ID`

- **Constraints:** UUID
- **Default:** —
- **Source:** system
- **Description:** ключ пользователя

### `Email`

- **Constraints:** адрес почты по правилу шаблона, без учёта регистра
- **Default:** —
- **Source:** input — первый запуск установки
- **Description:** им входят; писем приложение не шлёт

### `PasswordHash`

- **Constraints:** только хэш
- **Default:** —
- **Source:** computed
- **Description:** пароль нигде не хранится и не логируется

### `Name`

- **Constraints:** имя по правилу шаблона
- **Default:** —
- **Source:** input — первый запуск установки
- **Description:** имя учётной записи; записи подписывает не оно, а подпись

### `Status`

- **Constraints:** `active`; код шаблона знает ещё `blocked` и `deleted`
- **Default:** `active`
- **Source:** system
- **Description:** войти может только `active`

### `Role`

- **Constraints:** `admin`
- **Default:** `admin`
- **Source:** system
- **Description:** роль одна, с полными правами

### `Version`

- **Constraints:** растёт на 1 при каждой записи
- **Default:** 1
- **Source:** system
- **Description:** служебная версия

## Methods

| name | brief |
|---|---|
| `NewUser` | завести пользователя |
| `Promote` | задать новый пароль при повторном первом запуске |
| `SetPassword` | сменить пароль |
| `CanLogin` | может ли войти |

### `NewUser(email, passwordHash, name, role) (*User, error)`

- **params:** адрес почты, хэш пароля, имя, роль
- **returns:** `*User` или `ErrInvalidEmail` · `ErrInvalidName` · `ErrInvalidRole`
- **preconditions:** других пользователей в установке нет
- **postconditions:** `Status = active`, `Version = 1`
- **events emitted:** _нет_

### `Promote(passwordHash) error`

- **params:** хэш нового пароля
- **returns:** `ErrConcurrentUpdate`
- **preconditions:** адрес почты тот же
- **postconditions:** пароль новый, `Role = admin`, `Status = active` — заблокированная кодом шаблона учётная запись
  снова активна; все сессии закрывает use-case
- **events emitted:** _нет_

### `SetPassword(passwordHash, version) error`

- **params:** хэш нового пароля, прочитанная версия
- **returns:** `ErrConcurrentUpdate`, если версия другая
- **preconditions:** старый пароль проверил `auth`
- **postconditions:** пароль новый, все сессии закрыты в той же транзакции
- **events emitted:** _нет_

### `CanLogin() bool`

- **params:** —
- **returns:** `true`, когда `Status = active`
- **preconditions:** —
- **postconditions:** —
- **events emitted:** _нет_

## Invariants

1. **Пользователь в установке один.** Его создаёт первый запуск. Гарантируется `EnsureAdmin` и
   ограничением в базе.
2. **Адрес почты уникален.** Гарантируется базой.
3. **Пароль хранится только хэшем Argon2id.** Гарантируется конструктором и китом.
4. **Новый пароль закрывает все сессии.** Гарантируется `EnsureAdmin` и `auth.ChangePassword`.

## Lifecycle

| from | event/method | to | guard | side effects |
|---|---|---|---|---|
| ∅ | `NewUser` (`EnsureAdmin`) | `active` | пользователей ещё нет | — |
| `active` | `Promote` (`EnsureAdmin`) | `active` | тот же адрес почты | новый пароль, все сессии закрыты |
| `active` | `SetPassword` (`auth.ChangePassword`) | `active` | старый пароль верный | новый пароль, все сессии закрыты |

Терминальных состояний нет: ручек, которые ставят `blocked` и `deleted`, в приложении нет.

## Boundary

- **Внутри:** root entity `User`
- **Снаружи (только по ID):** сессии — по `UserID`

## Contained Entities

- root: `User` (этот файл)
- _нет child entities — aggregate-of-one_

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

- _нет_

## Use Cases

- [`EnsureAdmin`](use-cases/EnsureAdmin.md)
- [`SetPassword`](use-cases/SetPassword.md)
