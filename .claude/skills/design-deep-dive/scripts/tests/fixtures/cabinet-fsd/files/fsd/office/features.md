# features

> Иллюстрация: FSD-карта поверхности `office` демо-кабинета фикстуры `cabinet-fsd` — для самопроверок утилит скилла,
> не данные проекта. Форма и критерии — `docs/projects/_template/fsd/_template/features.md`.

| slug | name | description | situation | entities | exposes | результат | status |
|---|---|---|---|---|---|---|---|
| `create-request` | Заведение заявки | Менеджер записывает имя, телефон и адрес клиента, который позвонил | `create-request` | [`request`] | [`requests.create-request`] | появляется заявка со статусом «новая», открыта её карточка | `stable` |
| `schedule-visit` | Назначение замера | Менеджер ставит заявке дату и замерщика | `schedule-visit` | [`request`] | [`requests.schedule-visit`] | у заявки дата и замерщик, статус — «замер назначен» | `stable` |
| `mark-measured` | Отметка замера | Замерщик отмечает проведённый замер | `mark-measured` | [`request`] | [`requests.mark-measured`] | заявка в статусе «замер проведён»; без сети отметка уходит, когда связь вернётся | `stable` |
