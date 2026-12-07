# Тексты интерфейса — web, этап mockup
# Строки реестра texts.md: этап берёт approved; строка другого статуса — заглушка [PLACEHOLDER: текст на утверждении]. Тексты — дословно, maxlen — предел длины.

| ключ | роль | текст | maxlen | статус |
|---|---|---|---|---|
| `app.ne-najdeno.title.title` | title | Страница не найдена | 50 | approved |
| `app.ne-najdeno.body.body` | body | Возможно, в адресе опечатка или страницы больше нет | 100 | approved |
| `app.ne-najdeno.to-projects.link` | link | К проектам | 40 | approved |
| `app.vhod.title.title` | title | Вход | 30 | approved |
| `app.vhod.email.label` | label | Почта | 20 | approved |
| `app.vhod.password.label` | label | Пароль | 20 | approved |
| `app.vhod.submit.action` | action | Войти | 20 | approved |
| `app.vhod.submitting.status` | status | Вход… | 20 | approved |
| `app.vhod.email-empty.error` | error | Введите почту | 60 | approved |
| `app.vhod.email-format.error` | error | Введите почту целиком: с «@» и доменом | 60 | approved |
| `app.vhod.password-empty.error` | error | Введите пароль | 60 | approved |
| `app.vhod.wrong-credentials.inline-message` | inline-message | Почта или пароль не подошли. Проверьте раскладку и Caps Lock | 80 | approved |
| `app.vhod.too-many-attempts.inline-message` | inline-message | Слишком много попыток входа. Подождите немного и войдите снова | 80 | approved |
| `app.seans-zakonchilsya.title.title` | title | Сеанс закончился | 50 | approved |
| `app.seans-zakonchilsya.body.body` | body | Войдите заново — откроется этот же экран | 100 | approved |
| `app.seans-zakonchilsya.login.action` | action | Войти | 20 | approved |
| `app.servis-ne-otvechaet.title.title` | title | Сервис кабинета не отвечает | 50 | approved |
| `app.servis-ne-otvechaet.body.body` | body | Проверьте, что он запущен, или попросите агента запустить его | 100 | approved |
| `app.servis-ne-otvechaet.retry.action` | action | Повторить | 20 | approved |
| `app.shell.projects.link` | link | Проекты | 20 | approved |
| `app.metody.label.aria` | aria | Метод: | 20 | approved |
| `app.metody.kpo-code.action` | action | КПО | 10 | approved |
| `app.metody.kri-code.action` | action | КРИ | 10 | approved |
| `app.metody.kg-code.action` | action | КГ | 10 | approved |
| `app.metody.swot-code.action` | action | SWOT | 10 | approved |
| `app.metody.kpo-name.action` | action | Карта процесса-опыта | 40 | approved |
| `app.metody.kri-name.action` | action | Карта реализации историй | 40 | approved |
| `app.metody.kg-name.action` | action | Карта гипотез | 40 | approved |
| `app.metody.swot-name.action` | action | LinkedSWOT | 40 | approved |
| `app.metody.not-ready.badge` | badge | в разработке | 20 | approved |
| `app.metody.not-ready.tooltip` | tooltip | Метод ещё не подключён к кабинету | 60 | approved |
| `app.shell.all-maps.action` | action | Все карты проекта | 30 | approved |
| `app.shell.map-switch.aria` | aria | Карта: | 20 | approved |
| `app.shell.map-switch.read-only.status` | status | только для чтения | 20 | approved |
| `app.shell.map-switch.stable.status` | status | устойчивая | 20 | approved |
| `app.shell.project-switch.aria` | aria | Проект: | 20 | approved |
| `app.shell.help.link` | link | Помощь | 20 | approved |
| `app.shell.help.tooltip` | tooltip | Помощь | 40 | approved |
| `app.shell.nav.aria` | aria | Разделы | 20 | approved |
| `app.shell.nav-map.nav` | nav | Карта | 20 | approved |
| `app.shell.nav-files.nav` | nav | Файлы | 20 | approved |
| `app.shell.nav-toggle.tooltip` | tooltip | {state, select, open {Свернуть панель разделов} other {Развернуть панель разделов}} | 40 | approved |
| `app.shell.side-toggle.tooltip` | tooltip | {state, select, open {Скрыть панель} other {Показать панель}} | 40 | approved |
| `app.shell.side-show.aria` | aria | Показать панель: {name} | 120 | approved |
| `app.shell.account.tooltip` | tooltip | Меню кабинета | 40 | approved |
| `app.shell.account.nav` | nav | Профиль | 20 | approved |
| `app.shell.signature.action` | action | Подпись | 20 | approved |
| `app.shell.logout.action` | action | Выйти | 20 | approved |
| `app.shell.signature-dialog.title` | title | Задать подпись | 50 | approved |
| `app.shell.signature-dialog-close.action` | action | Закрыть | 20 | approved |
| `app.shell.signature-dialog-submit.action` | action | Задать подпись | 20 | approved |
| `app.shell.service-unavailable.banner` | banner | Сервис кабинета не отвечает. Проверьте, что он запущен, или попросите агента запустить его | 110 | approved |
| `app.shell.session-expiry.banner` | banner | Через {minutes, plural, one {# минуту} few {# минуты} many {# минут} other {# минуты}} придётся войти заново, введённое не пропадёт | 120 | approved |
| `app.shell.session-extend.action` | action | Продлить | 20 | approved |
| `app.shell.session-logout.action` | action | Выйти | 20 | approved |
| `app.shell.connection-lost.banner` | banner | Нет связи с сервисом кабинета, правки не записываются. Введённое не пропадёт: повторите, когда связь вернётся | 120 | approved |
| `app.shell.alert-error.label` | label | Ошибка | 20 | approved |
| `app.shell.alert-info.label` | label | К сведению | 20 | approved |
| `app.shell.reason-server-error.label` | label | сервис ответил ошибкой | 40 | approved |
| `app.shell.leave-unsaved.confirm-title` | confirm-title | Уйти без правки? | 110 | approved |
| `app.shell.leave-unsaved.confirm-body` | confirm-body | Если уйти сейчас, правка пропадёт: {state, select, writing {она ещё записывается} other {её не записали}} | 110 | approved |
| `app.shell.leave-unsaved-stay.action` | action | Остаться | 20 | approved |
| `app.shell.leave-unsaved-leave.action` | action | Уйти без правки | 30 | approved |
| `app.shell.toast-close.tooltip` | tooltip | Закрыть | 40 | approved |
| `app.shell.field-counter.caption` | caption | {count} из {max} | 20 | approved |
| `app.shell.back-to-list.aria` | aria | Назад: {name} | 60 | approved |
| `app.demo.not-ready.toast` | toast | В макете этого экрана пока нет | 60 | approved |
| `app.demo.no-action.toast` | toast | В макете этого действия пока нет | 60 | approved |
| `app.demo.sample.caption` | caption | Пример | 20 | approved |
| `app.demo.not-on-map.caption` | caption | В макете на карте только этап «Анализы и итог» | 60 | approved |
| `podpis.podpis-zapisej.loading-initial.status` | status | Подпись открывается | 40 | approved |
| `podpis.podpis-zapisej.error-load.inline-message` | inline-message | Кабинет не открыл подпись: {reason} | 100 | approved |
| `podpis.podpis-zapisej.retry.action` | action | Повторить | 20 | approved |
| `podpis.podpis-zapisej.error-action.inline-message` | inline-message | Кабинет не записал подпись, но введённое не пропало — повторите | 100 | approved |
| `podpis.podpis-zapisej.name.label` | label | Подпись | 30 | approved |
| `podpis.podpis-zapisej.set.status` | status | Подпись задана | 40 | approved |
| `podpis.podpis-zapisej.why.body` | body | {reason, select, first {Подпись нужна, чтобы записать правку: ею подписаны правки, комментарии, метки, подтверждения и ответы} other {Подписью отмечены правки, комментарии, метки, подтверждения и ответы, учётной записи за ней нет}} | 140 | approved |
| `podpis.podpis-zapisej.name.hint` | hint | Имя или роль, например «аналитик студии» | 90 | approved |
| `podpis.podpis-zapisej.name.error` | error | Укажите подпись: имя или роль | 70 | approved |
| `proekty.karty-v-proekte.loading.title` | title | Карты проекта | 50 | approved |
| `proekty.karty-v-proekte.loading-initial.status` | status | Карты открываются | 40 | approved |
| `proekty.karty-v-proekte.loading-refresh.status` | status | Список обновляется | 40 | approved |
| `proekty.karty-v-proekte.error-load.inline-message` | inline-message | Кабинет не открыл карты проекта: {reason} | 100 | approved |
| `proekty.karty-v-proekte.retry.action` | action | Повторить | 20 | approved |
| `proekty.karty-v-proekte.not-found.title` | title | Проект не найден | 50 | approved |
| `proekty.karty-v-proekte.not-found.body` | body | Возможно, в адресе опечатка или проект не подключён на этом устройстве | 100 | approved |
| `proekty.karty-v-proekte.not-found-to-projects.link` | link | К проектам | 40 | approved |
| `proekty.karty-v-proekte.empty-first-run.empty` | empty | Здесь появятся карты процессов. Расскажите о процессе агенту или нажмите «Добавить карту» | 120 | approved |
| `proekty.karty-v-proekte.no-active.empty` | empty | Все карты в архиве | 120 | approved |
| `proekty.karty-v-proekte.show-archived.action` | action | Показать карты в архиве | 30 | approved |
| `proekty.karty-v-proekte.search-empty.empty` | empty | Карт с таким названием нет | 120 | approved |
| `proekty.karty-v-proekte.search-reset.action` | action | Сбросить поиск | 30 | approved |
| `proekty.karty-v-proekte.overflow-many.status` | status | Показано {shown} из {total} | 40 | approved |
| `proekty.karty-v-proekte.read-only.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `proekty.karty-v-proekte.read-only-projects.link` | link | К проектам | 40 | approved |
| `proekty.karty-v-proekte.error-action.inline-message` | inline-message | {op, select, unarchive {Кабинет не вернул карту из архива} other {Кабинет не удалил карту}} — повторите | 100 | approved |
| `proekty.karty-v-proekte.action-retry.action` | action | Повторить | 20 | approved |
| `proekty.karty-v-proekte.map-archived.toast` | toast | Карта «{map}» удалена, она в архиве | 60 | approved |
| `proekty.karty-v-proekte.map-archived-return.action` | action | Вернуть из архива | 20 | approved |
| `proekty.vse-proekty.loading.title` | title | Проекты | 50 | approved |
| `proekty.vse-proekty.loading-initial.status` | status | Проекты открываются | 40 | approved |
| `proekty.vse-proekty.loading-refresh.status` | status | Список обновляется | 40 | approved |
| `proekty.vse-proekty.error-load.inline-message` | inline-message | Кабинет не открыл список проектов: {reason} | 100 | approved |
| `proekty.vse-proekty.retry.action` | action | Повторить | 20 | approved |
| `proekty.vse-proekty.empty-first-run.empty` | empty | Здесь появятся проекты заказчиков. Проект подключает агент — попросите его подключить стратегию заказчика | 120 | approved |
| `proekty.vse-proekty.to-learning.link` | link | База знаний и тестовая карта | 40 | approved |
| `proekty.vse-proekty.overflow-many.status` | status | Показано {shown} из {total} | 40 | approved |
| `proekty.vse-proekty.error-action.inline-message` | inline-message | {op, select, archive {Кабинет не перенёс проект в архив} other {Кабинет не вернул проект из архива}} — повторите | 100 | approved |
| `proekty.vse-proekty.action-retry.action` | action | Повторить | 20 | approved |
| `proekty.vse-proekty.archived.toast` | toast | Проект «{project}» в архиве | 60 | approved |
| `proekty.vse-proekty.archived-return.action` | action | Вернуть из архива | 20 | approved |
| `proekty.vse-proekty.unarchived.toast` | toast | Проект «{project}» вернули из архива | 60 | approved |
| `proekty.arkhiv-proekta.more.tooltip` | tooltip | Действия с проектом «{project}» | 110 | approved |
| `proekty.arkhiv-proekta.archive.action` | action | Архивировать | 20 | approved |
| `proekty.arkhiv-proekta.unarchive.action` | action | Вернуть из архива | 20 | approved |
| `proekty.karty-proekta.title.title` | title | Карты проекта «{project}» | 80 | approved |
| `proekty.karty-proekta.add.action` | action | Добавить карту | 20 | approved |
| `proekty.karty-proekta.active.tab` | tab | В работе | 20 | approved |
| `proekty.karty-proekta.archived.tab` | tab | В архиве | 20 | approved |
| `proekty.karty-proekta.search.placeholder` | placeholder | Найти карту | 30 | approved |
| `proekty.karty-proekta.last-change.caption` | caption | Последняя правка: {date} | 40 | approved |
| `proekty.karty-proekta.changes.link` | link | Неразобранные правки: {count} | 40 | approved |
| `proekty.karty-proekta.files-only.caption` | caption | Карта есть только в файлах стратегии. Перенести её в кабинет можно на листе версии | 100 | approved |
| `proekty.karty-proekta.more.tooltip` | tooltip | Действия с картой «{map}» | 110 | approved |
| `proekty.karty-proekta.modality.tooltip` | tooltip | {modality, select, tobe {Целевая конфигурация процесса} hybrid {Из «как есть» собирают «как будет»} other {Реальное положение дел и опыт}} | 40 | approved |
| `proekty.karty-proekta.modality.caption` | caption | {modality, select, tobe {Как будет} hybrid {Гибрид} other {Как есть}} | 20 | approved |
| `proekty.karty-proekta.no-purpose.caption` | caption | Цель картирования не записана | 60 | approved |
| `proekty.karty-proekta.read-only.status` | status | Только для чтения | 30 | approved |
| `proekty.karty-proekta.read-only.tooltip` | tooltip | Карту можно только смотреть: править её нельзя | 60 | approved |
| `proekty.karty-proekta.stable.status` | status | Устойчивая | 20 | approved |
| `proekty.karty-proekta.stable.tooltip` | tooltip | Устойчивую карту только читают и комментируют | 60 | approved |
| `proekty.karty-proekta.archived.tooltip` | tooltip | Удалённые карты с их подготовками | 40 | approved |
| `proekty.karty-proekta.remove.action` | action | Удалить карту | 20 | approved |
| `proekty.karty-proekta.restore.action` | action | Вернуть из архива | 20 | approved |
| `proekty.karty-proekta.add-dialog.title` | title | Добавить карту | 50 | approved |
| `proekty.karty-proekta.error-summary.inline-message` | inline-message | Чтобы добавить карту, исправьте {count, plural, one {# поле} few {# поля} many {# полей} other {# поля}} | 90 | approved |
| `proekty.karty-proekta.add-failed.inline-message` | inline-message | Кабинет не добавил карту, но введённое не пропало — повторите | 90 | approved |
| `proekty.karty-proekta.relation-failed.inline-message` | inline-message | Карта добавлена, но точка «{point}» не связана с ней — повторите | 90 | approved |
| `proekty.karty-proekta.relation-retry.action` | action | Повторить | 20 | approved |
| `proekty.karty-proekta.map-name.label` | label | Название процесса | 30 | approved |
| `proekty.karty-proekta.map-name.error` | error | Укажите название процесса | 70 | approved |
| `proekty.karty-proekta.modality.label` | label | Модальность | 30 | approved |
| `proekty.karty-proekta.modality-as-is.label` | label | Как есть | 30 | approved |
| `proekty.karty-proekta.modality-to-be.label` | label | Как будет | 30 | approved |
| `proekty.karty-proekta.modality-hybrid.label` | label | Гибрид | 30 | approved |
| `proekty.karty-proekta.modality.error` | error | Выберите модальность | 70 | approved |
| `proekty.karty-proekta.optional.section-title` | section-title | Цель, граница, контекст и пара — необязательно | 60 | approved |
| `proekty.karty-proekta.purpose.label` | label | Цель картирования | 30 | approved |
| `proekty.karty-proekta.purpose.hint` | hint | Зачем нужна карта | 90 | approved |
| `proekty.karty-proekta.purpose.error` | error | Сократите до {max} знаков | 70 | approved |
| `proekty.karty-proekta.boundary-start.label` | label | С чего процесс начинается | 30 | approved |
| `proekty.karty-proekta.boundary.error` | error | Сократите границу до {max} знаков | 70 | approved |
| `proekty.karty-proekta.boundary-end.label` | label | Чем процесс кончается | 30 | approved |
| `proekty.karty-proekta.context.label` | label | Контекст создания | 30 | approved |
| `proekty.karty-proekta.context.hint` | hint | Домен, цели процесса, как он идёт сейчас и что в нём мешает | 90 | approved |
| `proekty.karty-proekta.context.error` | error | Сократите контекст до {max} знаков | 70 | approved |
| `proekty.karty-proekta.relation.label` | label | Пара или точка | 30 | approved |
| `proekty.karty-proekta.relation.hint` | hint | Карта другой модальности — пара, или точка, которую раскроет эта карта | 90 | approved |
| `proekty.karty-proekta.relation.error` | error | Пара — карта другой модальности | 60 | approved |
| `proekty.karty-proekta.relation-point.caption` | caption | Точка карты «{map}» | 80 | approved |
| `proekty.karty-proekta.relation-none.empty` | empty | Карт и точек с таким названием нет | 60 | approved |
| `proekty.karty-proekta.cancel.action` | action | Отмена | 20 | approved |
| `proekty.karty-proekta.add-submit.action` | action | Добавить | 20 | approved |
| `proekty.karty-proekta.remove-confirm.confirm-title` | confirm-title | Удалить карту «{map}»? | 110 | approved |
| `proekty.karty-proekta.remove-confirm.confirm-body` | confirm-body | Карта и подготовки её встреч уйдут в архив, откуда их можно вернуть | 90 | approved |
| `proekty.karty-proekta.remove-cancel.action` | action | Отмена | 20 | approved |
| `proekty.karty-proekta.remove-submit.action` | action | Удалить карту | 20 | approved |
| `proekty.karty-proekta.map-empty.empty` | empty | Карта пока пустая | 40 | approved |
| `proekty.proekty-zakazchikov.title.title` | title | Проекты | 50 | approved |
| `proekty.proekty-zakazchikov.active.tab` | tab | В работе | 20 | approved |
| `proekty.proekty-zakazchikov.archived.tab` | tab | В архиве | 20 | approved |
| `proekty.proekty-zakazchikov.maps.caption` | caption | {count, plural, one {# карта} few {# карты} many {# карт} other {# карты}} | 20 | approved |
| `proekty.proekty-zakazchikov.no-maps.caption` | caption | Карт пока нет | 20 | approved |
| `proekty.proekty-zakazchikov.last-change.caption` | caption | Последняя правка: {date} | 40 | approved |
| `proekty.proekty-zakazchikov.changes.caption` | caption | Неразобранные правки: {count} | 40 | approved |
| `proekty.proekty-zakazchikov.maps-list.aria` | aria | Карты проекта «{project}» | 80 | approved |
| `proekty.proekty-zakazchikov.more-maps.link` | link | Все карты: {count} | 30 | approved |
| `karta.element.written.status` | status | Записано в {time} | 40 | approved |
| `karta.element.kind.caption` | caption | {kind, select, point {Ключевая точка} lane {Дорожка} trigger {Триггер} event {Событие} link {Линия} barrier {Барьер} stage {Этап} zone {Серая зона} blank {Белое пятно} corridor {Коридор} map {Табличка карты} other {Элемент карты}} | 30 | approved |
| `karta.element.corridor-title.caption` | caption | {open, select, true {после «{from}»} other {от «{from}» до «{to}»}} | 120 | approved |
| `karta.element.close.tooltip` | tooltip | Закрыть | 40 | approved |
| `karta.element.edit.action` | action | Изменить | 20 | approved |
| `karta.element.comment.action` | action | К комментариям | 20 | approved |
| `karta.element.loading.title` | title | Карта процесса | 50 | approved |
| `karta.element.loading-initial.status` | status | Карта открывается | 40 | approved |
| `karta.element.panel.section-title` | section-title | Элемент карты | 50 | approved |
| `karta.element.loading-element.status` | status | Элемент открывается | 40 | approved |
| `karta.element.error-load.inline-message` | inline-message | Кабинет не открыл элемент: {reason}. Карта на месте, знак выбран | 100 | approved |
| `karta.element.retry.action` | action | Повторить | 20 | approved |
| `karta.element.removed.section-title` | section-title | Элемент удалён | 50 | approved |
| `karta.element.removed.body` | body | Его нет на карте, а комментарии к нему остаются, пока их не решат | 100 | approved |
| `karta.element.not-found.section-title` | section-title | Элемента нет на карте | 50 | approved |
| `karta.element.not-found.body` | body | Возможно, в адресе опечатка | 100 | approved |
| `karta.element.not-found-whole-map.link` | link | Вся карта | 40 | approved |
| `karta.element.partial-failure.inline-message` | inline-message | Кабинет не открыл {parts}. Остальное работает | 100 | approved |
| `karta.element.partial-retry.action` | action | Повторить | 20 | approved |
| `karta.element.offline.inline-message` | inline-message | Без связи карта только для чтения: правки не записываются, а введённое остаётся в поле до повтора | 120 | approved |
| `karta.element.offline-view.inline-message` | inline-message | Карта показана на {time}: новых правок агента без связи не видно | 100 | approved |
| `karta.element.no-links.empty` | empty | Здесь появятся связи элемента с другими методами и частями стратегии | 120 | approved |
| `karta.element.no-comments.empty` | empty | Здесь появятся вопросы и сомнения | 120 | approved |
| `karta.element.loading-refresh.status` | status | Элемент обновляется | 40 | approved |
| `karta.element.writing.status` | status | Правка записывается | 40 | approved |
| `karta.element.not-written.status` | status | Правка не записана | 40 | approved |
| `karta.element.error-action.inline-message` | inline-message | Кабинет не записал правку, но она не пропала — повторите | 100 | approved |
| `karta.element.write-retry.action` | action | Повторить | 20 | approved |
| `karta.element.write-undo.action` | action | Отменить правку | 20 | approved |
| `karta.element.write-conflict.inline-message` | inline-message | {cause, select, files {Карту перезагрузили из файлов} other {Карту изменили}}, пока вы правили. Правка не пропала — обновите карту и повторите | 120 | approved |
| `karta.element.write-refresh.action` | action | Обновить карту | 20 | approved |
| `karta.element.write-removed.inline-message` | inline-message | Этот знак удалили, пока вы правили, — правку некуда записать. Обновите карту | 100 | approved |
| `karta.element.write-reference-gone.inline-message` | inline-message | Пока вы правили, удалили то, на что ссылается правка, — её не записали. Обновите карту | 100 | approved |
| `karta.element.write-rejected.inline-message` | inline-message | Кабинет не записал правку: {reason}. Она не пропала — исправьте и повторите | 120 | approved |
| `karta.element.write-check-failed.inline-message` | inline-message | Кабинет не записал правку: проверка карты нашла ошибку. Правка не пропала — исправьте и повторите | 120 | approved |
| `karta.element.error-action-panel.inline-message` | inline-message | Кабинет не записал правку, но введённое не пропало — повторите | 100 | approved |
| `karta.element.panel-retry.action` | action | Повторить | 20 | approved |
| `karta.element.write-conflict-panel.inline-message` | inline-message | {cause, select, files {Карту перезагрузили из файлов} other {Карту изменили}}, пока вы правили. Введённое не пропало — обновите карту и повторите | 120 | approved |
| `karta.element.write-rejected-panel.inline-message` | inline-message | Кабинет не записал правку: {reason}. Введённое не пропало — исправьте и повторите | 120 | approved |
| `karta.element.write-check-failed-panel.inline-message` | inline-message | Кабинет не записал правку: проверка карты нашла ошибку. Введённое не пропало — исправьте и повторите | 120 | approved |
| `karta.element.locked.inline-message` | inline-message | Чтобы изменить это место, сначала подтвердите или отклоните правку агента | 100 | approved |
| `karta.element.locked-open.link` | link | Открыть правку | 40 | approved |
| `karta.element.locked-panel.inline-message` | inline-message | Чтобы изменить это поле, сначала подтвердите или отклоните правку агента | 100 | approved |
| `karta.element.locked-panel-open.link` | link | Открыть правку | 40 | approved |
| `karta.element.read-only-stable.inline-message` | inline-message | Карта устойчивая, её можно только читать и комментировать. Чтобы изменить её, верните карту в работу | 120 | approved |
| `karta.element.read-only-version.link` | link | Версия карты | 40 | approved |
| `karta.element.read-only-archived.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `karta.element.stale.banner` | banner | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | approved |
| `karta.element.stale-retry.action` | action | Повторить | 20 | approved |
| `karta.element.files-changed.inline-message` | inline-message | Файлы в стратегии изменили в обход кабинета. Перенести изменения или перезаписать файлы можно на листе версии | 120 | approved |
| `karta.element.files-changed-version.link` | link | Открыть версию | 40 | approved |
| `karta.element.element-removed.toast` | toast | {kind, select, point {Точка удалена} lane {Дорожка удалена} trigger {Триггер удалён} event {Событие удалено} link {Линия удалена} barrier {Барьер удалён} stage {Этап удалён} zone {Серая зона удалена} corridor {Коридор удалён} other {Элемент удалён}} | 40 | approved |
| `karta.element.element-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.element.undo-unavailable.toast` | toast | Правку уже не отменить: после неё карту изменили | 80 | approved |
| `karta.element.undo-failed.toast` | toast | {cause, select, reloaded {Кабинет не отменил правку: карту перезагрузили из файлов — повторите} other {Кабинет не отменил правку — повторите}} | 80 | approved |
| `karta.element.undo-failed-retry.action` | action | Повторить | 20 | approved |
| `karta.element.link-removed.toast` | toast | Связь удалена | 40 | approved |
| `karta.element.link-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.element.comment-removed.toast` | toast | Комментарий удалён | 40 | approved |
| `karta.element.comment-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.element.comment-restore-failed.inline-message` | inline-message | Комментарий уже не вернуть: карту перенесли из файлов | 80 | approved |
| `karta.element.collision-kept.toast` | toast | Оставлена действующая, пришедшая отклонена | 60 | approved |
| `karta.element.collision-kept-undo.action` | action | Отменить | 20 | approved |
| `karta.element.mark-added.toast` | toast | Метка добавлена | 40 | approved |
| `karta.element.mark-removed.toast` | toast | Метка снята | 40 | approved |
| `karta.element.mark-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.holst.written.status` | status | Записано в {time} | 40 | approved |
| `karta.holst.findings-open.action` | action | Что разобрать | 30 | approved |
| `karta.holst.comments-open.tooltip` | tooltip | Открытые комментарии: {count} | 60 | approved |
| `karta.holst.version-open.tooltip` | tooltip | Версия карты | 40 | approved |
| `karta.holst.findings-open.tooltip` | tooltip | Что разобрать. Правки: {changes}, находки: {findings}, зоны и пятна: {zones} | 80 | approved |
| `karta.holst.legend-open.tooltip` | tooltip | Легенда | 40 | approved |
| `karta.holst.summary-open.tooltip` | tooltip | Описание карты | 40 | approved |
| `karta.holst.summary-close.tooltip` | tooltip | Закрыть | 40 | approved |
| `karta.holst.more.tooltip` | tooltip | Ещё: комментарии, что разобрать, описание, легенда | 60 | approved |
| `karta.holst.more-no-comments.tooltip` | tooltip | Ещё: что разобрать, описание, легенда | 60 | approved |
| `karta.holst.tools.aria` | aria | Инструменты карты | 30 | approved |
| `karta.holst.loading.title` | title | Карта процесса | 50 | approved |
| `karta.holst.loading-initial.status` | status | Карта открывается | 40 | approved |
| `karta.holst.error-load.inline-message` | inline-message | Кабинет не открыл карту: {reason}. Проект и его карты на месте | 100 | approved |
| `karta.holst.retry.action` | action | Повторить | 20 | approved |
| `karta.holst.reason-layout-failed.label` | label | сбой при построении | 40 | approved |
| `karta.holst.error-to-maps.link` | link | К картам проекта | 40 | approved |
| `karta.holst.not-found.title` | title | Карта не найдена | 50 | approved |
| `karta.holst.not-found.body` | body | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | approved |
| `karta.holst.not-found-to-maps.link` | link | К картам проекта | 40 | approved |
| `karta.holst.archived-deleted.title` | title | Карта в архиве | 50 | approved |
| `karta.holst.archived-deleted.body` | body | Карта удалена {date}, подпись: {author}. Подготовки её встреч тоже в архиве | 140 | approved |
| `karta.holst.restore.action` | action | Вернуть из архива | 20 | approved |
| `karta.holst.archived-to-maps.link` | link | К картам проекта | 40 | approved |
| `karta.holst.empty-first-run.empty` | empty | Здесь появится карта процесса. Расскажите о процессе агенту или добавьте первую дорожку | 120 | approved |
| `karta.holst.loading-refresh.status` | status | Карта обновляется | 40 | approved |
| `karta.holst.partial-failure.inline-message` | inline-message | Кабинет не открыл {parts}. Остальное работает | 100 | approved |
| `karta.holst.partial-retry.action` | action | Повторить | 20 | approved |
| `karta.holst.writing.status` | status | Правка записывается | 40 | approved |
| `karta.holst.not-written.status` | status | Правка не записана | 40 | approved |
| `karta.holst.error-action.inline-message` | inline-message | Кабинет не записал правку, но она не пропала — повторите | 100 | approved |
| `karta.holst.write-retry.action` | action | Повторить | 20 | approved |
| `karta.holst.write-undo.action` | action | Отменить правку | 20 | approved |
| `karta.holst.write-conflict.inline-message` | inline-message | {cause, select, files {Карту перезагрузили из файлов} other {Карту изменили}}, пока вы правили. Правка не пропала — обновите карту и повторите | 120 | approved |
| `karta.holst.write-refresh.action` | action | Обновить карту | 20 | approved |
| `karta.holst.write-removed.inline-message` | inline-message | Этот знак удалили, пока вы правили, — правку некуда записать. Обновите карту | 100 | approved |
| `karta.holst.write-reference-gone.inline-message` | inline-message | Пока вы правили, удалили то, на что ссылается правка, — её не записали. Обновите карту | 100 | approved |
| `karta.holst.write-rejected.inline-message` | inline-message | Кабинет не записал правку: {reason}. Она не пропала — исправьте и повторите | 120 | approved |
| `karta.holst.write-check-failed.inline-message` | inline-message | Кабинет не записал правку: проверка карты нашла ошибку. Правка не пропала — исправьте и повторите | 120 | approved |
| `karta.holst.offline.inline-message` | inline-message | Без связи карта только для чтения: правки не записываются, а введённое остаётся в поле до повтора | 120 | approved |
| `karta.holst.offline-view.inline-message` | inline-message | Карта показана на {time}: новых правок агента без связи не видно | 100 | approved |
| `karta.holst.stale.banner` | banner | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | approved |
| `karta.holst.stale-retry.action` | action | Повторить | 20 | approved |
| `karta.holst.files-changed.inline-message` | inline-message | Файлы в стратегии изменили в обход кабинета. Перенести изменения или перезаписать файлы можно на листе версии | 120 | approved |
| `karta.holst.files-changed-version.link` | link | Открыть версию | 40 | approved |
| `karta.holst.locked.inline-message` | inline-message | Чтобы изменить это место, сначала подтвердите или отклоните правку агента | 100 | approved |
| `karta.holst.locked-open.link` | link | Открыть правку | 40 | approved |
| `karta.holst.read-only-stable.inline-message` | inline-message | Карта устойчивая, её можно только читать и комментировать. Чтобы изменить её, верните карту в работу | 120 | approved |
| `karta.holst.read-only-version.link` | link | Версия карты | 40 | approved |
| `karta.holst.read-only-archived.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `karta.holst.read-only-folder.inline-message` | inline-message | Файлы проекта закрыты для записи: правки сохранятся в кабинете и попадут в файлы, когда вы разрешите ему запись | 120 | approved |
| `karta.holst.folder-unavailable.inline-message` | inline-message | Файлов проекта нет на этом устройстве: карту можно только смотреть. Чтобы править её, верните файлы на место или подключите проект заново | 140 | approved |
| `karta.holst.element-removed.toast` | toast | {kind, select, point {Точка удалена} lane {Дорожка удалена} trigger {Триггер удалён} event {Событие удалено} link {Линия удалена} barrier {Барьер удалён} stage {Этап удалён} zone {Серая зона удалена} corridor {Коридор удалён} other {Элемент удалён}} | 40 | approved |
| `karta.holst.element-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.holst.undo-unavailable.toast` | toast | Правку уже не отменить: после неё карту изменили | 80 | approved |
| `karta.holst.undo-failed.toast` | toast | {cause, select, reloaded {Кабинет не отменил правку: карту перезагрузили из файлов — повторите} other {Кабинет не отменил правку — повторите}} | 80 | approved |
| `karta.holst.undo-failed-retry.action` | action | Повторить | 20 | approved |
| `karta.holst.collision-kept.toast` | toast | Оставлена действующая, пришедшая отклонена | 60 | approved |
| `karta.holst.collision-kept-undo.action` | action | Отменить | 20 | approved |
| `karta.holst.mark-open.aria` | aria | {mark}: {name} | 220 | approved |
| `karta.versiya-i-vygruzka.title.title` | title | Версия карты «{map}» | 120 | approved |
| `karta.versiya-i-vygruzka.to-map.link` | link | К карте | 40 | approved |
| `karta.versiya-i-vygruzka.review-changes.link` | link | Неразобранные правки: {count} | 40 | approved |
| `karta.versiya-i-vygruzka.loading-initial.status` | status | Версия открывается | 40 | approved |
| `karta.versiya-i-vygruzka.error-load.inline-message` | inline-message | Кабинет не открыл версию карты: {reason}. Карта на месте | 100 | approved |
| `karta.versiya-i-vygruzka.retry.action` | action | Повторить | 20 | approved |
| `karta.versiya-i-vygruzka.not-found.title` | title | Карта не найдена | 50 | approved |
| `karta.versiya-i-vygruzka.not-found.body` | body | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | approved |
| `karta.versiya-i-vygruzka.not-found-to-maps.link` | link | К картам проекта | 40 | approved |
| `karta.versiya-i-vygruzka.nothing-changed.empty` | empty | После прошлой версии ничего не изменилось — фиксировать нечего | 120 | approved |
| `karta.versiya-i-vygruzka.context-changed.empty` | empty | Правок нет, но изменились комментарии, метки или находки — версию можно зафиксировать | 120 | approved |
| `karta.versiya-i-vygruzka.loading-refresh.status` | status | Лист обновляется | 40 | approved |
| `karta.versiya-i-vygruzka.committing.status` | status | Версия фиксируется | 40 | approved |
| `karta.versiya-i-vygruzka.version-refused.inline-message` | inline-message | Кабинет не зафиксировал версию: проверка карты нашла ошибки. Исправьте их и зафиксируйте снова | 120 | approved |
| `karta.versiya-i-vygruzka.version-not-written.inline-message` | inline-message | Кабинет не записал версию в стратегию. Файлы карты целы, повторите | 100 | approved |
| `karta.versiya-i-vygruzka.commit-retry.action` | action | Повторить | 20 | approved |
| `karta.versiya-i-vygruzka.pull-failed.inline-message` | inline-message | Кабинет не перенёс изменения: файлы и данные кабинета целы, повторите | 100 | approved |
| `karta.versiya-i-vygruzka.pull-retry.action` | action | Повторить | 20 | approved |
| `karta.versiya-i-vygruzka.read-only.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `karta.versiya-i-vygruzka.read-only-folder.inline-message` | inline-message | Файлы проекта закрыты для записи: версию не зафиксировать. Чтобы зафиксировать её, разрешите кабинету запись в файлы | 120 | approved |
| `karta.versiya-i-vygruzka.folder-unavailable.inline-message` | inline-message | Файлов проекта нет на этом устройстве: версию не зафиксировать. Верните их на место или подключите проект заново | 140 | approved |
| `karta.versiya-i-vygruzka.version-done.inline-message` | inline-message | Версия зафиксирована | 60 | approved |
| `karta.versiya-i-vygruzka.version-next.inline-message` | inline-message | Отправка дальше — отдельный шаг | 60 | approved |
| `karta.versiya-i-vygruzka.files-overwritten.toast` | toast | Файлы перезаписаны | 40 | approved |
| `karta.versiya-i-vygruzka.pulled.toast` | toast | Перенесено из файлов | 40 | approved |
| `karta.blok-pod-tochkoj.title.section-title` | section-title | Блок под точкой | 50 | approved |
| `karta.blok-pod-tochkoj.title-event.section-title` | section-title | Блок под событием | 50 | approved |
| `karta.blok-pod-tochkoj.title-trigger.section-title` | section-title | Блок под триггером | 50 | approved |
| `karta.blok-pod-tochkoj.channels.label` | label | Каналы | 30 | approved |
| `karta.blok-pod-tochkoj.in.label` | label | Вход | 30 | approved |
| `karta.blok-pod-tochkoj.actions.label` | label | Действия | 30 | approved |
| `karta.blok-pod-tochkoj.barriers.label` | label | Барьеры | 30 | approved |
| `karta.blok-pod-tochkoj.means.label` | label | Средства | 30 | approved |
| `karta.blok-pod-tochkoj.out.label` | label | Выход | 30 | approved |
| `karta.blok-pod-tochkoj.table.label` | label | Таблица решений | 30 | approved |
| `karta.blok-pod-tochkoj.table-verdict.label` | label | Вердикт | 30 | approved |
| `karta.blok-pod-tochkoj.table-to.label` | label | Куда | 30 | approved |
| `karta.blok-pod-tochkoj.feelings.label` | label | Чувства | 30 | approved |
| `karta.blok-pod-tochkoj.insights.label` | label | Инсайты | 30 | approved |
| `karta.blok-pod-tochkoj.ideas.label` | label | Идеи | 30 | approved |
| `karta.blok-pod-tochkoj.in-default.placeholder` | placeholder | Выход точки «{point}» | 60 | approved |
| `karta.blok-pod-tochkoj.item-channel.placeholder` | placeholder | Канал | 30 | approved |
| `karta.blok-pod-tochkoj.item-remove.tooltip` | tooltip | Удалить из раздела | 40 | approved |
| `karta.blok-pod-tochkoj.in-add.action` | action | Добавить вход | 20 | approved |
| `karta.blok-pod-tochkoj.item-limit.error` | error | Сократите до {max} знаков | 70 | approved |
| `karta.blok-pod-tochkoj.barrier-text.label` | label | Что мешает | 30 | approved |
| `karta.blok-pod-tochkoj.barrier-text.error` | error | Укажите, что мешает | 70 | approved |
| `karta.blok-pod-tochkoj.barrier-basis.label` | label | Основа | 30 | approved |
| `karta.blok-pod-tochkoj.basis-research.label` | label | Исследование | 30 | approved |
| `karta.blok-pod-tochkoj.basis-hypothesis.label` | label | Гипотеза | 30 | approved |
| `karta.blok-pod-tochkoj.basis-assumption.label` | label | Допущение | 30 | approved |
| `karta.blok-pod-tochkoj.remedies.label` | label | Средства снятия | 30 | approved |
| `karta.blok-pod-tochkoj.mark-exists.label` | label | Есть | 30 | approved |
| `karta.blok-pod-tochkoj.mark-building.label` | label | Строим | 30 | approved |
| `karta.blok-pod-tochkoj.mark-candidate.label` | label | Кандидат | 30 | approved |
| `karta.blok-pod-tochkoj.remedy-add.action` | action | Добавить средство снятия | 30 | approved |
| `karta.blok-pod-tochkoj.barrier-remove.action` | action | Удалить барьер | 20 | approved |
| `karta.blok-pod-tochkoj.barrier-add.action` | action | Добавить барьер | 20 | approved |
| `karta.blok-pod-tochkoj.means-add.action` | action | Добавить средство | 20 | approved |
| `karta.blok-pod-tochkoj.out-add.action` | action | Добавить выход | 20 | approved |
| `karta.blok-pod-tochkoj.done.action` | action | Закончить правку | 20 | approved |
| `karta.blok-pod-tochkoj.channels-add.action` | action | Добавить канал | 20 | approved |
| `karta.blok-pod-tochkoj.actions-add.action` | action | Добавить действие | 20 | approved |
| `karta.blok-pod-tochkoj.item-mark.placeholder` | placeholder | Пометка | 20 | approved |
| `karta.blok-pod-tochkoj.thoughts.label` | label | Мысли | 30 | approved |
| `karta.blok-pod-tochkoj.item-thing.caption` | caption | вещь | 10 | approved |
| `karta.blok-pod-tochkoj.item-remove.aria` | aria | Удалить из раздела: {item} | 220 | approved |
| `karta.blok-pod-tochkoj.barrier-remove.aria` | aria | Удалить барьер: {barrier} | 220 | approved |
| `karta.dvizhenie-po-karte.overview.tab` | tab | Общий вид | 20 | approved |
| `karta.dvizhenie-po-karte.details.tab` | tab | Подробности | 20 | approved |
| `karta.dvizhenie-po-karte.details-switch.label` | label | Подробности | 20 | approved |
| `karta.dvizhenie-po-karte.details-switch.tooltip` | tooltip | Описания под знаками и тексты зон. Выключите — карта сожмётся, останутся имена (Ctrl+Q или Alt+Q) | 100 | approved |
| `karta.dvizhenie-po-karte.zoom-out.tooltip` | tooltip | Отдалить | 40 | approved |
| `karta.dvizhenie-po-karte.zoom-out-limit.tooltip` | tooltip | Это самый мелкий масштаб — {scale} % | 60 | approved |
| `karta.dvizhenie-po-karte.scale.status` | status | {scale} % | 12 | approved |
| `karta.dvizhenie-po-karte.zoom-in.tooltip` | tooltip | Приблизить | 40 | approved |
| `karta.dvizhenie-po-karte.zoom-in-limit.tooltip` | tooltip | Это самый крупный масштаб — {scale} % | 60 | approved |
| `karta.dvizhenie-po-karte.whole-map.action` | action | Вся карта | 20 | approved |
| `karta.dvizhenie-po-karte.to-point.label` | label | К точке | 30 | approved |
| `karta.dvizhenie-po-karte.to-point.error` | error | Точки {number} на карте нет | 70 | approved |
| `karta.dvizhenie-po-karte.to-point.action` | action | Перейти | 20 | approved |
| `karta.dvizhenie-po-karte.blocks-in-details.hint` | hint | Блоки под точками видны в подробностях | 90 | approved |
| `karta.dvizhenie-po-karte.zen-toggle.aria` | aria | Только карта | 30 | approved |
| `karta.dvizhenie-po-karte.zen-toggle.tooltip` | tooltip | {state, select, on {Показать шапку и разделы (Esc)} other {Только карта}} | 40 | approved |
| `karta.istoriya-pravok.loading-initial.status` | status | История правок открывается | 40 | approved |
| `karta.istoriya-pravok.error-load.inline-message` | inline-message | Кабинет не открыл историю правок. Остальное работает | 100 | approved |
| `karta.istoriya-pravok.retry.action` | action | Повторить | 20 | approved |
| `karta.istoriya-pravok.empty-first-run.empty` | empty | Правок у элемента ещё нет | 120 | approved |
| `karta.istoriya-pravok.title.section-title` | section-title | История правок: {count} | 50 | approved |
| `karta.istoriya-pravok.before.label` | label | Было | 30 | approved |
| `karta.istoriya-pravok.after.label` | label | Стало | 30 | approved |
| `karta.istoriya-pravok.decided.label` | label | Ответ по правке | 30 | approved |
| `karta.istoriya-pravok.link-claim.caption` | caption | Пояснение связи | 30 | approved |
| `karta.istoriya-pravok.item-channel.caption` | caption | {section}: канал | 40 | approved |
| `karta.istoriya-pravok.item-mark.caption` | caption | {section}: пометка | 40 | approved |
| `karta.istoriya-pravok.more.action` | action | Показать ещё | 30 | approved |
| `karta.karta-processa.title.title` | title | Карта «{map}» | 100 | approved |
| `karta.karta-processa.version.link` | link | Версия карты | 40 | approved |
| `karta.karta-processa.purpose.label` | label | Цель картирования | 30 | approved |
| `karta.karta-processa.modality.label` | label | Модальность | 30 | approved |
| `karta.karta-processa.boundary.label` | label | Граница | 30 | approved |
| `karta.karta-processa.summary-toggle.tooltip` | tooltip | {state, select, open {Свернуть описание} other {Развернуть описание}} | 40 | approved |
| `karta.karta-processa.summary-hide.tooltip` | tooltip | Убрать описание | 40 | approved |
| `karta.karta-processa.summary-show.tooltip` | tooltip | Показать описание карты | 40 | approved |
| `karta.karta-processa.open-comments.section-title` | section-title | Открытые комментарии: {count} | 50 | approved |
| `karta.karta-processa.legend.section-title` | section-title | Легенда | 50 | approved |
| `karta.karta-processa.legend-channel.label` | label | канал | 40 | approved |
| `karta.karta-processa.legend-channel.tooltip` | tooltip | Канал — значок и слово. Плашки стоят под именем знака в обоих видах, полное имя — в подсказке плашки | 140 | approved |
| `karta.karta-processa.legend-channel-in.label` | label | вход | 40 | approved |
| `karta.karta-processa.legend-channel-out.label` | label | выход | 40 | approved |
| `karta.karta-processa.legend-channel-both.label` | label | вход и выход | 40 | approved |
| `karta.karta-processa.legend-channel-tmp.label` | label | временная плашка | 40 | approved |
| `karta.karta-processa.legend-channel-lit.tooltip` | tooltip | Плашка горит, пока знак выбран: у него — каналы входа и выхода, у соседей — каналы передачи. Временная — канала нет среди каналов знака | 140 | approved |
| `karta.karta-processa.legend-channel-dir.label` | label | знак входа или выхода | 40 | approved |
| `karta.karta-processa.legend-channel-dir.tooltip` | tooltip | Без подробностей у плашки канала входа или выхода — знак направления вместо значка. Выбрали точку, событие или триггер — плашки горят | 140 | approved |
| `karta.karta-processa.legend-keys.section-title` | section-title | Клавиши | 30 | approved |
| `karta.karta-processa.legend-key-arrows.label` | label | Стрелки | 20 | approved |
| `karta.karta-processa.legend-key-arrows.caption` | caption | перейти к соседнему знаку: вправо и влево — по дорожке, вверх и вниз — на соседнюю | 120 | approved |
| `karta.karta-processa.legend-key-enter.label` | label | Enter | 20 | approved |
| `karta.karta-processa.legend-key-enter.caption` | caption | выбрать знак и открыть его панель, ещё раз — снять выбор | 120 | approved |
| `karta.karta-processa.legend-key-menu.label` | label | Shift+F10 | 20 | approved |
| `karta.karta-processa.legend-key-menu.caption` | caption | открыть меню знака; в нём стрелки, Home и End, Tab закрывает | 120 | approved |
| `karta.karta-processa.legend-key-delete.label` | label | Delete | 20 | approved |
| `karta.karta-processa.legend-key-delete.caption` | caption | удалить выбранный знак | 120 | approved |
| `karta.karta-processa.legend-key-undo.label` | label | Ctrl+Z | 20 | approved |
| `karta.karta-processa.legend-key-undo.caption` | caption | отменить последнюю правку карты; в поле — сначала незаписанный текст | 120 | approved |
| `karta.karta-processa.legend-key-esc.label` | label | Esc | 20 | approved |
| `karta.karta-processa.legend-key-esc.caption` | caption | закрыть по шагам: меню, карточку, режим, поле, строку, список, панель, выбор | 140 | approved |
| `karta.karta-processa.legend-key-details.label` | label | Ctrl+Q, Alt+Q | 20 | approved |
| `karta.karta-processa.legend-key-details.caption` | caption | убрать или вернуть подробности — описания под знаками | 120 | approved |
| `karta.karta-processa.legend-key-search.label` | label | / | 20 | approved |
| `karta.karta-processa.legend-key-search.caption` | caption | открыть поиск по карте | 120 | approved |
| `karta.karta-processa.legend-key-zoom.label` | label | + − 0 | 20 | approved |
| `karta.karta-processa.legend-key-zoom.caption` | caption | сделать карту крупнее, мельче или показать целиком | 120 | approved |
| `karta.karta-processa.legend-key-island.label` | label | Tab, стрелки | 20 | approved |
| `karta.karta-processa.legend-key-island.caption` | caption | пройти по кнопкам островка: стрелки, Home и End; в меню Tab закрывает | 140 | approved |
| `karta.karta-processa.legend-key-lists.label` | label | ↑ ↓ Home End | 20 | approved |
| `karta.karta-processa.legend-key-lists.caption` | caption | перейти между строками в списках правой панели; Esc сворачивает строку | 120 | approved |
| `karta.karta-processa.legend-toggle.tooltip` | tooltip | {state, select, open {Свернуть легенду} other {Развернуть легенду}} | 40 | approved |
| `karta.karta-processa.change-mark.badge` | badge | Правка агента | 20 | approved |
| `karta.karta-processa.recheck-mark.badge` | badge | Перепроверить | 20 | approved |
| `karta.karta-processa.pending-mark.badge` | badge | Не записано | 20 | approved |
| `karta.karta-processa.comment-mark.aria` | aria | Комментарии, {count} | 40 | approved |
| `karta.karta-processa.sign-point.tooltip` | tooltip | Ключевая точка — участник решает, что-то меняется или участники встречаются | 100 | approved |
| `karta.karta-processa.sign-point.label` | label | ключевая точка | 40 | approved |
| `karta.karta-processa.sign-point-outside.tooltip` | tooltip | Точка вне контроля — на ближайшем шаге на неё не влияют. Почему — первой строкой под ней | 100 | approved |
| `karta.karta-processa.sign-point-outside.label` | label | точка вне контроля | 40 | approved |
| `karta.karta-processa.sign-point-optional.tooltip` | tooltip | Опциональная точка — бывает не всегда, «шляпка» её обходит. Когда бывает — под точкой | 100 | approved |
| `karta.karta-processa.sign-point-optional.label` | label | опциональная точка | 40 | approved |
| `karta.karta-processa.sign-point-joint.tooltip` | tooltip | Совместная точка — с участником без своей дорожки, он назван над точкой | 100 | approved |
| `karta.karta-processa.sign-point-joint.label` | label | совместная точка | 40 | approved |
| `karta.karta-processa.sign-wip.tooltip` | tooltip | В разработке — этот узел ещё прорабатывают | 100 | approved |
| `karta.karta-processa.sign-wip.label` | label | точка в разработке | 40 | approved |
| `karta.karta-processa.sign-trigger.tooltip` | tooltip | Триггер — развилка: по ответу на вопрос поток идёт по одной или нескольким веткам | 100 | approved |
| `karta.karta-processa.sign-trigger.label` | label | триггер | 40 | approved |
| `karta.karta-processa.sign-trigger-table.tooltip` | tooltip | Таблица решений — каждая строка ведёт поток в свой узел | 100 | approved |
| `karta.karta-processa.sign-trigger-table.label` | label | таблица решений | 40 | approved |
| `karta.karta-processa.sign-event-start.tooltip` | tooltip | Старт — событие, с которого начинается цепочка | 100 | approved |
| `karta.karta-processa.sign-event-milestone.tooltip` | tooltip | Веха — ориентир по результату. Ножка ведёт к точке, где он получен | 100 | approved |
| `karta.karta-processa.sign-event-control.tooltip` | tooltip | Управляющее событие — запускает одну или несколько цепочек | 100 | approved |
| `karta.karta-processa.sign-event-signal.tooltip` | tooltip | Внешний сигнал — событие за границей системы. Источник и код — под именем | 100 | approved |
| `karta.karta-processa.sign-event-notch.tooltip` | tooltip | Зарубка — результат, который пока не проектируют | 100 | approved |
| `karta.karta-processa.sign-event.tooltip` | tooltip | Событие — мгновенное изменение: старт, веха, управляющее событие, зарубка или внешний сигнал | 100 | approved |
| `karta.karta-processa.sign-event.label` | label | событие | 40 | approved |
| `karta.karta-processa.sign-edge-start.tooltip` | tooltip | Начало — здесь процесс входит в карту | 100 | approved |
| `karta.karta-processa.sign-edge-start.label` | label | начало | 40 | approved |
| `karta.karta-processa.sign-edge-continue.tooltip` | tooltip | Продолжение — карта обрезана, процесс идёт дальше | 100 | approved |
| `karta.karta-processa.sign-edge-continue.label` | label | продолжение | 40 | approved |
| `karta.karta-processa.sign-custom.tooltip` | tooltip | Свой знак карты: {meaning} | 100 | approved |
| `karta.karta-processa.line-flow-solid.tooltip` | tooltip | Сплошная линия тока — переход обеспечен, ничто не держит поток | 100 | approved |
| `karta.karta-processa.line-flow-solid.label` | label | линия тока | 40 | approved |
| `karta.karta-processa.line-flow-dashed.tooltip` | tooltip | Штриховая линия тока — переход пока не обеспечен: может прерваться или затянуться | 100 | approved |
| `karta.karta-processa.line-flow-dashed.label` | label | переход не обеспечен | 40 | approved |
| `karta.karta-processa.line-handover.tooltip` | tooltip | Передача хода без встречи — участник закончил свою часть, следующий продолжает у себя | 100 | approved |
| `karta.karta-processa.line-handover.label` | label | передача хода | 40 | approved |
| `karta.karta-processa.line-back.tooltip` | tooltip | Возврат — поток идёт назад, и ранняя точка проходит так же, как в первый раз | 100 | approved |
| `karta.karta-processa.line-back.label` | label | возврат | 40 | approved |
| `karta.karta-processa.line-parallel.tooltip` | tooltip | Параллельные ветки — поток идёт по ним разом, без развилки | 100 | approved |
| `karta.karta-processa.line-parallel.label` | label | параллельные ветки | 40 | approved |
| `karta.karta-processa.line-whisker.tooltip` | tooltip | Вход вне основного сценария — ещё один старт, который ведёт прямо в эту точку | 100 | approved |
| `karta.karta-processa.line-whisker.label` | label | вход вне сценария | 40 | approved |
| `karta.karta-processa.line-interaction-sync.tooltip` | tooltip | Взаимодействие — участники в одной ситуации одновременно: встреча, звонок, приём | 100 | approved |
| `karta.karta-processa.line-interaction-sync.label` | label | взаимодействие | 40 | approved |
| `karta.karta-processa.line-interaction-directed.tooltip` | tooltip | Направленное взаимодействие — передача сигнала, вещи или документа. Стрелка — у получателя | 100 | approved |
| `karta.karta-processa.line-interaction-directed.label` | label | направленное взаимодействие | 40 | approved |
| `karta.karta-processa.line-interaction-delay.tooltip` | tooltip | Взаимодействие с задержкой — получатель получает позже. Время и причина — на линии | 100 | approved |
| `karta.karta-processa.line-interaction-delay.label` | label | взаимодействие с задержкой | 40 | approved |
| `karta.karta-processa.area-grey-zone.tooltip` | tooltip | Серая зона — понимание мутное. Пока она есть, карта не закончена | 100 | approved |
| `karta.karta-processa.area-grey-zone.label` | label | серая зона | 40 | approved |
| `karta.karta-processa.area-blank.tooltip` | tooltip | Белое пятно — понимания нет. Пока оно есть, карта не закончена | 100 | approved |
| `karta.karta-processa.area-blank.label` | label | белое пятно | 40 | approved |
| `karta.karta-processa.area-corridor.tooltip` | tooltip | Коридор — между двумя событиями в любой момент возможны отмена, отказ или возврат | 100 | approved |
| `karta.karta-processa.area-corridor.label` | label | коридор | 40 | approved |
| `karta.karta-processa.corridor.aria` | aria | {open, select, true {Коридор после «{from}»} other {Коридор от «{from}» до «{to}»}} | 160 | approved |
| `karta.karta-processa.area-stage.tooltip` | tooltip | Этап — отрезок процесса: начинается своим первым узлом и длится до следующего этапа | 100 | approved |
| `karta.karta-processa.area-lane.tooltip` | tooltip | Дорожка участника. Каждая следующая обслуживает ту, что выше | 100 | approved |
| `karta.karta-processa.block-channels.tooltip` | tooltip | Каналы — русла, по которым идут люди, вещи и информация | 100 | approved |
| `karta.karta-processa.block-in.tooltip` | tooltip | Вход — данные и вещи, которые есть к этому моменту | 100 | approved |
| `karta.karta-processa.block-actions.tooltip` | tooltip | Действия — что участник делает в точке | 100 | approved |
| `karta.karta-processa.block-barriers.tooltip` | tooltip | Барьер — что мешает участнику в этой точке. После «→» — средство его снять | 100 | approved |
| `karta.karta-processa.block-means.tooltip` | tooltip | Средства — чем точка работает: инструменты, системы, оснащение | 100 | approved |
| `karta.karta-processa.block-out.tooltip` | tooltip | Выход — что получается в этот момент: данные, вещи, решение или состояние человека | 100 | approved |
| `karta.karta-processa.block-means-status.tooltip` | tooltip | {status, select, ready {Есть — уже работает} building {Строим — решено построить} other {Кандидат — предложено, не решено}} | 100 | approved |
| `karta.karta-processa.line-whisker-event.tooltip` | tooltip | Ус к событию — событие наступает по итогу этой точки и запускает свои цепочки | 100 | approved |
| `karta.karta-processa.line-channel.tooltip` | tooltip | Канал перехода — русло, по которому идут люди, вещи или информация | 100 | approved |
| `karta.karta-processa.node-channel.tooltip` | tooltip | Канал: {channel} | 140 | approved |
| `karta.karta-processa.node.aria` | aria | {kind, select, point {Точка «{name}»} trigger {Триггер «{name}»} event {Событие «{name}»} other {«{name}»}} | 160 | approved |
| `karta.karta-processa.node-channels.aria` | aria | Каналы: {channels} | 200 | approved |
| `karta.karta-processa.map-desc.aria` | aria | {lanes, plural, one {# дорожка} few {# дорожки} many {# дорожек} other {# дорожки}}, {nodes, plural, one {# узел} few {# узла} many {# узлов} other {# узла}}; {level} | 80 | approved |
| `karta.karta-processa.channel-filter.action` | action | Каналы | 20 | approved |
| `karta.karta-processa.channel-filter.tooltip` | tooltip | Узлы с выбранными каналами — ярко, остальные — бледнее. Карта не меняется | 140 | approved |
| `karta.karta-processa.channel-filter.aria` | aria | Выделить узлы по каналам | 40 | approved |
| `karta.karta-processa.channel-filter-on.aria` | aria | Каналы: выбрано {count}, узлов с ними: {shown} из {total} | 120 | approved |
| `karta.karta-processa.channel-filter.section-title` | section-title | Каналы карты | 40 | approved |
| `karta.karta-processa.channel-filter-reset.action` | action | Сбросить | 20 | approved |
| `karta.karta-processa.channel-filter-chosen.aria` | aria | Выбранные каналы | 40 | approved |
| `karta.karta-processa.channel-filter-empty.hint` | hint | Выберите канал и направление — остальные узлы станут бледнее | 100 | approved |
| `karta.karta-processa.channel-filter-in.label` | label | вход | 20 | approved |
| `karta.karta-processa.channel-filter-out.label` | label | выход | 20 | approved |
| `karta.karta-processa.channel-filter-any.label` | label | любое | 20 | approved |
| `karta.karta-processa.channel-filter-in.tooltip` | tooltip | Узлы, куда приходит по этому каналу | 100 | approved |
| `karta.karta-processa.channel-filter-out.tooltip` | tooltip | Узлы, откуда уходит по этому каналу | 100 | approved |
| `karta.karta-processa.channel-filter-any.tooltip` | tooltip | Узлы с этим каналом — на входе, на выходе или среди каналов | 100 | approved |
| `karta.karta-processa.channel-filter-dir-off.tooltip` | tooltip | На карте нет узлов с этим каналом в этом направлении | 100 | approved |
| `karta.karta-processa.channel-filter-in.aria` | aria | {channel} — на вход | 120 | approved |
| `karta.karta-processa.channel-filter-out.aria` | aria | {channel} — на выход | 120 | approved |
| `karta.karta-processa.channel-filter-any.aria` | aria | {channel} — любое направление | 120 | approved |
| `karta.karta-processa.channel-filter-remove.aria` | aria | Снять: {choice} | 140 | approved |
| `karta.karta-processa.channel-filter-shown.status` | status | Узлов с этими каналами: {shown} из {total} | 60 | approved |
| `karta.karta-processa.channel-filter-none.status` | status | Ни один узел не подходит | 40 | approved |
| `karta.karta-processa.node-channel-in.tooltip` | tooltip | Вход по каналу: {channel} | 140 | approved |
| `karta.karta-processa.node-channel-out.tooltip` | tooltip | Выход по каналу: {channel} | 140 | approved |
| `karta.karta-processa.node-channels-in.aria` | aria | Вход по каналам: {channels} | 200 | approved |
| `karta.karta-processa.node-channels-out.aria` | aria | Выход по каналам: {channels} | 200 | approved |
| `karta.karta-processa.block-condition.tooltip` | tooltip | Когда бывает — при каком условии проходят опциональную точку | 100 | approved |
| `karta.karta-processa.block-outside.tooltip` | tooltip | Вне контроля — почему на точку не влияют на ближайшем шаге | 100 | approved |
| `karta.karta-processa.block-table.tooltip` | tooltip | Таблица решений — какие условия к какому вердикту ведут. Поток из точки идёт одной линией | 100 | approved |
| `karta.karta-processa.block-thoughts.tooltip` | tooltip | Мысли — что участник думает в этой точке, его словами | 100 | approved |
| `karta.karta-processa.block-feelings.tooltip` | tooltip | Чувства — что участник чувствует в этой точке | 100 | approved |
| `karta.karta-processa.block-insights.tooltip` | tooltip | Инсайты — что команда поняла о точке на сессии | 100 | approved |
| `karta.karta-processa.block-ideas.tooltip` | tooltip | Идеи — что можно изменить в этой точке | 100 | approved |
| `karta.karta-processa.slice-sync.caption` | caption | одновременно — встреча | 40 | approved |
| `karta.karta-processa.slice-pass.caption` | caption | одновременно — передача: «{from}» → «{to}» | 130 | approved |
| `karta.karta-processa.slice-pass-brief.caption` | caption | одновременно — передача | 40 | approved |
| `karta.karta-processa.slice-mark.caption` | caption | одновременно — веха по итогу «{of}» | 130 | approved |
| `karta.karta-processa.slice-mark-brief.caption` | caption | одновременно — веха | 40 | approved |
| `karta.karta-processa.slice-parallel.caption` | caption | параллельно — обе ветки после «{after}» | 90 | approved |
| `karta.karta-processa.slice-or.caption` | caption | или — ветки триггера «{after}» | 90 | approved |
| `karta.karta-processa.slice-flow.caption` | caption | тот же столбец — по порядку: «{from}» → «{to}» | 130 | approved |
| `karta.karta-processa.slice-flow-brief.caption` | caption | тот же столбец — по порядку | 40 | approved |
| `karta.karta-processa.slice-none.caption` | caption | тот же столбец — связи нет, порядок не задан | 60 | approved |
| `karta.karta-processa.slice-background.caption` | caption | фоном: в любой момент от «{from}» до «{to}» | 110 | approved |
| `karta.karta-processa.slice-background-open.caption` | caption | фоном: в любой момент после «{from}» | 90 | approved |
| `karta.karta-processa.slice-periodic.caption` | caption | фоном, {period}: от «{from}» до «{to}» | 110 | approved |
| `karta.karta-processa.slice-periodic-open.caption` | caption | фоном, {period}: после «{from}» | 90 | approved |
| `karta.karta-processa.slice-window.caption` | caption | фоном: от «{from}» до «{to}» | 100 | approved |
| `karta.karta-processa.slice-window-open.caption` | caption | фоном: после «{from}» | 80 | approved |
| `karta.karta-processa.start-hint-point.hint` | hint | Наведите на точку — появится карточка с тем, что под ней | 60 | approved |
| `karta.karta-processa.start-hint-line.hint` | hint | Наведите на линию — подсветятся знаки на её концах | 60 | approved |
| `karta.karta-processa.start-hint-key.hint` | hint | Ctrl+Q — подробности под всеми точками | 60 | approved |
| `karta.karta-processa.start-hint-close.tooltip` | tooltip | Закрыть подсказку | 40 | approved |
| `karta.kommentarii-elementa.title.section-title` | section-title | Комментарии: {count} | 50 | approved |
| `karta.kommentarii-elementa.reply.action` | action | Ответить | 20 | approved |
| `karta.kommentarii-elementa.resolve.action` | action | Решить комментарий | 30 | approved |
| `karta.kommentarii-elementa.reopen.action` | action | Открыть снова | 20 | approved |
| `karta.kommentarii-elementa.remove.tooltip` | tooltip | Удалить комментарий | 40 | approved |
| `karta.kommentarii-elementa.reply-to.caption` | caption | Ответ на комментарий: {author}, {time} | 70 | approved |
| `karta.kommentarii-elementa.reply-cancel.action` | action | Отмена | 20 | approved |
| `karta.kommentarii-elementa.at-point.caption` | caption | Комментарий встанет у точки «{point}»: у {kind, select, link {линии} other {барьера}} нет своего адреса | 100 | approved |
| `karta.kommentarii-elementa.text.label` | label | Комментарий | 30 | approved |
| `karta.kommentarii-elementa.text.hint` | hint | Вопрос, сомнение или поправка — себе и тому, кому передадут карту | 90 | approved |
| `karta.kommentarii-elementa.text.error` | error | Введите текст комментария | 70 | approved |
| `karta.kommentarii-elementa.error-action.inline-message` | inline-message | Кабинет не записал комментарий, но текст не пропал — повторите | 100 | approved |
| `karta.kommentarii-elementa.retry.action` | action | Повторить | 20 | approved |
| `karta.kommentarii-elementa.comment.action` | action | Прокомментировать | 20 | approved |
| `karta.kommentarii-elementa.at-sign.caption` | caption | Комментарий встанет у {sign, select, event {события} trigger {триггера} other {точки}} «{point}»: у {kind, select, link {линии} other {барьера}} нет своего адреса | 100 | approved |
| `karta.kommentarii-elementa.status-open.caption` | caption | открыт | 12 | approved |
| `karta.kommentarii-elementa.status-done.caption` | caption | решён: {author}, {time} | 50 | approved |
| `karta.kommentarii-karty.title.section-title` | section-title | Комментарии карты | 40 | approved |
| `karta.kommentarii-karty.open.section-title` | section-title | Открытые: {count} | 40 | approved |
| `karta.kommentarii-karty.done.section-title` | section-title | Решённые: {count} | 40 | approved |
| `karta.kommentarii-karty.empty.empty` | empty | Комментариев нет. Вопрос или сомнение оставляют у элемента: выберите знак и откройте «Комментарии» | 120 | approved |
| `karta.kommentarii-karty.open-empty.empty` | empty | Открытых нет: все решены | 60 | approved |
| `karta.kommentarii-karty.replies.caption` | caption | {count, plural, one {# ответ} few {# ответа} many {# ответов} other {# ответа}} | 20 | approved |
| `karta.metki.title.section-title` | section-title | Метки «перепроверить» | 50 | approved |
| `karta.metki.recheck.inline-message` | inline-message | Перепроверить: то, на что элемент опирается, изменилось | 100 | approved |
| `karta.metki.recheck.action` | action | Снять метку | 20 | approved |
| `karta.metki.add.section-title` | section-title | Добавить метку | 50 | approved |
| `karta.metki.why.label` | label | Что изменилось и что проверить | 40 | approved |
| `karta.metki.why.error` | error | Укажите, что изменилось и что проверить | 70 | approved |
| `karta.metki.add.action` | action | Добавить метку | 20 | approved |
| `karta.metki.no-mark.empty` | empty | Метки нет | 60 | approved |
| `karta.nakhodki-i-probely.loading-initial.status` | status | Проверка карты идёт | 40 | approved |
| `karta.nakhodki-i-probely.error-load.inline-message` | inline-message | Кабинет не открыл находки проверки. Остальное работает | 100 | approved |
| `karta.nakhodki-i-probely.retry.action` | action | Повторить | 20 | approved |
| `karta.nakhodki-i-probely.empty-first-run.empty` | empty | Находок нет | 120 | approved |
| `karta.nakhodki-i-probely.not-run.caption` | caption | {kind, select, check {Проверка карты ещё не запускалась} other {Смысловой аудит ещё не запускали}} | 70 | approved |
| `karta.nakhodki-i-probely.title.section-title` | section-title | Что разобрать | 50 | approved |
| `karta.nakhodki-i-probely.next-zone.action` | action | К следующей зоне | 20 | approved |
| `karta.nakhodki-i-probely.zone-position.status` | status | Зона {position} из {count} | 40 | approved |
| `karta.nakhodki-i-probely.spot-zone.caption` | caption | {kind} · {position} из {count} | 40 | approved |
| `karta.nakhodki-i-probely.spot-off.tooltip` | tooltip | Снять подсветку | 40 | approved |
| `karta.nakhodki-i-probely.no-zones.tooltip` | tooltip | Серых зон и белых пятен на карте нет | 60 | approved |
| `karta.nakhodki-i-probely.collapse.tooltip` | tooltip | Свернуть панель | 40 | approved |
| `karta.nakhodki-i-probely.findings.section-title` | section-title | Находки проверки: {count} | 50 | approved |
| `karta.nakhodki-i-probely.kind-check.badge` | badge | Проверка карты | 20 | approved |
| `karta.nakhodki-i-probely.kind-audit.badge` | badge | Смысловой аудит | 20 | approved |
| `karta.nakhodki-i-probely.risk.label` | label | Чем грозит | 30 | approved |
| `karta.nakhodki-i-probely.suggestion.label` | label | Как исправить | 30 | approved |
| `karta.nakhodki-i-probely.evidence.label` | label | Основание | 30 | approved |
| `karta.nakhodki-i-probely.zones.section-title` | section-title | Серые зоны и белые пятна: {count} | 50 | approved |
| `karta.nakhodki-i-probely.changes.section-title` | section-title | Неразобранные правки: {count} | 50 | approved |
| `karta.nakhodki-i-probely.zones-empty.empty` | empty | Серых зон и белых пятен на карте нет | 120 | approved |
| `karta.nakhodki-i-probely.ask-who.label` | label | Кого спросить | 30 | approved |
| `karta.nakhodki-i-probely.ask-what.label` | label | Что спросить | 30 | approved |
| `karta.nakhodki-i-probely.zone-span.caption` | caption | от «{from}» до «{to}» | 130 | approved |
| `karta.nakhodki-i-probely.zone-point.caption` | caption | у {kind, select, trigger {триггера} event {события} other {точки}} «{point}» | 100 | approved |
| `karta.nakhodki-i-probely.zone-close.label` | label | Как закрыть | 30 | approved |
| `karta.nakhodki-i-probely.zone-close.caption` | caption | Выясните это на встрече, допишите карту и уберите зону | 90 | approved |
| `karta.nakhodki-i-probely.ask-what.hint` | hint | Вопрос на строку | 60 | approved |
| `karta.nakhodki-i-probely.empty.empty` | empty | Разбирать нечего: правок агента без ответа, находок и серых зон нет | 120 | approved |
| `karta.nakhodki-i-probely.open-element.action` | action | Открыть элемент | 30 | approved |
| `karta.otvet-na-nakhodku.title.section-title` | section-title | Ответ на находку | 50 | approved |
| `karta.otvet-na-nakhodku.error-not-answered.caption` | caption | Ошибку ответом не закрыть, её исправляют | 70 | approved |
| `karta.otvet-na-nakhodku.act-only.caption` | caption | Ответ не нужен: сделайте это, и находка уйдёт | 70 | approved |
| `karta.otvet-na-nakhodku.answer-choice.label` | label | Ответ | 30 | approved |
| `karta.otvet-na-nakhodku.answer-fix.label` | label | Нужна правка | 30 | approved |
| `karta.otvet-na-nakhodku.answer-accepted.label` | label | Так задумано | 30 | approved |
| `karta.otvet-na-nakhodku.answer-false.label` | label | Находка ложная | 30 | approved |
| `karta.otvet-na-nakhodku.answer-choice.error` | error | Выберите ответ | 70 | approved |
| `karta.otvet-na-nakhodku.answer-why.label` | label | Почему | 30 | approved |
| `karta.otvet-na-nakhodku.answer-why.error` | error | Напишите почему: без этого ответ не записать | 70 | approved |
| `karta.otvet-na-nakhodku.answer.action` | action | Ответить | 20 | approved |
| `karta.otvet-na-nakhodku.answer-undo.action` | action | Отменить | 20 | approved |
| `karta.podrobnosti-elementa.findings.section-title` | section-title | Находки проверки: {count} | 50 | approved |
| `karta.podrobnosti-elementa.to-findings.link` | link | К находкам | 40 | approved |
| `karta.podrobnosti-elementa.properties.section-title` | section-title | Свойства | 50 | approved |
| `karta.podrobnosti-elementa.row.label` | label | Ряд | 30 | approved |
| `karta.podrobnosti-elementa.joint.label` | label | Ещё участвуют | 30 | approved |
| `karta.podrobnosti-elementa.flag-on.caption` | caption | да | 10 | approved |
| `karta.podrobnosti-elementa.lines.section-title` | section-title | Линии: {count} | 50 | approved |
| `karta.podrobnosti-elementa.lines-from.label` | label | Откуда | 30 | approved |
| `karta.podrobnosti-elementa.lines-to.label` | label | Куда | 30 | approved |
| `karta.podrobnosti-elementa.lines-contact.label` | label | Взаимодействия | 30 | approved |
| `karta.podrobnosti-elementa.no-lines.empty` | empty | Линий пока нет. Добавить линию — «Соединить» в меню «Ещё» | 120 | approved |
| `karta.podrobnosti-elementa.no-lines-read.empty` | empty | Линий нет | 120 | approved |
| `karta.podrobnosti-elementa.width.tooltip` | tooltip | Потяните, чтобы изменить ширину. Двойное нажатие вернёт обычную | 100 | approved |
| `karta.podrobnosti-elementa.nested-map.section-title` | section-title | Вложенная карта | 50 | approved |
| `karta.podrobnosti-elementa.source.section-title` | section-title | Откуда факт | 50 | approved |
| `karta.podrobnosti-elementa.passport-name.label` | label | Название процесса | 30 | approved |
| `karta.podrobnosti-elementa.passport-name.error` | error | Укажите название процесса | 70 | approved |
| `karta.podrobnosti-elementa.passport-purpose.label` | label | Цель картирования | 30 | approved |
| `karta.podrobnosti-elementa.passport-limit.error` | error | Сократите до {max} знаков | 70 | approved |
| `karta.podrobnosti-elementa.passport-system.label` | label | Целевая система | 30 | approved |
| `karta.podrobnosti-elementa.passport-system.hint` | hint | Вся деятельность вокруг процесса, а не одно приложение | 90 | approved |
| `karta.podrobnosti-elementa.passport-position.label` | label | Мыслительная позиция | 30 | approved |
| `karta.podrobnosti-elementa.passport-position.hint` | hint | Чьими глазами видят процесс | 90 | approved |
| `karta.podrobnosti-elementa.passport-perspective.label` | label | Перспектива | 30 | approved |
| `karta.podrobnosti-elementa.passport-start.label` | label | С чего процесс начинается | 30 | approved |
| `karta.podrobnosti-elementa.passport-end.label` | label | Чем процесс кончается | 30 | approved |
| `karta.podrobnosti-elementa.passport-context.label` | label | Контекст создания | 30 | approved |
| `karta.podrobnosti-elementa.passport-authors.label` | label | Авторы | 30 | approved |
| `karta.podrobnosti-elementa.passport-pair.label` | label | Пара | 30 | approved |
| `karta.podrobnosti-elementa.passport-legend.label` | label | Свои знаки | 30 | approved |
| `karta.podrobnosti-elementa.passport-legend.hint` | hint | Свой знак и что он значит — строкой | 90 | approved |
| `karta.podrobnosti-elementa.passport-done.action` | action | Закончить правку | 20 | approved |
| `karta.podrobnosti-elementa.lane-points.section-title` | section-title | Точки: {count} | 50 | approved |
| `karta.podrobnosti-elementa.width.aria` | aria | Ширина панели | 40 | approved |
| `karta.podrobnosti-elementa.content.aria` | aria | Подробности элемента | 40 | approved |
| `karta.podrobnosti-elementa.line-open.aria` | aria | Свойства линии: «{from}» → «{to}» | 220 | approved |
| `karta.podrobnosti-elementa.flag-off.caption` | caption | нет | 8 | approved |
| `karta.podrobnosti-elementa.open-lane.tooltip` | tooltip | Открыть дорожку | 40 | approved |
| `karta.podrobnosti-elementa.open-lane.aria` | aria | Открыть дорожку: {name} | 80 | approved |
| `karta.podrobnosti-elementa.not-filled.caption` | caption | Не заполнено | 20 | approved |
| `karta.podrobnosti-elementa.fill.tooltip` | tooltip | Заполнить: {label} | 60 | approved |
| `karta.podrobnosti-elementa.switch-on.tooltip` | tooltip | Включить: {label} | 60 | approved |
| `karta.podrobnosti-elementa.lane-point-barriers.aria` | aria | Барьеры: {count} | 30 | approved |
| `karta.podrobnosti-elementa.lane-point-finding.aria` | aria | Есть находка | 30 | approved |
| `karta.podrobnosti-elementa.lane-point-comments.aria` | aria | Открытые комментарии: {count} | 40 | approved |
| `karta.podrobnosti-elementa.lane-contact.caption` | caption | Линии взаимодействия: {count} | 30 | approved |
| `karta.podrobnosti-elementa.row-channel.caption` | caption | канал: {channel} | 40 | approved |
| `karta.podrobnosti-elementa.properties-jump.tooltip` | tooltip | Свойства: {count} | 30 | approved |
| `karta.polnota-karty.title.section-title` | section-title | Полнота карты | 50 | approved |
| `karta.polnota-karty.promote.action` | action | Сделать устойчивой | 30 | approved |
| `karta.polnota-karty.reopen.action` | action | Вернуть в работу | 30 | approved |
| `karta.polnota-karty.promote-confirm.confirm-title` | confirm-title | Сделать карту «{map}» устойчивой? | 120 | approved |
| `karta.polnota-karty.promote-confirm.confirm-body` | confirm-body | Устойчивую карту только читают и комментируют | 110 | approved |
| `karta.polnota-karty.promote-back.confirm-body` | confirm-body | Чтобы её дополнить, верните карту в работу | 110 | approved |
| `karta.polnota-karty.promote-cancel.action` | action | Отмена | 20 | approved |
| `karta.polnota-karty.promote-submit.action` | action | Сделать устойчивой | 30 | approved |
| `karta.pravka-karty.add.action` | action | Добавить | 20 | approved |
| `karta.pravka-karty.add-lane.action` | action | Дорожка | 20 | approved |
| `karta.pravka-karty.add-point.action` | action | Точка | 20 | approved |
| `karta.pravka-karty.need-lane.tooltip` | tooltip | Сначала добавьте дорожку | 60 | approved |
| `karta.pravka-karty.add-trigger.action` | action | Триггер | 20 | approved |
| `karta.pravka-karty.add-event.action` | action | Событие | 20 | approved |
| `karta.pravka-karty.add-barrier.action` | action | Барьер | 20 | approved |
| `karta.pravka-karty.need-point.tooltip` | tooltip | Сначала выберите точку | 60 | approved |
| `karta.pravka-karty.add-stage.action` | action | Этап | 20 | approved |
| `karta.pravka-karty.need-node.tooltip` | tooltip | Сначала выберите точку, триггер или событие | 60 | approved |
| `karta.pravka-karty.add-zone.action` | action | Серая зона | 20 | approved |
| `karta.pravka-karty.add-corridor.action` | action | Коридор | 20 | approved |
| `karta.pravka-karty.need-event.tooltip` | tooltip | Сначала выберите событие | 60 | approved |
| `karta.pravka-karty.connect.tooltip` | tooltip | Соединить | 40 | approved |
| `karta.pravka-karty.connect-about.tooltip` | tooltip | Соединить: укажите два узла, линию карта проложит сама | 100 | approved |
| `karta.pravka-karty.move.tooltip` | tooltip | Перенести | 40 | approved |
| `karta.pravka-karty.move-about.tooltip` | tooltip | Перенести: укажите дорожку и столбец, линии пойдут следом | 100 | approved |
| `karta.pravka-karty.remove.tooltip` | tooltip | Удалить | 40 | approved |
| `karta.pravka-karty.undo.tooltip` | tooltip | Отменить | 40 | approved |
| `karta.pravka-karty.nothing-to-undo.tooltip` | tooltip | Отменять пока нечего | 60 | approved |
| `karta.pravka-karty.mode-connect.status` | status | Выберите второй узел: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.link-exists.status` | status | Выберите другой узел: такая линия уже есть | 90 | approved |
| `karta.pravka-karty.mode-connect-first.status` | status | Выберите первый узел: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-move.status` | status | Выберите дорожку и столбец: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-move-first.status` | status | Выберите, что перенести: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-place.status` | status | Выберите место нового элемента: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-zone-first.status` | status | Выберите первую точку участка: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-zone.status` | status | Выберите последнюю точку участка: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-cancel.action` | action | Отмена | 20 | approved |
| `karta.pravka-karty.point-name.label` | label | Имя точки | 30 | approved |
| `karta.pravka-karty.point-name.error` | error | Укажите имя точки | 70 | approved |
| `karta.pravka-karty.lane-name.label` | label | Роль | 30 | approved |
| `karta.pravka-karty.lane-name.error` | error | Укажите роль | 70 | approved |
| `karta.pravka-karty.lane-kind.label` | label | Актор или агент | 30 | approved |
| `karta.pravka-karty.lane-kind.hint` | hint | Актор волен сойти с линий, агент служит процессу | 90 | approved |
| `karta.pravka-karty.lane-kind.error` | error | Выберите: актор или агент | 70 | approved |
| `karta.pravka-karty.trigger-question.label` | label | Вопрос триггера | 30 | approved |
| `karta.pravka-karty.trigger-question.error` | error | Укажите вопрос триггера | 70 | approved |
| `karta.pravka-karty.event-name.label` | label | Что произошло | 30 | approved |
| `karta.pravka-karty.event-name.error` | error | Укажите, что произошло | 70 | approved |
| `karta.pravka-karty.barrier-text.label` | label | Что мешает | 30 | approved |
| `karta.pravka-karty.barrier-text.error` | error | Укажите, что мешает | 70 | approved |
| `karta.pravka-karty.zone-span.label` | label | Участок | 30 | approved |
| `karta.pravka-karty.zone-span.caption` | caption | от «{from}» до «{to}» | 60 | approved |
| `karta.pravka-karty.zone-span-change.action` | action | Изменить участок | 30 | approved |
| `karta.pravka-karty.zone-note.label` | label | Что неясно | 30 | approved |
| `karta.pravka-karty.stage-name.label` | label | Имя этапа | 30 | approved |
| `karta.pravka-karty.stage-name.error` | error | Укажите имя этапа | 70 | approved |
| `karta.pravka-karty.corridor-event.label` | label | Событие внутри коридора | 30 | approved |
| `karta.pravka-karty.corridor-event.error` | error | Выберите событие этой карты | 70 | approved |
| `karta.pravka-karty.properties.tooltip` | tooltip | Свойства элемента | 40 | approved |
| `karta.pravka-karty.point-properties.section-title` | section-title | Свойства точки | 50 | approved |
| `karta.pravka-karty.point-lane.label` | label | Дорожка | 30 | approved |
| `karta.pravka-karty.point-basis.label` | label | Основание | 30 | approved |
| `karta.pravka-karty.point-control.label` | label | Вне контроля | 30 | approved |
| `karta.pravka-karty.point-control-reason.label` | label | Почему вне контроля | 30 | approved |
| `karta.pravka-karty.point-optional.label` | label | Опциональная | 30 | approved |
| `karta.pravka-karty.point-condition.label` | label | Когда бывает | 30 | approved |
| `karta.pravka-karty.point-wip.label` | label | В разработке | 30 | approved |
| `karta.pravka-karty.point-edge.label` | label | Граница | 30 | approved |
| `karta.pravka-karty.point-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.lane-properties.section-title` | section-title | Свойства дорожки | 50 | approved |
| `karta.pravka-karty.lane-form.label` | label | Человек или машина | 30 | approved |
| `karta.pravka-karty.lane-external.label` | label | Внешний участник | 30 | approved |
| `karta.pravka-karty.lane-rows.label` | label | Ряды | 30 | approved |
| `karta.pravka-karty.lane-rows.hint` | hint | Подпись ряда — строкой | 90 | approved |
| `karta.pravka-karty.lane-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.trigger-properties.section-title` | section-title | Свойства триггера | 50 | approved |
| `karta.pravka-karty.trigger-lane.label` | label | Дорожка | 30 | approved |
| `karta.pravka-karty.trigger-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.event-properties.section-title` | section-title | Свойства события | 50 | approved |
| `karta.pravka-karty.event-role.label` | label | Назначение | 30 | approved |
| `karta.pravka-karty.event-lane.label` | label | Дорожка | 30 | approved |
| `karta.pravka-karty.event-attach.label` | label | Точка вехи | 30 | approved |
| `karta.pravka-karty.event-source.label` | label | Система-источник | 30 | approved |
| `karta.pravka-karty.event-code.label` | label | Код сигнала | 30 | approved |
| `karta.pravka-karty.event-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.link-properties.section-title` | section-title | Свойства линии | 50 | approved |
| `karta.pravka-karty.link-type.label` | label | Вид линии | 30 | approved |
| `karta.pravka-karty.link-type.error` | error | Взаимодействие бывает только между точками разных дорожек | 70 | approved |
| `karta.pravka-karty.link-label.label` | label | Подпись линии | 30 | approved |
| `karta.pravka-karty.link-label.error` | error | Сократите подпись линии до {max} знаков | 70 | approved |
| `karta.pravka-karty.link-gap.label` | label | Штриховая | 30 | approved |
| `karta.pravka-karty.link-back.label` | label | Возврат | 30 | approved |
| `karta.pravka-karty.link-direction.label` | label | Направление | 30 | approved |
| `karta.pravka-karty.link-channel.label` | label | Канал | 30 | approved |
| `karta.pravka-karty.link-delay-time.label` | label | Задержка — сколько | 30 | approved |
| `karta.pravka-karty.link-delay-reason.label` | label | Задержка — почему | 30 | approved |
| `karta.pravka-karty.zone-properties.section-title` | section-title | Свойства серой зоны | 50 | approved |
| `karta.pravka-karty.zone-kind.label` | label | Вид | 30 | approved |
| `karta.pravka-karty.zone-lanes.label` | label | Дорожки | 30 | approved |
| `karta.pravka-karty.stage-properties.section-title` | section-title | Свойства этапа | 50 | approved |
| `karta.pravka-karty.stage-from.label` | label | С какого узла начинается | 30 | approved |
| `karta.pravka-karty.stage-from.error` | error | Выберите точку, триггер или событие этой карты | 70 | approved |
| `karta.pravka-karty.corridor-properties.section-title` | section-title | Свойства коридора | 50 | approved |
| `karta.pravka-karty.corridor-from.label` | label | Начало — событие | 30 | approved |
| `karta.pravka-karty.corridor-from.error` | error | Выберите событие, с которого коридор начинается | 70 | approved |
| `karta.pravka-karty.corridor-to.label` | label | Конец — событие | 30 | approved |
| `karta.pravka-karty.corridor-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.sign-menu.tooltip` | tooltip | Ещё | 40 | approved |
| `karta.pravka-karty.sign-edit.action` | action | Изменить | 20 | approved |
| `karta.pravka-karty.sign-connect.action` | action | Соединить | 20 | approved |
| `karta.pravka-karty.sign-move.action` | action | Перенести | 20 | approved |
| `karta.pravka-karty.lane-up.action` | action | Перенести выше | 20 | approved |
| `karta.pravka-karty.lane-down.action` | action | Перенести ниже | 20 | approved |
| `karta.pravka-karty.sign-comment.action` | action | К комментариям | 20 | approved |
| `karta.pravka-karty.sign-remove.action` | action | Удалить | 20 | approved |
| `karta.pravka-karty.point-lane.error` | error | Выберите дорожку этой карты | 70 | approved |
| `karta.pravka-karty.limit.error` | error | Сократите до {max} знаков | 70 | approved |
| `karta.pravka-karty.undo-keys.tooltip` | tooltip | Отменить (Ctrl+Z) | 40 | approved |
| `karta.pravka-karty.not-set.label` | label | Не указано | 20 | approved |
| `karta.pravka-karty.lane-note.placeholder` | placeholder | Кто это — одной строкой | 40 | approved |
| `karta.pravka-karty.need-points.tooltip` | tooltip | Сначала добавьте точку | 60 | approved |
| `karta.pravka-karty.stage-exists.tooltip` | tooltip | С этого столбца уже начинается этап | 60 | approved |
| `karta.pravka-karty.corridor-event.empty` | empty | Других событий на карте нет — сначала добавьте событие | 120 | approved |
| `karta.pravka-karty.corridor-to.hint` | hint | Без конца коридор открыт | 90 | approved |
| `karta.stolknovenie-pravok.title.section-title` | section-title | Две правки в одном месте | 50 | approved |
| `karta.stolknovenie-pravok.choose.hint` | hint | Подтвердите одну правку: останется она | 90 | approved |
| `karta.stolknovenie-pravok.before.label` | label | Было | 20 | approved |
| `karta.stolknovenie-pravok.current.label` | label | Действующая | 30 | approved |
| `karta.stolknovenie-pravok.keep-current.action` | action | Подтвердить действующую | 30 | approved |
| `karta.stolknovenie-pravok.incoming.label` | label | Пришедшая | 30 | approved |
| `karta.stolknovenie-pravok.take-incoming.action` | action | Подтвердить пришедшую | 30 | approved |
| `karta.stolknovenie-pravok.before.tooltip` | tooltip | Значение до обеих правок | 40 | approved |
| `karta.stolknovenie-pravok.current.tooltip` | tooltip | Правка, которая сейчас на карте | 40 | approved |
| `karta.stolknovenie-pravok.incoming.tooltip` | tooltip | Пришла со старой версией карты | 40 | approved |
| `karta.stolknovenie-pravok.result.status` | status | {result, select, kept {Оставлена действующая} other {Оставлена пришедшая}} | 40 | approved |
| `karta.stolknovenie-pravok.answer-undo.action` | action | Отменить | 20 | approved |
| `karta.svyazi-s-metodami.title.section-title` | section-title | Связи с методами: {count} | 50 | approved |
| `karta.svyazi-s-metodami.missing.caption` | caption | Запись не найдена: {method} | 70 | approved |
| `karta.svyazi-s-metodami.neighbour-off.caption` | caption | Приложение «{method}» не запущено: запись можно прочитать в стратегии заказчика | 100 | approved |
| `karta.svyazi-s-metodami.open-neighbour.link` | link | Открыть в «{method}» | 40 | approved |
| `karta.svyazi-s-metodami.why-confirm.action` | action | Подтвердить пояснение | 30 | approved |
| `karta.svyazi-s-metodami.edit.action` | action | Изменить связь | 20 | approved |
| `karta.svyazi-s-metodami.edit-done.action` | action | Закончить правку | 20 | approved |
| `karta.svyazi-s-metodami.ask.action` | action | К комментариям | 20 | approved |
| `karta.svyazi-s-metodami.remove.tooltip` | tooltip | Удалить связь | 40 | approved |
| `karta.svyazi-s-metodami.new.section-title` | section-title | Новая связь | 50 | approved |
| `karta.svyazi-s-metodami.address.label` | label | Адрес записи | 30 | approved |
| `karta.svyazi-s-metodami.address.hint` | hint | Как в стратегии: код метода или части стратегии, вид и id записи | 90 | approved |
| `karta.svyazi-s-metodami.address.error` | error | Проверьте адрес: такой записи в стратегии нет | 70 | approved |
| `karta.svyazi-s-metodami.address-direction.error` | error | Эта запись опирается на карту: связь ставят с её стороны | 70 | approved |
| `karta.svyazi-s-metodami.rel.label` | label | Род связи | 30 | approved |
| `karta.svyazi-s-metodami.rel.error` | error | Выберите род связи | 70 | approved |
| `karta.svyazi-s-metodami.why.label` | label | Почему связаны (необязательно) | 40 | approved |
| `karta.svyazi-s-metodami.why.hint` | hint | Пояснение можно дописать позже, но сделать карту устойчивой без него нельзя | 90 | approved |
| `karta.svyazi-s-metodami.relate.action` | action | Связать | 20 | approved |
| `karta.svyazi-s-metodami.record.caption` | caption | {method}, {kind, select, stakeholder {стейкхолдер} segment {сегмент} job {работа} segment_problem {трение} hypothesis {гипотеза} goal {цель} business_problem {проблема бизнеса} offering {продукт или услуга} channel {канал} material {материал} other {запись}} | 60 | approved |
| `karta.svyazi-s-metodami.remove.aria` | aria | Удалить связь: {name} | 160 | approved |
| `karta.svyazi-s-metodami.claim-origin.caption` | caption | откуда: {origin} | 40 | approved |
| `karta.versiya-karty.title.section-title` | section-title | Версия карты | 50 | approved |
| `karta.versiya-karty.last-version.label` | label | Последняя версия | 30 | approved |
| `karta.versiya-karty.no-version.caption` | caption | Версию этой карты ещё не фиксировали | 70 | approved |
| `karta.versiya-karty.commit.action` | action | Зафиксировать версию | 30 | approved |
| `karta.versiya-karty.commit-blocked.caption` | caption | Проверка карты нашла ошибки: исправьте их, чтобы зафиксировать версию | 90 | approved |
| `karta.versiya-karty.unanswered.caption` | caption | Неразобранных правок агента: {count}. В версию они войдут допущениями | 90 | approved |
| `karta.versiya-karty.collisions.caption` | caption | Столкновений: {count}. В версию войдёт действующая правка, пришедшая будет ждать ответа | 100 | approved |
| `karta.versiya-karty.files-changed.inline-message` | inline-message | Файлы в стратегии изменили в обход кабинета | 90 | approved |
| `karta.versiya-karty.diff.section-title` | section-title | Что изменилось в файлах | 50 | approved |
| `karta.versiya-karty.in-cabinet.label` | label | В кабинете | 30 | approved |
| `karta.versiya-karty.in-strategy.label` | label | В стратегии | 30 | approved |
| `karta.versiya-karty.files-choice.hint` | hint | Выбор за вами: без него кабинет ничего не перезапишет | 90 | approved |
| `karta.versiya-karty.pull.action` | action | Перенести из файлов | 30 | approved |
| `karta.versiya-karty.overwrite.action` | action | Перезаписать файлы | 30 | approved |
| `karta.versiya-karty.changes.section-title` | section-title | Правки вне версии: {count} | 50 | approved |
| `karta.versiya-karty.checks.section-title` | section-title | Проверка карты | 50 | approved |
| `karta.versiya-karty.checks-passed.body` | body | Ошибок нет | 100 | approved |
| `karta.versiya-karty.commit-confirm.confirm-title` | confirm-title | Зафиксировать версию? | 110 | approved |
| `karta.versiya-karty.commit-confirm.confirm-body` | confirm-body | Файлы карты станут новой версией в стратегии заказчика, отправка дальше — отдельный шаг | 110 | approved |
| `karta.versiya-karty.commit-cancel.action` | action | Отмена | 20 | approved |
| `karta.versiya-karty.commit-submit.action` | action | Зафиксировать версию | 30 | approved |
| `karta.versiya-karty.pull-confirm.confirm-title` | confirm-title | Перенести изменения из файлов? | 110 | approved |
| `karta.versiya-karty.pull-confirm.confirm-body` | confirm-body | Изменения из файлов встанут в кабинет одной правкой, их допущения останутся допущениями | 110 | approved |
| `karta.versiya-karty.pull-cancel.action` | action | Отмена | 20 | approved |
| `karta.versiya-karty.pull-submit.action` | action | Перенести из файлов | 30 | approved |
| `karta.versiya-karty.overwrite-confirm.confirm-title` | confirm-title | Перезаписать файлы карты? | 110 | approved |
| `karta.versiya-karty.overwrite-confirm.confirm-body` | confirm-body | Изменения в файлах уйдут, на их место встанет то, что записал кабинет | 110 | approved |
| `karta.versiya-karty.overwrite-restore.confirm-body` | confirm-body | Вернуть их можно только из истории стратегии | 110 | approved |
| `karta.versiya-karty.overwrite-cancel.action` | action | Отмена | 20 | approved |
| `karta.versiya-karty.overwrite-submit.action` | action | Перезаписать файлы | 30 | approved |
| `karta.vygruzki-karty.title.section-title` | section-title | Выгрузки | 50 | approved |
| `karta.vygruzki-karty.about.caption` | caption | Чтобы показать карту тем, у кого нет кабинета | 100 | approved |
| `karta.vygruzki-karty.kind.label` | label | Что выгрузить | 30 | approved |
| `karta.vygruzki-karty.kind-pdf.label` | label | PDF | 20 | approved |
| `karta.vygruzki-karty.kind-pdf.hint` | hint | Для печати и пересылки | 60 | approved |
| `karta.vygruzki-karty.kind-image.label` | label | Картинка | 20 | approved |
| `karta.vygruzki-karty.kind-image.hint` | hint | Для письма или презентации | 60 | approved |
| `karta.vygruzki-karty.kind.hint` | hint | Легенда и подписи знаков словами уходят вместе с картой | 90 | approved |
| `karta.vygruzki-karty.kind.error` | error | Выберите, что выгрузить | 70 | approved |
| `karta.vygruzki-karty.export.action` | action | Выгрузить карту | 20 | approved |
| `karta.vygruzki-karty.last-export.label` | label | Последняя выгрузка | 30 | approved |
| `karta.vygruzki-karty.exporting.status` | status | {what, select, prep {Подготовка выгружается} other {Карта выгружается}} | 40 | approved |
| `karta.vygruzki-karty.export-image.action` | action | Выгрузить картинку | 20 | approved |
| `karta.vygruzki-karty.export.tooltip` | tooltip | PDF для печати и пересылки | 40 | approved |
| `karta.vygruzki-karty.export-image.tooltip` | tooltip | Для письма или презентации | 40 | approved |
| `karta.vygruzki-karty.open.action` | action | Выгрузить | 20 | approved |
| `karta.vygruzki-karty.run.action` | action | Выгрузить | 20 | approved |
| `karta.vygruzki-karty.what-map.label` | label | Карта | 20 | approved |
| `karta.vygruzki-karty.what-prep.label` | label | Подготовка | 20 | approved |
| `karta.vygruzki-karty.format.label` | label | Формат | 20 | approved |
| `karta.vygruzki-karty.light.label` | label | Светлая для печати | 30 | approved |
| `karta.vygruzki-karty.result-pdf.caption` | caption | PDF карты «{name}», {tone, select, light {светлый} other {тёмный}} | 160 | approved |
| `karta.vygruzki-karty.result-image.caption` | caption | Картинка карты «{name}», {tone, select, light {светлая} other {тёмная}} | 160 | approved |
| `karta.vygruzki-karty.export-name.caption` | caption | {kind, select, image {картинка} other {PDF}} {what, select, host {подготовки для ведущего} attendees {подготовки для приглашённых} other {карты}} | 40 | approved |
| `karta.vygruzki-karty.for.label` | label | Кому | 20 | approved |
| `karta.vygruzki-karty.for-attendees.label` | label | Приглашённым | 20 | approved |
| `karta.vygruzki-karty.for-host.label` | label | Ведущему | 20 | approved |
| `karta.vygruzki-karty.result-prep-pdf.caption` | caption | PDF подготовки «{name}» {for, select, host {для ведущего} other {для приглашённых}}, {tone, select, light {светлый} other {тёмный}} | 180 | approved |
| `karta.vygruzki-karty.result-prep-image.caption` | caption | Картинка подготовки «{name}» {for, select, host {для ведущего} other {для приглашённых}}, {tone, select, light {светлая} other {тёмная}} | 180 | approved |
| `karta.opisanie-karty.version.label` | label | Версия | 20 | approved |
| `karta.opisanie-karty.version-current.caption` | caption | Текущая — {status, select, stable {устойчивая} other {черновик}} | 40 | approved |
| `karta.opisanie-karty.versions.action` | action | Другие версии | 30 | approved |
| `karta.opisanie-karty.versions-none.tooltip` | tooltip | Зафиксированных версий пока нет | 60 | approved |
| `karta.poisk-po-karte.title.section-title` | section-title | Поиск по карте | 50 | approved |
| `karta.poisk-po-karte.open.tooltip` | tooltip | Поиск по карте (/) | 40 | approved |
| `karta.poisk-po-karte.back.action` | action | Поиск | 20 | approved |
| `karta.poisk-po-karte.field.aria` | aria | Найти на карте | 30 | approved |
| `karta.poisk-po-karte.field.placeholder` | placeholder | Имя знака или слово из него | 30 | approved |
| `karta.poisk-po-karte.clear.tooltip` | tooltip | Очистить | 40 | approved |
| `karta.poisk-po-karte.start.empty` | empty | Введите слово, его часть или номер точки. Поиск идёт по именам и полям точек, событий, дорожек, линий и зон | 120 | approved |
| `karta.poisk-po-karte.none.empty` | empty | По запросу «{query}» ничего не нашлось. Попробуйте часть слова или номер точки | 120 | approved |
| `karta.poisk-po-karte.busy.status` | status | Идёт поиск | 30 | approved |
| `karta.poisk-po-karte.found.status` | status | Нашлось: {count} | 30 | approved |
| `karta.poisk-po-karte.more.caption` | caption | И ещё: {fields} | 160 | approved |
| `pravki.spisok-pravok.loading.title` | title | Неразобранные правки | 50 | approved |
| `pravki.spisok-pravok.loading-initial.status` | status | Правки открываются | 40 | approved |
| `pravki.spisok-pravok.loading-refresh.status` | status | Список обновляется | 40 | approved |
| `pravki.spisok-pravok.error-load.inline-message` | inline-message | Кабинет не открыл список правок: {reason}. Карта на месте | 100 | approved |
| `pravki.spisok-pravok.retry.action` | action | Повторить | 20 | approved |
| `pravki.spisok-pravok.not-found.title` | title | Карта не найдена | 50 | approved |
| `pravki.spisok-pravok.not-found.body` | body | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | approved |
| `pravki.spisok-pravok.not-found-to-maps.link` | link | К картам проекта | 40 | approved |
| `pravki.spisok-pravok.empty-first-run.empty` | empty | Неразобранных правок нет | 120 | approved |
| `pravki.spisok-pravok.empty-cleared.empty` | empty | Все правки разобраны | 120 | approved |
| `pravki.spisok-pravok.cleared-version.link` | link | Версия карты | 40 | approved |
| `pravki.spisok-pravok.empty-filtered.empty` | empty | Правок с таким статусом нет | 120 | approved |
| `pravki.spisok-pravok.show-all.action` | action | Показать все правки | 30 | approved |
| `pravki.spisok-pravok.partial-failure.inline-message` | inline-message | Кабинет не открыл {parts}. Остальное работает | 100 | approved |
| `pravki.spisok-pravok.partial-retry.action` | action | Повторить | 20 | approved |
| `pravki.spisok-pravok.error-action.inline-message` | inline-message | Кабинет не записал ответ по правке: она осталась в списке, повторите | 100 | approved |
| `pravki.spisok-pravok.answer-retry.action` | action | Повторить | 20 | approved |
| `pravki.spisok-pravok.rejected.toast` | toast | Правка отклонена | 40 | approved |
| `pravki.spisok-pravok.rejected-undo.action` | action | Отменить | 20 | approved |
| `pravki.spisok-pravok.collision-kept.toast` | toast | Оставлена действующая, пришедшая отклонена | 60 | approved |
| `pravki.spisok-pravok.collision-kept-undo.action` | action | Отменить | 20 | approved |
| `pravki.spisok-pravok.undo-unavailable.toast` | toast | Ответ уже не отменить: отменить можно только последнюю свою правку | 90 | approved |
| `pravki.spisok-pravok.undo-element-changed.toast` | toast | Ответ уже не отменить: после него элементы правки изменили | 90 | approved |
| `pravki.spisok-pravok.stale.banner` | banner | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | approved |
| `pravki.spisok-pravok.stale-retry.action` | action | Повторить | 20 | approved |
| `pravki.spisok-pravok.offline.inline-message` | inline-message | Без связи правки агента только читают: ответ по правке кабинет не запишет | 100 | approved |
| `pravki.spisok-pravok.read-only.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `pravki.pravki-agenta.title.title` | title | Неразобранные правки: {count} | 50 | approved |
| `pravki.pravki-agenta.undo.tooltip` | tooltip | Отменить последний ответ | 40 | approved |
| `pravki.pravki-agenta.undo-empty.tooltip` | tooltip | Сначала ответьте на правку | 40 | approved |
| `pravki.pravki-agenta.all.tab` | tab | Все | 20 | approved |
| `pravki.pravki-agenta.assumed.tab` | tab | Допущения | 20 | approved |
| `pravki.pravki-agenta.collisions.tab` | tab | Столкновения | 20 | approved |
| `pravki.pravki-agenta.details.section-title` | section-title | Правка {n} | 50 | approved |
| `pravki.pravki-agenta.who.label` | label | Кто | 20 | approved |
| `pravki.pravki-agenta.who-agent.caption` | caption | Агент | 20 | approved |
| `pravki.pravki-agenta.when.label` | label | Когда | 20 | approved |
| `pravki.pravki-agenta.where.column-header` | column-header | Где | 20 | approved |
| `pravki.pravki-agenta.before.column-header` | column-header | Было | 20 | approved |
| `pravki.pravki-agenta.after.column-header` | column-header | Стало | 20 | approved |
| `pravki.pravki-agenta.signed-as.caption` | caption | Подтверждаете как | 30 | approved |
| `pravki.pravki-agenta.reject.action` | action | Отклонить | 20 | approved |
| `pravki.pravki-agenta.confirm-edit.action` | action | Подтвердить и изменить | 30 | approved |
| `pravki.pravki-agenta.confirm.action` | action | Подтвердить | 20 | approved |
| `pravki.pravki-agenta.to-record.link` | link | Открыть запись | 30 | approved |
| `pravki.pravki-agenta.when.caption` | caption | {day, select, today {сегодня, {time}} other {{date}, {time}}} | 30 | approved |
| `pravki.pravki-agenta.where.label` | label | Где | 10 | approved |
| `pravki.pravki-agenta.path.caption` | caption | {map} › {stage} › {element} | 160 | approved |
| `pravki.pravki-agenta.element.caption` | caption | {kind, select, point {Точка «{name}»} barrier {Барьер «{name}»} means {Средство «{name}»} other {{name}}} | 90 | approved |
| `pravki.pravki-agenta.show-on-map.link` | link | Открыть на карте | 30 | approved |
| `pravki.pravki-agenta.field.label` | label | Поле | 10 | approved |
| `pravki.pravki-agenta.field-mark.caption` | caption | Пометка | 20 | approved |
| `pravki.pravki-agenta.source.label` | label | Откуда | 10 | approved |
| `pravki.pravki-agenta.source.link` | link | Запись встречи {where} | 40 | approved |
| `pravki.pravki-agenta.added.status` | status | Добавлено | 16 | approved |
| `pravki.pravki-agenta.removed.status` | status | Удалено | 16 | approved |
| `pravki.pravki-agenta.added-text.aria` | aria | добавлено: | 20 | approved |
| `pravki.pravki-agenta.removed-text.aria` | aria | удалено: | 20 | approved |
| `pravki.pravki-agenta.assumed.tooltip` | tooltip | Агент предложил сам — ждёт вашего «да» | 40 | approved |
| `pravki.pravki-agenta.collision.tooltip` | tooltip | Две правки в одном месте — выберите одну | 40 | approved |
| `pravki.pravki-agenta.source.tooltip` | tooltip | Место в записи встречи, где это сказано | 40 | approved |
| `pravki.pravki-agenta.added-mark.tooltip` | tooltip | Добавлено этой правкой | 40 | approved |
| `pravki.pravki-agenta.removed-mark.tooltip` | tooltip | Удалено этой правкой | 40 | approved |
| `pravki.pravki-agenta.confirm-edit.tooltip` | tooltip | Подтвердить и сразу изменить руками | 40 | approved |
| `pravki.pravki-agenta.reject.tooltip` | tooltip | Место вернётся к виду до правки | 40 | approved |
| `pravki.pravki-agenta.none-selected.empty` | empty | Выберите правку в списке | 60 | approved |
| `pravki.pravki-agenta.result.status` | status | {result, select, rejected {отклонена} other {подтверждена}} | 20 | approved |
| `pravki.pravki-agenta.answer-undo.action` | action | Отменить | 20 | approved |
| `pravki.pravki-agenta.next.action` | action | Следующая правка | 30 | approved |
| `podgotovka.podgotovka-k-vstreche.agent-changes.link` | link | Неразобранные правки: {count} | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.written.status` | status | Записано в {time} | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.loading.title` | title | Подготовка к встрече | 50 | approved |
| `podgotovka.podgotovka-k-vstreche.loading-initial.status` | status | Подготовка открывается | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.error-load.inline-message` | inline-message | Кабинет не открыл подготовку: {reason} | 100 | approved |
| `podgotovka.podgotovka-k-vstreche.retry.action` | action | Повторить | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.not-found.title` | title | Подготовка не найдена | 50 | approved |
| `podgotovka.podgotovka-k-vstreche.not-found.body` | body | Возможно, в адресе опечатка или подготовку удалили | 100 | approved |
| `podgotovka.podgotovka-k-vstreche.not-found-to-maps.link` | link | К картам проекта | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.archived-deleted.title` | title | Подготовка в архиве | 50 | approved |
| `podgotovka.podgotovka-k-vstreche.archived-deleted.body` | body | Карта «{map}» удалена {date}, подготовки её встреч в архиве вместе с ней | 140 | approved |
| `podgotovka.podgotovka-k-vstreche.restore-map.action` | action | Вернуть карту из архива | 30 | approved |
| `podgotovka.podgotovka-k-vstreche.archived-to-maps.link` | link | К картам проекта | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.empty-first-run.empty` | empty | Здесь появятся приглашённые, вопросы и ход встречи. Их соберёт агент — попросите его или добавьте сами | 120 | approved |
| `podgotovka.podgotovka-k-vstreche.loading-refresh.status` | status | Лист обновляется | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.writing.status` | status | Правка записывается | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.not-written.status` | status | Правка не записана | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.error-action.inline-message` | inline-message | Кабинет не записал правку, но она не пропала — повторите | 100 | approved |
| `podgotovka.podgotovka-k-vstreche.write-retry.action` | action | Повторить | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.write-undo.action` | action | Отменить правку | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.collision.inline-message` | inline-message | Две правки в одном месте. Подтвердите одну правку: останется она | 100 | approved |
| `podgotovka.podgotovka-k-vstreche.collision-open.link` | link | Открыть правку | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.export-failed.inline-message` | inline-message | Кабинет не собрал выгрузку «{export}»: {reason}. Подготовка осталась как была | 120 | approved |
| `podgotovka.podgotovka-k-vstreche.export-ready.inline-message` | inline-message | Выгрузка «{export}» готова | 60 | approved |
| `podgotovka.podgotovka-k-vstreche.export-retry.action` | action | Повторить | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.locked.inline-message` | inline-message | Чтобы изменить это место, сначала подтвердите или отклоните правку агента | 100 | approved |
| `podgotovka.podgotovka-k-vstreche.locked-open.link` | link | Открыть правку | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.stale.banner` | banner | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | approved |
| `podgotovka.podgotovka-k-vstreche.stale-retry.action` | action | Повторить | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.read-only.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `podgotovka.podgotovka-k-vstreche.attendee-removed.toast` | toast | Приглашённый удалён | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.attendee-removed-undo.action` | action | Отменить | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.question-removed.toast` | toast | Вопрос удалён | 40 | approved |
| `podgotovka.podgotovka-k-vstreche.question-removed-undo.action` | action | Отменить | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.item-removed.toast` | toast | {list, select, agenda {Удалено из хода встречи} other {Удалено из списка «Что принести»}} | 50 | approved |
| `podgotovka.podgotovka-k-vstreche.item-removed-undo.action` | action | Отменить | 20 | approved |
| `podgotovka.podgotovka-k-vstreche.export-done.toast` | toast | Выгрузка готова: {export} | 60 | approved |
| `podgotovka.podgotovka-k-vstreche.export-done.link` | link | Открыть файл | 40 | approved |
| `podgotovka.podgotovka-vstrechi.title.title` | title | Подготовка к встрече «{meeting}» | 130 | approved |
| `podgotovka.podgotovka-vstrechi.map.link` | link | Карта «{map}» | 90 | approved |
| `podgotovka.podgotovka-vstrechi.other-meeting.placeholder` | placeholder | Другая встреча | 30 | approved |
| `podgotovka.podgotovka-vstrechi.undo.tooltip` | tooltip | Отменить | 40 | approved |
| `podgotovka.podgotovka-vstrechi.more.tooltip` | tooltip | Ещё | 40 | approved |
| `podgotovka.podgotovka-vstrechi.prep-remove.action` | action | Удалить подготовку | 30 | approved |
| `podgotovka.podgotovka-vstrechi.ready.action` | action | Отметить готовой | 30 | approved |
| `podgotovka.podgotovka-vstrechi.meeting.section-title` | section-title | Встреча | 50 | approved |
| `podgotovka.podgotovka-vstrechi.open-change.link` | link | Открыть правку | 40 | approved |
| `podgotovka.podgotovka-vstrechi.meeting-edit.action` | action | Изменить встречу | 20 | approved |
| `podgotovka.podgotovka-vstrechi.meeting-title.label` | label | Название встречи | 30 | approved |
| `podgotovka.podgotovka-vstrechi.meeting-title.error` | error | Укажите название встречи | 70 | approved |
| `podgotovka.podgotovka-vstrechi.when.label` | label | Когда | 30 | approved |
| `podgotovka.podgotovka-vstrechi.when.hint` | hint | День и время словами — так их прочтут приглашённые | 90 | approved |
| `podgotovka.podgotovka-vstrechi.limit.error` | error | Сократите до {max} знаков | 70 | approved |
| `podgotovka.podgotovka-vstrechi.duration.label` | label | Сколько минут | 30 | approved |
| `podgotovka.podgotovka-vstrechi.duration.hint` | hint | Минуты числом | 90 | approved |
| `podgotovka.podgotovka-vstrechi.format.label` | label | Формат | 30 | approved |
| `podgotovka.podgotovka-vstrechi.format-onsite.label` | label | Очно | 30 | approved |
| `podgotovka.podgotovka-vstrechi.format-remote.label` | label | Удалённо | 30 | approved |
| `podgotovka.podgotovka-vstrechi.facilitator.label` | label | Ведущий | 30 | approved |
| `podgotovka.podgotovka-vstrechi.facilitator.hint` | hint | Задаёт вопросы и держит ход встречи | 90 | approved |
| `podgotovka.podgotovka-vstrechi.cartographer.label` | label | Картограф | 30 | approved |
| `podgotovka.podgotovka-vstrechi.cartographer.hint` | hint | Ставит на карту точки, линии и дорожки | 90 | approved |
| `podgotovka.podgotovka-vstrechi.done.action` | action | Закончить правку | 20 | approved |
| `podgotovka.podgotovka-vstrechi.frame.section-title` | section-title | Рамка | 50 | approved |
| `podgotovka.podgotovka-vstrechi.frame-edit.action` | action | Изменить рамку | 20 | approved |
| `podgotovka.podgotovka-vstrechi.purpose.label` | label | Назначение встречи | 30 | approved |
| `podgotovka.podgotovka-vstrechi.lead.label` | label | Ведущий участник | 30 | approved |
| `podgotovka.podgotovka-vstrechi.lead.hint` | hint | Чья дорожка стоит наверху | 90 | approved |
| `podgotovka.podgotovka-vstrechi.detail.label` | label | Чей опыт подробно | 30 | approved |
| `podgotovka.podgotovka-vstrechi.detail.hint` | hint | Чей опыт на карте подробно, а чей — только стыками | 90 | approved |
| `podgotovka.podgotovka-vstrechi.depth.label` | label | Глубина | 30 | approved |
| `podgotovka.podgotovka-vstrechi.depth-overview.label` | label | Обзор | 30 | approved |
| `podgotovka.podgotovka-vstrechi.depth-detailed.label` | label | Детальная проработка | 30 | approved |
| `podgotovka.podgotovka-vstrechi.modality.label` | label | Модальность | 30 | approved |
| `podgotovka.podgotovka-vstrechi.modality-as-is.label` | label | Как есть | 30 | approved |
| `podgotovka.podgotovka-vstrechi.modality-to-be.label` | label | Как будет | 30 | approved |
| `podgotovka.podgotovka-vstrechi.modality-hybrid.label` | label | Гибрид | 30 | approved |
| `podgotovka.podgotovka-vstrechi.position.label` | label | Мыслительная позиция | 30 | approved |
| `podgotovka.podgotovka-vstrechi.position.hint` | hint | Чьими глазами видят процесс | 90 | approved |
| `podgotovka.podgotovka-vstrechi.system.label` | label | Целевая система | 30 | approved |
| `podgotovka.podgotovka-vstrechi.system.hint` | hint | Вся деятельность вокруг процесса, а не одно приложение | 90 | approved |
| `podgotovka.podgotovka-vstrechi.perspective.label` | label | Перспектива | 30 | approved |
| `podgotovka.podgotovka-vstrechi.perspective-path.label` | label | Путь героя | 30 | approved |
| `podgotovka.podgotovka-vstrechi.perspective-value.label` | label | Конвейер ценности | 30 | approved |
| `podgotovka.podgotovka-vstrechi.perspective-cycle.label` | label | Временной цикл | 30 | approved |
| `podgotovka.podgotovka-vstrechi.boundary-start.label` | label | С чего процесс начинается | 30 | approved |
| `podgotovka.podgotovka-vstrechi.boundary-end.label` | label | Чем процесс кончается | 30 | approved |
| `podgotovka.podgotovka-vstrechi.business.section-title` | section-title | Бизнес и предположения | 50 | approved |
| `podgotovka.podgotovka-vstrechi.business-edit.action` | action | Изменить | 20 | approved |
| `podgotovka.podgotovka-vstrechi.business-summary.label` | label | Что известно о бизнесе | 30 | approved |
| `podgotovka.podgotovka-vstrechi.business-facts.label` | label | Факты о бизнесе | 30 | approved |
| `podgotovka.podgotovka-vstrechi.business-facts.hint` | hint | Факт на строку — с материалом, из которого он | 90 | approved |
| `podgotovka.podgotovka-vstrechi.business-gaps.label` | label | Чего о бизнесе не известно | 30 | approved |
| `podgotovka.podgotovka-vstrechi.business-gaps.hint` | hint | Чего не знают — по одному на строку | 90 | approved |
| `podgotovka.podgotovka-vstrechi.onion.label` | label | Луковица заинтересованных лиц | 30 | approved |
| `podgotovka.podgotovka-vstrechi.onion.hint` | hint | Кольцо и кто в нём — строкой | 90 | approved |
| `podgotovka.podgotovka-vstrechi.hypotheses.label` | label | Предположения до встречи | 30 | approved |
| `podgotovka.podgotovka-vstrechi.hypotheses.hint` | hint | Предположение и как его проверить — строкой | 90 | approved |
| `podgotovka.podgotovka-vstrechi.attendees.section-title` | section-title | Кто придёт: {count} | 50 | approved |
| `podgotovka.podgotovka-vstrechi.without-questions.caption` | caption | Ещё без вопросов: {names} | 90 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-edit.action` | action | Изменить | 20 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-remove.action` | action | Удалить | 20 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-name.label` | label | Кто | 30 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-role.label` | label | Роль в процессе | 30 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-role.error` | error | Укажите роль в процессе | 70 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-area.label` | label | За какой участок отвечает | 30 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-area.error` | error | Укажите участок процесса | 70 | approved |
| `podgotovka.podgotovka-vstrechi.session-role.label` | label | Роль на встрече | 30 | approved |
| `podgotovka.podgotovka-vstrechi.session-role-beneficiary.label` | label | Выгодополучатель | 30 | approved |
| `podgotovka.podgotovka-vstrechi.session-role-expert.label` | label | Эксперт | 30 | approved |
| `podgotovka.podgotovka-vstrechi.session-role-decider.label` | label | Решает, что менять | 30 | approved |
| `podgotovka.podgotovka-vstrechi.session-role-designer.label` | label | Проектировщик | 30 | approved |
| `podgotovka.podgotovka-vstrechi.session-role.hint` | hint | Кем он будет на встрече | 90 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-lane.label` | label | Дорожка | 30 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-lane.hint` | hint | Какую дорожку карты он представляет | 90 | approved |
| `podgotovka.podgotovka-vstrechi.stakeholder.label` | label | Кто он в бизнесе | 30 | approved |
| `podgotovka.podgotovka-vstrechi.stakeholder.hint` | hint | Каким заинтересованным лицом его видит стратегия заказчика | 90 | approved |
| `podgotovka.podgotovka-vstrechi.ask.label` | label | Что спросить | 30 | approved |
| `podgotovka.podgotovka-vstrechi.ask.hint` | hint | Вопрос на строку | 90 | approved |
| `podgotovka.podgotovka-vstrechi.dig.label` | label | Куда копать | 30 | approved |
| `podgotovka.podgotovka-vstrechi.dig.hint` | hint | Направление на строку | 90 | approved |
| `podgotovka.podgotovka-vstrechi.attendee-add.action` | action | Добавить приглашённого | 30 | approved |
| `podgotovka.podgotovka-vstrechi.agenda.section-title` | section-title | Ход встречи | 50 | approved |
| `podgotovka.podgotovka-vstrechi.agenda-edit.action` | action | Изменить ход встречи | 30 | approved |
| `podgotovka.podgotovka-vstrechi.item-remove.tooltip` | tooltip | Удалить из списка | 40 | approved |
| `podgotovka.podgotovka-vstrechi.agenda-add.action` | action | Добавить в ход встречи | 30 | approved |
| `podgotovka.podgotovka-vstrechi.questions.section-title` | section-title | Вопросы: {count} | 50 | approved |
| `podgotovka.podgotovka-vstrechi.question-group-edit.action` | action | Изменить участок | 20 | approved |
| `podgotovka.podgotovka-vstrechi.question.label` | label | Вопрос | 30 | approved |
| `podgotovka.podgotovka-vstrechi.question.error` | error | Введите вопрос | 70 | approved |
| `podgotovka.podgotovka-vstrechi.probes.label` | label | Уточнения | 30 | approved |
| `podgotovka.podgotovka-vstrechi.probes.hint` | hint | Уточнение на строку | 90 | approved |
| `podgotovka.podgotovka-vstrechi.why.label` | label | Что даст ответ | 30 | approved |
| `podgotovka.podgotovka-vstrechi.fills.label` | label | Что закроет на карте | 30 | approved |
| `podgotovka.podgotovka-vstrechi.question-remove.action` | action | Удалить вопрос | 20 | approved |
| `podgotovka.podgotovka-vstrechi.group-title.label` | label | Участок процесса | 30 | approved |
| `podgotovka.podgotovka-vstrechi.group-title.error` | error | Назовите участок процесса | 70 | approved |
| `podgotovka.podgotovka-vstrechi.group-for.label` | label | Кому вопросы | 30 | approved |
| `podgotovka.podgotovka-vstrechi.question-add.action` | action | Добавить вопрос | 20 | approved |
| `podgotovka.podgotovka-vstrechi.group-add.action` | action | Добавить участок | 20 | approved |
| `podgotovka.podgotovka-vstrechi.bring.section-title` | section-title | Что попросить принести | 50 | approved |
| `podgotovka.podgotovka-vstrechi.bring-edit.action` | action | Изменить список | 20 | approved |
| `podgotovka.podgotovka-vstrechi.bring-add.action` | action | Добавить в список | 20 | approved |
| `podgotovka.podgotovka-vstrechi.talk-memo.section-title` | section-title | Разговор и памятка | 50 | approved |
| `podgotovka.podgotovka-vstrechi.talk-memo-edit.action` | action | Изменить | 20 | approved |
| `podgotovka.podgotovka-vstrechi.talk.label` | label | Как пройдёт разговор | 30 | approved |
| `podgotovka.podgotovka-vstrechi.talk.hint` | hint | Без своего текста выгрузка приглашённым возьмёт стандартный абзац метода | 90 | approved |
| `podgotovka.podgotovka-vstrechi.memo.label` | label | Памятка ведущему | 30 | approved |
| `podgotovka.podgotovka-vstrechi.memo.hint` | hint | Что напомнить ведущему — по одному на строку | 90 | approved |
| `podgotovka.podgotovka-vstrechi.agenda-minutes.caption` | caption | {minutes, plural, one {# минута} few {# минуты} many {# минут} other {# минуты}} | 30 | approved |
| `podgotovka.vygruzki-podgotovki.title.section-title` | section-title | Выгрузки к встрече | 50 | approved |
| `podgotovka.vygruzki-podgotovki.not-ready.caption` | caption | Подготовка в работе: выгрузка возьмёт её как есть | 90 | approved |
| `podgotovka.vygruzki-podgotovki.host.action` | action | Выгрузить ведущему | 30 | approved |
| `podgotovka.vygruzki-podgotovki.host.caption` | caption | Рамка, люди, ход по минутам, вопросы с подсказками, что проверить, памятка и заготовка карты | 120 | approved |
| `podgotovka.vygruzki-podgotovki.last-export.label` | label | Последняя выгрузка | 30 | approved |
| `podgotovka.vygruzki-podgotovki.attendees.action` | action | Выгрузить приглашённым | 30 | approved |
| `podgotovka.vygruzki-podgotovki.attendees.caption` | caption | Зачем встреча, кто за что отвечает, ход встречи, что подготовить и принести | 120 | approved |
| `podgotovka.vygruzki-podgotovki.both.action` | action | Выгрузить обе | 20 | approved |
| `fajly.fajly-karty.title.title` | title | Файлы карты «{map}» | 80 | approved |
| `fajly.fajly-karty.files.section-title` | section-title | Файлы карты в стратегии | 50 | approved |
| `fajly.fajly-karty.files-written.status` | status | Записано в {time} | 40 | approved |
| `fajly.fajly-karty.files-written.caption` | caption | Карта и её текст для чтения: кабинет записывает их в стратегию после каждой правки | 100 | approved |
| `fajly.fajly-karty.version.link` | link | Версия карты | 30 | approved |
| `fajly.fajly-karty.loading-initial.status` | status | Файлы открываются | 40 | approved |
| `fajly.fajly-karty.loading-refresh.status` | status | Лист обновляется | 40 | approved |
| `fajly.fajly-karty.error-load.inline-message` | inline-message | Кабинет не открыл файлы карты: {reason}. Карта на месте | 100 | approved |
| `fajly.fajly-karty.retry.action` | action | Повторить | 20 | approved |
| `fajly.fajly-karty.not-found.title` | title | Карта не найдена | 50 | approved |
| `fajly.fajly-karty.not-found.body` | body | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | approved |
| `fajly.fajly-karty.not-found-to-maps.link` | link | К картам проекта | 40 | approved |
| `fajly.fajly-karty.no-prep.empty` | empty | Здесь появятся подготовки к встречам по этой карте. Их собирает агент — попросите его подготовить встречу | 120 | approved |
| `fajly.fajly-karty.export-failed.inline-message` | inline-message | Кабинет не собрал выгрузку «{export}»: {reason}. Карта осталась как была | 120 | approved |
| `fajly.fajly-karty.export-retry.action` | action | Повторить | 20 | approved |
| `fajly.fajly-karty.files-changed.inline-message` | inline-message | Файлы в стратегии изменили в обход кабинета. Перенести изменения или перезаписать файлы можно на листе версии | 120 | approved |
| `fajly.fajly-karty.files-changed-version.link` | link | Открыть версию | 30 | approved |
| `fajly.fajly-karty.read-only.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `fajly.fajly-karty.read-only-folder.inline-message` | inline-message | Файлы проекта закрыты для записи: правки сохранятся в кабинете и попадут в файлы, когда вы разрешите ему запись | 120 | approved |
| `fajly.fajly-karty.folder-unavailable.inline-message` | inline-message | Файлов проекта нет на этом устройстве. Верните их на место или подключите проект заново | 140 | approved |
| `fajly.fajly-karty.export-done.toast` | toast | Выгрузка готова: {export} | 60 | approved |
| `fajly.fajly-karty.export-done.link` | link | Открыть файл | 30 | approved |
| `fajly.fajly-karty.prep-removed.toast` | toast | Подготовка «{meeting}» удалена | 60 | approved |
| `fajly.fajly-karty.prep-removed-undo.action` | action | Отменить | 20 | approved |
| `fajly.fajly-karty.prep-open.action` | action | Открыть подготовку | 20 | approved |
| `fajly.fajly-karty.prep-open.tooltip` | tooltip | Приглашённые, ход встречи и вопросы | 40 | approved |
| `fajly.fajly-karty.prep-open-empty.tooltip` | tooltip | Подготовки ещё нет, её собирает агент | 40 | approved |
| `fajly.podgotovki-karty.preps.section-title` | section-title | Подготовка к встрече | 50 | approved |
| `fajly.podgotovki-karty.questions.section-title` | section-title | Вопросы к встрече | 50 | approved |
| `fajly.podgotovki-karty.questions.caption` | caption | Вопросы — раздел подготовки: строка открывает его на листе подготовки | 100 | approved |
| `fajly.podgotovki-karty.questions-count.caption` | caption | {count, plural, one {# вопрос} few {# вопроса} many {# вопросов} other {# вопроса}} | 30 | approved |
| `fajly.podgotovki-karty.meetings.section-title` | section-title | Встречи по карте | 50 | approved |
| `fajly.podgotovki-karty.meetings.caption` | caption | Подготовку собирает агент, её можно открыть и изменить | 100 | approved |
| `fajly.podgotovki-karty.prep-row.label` | label | Подготовка к встрече | 30 | approved |
| `fajly.podgotovki-karty.prep-row.caption` | caption | Приглашённые и ход встречи | 60 | approved |
| `fajly.podgotovki-karty.questions-row.label` | label | Вопросы к встрече | 30 | approved |
| `fajly.podgotovki-karty.questions-row.caption` | caption | Что спросить на встрече | 60 | approved |
| `fajly.podgotovki-karty.after-meeting.link` | link | Как отдать агенту расшифровку | 50 | approved |
| `fajly.provodnik-karty.tree.aria` | aria | Файлы карты | 20 | approved |
| `fajly.provodnik-karty.folder-map.label` | label | Карта | 30 | approved |
| `fajly.provodnik-karty.folder-toggle.tooltip` | tooltip | {state, select, open {Свернуть} other {Раскрыть}} | 40 | approved |
| `fajly.provodnik-karty.col-name.label` | label | Имя | 20 | approved |
| `fajly.provodnik-karty.col-about.label` | label | Что это | 20 | approved |
| `fajly.provodnik-karty.written.label` | label | Записан | 20 | approved |
| `fajly.provodnik-karty.written-when.caption` | caption | {day, select, today {сегодня, {time}} other {{date}, {time}}} | 30 | approved |
| `fajly.provodnik-karty.file-state.status` | status | {state, select, written {{when}} behind {Ждёт записи} changed {Изменён в обход кабинета} missing {Файла нет} outside {Кабинет не пишет} unchecked {Не сверяется} unreadable {Кабинет не показывает} other {—}} | 30 | approved |
| `fajly.provodnik-karty.about-map.caption` | caption | Карта: дорожки, знаки, линии и описания | 60 | approved |
| `fajly.provodnik-karty.about-text.caption` | caption | Карта текстом, для чтения | 60 | approved |
| `fajly.provodnik-karty.about-comments.caption` | caption | Комментарии к карте | 60 | approved |
| `fajly.provodnik-karty.about-changes.caption` | caption | История правок карты | 60 | approved |
| `fajly.provodnik-karty.about-marks.caption` | caption | Метки «перепроверить» | 60 | approved |
| `fajly.provodnik-karty.about-findings.caption` | caption | Находки проверки и ответы на них | 60 | approved |
| `fajly.provodnik-karty.about-prep.caption` | caption | Приглашённые, ход встречи и вопросы | 60 | approved |
| `fajly.provodnik-karty.about-exports.caption` | caption | PDF и картинки карты и подготовки | 60 | approved |
| `fajly.provodnik-karty.place.label` | label | Где лежит | 20 | approved |
| `fajly.provodnik-karty.written-by.label` | label | Кто записывает | 30 | approved |
| `fajly.provodnik-karty.by-cabinet.caption` | caption | Кабинет, после каждой правки | 60 | approved |
| `fajly.provodnik-karty.by-build.caption` | caption | Кабинет, вместе с картой | 60 | approved |
| `fajly.provodnik-karty.by-findings.caption` | caption | Кабинет, после проверки и ваших ответов | 60 | approved |
| `fajly.provodnik-karty.by-agent.caption` | caption | Агент, вы можете изменить | 60 | approved |
| `fajly.provodnik-karty.by-export.caption` | caption | Кабинет, по кнопке «Выгрузить» | 60 | approved |
| `fajly.provodnik-karty.size.label` | label | Размер | 20 | approved |
| `fajly.provodnik-karty.size.caption` | caption | {unit, select, kb {{size} КБ} mb {{size} МБ} none {—} other {{size} Б}} | 20 | approved |
| `fajly.provodnik-karty.preview.aria` | aria | Просмотр файла | 30 | approved |
| `fajly.provodnik-karty.preview-empty.empty` | empty | Нажмите на файл, и он откроется здесь | 120 | approved |
| `fajly.provodnik-karty.file-loading.status` | status | Файл открывается | 40 | approved |
| `fajly.provodnik-karty.file-error.inline-message` | inline-message | Кабинет не открыл файл: {reason}. Сам файл на месте | 100 | approved |
| `fajly.provodnik-karty.file-retry.action` | action | Повторить | 20 | approved |
| `fajly.provodnik-karty.file-unreadable.inline-message` | inline-message | Этот файл кабинет не показывает: он не текстовый, слишком большой или закрыт для чтения. Сам файл на месте | 120 | approved |
| `fajly.provodnik-karty.folder-empty.empty` | empty | Здесь пока нет файлов | 120 | approved |
| `fajly.provodnik-karty.no-exports.empty` | empty | PDF и картинки карты и подготовки делает агент. Попросите его — он сделает и светлые для печати | 120 | approved |
| `fajly.provodnik-karty.zoom.tooltip` | tooltip | {state, select, full {Показать целиком} other {Показать крупно}} | 40 | approved |
| `fajly.provodnik-karty.about-export.caption` | caption | {what, select, host {Подготовка для ведущего} attendees {Подготовка для приглашённых} other {Карта}}, {tone, select, light {светлая} other {тёмная}} | 60 | approved |
| `fajly.provodnik-karty.view.aria` | aria | Как показать файл | 30 | approved |
| `fajly.provodnik-karty.view-look.tab` | tab | {file, select, prep {Подготовка} other {Карта}} | 20 | approved |
| `fajly.provodnik-karty.view-file.tab` | tab | {file, select, text {Текст} other {Файл}} | 20 | approved |
| `fajly.provodnik-karty.map-picture.aria` | aria | Карта «{map}» | 100 | approved |
| `fajly.provodnik-karty.big.tooltip` | tooltip | Открыть крупно | 40 | approved |
| `fajly.provodnik-karty.big-close.tooltip` | tooltip | Закрыть | 40 | approved |
| `fajly.provodnik-karty.big-map.hint` | hint | Масштаб — колёсико или щипок, двойное нажатие — вся карта | 90 | approved |
| `fajly.provodnik-karty.copy-path.tooltip` | tooltip | Скопировать полный путь | 40 | approved |
| `fajly.provodnik-karty.copy-path.status` | status | Скопировано | 40 | approved |
| `fajly.provodnik-karty.copy-path.inline-message` | inline-message | Браузер не дал скопировать. Выделите полный путь и скопируйте сами | 100 | approved |
| `obuchenie.obuchenie-i-baza.loading.title` | title | База знаний | 50 | approved |
| `obuchenie.obuchenie-i-baza.loading-initial.status` | status | Статьи открываются | 40 | approved |
| `obuchenie.obuchenie-i-baza.loading-refresh.status` | status | Статьи обновляются | 40 | approved |
| `obuchenie.obuchenie-i-baza.error-load.inline-message` | inline-message | Кабинет не открыл базу знаний: {reason} | 100 | approved |
| `obuchenie.obuchenie-i-baza.retry.action` | action | Повторить | 20 | approved |
| `obuchenie.obuchenie-i-baza.test-map-failed.inline-message` | inline-message | Кабинет не открыл тестовую карту: {reason}. База знаний доступна и без неё | 120 | approved |
| `obuchenie.obuchenie-i-baza.test-map-retry.action` | action | Повторить | 20 | approved |
| `obuchenie.obuchenie-metodu.title.title` | title | База знаний | 50 | approved |
| `obuchenie.obuchenie-metodu.test-map.action` | action | Открыть тестовую карту | 30 | approved |
| `obuchenie.obuchenie-metodu.start.section-title` | section-title | Начать за {minutes, plural, one {# минуту} few {# минуты} many {# минут} other {# минуты}} | 40 | approved |
| `obuchenie.obuchenie-metodu.method.section-title` | section-title | Метод | 30 | approved |
| `obuchenie.obuchenie-metodu.meeting.section-title` | section-title | Встреча | 30 | approved |
| `obuchenie.obuchenie-metodu.agent.section-title` | section-title | Агент | 30 | approved |
| `obuchenie.obuchenie-metodu.glossary.section-title` | section-title | Словарь | 30 | approved |
| `obuchenie.obuchenie-metodu.course-progress.caption` | caption | Пройдено {done} из {total} | 70 | approved |
| `obuchenie.obuchenie-metodu.lesson-done.badge` | badge | Пройден | 16 | approved |
| `obuchenie.obuchenie-metodu.read-time.caption` | caption | {minutes, plural, one {# минута} few {# минуты} many {# минут} other {# минуты}} чтения | 30 | approved |
| `obuchenie.obuchenie-metodu.next.link` | link | Дальше | 40 | approved |
| `obuchenie.obuchenie-metodu.in-article.section-title` | section-title | В этой статье | 30 | approved |
| `obuchenie.obuchenie-metodu.figure-lanes.caption` | caption | Пример «Запись к врачу»: первая дорожка — пациент, за ним администратор, врач и лаборатория | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-points.caption` | caption | Пример «Запись к врачу»: точки записи в том порядке, в каком идёт процесс | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-under.caption` | caption | Что записано под точкой 4: барьер администратора и средство, которое может его снять | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-lines.caption` | caption | Пример «Запись к врачу»: пациент не всегда дозванивается, с администратором говорит по телефону, а слот проверяют развилкой | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-legend.caption` | caption | Знаки карты. Легенда на карте показывает те, что на ней есть | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-lanes.aria` | aria | Четыре дорожки по порядку: пациент, администратор, врач, лаборатория. Точки и линии на них приглушены | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-points.aria` | aria | Точки записи к врачу по порядку. У пациента — «Дозвон в клинику» и «Подтверждение записи». У администратора — «Подбор врача и слота» и «Внесение записи в расписание». Линии между ними приглушены | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-lines.aria` | aria | Линии на дорожках пациента и администратора. Сплошная ведёт к «Дозвону в клинику», от неё — штриховая «не всегда дозванивается». Линия точками — разговор с администратором. От «Подбора врача и слота» сплошная идёт к ромбу развилки «Слот ещё свободен?» и дальше по «Да». Точки приглушены | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-axes.caption` | caption | Пример «Запись к врачу»: этапы «Обращение» и «Запись», дорожки пациента и администратора, ряды пациента | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-point-signs.caption` | caption | Четыре знака точек: ключевой, опциональной, вне контроля и той, за которой карта обрезана | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-trigger-table.caption` | caption | Триггер с таблицей решений: каждая строка ведёт в свою точку | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-milestone.caption` | caption | Веха «Запись создана»: ножка ведёт к точке, где получен результат | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-flow.caption` | caption | Линия тока: возврат, передача хода без встречи и параллельные ветки | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-interaction.caption` | caption | Взаимодействие: звонок, СМС со стрелкой у получателя и письмо с задержкой | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-barrier.caption` | caption | Барьер точки «Выбор врача и времени» с пометкой «гипотеза» и два средства снятия: «кандидат» и «есть» | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-corridor.caption` | caption | Коридор: от «Запись создана» до «Пациент пришёл» запись могут отменить в любой момент | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-skeleton.caption` | caption | Скелет примера «Запись к врачу»: точки пациента по порядку, триггеры и линии тока между ними | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-one-point.caption` | caption | Точка 4: три действия администратора собраны в одной точке | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-open.caption` | caption | Конец примера: серая зона и белое пятно с вопросами, на которые ответа пока нет | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-waves.caption` | caption | Один фрагмент примера в трёх волнах: скелет, другие участники и их встречи, подробности | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-quote.caption` | caption | Барьер точки «Подбор врача и слота» и место в расшифровке, где о нём говорит старший администратор | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-whole.caption` | caption | Вся карта «Запись к врачу»: штриховые линии показывают, где пациент ждёт или может уйти | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-axes.aria` | aria | Левый верхний угол карты: этапы «Обращение» и «Запись», дорожки «Пациент» и «Администратор», у пациента ряды «САЙТ» и «ТЕЛЕФОН». Точки и линии приглушены | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-point-signs.aria` | aria | Четыре точки крупно. Залитая — «Подбор врача и слота». Со «шляпкой» и условием — «Напоминание о визите». Без заливки и с причиной — «Анализ проб». Со стрелкой вправо — «Освобождение слота» | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-trigger-table.aria` | aria | Ромб «Нужны анализы?» с таблицей. Анализы не нужны — к точке «Рекомендации на руках». Нужны по полису ОМС — к «Сдаче анализов». Нужны платно — к «Оплате анализов» | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-milestone.aria` | aria | Ряд вех над дорожкой пациента. От события «Запись создана» точечная ножка ведёт к точке «Подтверждение записи». Остальное приглушено | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-flow.aria` | aria | Три фрагмента. Ветка «Нет» возвращает от «Слот ещё свободен?» к «Подбору врача и слота». Передача хода «карта пациента» — от «Оформления визита» к «Осмотру и назначениям». Параллельные ветки — от события «Результат загружен» к «Передаче результата пациенту» и «Сверке результатов» | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-interaction.aria` | aria | Три взаимодействия. Звонок между «Дозвоном в клинику» и «Подбором врача и слота» — без стрелок. СМС «подтверждение» от «Внесения записи в расписание» — со стрелкой у «Подтверждения записи». Письмо от «Передачи результата пациенту» к «Получению результата» — наклонная линия с задержкой «до суток» | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-barrier.aria` | aria | Блок под точкой «Выбор врача и времени, 2». Барьер «Удобного времени до работы и после неё нет», гипотеза. Средства: лист ожидания с уведомлением — кандидат, запись в соседнюю клинику сети — есть. Остальное приглушено | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-corridor.aria` | aria | Светлая полоса между событиями «Запись создана» и «Пациент пришёл». На ней событие «Запись отменена», от него линия тока к точке «Освобождение слота, 8». Остальное приглушено | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-skeleton.aria` | aria | Дорожка пациента от точки «Хочу к врачу!, 1» до точки «Рекомендации на руках, 17», с триггерами и линиями тока. Другие дорожки и взаимодействия приглушены | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-one-point.aria` | aria | Точка «Подбор врача и слота, 4» и её действия: расспрос о жалобе, поиск окна в МИС, согласование времени с пациентом. Остальное приглушено | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-open.aria` | aria | Серая зона — от точки «Сверка результатов, 14» до точки «Разбор результатов, 15». Белое пятно — от неё до точки «Рекомендации на руках, 17». У каждой зоны свой вопрос. Остальное приглушено | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-waves.aria` | aria | Три кадра. Первый — точки пациента 3 и 6 и штриховая линия между ними. Второй добавляет администратора, точки 4 и 5, триггер «Слот ещё свободен?» и взаимодействия. Третий — подробности под точками | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-quote.aria` | aria | Точка «Подбор врача и слота, 4» с барьером «Пока ищу окно, на линии копятся звонки». Рядом — место в расшифровке: 52:10, старший администратор. Остальное приглушено | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-whole.aria` | aria | Четыре дорожки и пять этапов. Ярко — штриховые линии пациента с подписями: от 3 к 6, от 6 к 7.1, от 7.1 к 9 и от 12.1 к 16. Остальное приглушено | 300 | approved |
| `obuchenie.obuchenie-metodu.point-channels.body` | body | Под именем точки, события и триггера — плашки их каналов: значок и слово. Они видны в обоих видах; без подробностей у каналов входа и выхода вместо значка — знак направления. Выберите точку, событие или триггер — загорятся каналы входа и выхода, а у соседей — каналы, по которым идёт передача | 300 | approved |
| `obuchenie.obuchenie-metodu.figure-channels.caption` | caption | Точка без подробностей: у «Почты» знак «Вход». Во второй копии точка выбрана: «Почта» горит, у соседа — временная плашка выхода | 140 | approved |
| `obuchenie.obuchenie-metodu.figure-channels.aria` | aria | Две копии точки «Получение результата». В первой, без подробностей, под именем — плашка «Почта» со знаком «Вход». Во второй точка выбрана, плашка ярче. У точки «Передача результата пациенту» — временная плашка «Почта» со знаком «Выход» | 300 | approved |
