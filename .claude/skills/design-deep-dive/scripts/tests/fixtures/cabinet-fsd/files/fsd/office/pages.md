# pages

> Иллюстрация: FSD-карта поверхности `office` демо-кабинета фикстуры `cabinet-fsd` — для самопроверок утилит скилла,
> не данные проекта. Форма и критерии — `docs/projects/_template/fsd/_template/pages.md`.

| slug | name | description | screen | path | guard | widgets | features | entities | status |
|---|---|---|---|---|---|---|---|---|---|
| `plan-dashboard` | План замеров | Сколько замеров проведено против плана месяца | `plan-dashboard` | / | [`manager`] | — | — | [`plan`] | `stable` |
| `requests-list` | Список заявок | Все заявки на замер с поиском, фильтром по статусу и созданием новой | `requests-list` | /requests | [`manager`, `surveyor`] | — | — | [`request`] | `stable` |
| `request-card` | Карточка заявки | Одна заявка: клиент, адрес, дата замера, назначение и отметка замера | `request-card` | /requests/:id | [`manager`, `surveyor`] | — | [`schedule-visit`, `mark-measured`] | [`request`] | `stable` |
| `request-new` | Новая заявка | Бланк заявки, пришедшей звонком | `request-new` | /requests/new | [`manager`] | — | [`create-request`] | [`request`] | `stable` |
| `not-found` | Страница не найдена | Служебный экран для адреса вне реестра маршрутов | `not-found` | * | `authenticated` | — | — | — | `stable` |
