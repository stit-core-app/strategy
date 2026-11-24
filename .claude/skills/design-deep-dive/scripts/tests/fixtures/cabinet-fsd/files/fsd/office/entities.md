# entities

> Иллюстрация: FSD-карта поверхности `office` демо-кабинета фикстуры `cabinet-fsd` — для самопроверок утилит скилла,
> не данные проекта. Форма и критерии — `docs/projects/_template/fsd/_template/entities.md`.

| slug | name | description | source | exposes | связи | status |
|---|---|---|---|---|---|---|
| `request` | Заявка на замер | Просьба клиента приехать и снять размеры квартиры до сметы | `requests/intake/Request` | [`requests.list-requests`, `requests.get-request`] | — | `stable` |
| `plan` | План замеров | Сколько замеров студия берётся провести за месяц и сколько проведено | `plan` | — | [`request`] | `stable` |
