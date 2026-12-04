# Тексты интерфейса — web, этап mockup
# Строки реестра texts.md: этап берёт approved; строка другого статуса — заглушка [PLACEHOLDER: текст на утверждении]. Тексты — дословно, maxlen — предел длины.

| ключ | роль | текст | maxlen | статус |
|---|---|---|---|---|
| `app.shell.projects.link` | link | Проекты | 20 | approved |
| `app.shell.all-maps.action` | action | Все карты проекта | 30 | approved |
| `app.shell.map-switch.aria` | aria | Карта: | 20 | approved |
| `app.shell.map-switch.read-only.status` | status | только для чтения | 20 | approved |
| `app.shell.map-switch.stable.status` | status | устойчивая | 20 | approved |
| `app.shell.help.link` | link | Помощь | 20 | approved |
| `app.shell.nav.aria` | aria | Разделы | 20 | approved |
| `app.shell.nav-map.nav` | nav | Карта | 20 | approved |
| `app.shell.nav-files.nav` | nav | Файлы | 20 | approved |
| `app.shell.nav-toggle.tooltip` | tooltip | {state, select, open {Свернуть панель разделов} other {Развернуть панель разделов}} | 40 | approved |
| `app.shell.side-toggle.tooltip` | tooltip | {state, select, open {Скрыть панель} other {Показать панель}} | 40 | approved |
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
| `app.shell.back-to-list.aria` | aria | Назад: {name} | 60 | approved |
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
| `proekty.karty-proekta.title.title` | title | Карты проекта «{project}» | 80 | approved |
| `proekty.karty-proekta.add.action` | action | Добавить карту | 20 | approved |
| `proekty.karty-proekta.active.tab` | tab | В работе | 20 | approved |
| `proekty.karty-proekta.archived.tab` | tab | В архиве | 20 | approved |
| `proekty.karty-proekta.search.placeholder` | placeholder | Найти карту | 30 | approved |
| `proekty.karty-proekta.last-change.caption` | caption | Последняя правка: {date} | 40 | approved |
| `proekty.karty-proekta.changes.link` | link | Неразобранные правки: {count} | 40 | approved |
| `proekty.karty-proekta.files-only.caption` | caption | Карта есть только в файлах стратегии. Перенести её в кабинет можно на листе версии | 100 | approved |
| `proekty.karty-proekta.modality.tooltip` | tooltip | {modality, select, tobe {Целевая конфигурация процесса} hybrid {Из «как есть» собирают «как будет»} other {Реальное положение дел и опыт}} | 40 | approved |
| `proekty.karty-proekta.modality.caption` | caption | {modality, select, tobe {Как будет} hybrid {Гибрид} other {Как есть}} | 20 | approved |
| `proekty.karty-proekta.no-purpose.caption` | caption | Цель картирования не записана | 60 | approved |
| `proekty.karty-proekta.read-only.status` | status | Только для чтения | 30 | approved |
| `proekty.karty-proekta.read-only.tooltip` | tooltip | Карту можно только смотреть: править её нельзя | 60 | approved |
| `proekty.karty-proekta.stable.status` | status | Устойчивая | 20 | approved |
| `proekty.karty-proekta.stable.tooltip` | tooltip | Устойчивую карту только читают и комментируют | 60 | approved |
| `proekty.karty-proekta.archived.tooltip` | tooltip | Удалённые карты с их подготовками | 40 | approved |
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
| `proekty.karty-proekta.map-empty.empty` | empty | Карта пока пустая | 40 | approved |
| `karta.element.written.status` | status | Записано в {time} | 40 | approved |
| `karta.element.kind.caption` | caption | {kind, select, point {Ключевая точка} lane {Дорожка} trigger {Триггер} event {Событие} link {Линия} barrier {Барьер} stage {Этап} zone {Серая зона} blank {Белое пятно} corridor {Коридор} map {Табличка карты} other {Элемент карты}} | 30 | approved |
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
| `karta.element.comment-restore-failed.inline-message` | inline-message | Комментарий уже не вернуть: карту перенесли из файлов | 80 | approved |
| `karta.element.collision-kept.toast` | toast | Оставлена действующая, пришедшая отклонена | 60 | approved |
| `karta.element.collision-kept-undo.action` | action | Отменить | 20 | approved |
| `karta.element.mark-added.toast` | toast | Метка добавлена | 40 | approved |
| `karta.element.mark-removed.toast` | toast | Метка снята | 40 | approved |
| `karta.holst.written.status` | status | Записано в {time} | 40 | approved |
| `karta.holst.comments-open.tooltip` | tooltip | Открытые комментарии: {count} | 60 | approved |
| `karta.holst.findings-open.tooltip` | tooltip | Что разобрать. Правки: {changes}, находки: {findings}, зоны и пятна: {zones} | 80 | approved |
| `karta.holst.legend-open.tooltip` | tooltip | Легенда | 40 | approved |
| `karta.holst.summary-open.tooltip` | tooltip | Описание карты | 40 | approved |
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
| `karta.holst.read-only-folder.inline-message` | inline-message | Файлы проекта закрыты для записи: правки сохранятся в кабинете и попадут в файлы, когда вы разрешите ему запись | 120 | approved |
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
| `karta.blok-pod-tochkoj.table.label` | label | Таблица решений | 30 | approved |
| `karta.blok-pod-tochkoj.table-verdict.label` | label | Вердикт | 30 | approved |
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
| `karta.blok-pod-tochkoj.channels-add.action` | action | Добавить канал | 20 | approved |
| `karta.blok-pod-tochkoj.actions-add.action` | action | Добавить действие | 20 | approved |
| `karta.blok-pod-tochkoj.item-mark.placeholder` | placeholder | Пометка | 20 | approved |
| `karta.blok-pod-tochkoj.thoughts.label` | label | Мысли | 30 | approved |
| `karta.blok-pod-tochkoj.item-thing.caption` | caption | вещь | 10 | approved |
| `karta.blok-pod-tochkoj.item-remove.aria` | aria | Удалить из раздела: {item} | 220 | approved |
| `karta.dvizhenie-po-karte.details-switch.label` | label | Подробности | 20 | approved |
| `karta.dvizhenie-po-karte.details-switch.tooltip` | tooltip | Описания под знаками и тексты зон. Выключите — карта сожмётся, останутся имена (Ctrl+Q или Alt+Q) | 100 | approved |
| `karta.dvizhenie-po-karte.whole-map.action` | action | Вся карта | 20 | approved |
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
| `karta.karta-processa.title.title` | title | Карта «{map}» | 100 | approved |
| `karta.karta-processa.version.link` | link | Версия карты | 40 | approved |
| `karta.karta-processa.purpose.label` | label | Цель картирования | 30 | approved |
| `karta.karta-processa.modality.label` | label | Модальность | 30 | approved |
| `karta.karta-processa.boundary.label` | label | Граница | 30 | approved |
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
| `karta.karta-processa.change-mark.badge` | badge | Правка агента | 20 | approved |
| `karta.karta-processa.recheck-mark.badge` | badge | Перепроверить | 20 | approved |
| `karta.karta-processa.pending-mark.badge` | badge | Не записано | 20 | approved |
| `karta.karta-processa.node-channel.tooltip` | tooltip | Канал: {channel} | 140 | approved |
| `karta.karta-processa.node.aria` | aria | {kind, select, point {Точка «{name}»} trigger {Триггер «{name}»} event {Событие «{name}»} other {«{name}»}} | 160 | approved |
| `karta.karta-processa.node-channels.aria` | aria | Каналы: {channels} | 200 | approved |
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
| `karta.kommentarii-elementa.at-point.caption` | caption | Комментарий встанет у точки «{point}»: у {kind, select, link {линии} other {барьера}} нет своего адреса | 100 | approved |
| `karta.kommentarii-elementa.text.label` | label | Комментарий | 30 | approved |
| `karta.kommentarii-elementa.text.hint` | hint | Вопрос, сомнение или поправка — себе и тому, кому передадут карту | 90 | approved |
| `karta.kommentarii-elementa.text.error` | error | Введите текст комментария | 70 | approved |
| `karta.kommentarii-elementa.error-action.inline-message` | inline-message | Кабинет не записал комментарий, но текст не пропал — повторите | 100 | approved |
| `karta.kommentarii-elementa.retry.action` | action | Повторить | 20 | approved |
| `karta.kommentarii-elementa.comment.action` | action | Прокомментировать | 20 | approved |
| `karta.kommentarii-karty.title.section-title` | section-title | Комментарии карты | 40 | approved |
| `karta.kommentarii-karty.open.section-title` | section-title | Открытые: {count} | 40 | approved |
| `karta.kommentarii-karty.done.section-title` | section-title | Решённые: {count} | 40 | approved |
| `karta.kommentarii-karty.replies.caption` | caption | {count, plural, one {# ответ} few {# ответа} many {# ответов} other {# ответа}} | 20 | approved |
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
| `karta.nakhodki-i-probely.zone-position.status` | status | Зона {position} из {count} | 40 | approved |
| `karta.nakhodki-i-probely.spot-zone.caption` | caption | {kind} · {position} из {count} | 40 | approved |
| `karta.nakhodki-i-probely.spot-off.tooltip` | tooltip | Снять подсветку | 40 | approved |
| `karta.nakhodki-i-probely.no-zones.tooltip` | tooltip | Серых зон и белых пятен на карте нет | 60 | approved |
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
| `karta.podrobnosti-elementa.lines.section-title` | section-title | Линии: {count} | 50 | approved |
| `karta.podrobnosti-elementa.lines-from.label` | label | Откуда | 30 | approved |
| `karta.podrobnosti-elementa.lines-to.label` | label | Куда | 30 | approved |
| `karta.podrobnosti-elementa.lines-contact.label` | label | Взаимодействия | 30 | approved |
| `karta.podrobnosti-elementa.no-lines.empty` | empty | Линий пока нет. Добавить линию — «Соединить» в меню «Ещё» | 120 | approved |
| `karta.podrobnosti-elementa.no-lines-read.empty` | empty | Линий нет | 120 | approved |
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
| `karta.podrobnosti-elementa.lane-points.section-title` | section-title | Точки: {count} | 50 | approved |
| `karta.podrobnosti-elementa.open-lane.tooltip` | tooltip | Открыть дорожку | 40 | approved |
| `karta.podrobnosti-elementa.not-filled.caption` | caption | Не заполнено | 20 | approved |
| `karta.podrobnosti-elementa.fill.tooltip` | tooltip | Заполнить: {label} | 60 | approved |
| `karta.podrobnosti-elementa.switch-on.tooltip` | tooltip | Включить: {label} | 60 | approved |
| `karta.podrobnosti-elementa.properties-jump.tooltip` | tooltip | Свойства: {count} | 30 | approved |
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
| `karta.pravka-karty.zone-span.caption` | caption | от «{from}» до «{to}» | 60 | approved |
| `karta.pravka-karty.zone-span-change.action` | action | Изменить участок | 30 | approved |
| `karta.pravka-karty.zone-note.label` | label | Что неясно | 30 | approved |
| `karta.pravka-karty.stage-name.label` | label | Имя этапа | 30 | approved |
| `karta.pravka-karty.stage-name.error` | error | Укажите имя этапа | 70 | approved |
| `karta.pravka-karty.corridor-event.label` | label | Событие внутри коридора | 30 | approved |
| `karta.pravka-karty.corridor-event.error` | error | Выберите событие этой карты | 70 | approved |
| `karta.pravka-karty.point-lane.label` | label | Дорожка | 30 | approved |
| `karta.pravka-karty.point-basis.label` | label | Основание | 30 | approved |
| `karta.pravka-karty.point-control.label` | label | Вне контроля | 30 | approved |
| `karta.pravka-karty.point-control-reason.label` | label | Почему вне контроля | 30 | approved |
| `karta.pravka-karty.point-optional.label` | label | Опциональная | 30 | approved |
| `karta.pravka-karty.point-condition.label` | label | Когда бывает | 30 | approved |
| `karta.pravka-karty.point-wip.label` | label | В разработке | 30 | approved |
| `karta.pravka-karty.point-edge.label` | label | Граница | 30 | approved |
| `karta.pravka-karty.point-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.lane-form.label` | label | Человек или машина | 30 | approved |
| `karta.pravka-karty.lane-external.label` | label | Внешний участник | 30 | approved |
| `karta.pravka-karty.lane-rows.label` | label | Ряды | 30 | approved |
| `karta.pravka-karty.lane-rows.hint` | hint | Подпись ряда — строкой | 90 | approved |
| `karta.pravka-karty.trigger-lane.label` | label | Дорожка | 30 | approved |
| `karta.pravka-karty.trigger-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.event-role.label` | label | Назначение | 30 | approved |
| `karta.pravka-karty.event-lane.label` | label | Дорожка | 30 | approved |
| `karta.pravka-karty.event-attach.label` | label | Точка вехи | 30 | approved |
| `karta.pravka-karty.event-source.label` | label | Система-источник | 30 | approved |
| `karta.pravka-karty.event-code.label` | label | Код сигнала | 30 | approved |
| `karta.pravka-karty.event-note.label` | label | Уточнение | 30 | approved |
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
| `karta.pravka-karty.stage-from.error` | error | Выберите точку, триггер или событие этой карты | 70 | approved |
| `karta.pravka-karty.corridor-from.label` | label | Начало — событие | 30 | approved |
| `karta.pravka-karty.corridor-from.error` | error | Выберите событие, с которого коридор начинается | 70 | approved |
| `karta.pravka-karty.corridor-to.label` | label | Конец — событие | 30 | approved |
| `karta.pravka-karty.corridor-note.label` | label | Уточнение | 30 | approved |
| `karta.pravka-karty.sign-menu.tooltip` | tooltip | Ещё | 40 | approved |
| `karta.pravka-karty.sign-connect.action` | action | Соединить | 20 | approved |
| `karta.pravka-karty.sign-move.action` | action | Перенести | 20 | approved |
| `karta.pravka-karty.lane-up.action` | action | Перенести выше | 20 | approved |
| `karta.pravka-karty.lane-down.action` | action | Перенести ниже | 20 | approved |
| `karta.pravka-karty.sign-comment.action` | action | К комментариям | 20 | approved |
| `karta.pravka-karty.sign-remove.action` | action | Удалить | 20 | approved |
| `karta.pravka-karty.point-lane.error` | error | Выберите дорожку этой карты | 70 | approved |
| `karta.pravka-karty.limit.error` | error | Сократите до {max} знаков | 70 | approved |
| `karta.pravka-karty.not-set.label` | label | Не указано | 20 | approved |
| `karta.pravka-karty.lane-note.placeholder` | placeholder | Кто это — одной строкой | 40 | approved |
| `karta.pravka-karty.corridor-event.empty` | empty | Других событий на карте нет — сначала добавьте событие | 120 | approved |
| `karta.pravka-karty.corridor-to.hint` | hint | Без конца коридор открыт | 90 | approved |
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
| `karta.vygruzki-karty.kind.error` | error | Выберите, что выгрузить | 70 | approved |
| `karta.opisanie-karty.version.label` | label | Версия | 20 | approved |
| `karta.opisanie-karty.version-current.caption` | caption | Текущая — {status, select, stable {устойчивая} other {черновик}} | 40 | approved |
| `karta.opisanie-karty.versions.action` | action | Другие версии | 30 | approved |
| `karta.poisk-po-karte.open.tooltip` | tooltip | Поиск по карте (/) | 40 | approved |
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
| `fajly.fajly-karty.title.title` | title | Файлы карты «{map}» | 80 | approved |
| `fajly.fajly-karty.files-written.status` | status | Записано в {time} | 40 | approved |
| `fajly.fajly-karty.loading-initial.status` | status | Файлы открываются | 40 | approved |
| `fajly.fajly-karty.loading-refresh.status` | status | Лист обновляется | 40 | approved |
| `fajly.fajly-karty.error-load.inline-message` | inline-message | Кабинет не открыл файлы карты: {reason}. Карта на месте | 100 | approved |
| `fajly.fajly-karty.retry.action` | action | Повторить | 20 | approved |
| `fajly.fajly-karty.not-found.title` | title | Карта не найдена | 50 | approved |
| `fajly.fajly-karty.not-found.body` | body | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | approved |
| `fajly.fajly-karty.not-found-to-maps.link` | link | К картам проекта | 40 | approved |
| `fajly.fajly-karty.no-prep.empty` | empty | Здесь появятся подготовки к встречам по этой карте. Их собирает агент — попросите его подготовить встречу | 120 | approved |
| `fajly.fajly-karty.files-changed.inline-message` | inline-message | Файлы в стратегии изменили в обход кабинета. Перенести изменения или перезаписать файлы можно на листе версии | 120 | approved |
| `fajly.fajly-karty.files-changed-version.link` | link | Открыть версию | 30 | approved |
| `fajly.fajly-karty.read-only-folder.inline-message` | inline-message | Файлы проекта закрыты для записи: правки сохранятся в кабинете и попадут в файлы, когда вы разрешите ему запись | 120 | approved |
| `fajly.podgotovki-karty.preps.section-title` | section-title | Подготовка к встрече | 50 | approved |
| `fajly.podgotovki-karty.after-meeting.link` | link | Как отдать агенту расшифровку | 50 | approved |
| `fajly.provodnik-karty.tree.aria` | aria | Файлы карты | 20 | approved |
| `fajly.provodnik-karty.folder-map.label` | label | Карта | 30 | approved |
| `fajly.provodnik-karty.folder-toggle.tooltip` | tooltip | {state, select, open {Свернуть} other {Раскрыть}} | 40 | approved |
| `fajly.provodnik-karty.written.label` | label | Записан | 20 | approved |
| `fajly.provodnik-karty.place.label` | label | Где лежит | 20 | approved |
| `fajly.provodnik-karty.written-by.label` | label | Кто записывает | 30 | approved |
| `fajly.provodnik-karty.preview.aria` | aria | Просмотр файла | 30 | approved |
| `fajly.provodnik-karty.preview-empty.empty` | empty | Нажмите на файл, и он откроется здесь | 120 | approved |
| `fajly.provodnik-karty.file-loading.status` | status | Файл открывается | 40 | approved |
| `fajly.provodnik-karty.file-error.inline-message` | inline-message | Кабинет не открыл файл: {reason}. Сам файл на месте | 100 | approved |
| `fajly.provodnik-karty.file-retry.action` | action | Повторить | 20 | approved |
| `fajly.provodnik-karty.folder-empty.empty` | empty | Здесь пока нет файлов | 120 | approved |
| `fajly.provodnik-karty.no-exports.empty` | empty | PDF и картинки карты и подготовки делает агент. Попросите его — он сделает и светлые для печати | 120 | approved |
| `fajly.provodnik-karty.zoom.tooltip` | tooltip | {state, select, full {Показать целиком} other {Показать крупно}} | 40 | approved |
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
