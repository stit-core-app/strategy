# Тексты интерфейса — web, этап mockup
# Строки реестра texts.md: этап берёт approved; строка другого статуса — заглушка [PLACEHOLDER: текст на утверждении]. Тексты — дословно, maxlen — предел длины.

| ключ | роль | текст | maxlen | статус |
|---|---|---|---|---|
| `app.shell.projects.link` | link | Проекты | 20 | approved |
| `app.shell.all-maps.action` | action | Все карты проекта | 30 | approved |
| `app.shell.crumbs.aria` | aria | Путь | 20 | approved |
| `app.shell.theme.aria` | aria | Оформление | 30 | approved |
| `app.shell.theme-light.tab` | tab | Светлое | 20 | approved |
| `app.shell.theme-dark.tab` | tab | Тёмное | 20 | approved |
| `app.shell.theme-system.tab` | tab | Как в системе | 20 | approved |
| `app.shell.help.link` | link | Помощь | 20 | approved |
| `app.shell.nav.aria` | aria | Разделы | 20 | approved |
| `app.shell.nav-map.nav` | nav | Карта | 20 | approved |
| `app.shell.nav-changes.nav` | nav | Правки | 20 | approved |
| `app.shell.nav-changes.badge` | badge | {count} | 10 | approved |
| `app.shell.nav-files.nav` | nav | Файлы | 20 | approved |
| `app.shell.nav-knowledge.nav` | nav | База знаний | 20 | approved |
| `app.shell.nav-toggle.tooltip` | tooltip | {state, select, open {Свернуть панель разделов} other {Развернуть панель разделов}} | 40 | approved |
| `app.shell.account.tooltip` | tooltip | Меню кабинета | 40 | approved |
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
| `proekty.karty-v-proekte.loading.title` | title | Карты проекта | 50 | approved |
| `proekty.karty-v-proekte.loading-initial.status` | status | Карты открываются | 40 | approved |
| `proekty.karty-v-proekte.loading-refresh.status` | status | Список обновляется | 40 | approved |
| `proekty.karty-v-proekte.error-load.inline-message` | inline-message | Кабинет не открыл карты проекта: {reason} | 100 | approved |
| `proekty.karty-v-proekte.retry.action` | action | Повторить | 20 | approved |
| `proekty.karty-v-proekte.not-found.title` | title | Проект не найден | 50 | approved |
| `proekty.karty-v-proekte.not-found.body` | body | Возможно, в адресе опечатка или проект не подключён на этом устройстве | 100 | approved |
| `proekty.karty-v-proekte.not-found-to-projects.link` | link | К проектам заказчиков | 40 | approved |
| `proekty.karty-v-proekte.empty-first-run.empty` | empty | Здесь появятся карты процессов. Расскажите о процессе агенту или нажмите «Добавить карту» | 120 | approved |
| `proekty.karty-v-proekte.no-active.empty` | empty | Все карты в архиве | 120 | approved |
| `proekty.karty-v-proekte.show-archived.action` | action | Показать карты в архиве | 30 | approved |
| `proekty.karty-v-proekte.no-archived.empty` | empty | В архиве карт нет | 120 | approved |
| `proekty.karty-v-proekte.show-active.action` | action | Показать карты в работе | 30 | approved |
| `proekty.karty-v-proekte.search-empty.empty` | empty | Карт с таким названием нет | 120 | approved |
| `proekty.karty-v-proekte.search-reset.action` | action | Сбросить поиск | 30 | approved |
| `proekty.karty-v-proekte.overflow-many.status` | status | Показано {shown} из {total} | 40 | approved |
| `proekty.karty-v-proekte.read-only.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `proekty.karty-v-proekte.read-only-projects.link` | link | К проектам заказчиков | 40 | approved |
| `proekty.karty-v-proekte.error-action.inline-message` | inline-message | {op, select, unarchive {Кабинет не вернул карту из архива} other {Кабинет не удалил карту}} — повторите | 100 | approved |
| `proekty.karty-v-proekte.action-retry.action` | action | Повторить | 20 | approved |
| `proekty.karty-v-proekte.map-archived.toast` | toast | Карта «{map}» удалена, она в архиве | 60 | approved |
| `proekty.karty-v-proekte.map-archived-return.action` | action | Вернуть из архива | 20 | approved |
| `proekty.karty-proekta.title.title` | title | Карты проекта «{project}» | 80 | approved |
| `proekty.karty-proekta.add.action` | action | Добавить карту | 20 | approved |
| `proekty.karty-proekta.active.tab` | tab | В работе | 20 | approved |
| `proekty.karty-proekta.archived.tab` | tab | В архиве | 20 | approved |
| `proekty.karty-proekta.search.placeholder` | placeholder | Найти карту | 30 | approved |
| `proekty.karty-proekta.last-change.caption` | caption | Последняя правка: {date} | 40 | approved |
| `proekty.karty-proekta.changes.link` | link | Неразобранные правки: {count} | 40 | approved |
| `proekty.karty-proekta.files-only.caption` | caption | Карта есть только в файлах стратегии. Перенести её в кабинет можно на листе версии | 100 | approved |
| `proekty.karty-proekta.more.tooltip` | tooltip | Действия с картой «{map}» | 110 | approved |
| `proekty.karty-proekta.remove.action` | action | Удалить карту | 20 | approved |
| `proekty.karty-proekta.restore.action` | action | Вернуть из архива | 20 | approved |
| `proekty.karty-proekta.add-dialog.title` | title | Добавить карту | 50 | approved |
| `proekty.karty-proekta.error-summary.inline-message` | inline-message | Чтобы добавить карту, исправьте {count, plural, one {# поле} few {# поля} many {# полей} other {# поля}} | 90 | approved |
| `proekty.karty-proekta.add-failed.inline-message` | inline-message | Кабинет не добавил карту, но введённое не пропало — повторите | 90 | approved |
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
| `proekty.karty-proekta.cancel.action` | action | Отмена | 20 | approved |
| `proekty.karty-proekta.add-submit.action` | action | Добавить | 20 | approved |
| `proekty.karty-proekta.remove-confirm.confirm-title` | confirm-title | Удалить карту «{map}»? | 110 | approved |
| `proekty.karty-proekta.remove-confirm.confirm-body` | confirm-body | Карта и подготовки её встреч уйдут в архив, откуда их можно вернуть | 90 | approved |
| `proekty.karty-proekta.remove-cancel.action` | action | Отмена | 20 | approved |
| `proekty.karty-proekta.remove-submit.action` | action | Удалить карту | 20 | approved |
| `karta.element.written.status` | status | Записано в {time} | 40 | approved |
| `karta.element.kind.caption` | caption | {kind, select, point {Ключевая точка} lane {Дорожка} trigger {Триггер} event {Событие} link {Линия} barrier {Барьер} stage {Этап} zone {Серая зона} blank {Белое пятно} corridor {Коридор} map {Табличка карты} other {Элемент карты}} | 30 | approved |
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
| `karta.element.error-action-panel.inline-message` | inline-message | Кабинет не записал правку, но введённое не пропало — повторите | 100 | approved |
| `karta.element.panel-retry.action` | action | Повторить | 20 | approved |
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
| `karta.element.link-removed.toast` | toast | Связь удалена | 40 | approved |
| `karta.element.link-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.element.comment-removed.toast` | toast | Комментарий удалён | 40 | approved |
| `karta.element.comment-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.element.collision-kept.toast` | toast | Оставлена действующая, пришедшая отклонена | 60 | approved |
| `karta.element.collision-kept-undo.action` | action | Отменить | 20 | approved |
| `karta.element.mark-added.toast` | toast | Метка добавлена | 40 | approved |
| `karta.element.mark-removed.toast` | toast | Метка снята | 40 | approved |
| `karta.holst.written.status` | status | Записано в {time} | 40 | approved |
| `karta.holst.findings-open.action` | action | Что разобрать | 30 | approved |
| `karta.holst.loading.title` | title | Карта процесса | 50 | approved |
| `karta.holst.loading-initial.status` | status | Карта открывается | 40 | approved |
| `karta.holst.error-load.inline-message` | inline-message | Кабинет не открыл карту: {reason}. Проект и его карты на месте | 100 | approved |
| `karta.holst.retry.action` | action | Повторить | 20 | approved |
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
| `karta.holst.element-removed.toast` | toast | {kind, select, point {Точка удалена} lane {Дорожка удалена} trigger {Триггер удалён} event {Событие удалено} link {Линия удалена} barrier {Барьер удалён} stage {Этап удалён} zone {Серая зона удалена} corridor {Коридор удалён} other {Элемент удалён}} | 40 | approved |
| `karta.holst.element-removed-undo.action` | action | Отменить | 20 | approved |
| `karta.holst.collision-kept.toast` | toast | Оставлена действующая, пришедшая отклонена | 60 | approved |
| `karta.holst.collision-kept-undo.action` | action | Отменить | 20 | approved |
| `karta.blok-pod-tochkoj.title.section-title` | section-title | Блок под точкой | 50 | approved |
| `karta.blok-pod-tochkoj.channels.label` | label | Каналы | 30 | approved |
| `karta.blok-pod-tochkoj.in.label` | label | Вход | 30 | approved |
| `karta.blok-pod-tochkoj.actions.label` | label | Действия | 30 | approved |
| `karta.blok-pod-tochkoj.barriers.label` | label | Барьеры | 30 | approved |
| `karta.blok-pod-tochkoj.means.label` | label | Средства | 30 | approved |
| `karta.blok-pod-tochkoj.out.label` | label | Выход | 30 | approved |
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
| `karta.dvizhenie-po-karte.overview.tab` | tab | Общий вид | 20 | approved |
| `karta.dvizhenie-po-karte.details.tab` | tab | Подробности | 20 | approved |
| `karta.dvizhenie-po-karte.zoom-out.tooltip` | tooltip | Отдалить | 40 | approved |
| `karta.dvizhenie-po-karte.scale.status` | status | {scale} % | 12 | approved |
| `karta.dvizhenie-po-karte.zoom-in.tooltip` | tooltip | Приблизить | 40 | approved |
| `karta.dvizhenie-po-karte.whole-map.action` | action | Вся карта | 20 | approved |
| `karta.dvizhenie-po-karte.to-point.label` | label | К точке | 30 | approved |
| `karta.dvizhenie-po-karte.to-point.error` | error | Точки {number} на карте нет | 70 | approved |
| `karta.dvizhenie-po-karte.to-point.action` | action | Перейти | 20 | approved |
| `karta.dvizhenie-po-karte.blocks-in-details.hint` | hint | Блоки под точками видны в подробностях | 90 | approved |
| `karta.istoriya-pravok.loading-initial.status` | status | История правок открывается | 40 | approved |
| `karta.istoriya-pravok.error-load.inline-message` | inline-message | Кабинет не открыл историю правок. Остальное работает | 100 | approved |
| `karta.istoriya-pravok.retry.action` | action | Повторить | 20 | approved |
| `karta.istoriya-pravok.empty-first-run.empty` | empty | Правок у элемента ещё нет | 120 | approved |
| `karta.istoriya-pravok.title.section-title` | section-title | История правок: {count} | 50 | approved |
| `karta.istoriya-pravok.before.label` | label | Было | 30 | approved |
| `karta.istoriya-pravok.after.label` | label | Стало | 30 | approved |
| `karta.istoriya-pravok.decided.label` | label | Ответ по правке | 30 | approved |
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
| `karta.karta-processa.legend-toggle.tooltip` | tooltip | {state, select, open {Свернуть легенду} other {Развернуть легенду}} | 40 | approved |
| `karta.karta-processa.change-mark.badge` | badge | Правка агента | 20 | approved |
| `karta.karta-processa.recheck-mark.badge` | badge | Перепроверить | 20 | approved |
| `karta.karta-processa.pending-mark.badge` | badge | Не записано | 20 | approved |
| `karta.kommentarii-elementa.title.section-title` | section-title | Комментарии: {count} | 50 | approved |
| `karta.kommentarii-elementa.reply.action` | action | Ответить | 20 | approved |
| `karta.kommentarii-elementa.resolve.action` | action | Решить комментарий | 30 | approved |
| `karta.kommentarii-elementa.reopen.action` | action | Открыть снова | 20 | approved |
| `karta.kommentarii-elementa.remove.tooltip` | tooltip | Удалить комментарий | 40 | approved |
| `karta.kommentarii-elementa.reply-to.caption` | caption | Ответ на комментарий: {author}, {time} | 70 | approved |
| `karta.kommentarii-elementa.at-point.caption` | caption | Комментарий встанет у точки «{point}»: у {kind, select, link {линии} other {барьера}} нет своего адреса | 100 | approved |
| `karta.kommentarii-elementa.text.label` | label | Комментарий | 30 | approved |
| `karta.kommentarii-elementa.text.hint` | hint | Вопрос, сомнение или поправка — себе и тому, кому передадут карту | 90 | approved |
| `karta.kommentarii-elementa.text.error` | error | Введите текст комментария | 70 | approved |
| `karta.kommentarii-elementa.comment.action` | action | Прокомментировать | 20 | approved |
| `karta.metki.title.section-title` | section-title | Метки «перепроверить» | 50 | approved |
| `karta.metki.recheck.inline-message` | inline-message | Перепроверить: то, на что элемент опирается, изменилось | 100 | approved |
| `karta.metki.recheck.action` | action | Снять метку | 20 | approved |
| `karta.metki.add.section-title` | section-title | Добавить метку | 50 | approved |
| `karta.metki.why.label` | label | Что изменилось и что проверить | 40 | approved |
| `karta.metki.why.error` | error | Укажите, что изменилось и что проверить | 70 | approved |
| `karta.metki.add.action` | action | Добавить метку | 20 | approved |
| `karta.nakhodki-i-probely.loading-initial.status` | status | Проверка карты идёт | 40 | approved |
| `karta.nakhodki-i-probely.error-load.inline-message` | inline-message | Кабинет не открыл находки проверки. Остальное работает | 100 | approved |
| `karta.nakhodki-i-probely.retry.action` | action | Повторить | 20 | approved |
| `karta.nakhodki-i-probely.empty-first-run.empty` | empty | Находок нет | 120 | approved |
| `karta.nakhodki-i-probely.not-run.caption` | caption | {kind, select, check {Проверка карты ещё не запускалась} other {Смысловой аудит ещё не запускали}} | 70 | approved |
| `karta.nakhodki-i-probely.title.section-title` | section-title | Что разобрать | 50 | approved |
| `karta.nakhodki-i-probely.next-zone.action` | action | К следующей зоне | 20 | approved |
| `karta.nakhodki-i-probely.collapse.tooltip` | tooltip | Свернуть панель | 40 | approved |
| `karta.nakhodki-i-probely.findings.section-title` | section-title | Находки проверки: {count} | 50 | approved |
| `karta.nakhodki-i-probely.kind-check.badge` | badge | Проверка карты | 20 | approved |
| `karta.nakhodki-i-probely.kind-audit.badge` | badge | Смысловой аудит | 20 | approved |
| `karta.nakhodki-i-probely.risk.label` | label | Чем грозит | 30 | approved |
| `karta.nakhodki-i-probely.suggestion.label` | label | Как исправить | 30 | approved |
| `karta.nakhodki-i-probely.evidence.label` | label | Основание | 30 | approved |
| `karta.nakhodki-i-probely.zones.section-title` | section-title | Серые зоны и белые пятна: {count} | 50 | approved |
| `karta.otvet-na-nakhodku.title.section-title` | section-title | Ответ на находку | 50 | approved |
| `karta.otvet-na-nakhodku.error-not-answered.caption` | caption | Ошибку ответом не закрыть, её исправляют | 70 | approved |
| `karta.otvet-na-nakhodku.answer-choice.label` | label | Ответ | 30 | approved |
| `karta.otvet-na-nakhodku.answer-fix.label` | label | Нужна правка | 30 | approved |
| `karta.otvet-na-nakhodku.answer-accepted.label` | label | Так задумано | 30 | approved |
| `karta.otvet-na-nakhodku.answer-false.label` | label | Находка ложная | 30 | approved |
| `karta.otvet-na-nakhodku.answer-choice.error` | error | Выберите ответ | 70 | approved |
| `karta.otvet-na-nakhodku.answer-why.label` | label | Почему | 30 | approved |
| `karta.otvet-na-nakhodku.answer-why.error` | error | Напишите почему: без этого ответ не записать | 70 | approved |
| `karta.otvet-na-nakhodku.answer.action` | action | Ответить | 20 | approved |
| `karta.podrobnosti-elementa.findings.section-title` | section-title | Находки проверки: {count} | 50 | approved |
| `karta.podrobnosti-elementa.to-findings.link` | link | К находкам | 40 | approved |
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
| `karta.pravka-karty.move.tooltip` | tooltip | Перенести | 40 | approved |
| `karta.pravka-karty.remove.tooltip` | tooltip | Удалить | 40 | approved |
| `karta.pravka-karty.undo.tooltip` | tooltip | Отменить | 40 | approved |
| `karta.pravka-karty.mode-connect.status` | status | Выберите второй узел: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-move.status` | status | Выберите дорожку и столбец: нажатием или стрелками и Enter | 90 | approved |
| `karta.pravka-karty.mode-place.status` | status | Выберите место нового элемента: нажатием или стрелками и Enter | 90 | approved |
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
| `karta.pravka-karty.zone-span.hint` | hint | Номера первой и последней точки через тире | 90 | approved |
| `karta.pravka-karty.zone-span.error` | error | Укажите номера точек этой карты, первая — не правее последней | 80 | approved |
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
| `karta.stolknovenie-pravok.title.section-title` | section-title | Две правки в одном месте | 50 | approved |
| `karta.stolknovenie-pravok.choose.hint` | hint | Подтвердите одну правку: останется она | 90 | approved |
| `karta.stolknovenie-pravok.before.label` | label | Было | 20 | approved |
| `karta.stolknovenie-pravok.current.label` | label | Действующая | 30 | approved |
| `karta.stolknovenie-pravok.keep-current.action` | action | Подтвердить действующую | 30 | approved |
| `karta.stolknovenie-pravok.incoming.label` | label | Пришедшая | 30 | approved |
| `karta.stolknovenie-pravok.take-incoming.action` | action | Подтвердить пришедшую | 30 | approved |
| `karta.svyazi-s-metodami.title.section-title` | section-title | Связи с методами: {count} | 50 | approved |
| `karta.svyazi-s-metodami.missing.caption` | caption | Запись не найдена: {method} | 70 | approved |
| `karta.svyazi-s-metodami.neighbour-off.caption` | caption | Приложение «{method}» не запущено: запись можно прочитать в стратегии заказчика | 100 | approved |
| `karta.svyazi-s-metodami.open-neighbour.link` | link | Открыть в «{method}» | 40 | approved |
| `karta.svyazi-s-metodami.why-confirm.action` | action | Подтвердить пояснение | 30 | approved |
| `karta.svyazi-s-metodami.edit.action` | action | Изменить связь | 20 | approved |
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
| `karta.vygruzki-karty.title.section-title` | section-title | Выгрузки | 50 | approved |
| `karta.vygruzki-karty.kind.label` | label | Что выгрузить | 30 | approved |
| `karta.vygruzki-karty.kind-pdf.label` | label | PDF | 20 | approved |
| `karta.vygruzki-karty.kind-image.label` | label | Картинка | 20 | approved |
| `karta.vygruzki-karty.kind.hint` | hint | Легенда и подписи знаков словами уходят вместе с картой | 90 | approved |
| `karta.vygruzki-karty.kind.error` | error | Выберите, что выгрузить | 70 | approved |
| `karta.vygruzki-karty.export.action` | action | Выгрузить карту | 20 | approved |
| `karta.vygruzki-karty.last-export.label` | label | Последняя выгрузка | 30 | approved |
| `pravki.spisok-pravok.loading.title` | title | Неразобранные правки | 50 | approved |
| `pravki.spisok-pravok.crumb.nav` | nav | Правки | 20 | approved |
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
| `pravki.spisok-pravok.stale.banner` | banner | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | approved |
| `pravki.spisok-pravok.stale-retry.action` | action | Повторить | 20 | approved |
| `pravki.spisok-pravok.offline.inline-message` | inline-message | Без связи правки агента только читают: ответ по правке кабинет не запишет | 100 | approved |
| `pravki.spisok-pravok.read-only.inline-message` | inline-message | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | approved |
| `pravki.pravki-agenta.title.title` | title | Неразобранные правки: {count} | 50 | approved |
| `pravki.pravki-agenta.undo.tooltip` | tooltip | Отменить последний ответ | 40 | approved |
| `pravki.pravki-agenta.all.tab` | tab | Все | 20 | approved |
| `pravki.pravki-agenta.assumed.tab` | tab | Допущения | 20 | approved |
| `pravki.pravki-agenta.collisions.tab` | tab | Столкновения | 20 | approved |
| `pravki.pravki-agenta.details.section-title` | section-title | Правка {n} | 50 | approved |
| `pravki.pravki-agenta.who.label` | label | Кто | 20 | approved |
| `pravki.pravki-agenta.when.label` | label | Когда | 20 | approved |
| `pravki.pravki-agenta.where.column-header` | column-header | Где | 20 | approved |
| `pravki.pravki-agenta.before.column-header` | column-header | Было | 20 | approved |
| `pravki.pravki-agenta.after.column-header` | column-header | Стало | 20 | approved |
| `pravki.pravki-agenta.signed-as.caption` | caption | Подтверждаете как | 30 | approved |
| `pravki.pravki-agenta.reject.action` | action | Отклонить | 20 | approved |
| `pravki.pravki-agenta.confirm-edit.action` | action | Подтвердить и изменить | 30 | approved |
| `pravki.pravki-agenta.confirm.action` | action | Подтвердить | 20 | approved |
| `pravki.pravki-agenta.to-record.link` | link | Открыть запись | 30 | approved |
| `fajly.fajly-karty.crumb.nav` | nav | Файлы | 20 | approved |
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
| `fajly.fajly-karty.export-done.toast` | toast | Выгрузка готова: {export} | 60 | approved |
| `fajly.fajly-karty.export-done.link` | link | Открыть файл | 30 | approved |
| `fajly.fajly-karty.prep-removed.toast` | toast | Подготовка «{meeting}» удалена | 60 | approved |
| `fajly.fajly-karty.prep-removed-undo.action` | action | Отменить | 20 | approved |
| `fajly.podgotovki-karty.preps.section-title` | section-title | Подготовка к встрече | 50 | approved |
| `fajly.podgotovki-karty.questions.section-title` | section-title | Вопросы к встрече | 50 | approved |
| `fajly.podgotovki-karty.questions.caption` | caption | Вопросы — раздел подготовки: строка открывает его на листе подготовки | 100 | approved |
| `fajly.podgotovki-karty.questions-count.caption` | caption | {count, plural, one {# вопрос} few {# вопроса} many {# вопросов} other {# вопроса}} | 30 | approved |
| `obuchenie.obuchenie-i-baza.loading.title` | title | База знаний | 50 | approved |
| `obuchenie.obuchenie-i-baza.crumb.nav` | nav | База знаний | 30 | approved |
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
