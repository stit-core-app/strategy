# texts

Тексты интерфейса кабинета (форма — `docs/projects/_template/screens/_template/texts.md`). Строки держатся голоса продукта
(`docs/projects/xpm-app/voice.product.yaml`), общих строк приложений методов, глоссария, словаря действий и норм
ux 07/02: кабинет обращается на «вы», говорит коротко, без кодов и без «мы», о записи — ровно то, что есть. Глагол
действия и имя объекта берутся из словаря и глоссария. Где предела длины нет в ux 07/05 §4.6, он — решение сессии,
пока не известны ширины компонентов дизайн-системы.

Строки проходят линтер (`copy_lint.py texts.md --voice voice.product.yaml`) без ошибок и утверждены владельцем заранее:
«Я тексты все заранее утверждаю, все тексты норм. Я их даже смотреть не буду, всё утверждаю» — слово владельца в окне
оркестратора, 30.11, 02:11, заранее, без просмотра строк. Строка, которую поправили, снова проходит линтер и остаётся
утверждённой (`approved`): так решил владелец.

| key | role | text | maxlen | action | object | group | context | status |
|---|---|---|---|---|---|---|---|---|
| `app.ne-najdeno.title.title` | `title` | Страница не найдена | 50 | — | — | — | заголовок служебного экрана: такого адреса в кабинете нет | `approved` |
| `app.ne-najdeno.body.body` | `body` | Возможно, в адресе опечатка или страницы больше нет | 100 | — | — | — | пояснение служебного экрана | `approved` |
| `app.ne-najdeno.to-projects.link` | `link` | К проектам заказчиков | 40 | — | `project` | — | выход со служебного экрана на стартовый | `approved` |
| `app.shell.product.link` | `link` | XPM-app | 40 | — | — | — | имя продукта на верхней панели, ведёт на стартовый экран | `approved` |
| `app.shell.help.tooltip` | `tooltip` | Помощь | 40 | — | `hint` | — | кнопка с иконкой на верхней панели, открывает подсказку метода | `approved` |
| `app.shell.help.section-title` | `section-title` | Подсказка метода | 50 | — | `hint` | — | заголовок поповера помощи, под ним — текст из скилла метода | `approved` |
| `app.shell.help-learning.link` | `link` | Обучение методу | 40 | — | — | — | ссылка в поповере помощи, ведёт в «Обучение» | `approved` |
| `app.shell.account.tooltip` | `tooltip` | Меню кабинета | 40 | — | — | — | кнопка с иконкой на верхней панели: в меню подпись и выход | `approved` |
| `app.shell.signature.action` | `action` | Подпись | 20 | — | `signature` | меню кабинета | пункт меню кабинета, открывает окно «Задать подпись» | `approved` |
| `app.shell.logout.action` | `action` | Выйти | 20 | — | — | меню кабинета | пункт меню кабинета, выход из кабинета | `approved` |
| `app.shell.signature-dialog.title` | `title` | Задать подпись | 50 | `set` | `signature` | — | заголовок окна подписи: из меню кабинета и перед первой записью, когда подписи нет | `approved` |
| `app.shell.signature-dialog-close.action` | `action` | Закрыть | 20 | — | — | — | закрывает окно подписи; перед первой записью правка не записана, введённое в поле | `approved` |
| `app.shell.signature-dialog-submit.action` | `action` | Задать подпись | 20 | `set` | `signature` | — | кнопка окна: записывает подпись; перед первой записью следом записывается правка | `approved` |
| `app.shell.service-unavailable.banner` | `banner` | Сервис кабинета не отвечает. Проверьте, что он запущен, или попросите агента запустить его | 110 | — | — | — | баннер под верхней панелью: бэкенд кабинета не отвечает; кабинет поднимает агент | `approved` |
| `app.shell.session-expiry.banner` | `banner` | Через {minutes, plural, one {# минуту} few {# минуты} many {# минут} other {# минуты}} придётся войти заново, введённое не пропадёт | 120 | — | — | — | {minutes} — сколько осталось до конца сеанса; строка под верхней панелью, без окна | `approved` |
| `app.shell.session-extend.action` | `action` | Продлить | 20 | — | — | — | кнопка строки сеанса; продлевать можно сколько угодно раз | `approved` |
| `app.shell.session-logout.action` | `action` | Выйти | 20 | — | — | — | кнопка строки сеанса | `approved` |
| `app.shell.connection-lost.banner` | `banner` | Нет связи с сервисом кабинета, правки не записываются. Введённое не пропадёт: повторите, когда связь вернётся | 120 | — | — | — | баннер под верхней панелью на всех экранах: правки без связи не копятся и сами не уходят | `approved` |
| `podpis.podpis-zapisej.loading-initial.status` | `status` | Подпись открывается | 40 | `open` | — | — | окно подписи, первый показ | `approved` |
| `podpis.podpis-zapisej.error-load.inline-message` | `inline-message` | Кабинет не открыл подпись: {reason} | 100 | `open` | — | — | {reason} — причина словами, от сервера | `approved` |
| `podpis.podpis-zapisej.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: подпись не открылась | `approved` |
| `podpis.podpis-zapisej.error-action.inline-message` | `inline-message` | Кабинет не записал подпись, но введённое не пропало — повторите | 100 | — | `signature` | — | отказ записи подписи, причина неизвестна; «Задать подпись» повторяет запись | `approved` |
| `podpis.podpis-zapisej.name.label` | `label` | Подпись | 30 | — | `signature` | — | поле окна подписи | `approved` |
| `podpis.podpis-zapisej.set.status` | `status` | Подпись задана | 40 | `set` | `signature` | — | в окне, открытом из меню, после «Задать подпись» | `approved` |
| `podpis.podpis-zapisej.why.body` | `body` | {reason, select, first {Подпись нужна, чтобы записать правку: ею подписаны правки, комментарии, метки, подтверждения и ответы} other {Подписью отмечены правки, комментарии, метки, подтверждения и ответы, учётной записи за ней нет}} | 140 | — | `signature` | — | {reason} — окно открыли перед первой записью или из меню кабинета | `approved` |
| `podpis.podpis-zapisej.name.hint` | `hint` | Имя или роль, например «аналитик студии» | 90 | — | `signature` | — | подсказка поля; пример — из канона общего контекста | `approved` |
| `podpis.podpis-zapisej.name.error` | `error` | Укажите подпись: имя или роль | 70 | — | `signature` | — | ошибка поля: пусто | `approved` |
| `proekty.karty-v-proekte.loading.title` | `title` | Карты проекта | 50 | — | `map` | — | заголовок экрана, пока список открывается: на него ставят фокус | `approved` |
| `proekty.karty-v-proekte.loading-initial.status` | `status` | Карты открываются | 40 | `open` | `map` | — | первый показ списка карт | `approved` |
| `proekty.karty-v-proekte.loading-refresh.status` | `status` | Список обновляется | 40 | — | `map` | — | повторный запрос: список карт остаётся видимым | `approved` |
| `proekty.karty-v-proekte.error-load.inline-message` | `inline-message` | Кабинет не открыл карты проекта: {reason} | 100 | `open` | `map` | — | {reason} — причина словами, от сервера | `approved` |
| `proekty.karty-v-proekte.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: список карт не открылся | `approved` |
| `proekty.karty-v-proekte.not-found.title` | `title` | Проект не найден | 50 | — | `project` | — | заголовок: проекта по адресу нет | `approved` |
| `proekty.karty-v-proekte.not-found.body` | `body` | Возможно, в адресе опечатка или проект не подключён на этом устройстве | 100 | — | `project` | — | пояснение: проекта по адресу нет | `approved` |
| `proekty.karty-v-proekte.not-found-to-projects.link` | `link` | К проектам заказчиков | 40 | — | `project` | — | выход к списку проектов | `approved` |
| `proekty.karty-v-proekte.empty-first-run.empty` | `empty` | Здесь появятся карты процессов. Расскажите о процессе агенту или нажмите «Добавить карту» | 120 | `add` | `map` | — | карт в проекте нет; основной путь — через агента, руками — главной кнопкой | `approved` |
| `proekty.karty-v-proekte.no-active.empty` | `empty` | Все карты в архиве | 120 | — | `map` | — | вкладка «В работе» пуста, карты есть в архиве | `approved` |
| `proekty.karty-v-proekte.show-archived.action` | `action` | Показать карты в архиве | 30 | — | `map` | — | открывает вкладку «В архиве» | `approved` |
| `proekty.karty-v-proekte.no-archived.empty` | `empty` | В архиве карт нет | 120 | — | `map` | — | вкладка «В архиве» пуста, карты есть в работе | `approved` |
| `proekty.karty-v-proekte.show-active.action` | `action` | Показать карты в работе | 30 | — | `map` | — | открывает вкладку «В работе» | `approved` |
| `proekty.karty-v-proekte.overflow-many.status` | `status` | Показано {shown} из {total} | 40 | — | `map` | — | {shown} — сколько карт на странице, {total} — сколько всего | `approved` |
| `proekty.karty-v-proekte.read-only.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | карты архивного проекта: правки, удаления и новых карт нет | `approved` |
| `proekty.karty-v-proekte.read-only-projects.link` | `link` | К проектам заказчиков | 40 | — | `project` | — | ссылка у сообщения об архивном проекте | `approved` |
| `proekty.karty-v-proekte.error-action.inline-message` | `inline-message` | {op, select, unarchive {Кабинет не вернул карту из архива} other {Кабинет не удалил карту}} — повторите | 100 | `remove-map` | `map` | — | {op} — что не записалось: удаление или возврат; карта остаётся на своей вкладке | `approved` |
| `proekty.karty-v-proekte.action-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: удаление или возврат карты не записались | `approved` |
| `proekty.karty-v-proekte.map-archived.toast` | `toast` | Карта «{map}» удалена, она в архиве | 60 | `remove-map` | `map` | — | {map} — название процесса; уведомление живёт до закрытия | `approved` |
| `proekty.karty-v-proekte.map-archived-return.action` | `action` | Вернуть из архива | 20 | `unarchive` | `map` | — | кнопка уведомления; то же — в меню карты на вкладке «В архиве» | `approved` |
| `proekty.karty-v-proekte.prep-removed.toast` | `toast` | Подготовка «{meeting}» удалена | 60 | `remove` | `prep` | — | {meeting} — тема встречи; уведомление живёт до закрытия | `approved` |
| `proekty.karty-v-proekte.prep-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: подготовка возвращается | `approved` |
| `proekty.vse-proekty.loading.title` | `title` | Проекты заказчиков | 50 | — | `project` | — | заголовок экрана, пока список открывается: на него ставят фокус | `approved` |
| `proekty.vse-proekty.loading-initial.status` | `status` | Проекты открываются | 40 | `open` | `project` | — | первый показ списка проектов | `approved` |
| `proekty.vse-proekty.loading-refresh.status` | `status` | Список обновляется | 40 | — | `project` | — | повторный запрос: список проектов остаётся видимым | `approved` |
| `proekty.vse-proekty.error-load.inline-message` | `inline-message` | Кабинет не открыл список проектов: {reason} | 100 | `open` | `project` | — | {reason} — причина словами, от сервера | `approved` |
| `proekty.vse-proekty.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: список проектов не открылся | `approved` |
| `proekty.vse-proekty.empty-first-run.empty` | `empty` | Здесь появятся проекты заказчиков. Проект подключает агент — попросите его подключить стратегию заказчика | 120 | — | `project` | — | первый вход: проектов нет, а подключает их агент | `approved` |
| `proekty.vse-proekty.to-learning.link` | `link` | Обучение и тестовая карта | 40 | — | `map` | — | ссылка в пустом списке проектов на обучение методу | `approved` |
| `proekty.vse-proekty.no-active.empty` | `empty` | Все проекты в архиве | 120 | — | `project` | — | вкладка «В работе» пуста, проекты есть в архиве | `approved` |
| `proekty.vse-proekty.show-archived.action` | `action` | Показать проекты в архиве | 30 | — | `project` | — | открывает вкладку «В архиве» | `approved` |
| `proekty.vse-proekty.no-archived.empty` | `empty` | В архиве проектов нет | 120 | — | `project` | — | вкладка «В архиве» пуста, проекты есть в работе | `approved` |
| `proekty.vse-proekty.show-active.action` | `action` | Показать проекты в работе | 30 | — | `project` | — | открывает вкладку «В работе» | `approved` |
| `proekty.vse-proekty.overflow-many.status` | `status` | Показано {shown} из {total} | 40 | — | `project` | — | {shown} — сколько проектов на странице, {total} — сколько всего | `approved` |
| `proekty.vse-proekty.error-action.inline-message` | `inline-message` | {op, select, archive {Кабинет не перенёс проект в архив} other {Кабинет не вернул проект из архива}} — повторите | 100 | `archive` | `project` | — | {op} — что не записалось: архив или возврат; проект остаётся на своей вкладке | `approved` |
| `proekty.vse-proekty.action-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: архив или возврат не записались | `approved` |
| `proekty.vse-proekty.archived.toast` | `toast` | Проект «{project}» в архиве | 60 | `archive` | `project` | — | {project} — имя заказчика; уведомление живёт до закрытия | `approved` |
| `proekty.vse-proekty.archived-return.action` | `action` | Вернуть из архива | 20 | `unarchive` | `project` | — | кнопка уведомления; то же — в меню проекта на вкладке «В архиве» | `approved` |
| `proekty.vse-proekty.unarchived.toast` | `toast` | Проект «{project}» вернули из архива | 60 | `unarchive` | `project` | — | {project} — имя заказчика; уведомление без действия, 6 с | `approved` |
| `proekty.arkhiv-proekta.more.tooltip` | `tooltip` | Действия с проектом «{project}» | 110 | — | `project` | — | {project} — имя заказчика; кнопка меню в строке проекта | `approved` |
| `proekty.arkhiv-proekta.archive.action` | `action` | Архивировать | 20 | `archive` | `project` | меню проекта | пункт меню на вкладке «В работе»; архив — только на этом устройстве | `approved` |
| `proekty.arkhiv-proekta.unarchive.action` | `action` | Вернуть из архива | 20 | `unarchive` | `project` | меню проекта | пункт меню на вкладке «В архиве» | `approved` |
| `proekty.karty-proekta.all-projects.link` | `link` | Все проекты | 40 | — | `project` | — | ссылка над заголовком: назад к списку проектов | `approved` |
| `proekty.karty-proekta.title.title` | `title` | Карты проекта «{project}» | 80 | — | `map` | — | {project} — имя заказчика; заголовок экрана | `approved` |
| `proekty.karty-proekta.add.action` | `action` | Добавить карту | 20 | `add` | `map` | — | главная кнопка экрана, открывает окно новой карты | `approved` |
| `proekty.karty-proekta.active.tab` | `tab` | В работе | 20 | — | `map` | вкладки карт | вкладка списка карт | `approved` |
| `proekty.karty-proekta.archived.tab` | `tab` | В архиве | 20 | — | `map` | вкладки карт | вкладка списка карт: удалённые карты | `approved` |
| `proekty.karty-proekta.prep.link` | `link` | Подготовки встреч: {count} | 40 | — | `prep` | — | {count} — сколько подготовок у карты; ссылка открывает последнюю | `approved` |
| `proekty.karty-proekta.no-prep.caption` | `caption` | Подготовки ещё нет: её собирает агент | 70 | — | `prep` | — | у карты нет ни одной подготовки | `approved` |
| `proekty.karty-proekta.files-only.caption` | `caption` | Карта есть только в файлах стратегии. Перенести её в кабинет можно на листе версии | 100 | `pull` | `map` | — | карта, начатая файлами: в кабинете её ещё нет | `approved` |
| `proekty.karty-proekta.more.tooltip` | `tooltip` | Действия с картой «{map}» | 110 | — | `map` | — | {map} — название процесса; кнопка меню в строке карты | `approved` |
| `proekty.karty-proekta.remove.action` | `action` | Удалить карту | 20 | `remove-map` | `map` | меню карты | пункт меню на вкладке «В работе», открывает подтверждение | `approved` |
| `proekty.karty-proekta.restore.action` | `action` | Вернуть из архива | 20 | `unarchive` | `map` | меню карты | пункт меню на вкладке «В архиве»: карта и её подготовки | `approved` |
| `proekty.karty-proekta.add-dialog.title` | `title` | Добавить карту | 50 | `add` | `map` | — | заголовок окна — тот же, что на кнопке, которая его открыла | `approved` |
| `proekty.karty-proekta.error-summary.inline-message` | `inline-message` | Чтобы добавить карту, исправьте {count, plural, one {# поле} few {# поля} many {# полей} other {# поля}} | 90 | `add` | `map` | — | {count} — сколько полей с ошибкой; сводка вверху окна, фокус — на первом поле с ошибкой | `approved` |
| `proekty.karty-proekta.add-failed.inline-message` | `inline-message` | Кабинет не добавил карту, но введённое не пропало — повторите | 90 | `add` | `map` | — | вверху окна: отказ записи новой карты, причина неизвестна | `approved` |
| `proekty.karty-proekta.map-name.label` | `label` | Название процесса | 30 | — | `map` | — | поле окна новой карты | `approved` |
| `proekty.karty-proekta.map-name.error` | `error` | Укажите название процесса | 70 | — | `map` | — | ошибка поля: пусто | `approved` |
| `proekty.karty-proekta.modality.label` | `label` | Модальность | 30 | — | `map` | — | поле окна новой карты | `approved` |
| `proekty.karty-proekta.modality-as-is.label` | `label` | Как есть | 30 | — | `map` | модальность | вариант модальности | `approved` |
| `proekty.karty-proekta.modality-to-be.label` | `label` | Как будет | 30 | — | `map` | модальность | вариант модальности | `approved` |
| `proekty.karty-proekta.modality-hybrid.label` | `label` | Гибрид | 30 | — | `map` | модальность | вариант модальности | `approved` |
| `proekty.karty-proekta.modality.error` | `error` | Выберите модальность | 70 | — | `map` | — | ошибка поля: не выбрано | `approved` |
| `proekty.karty-proekta.optional.section-title` | `section-title` | Цель, граница, контекст и пара — необязательно | 60 | — | `map` | — | свёрнутый раздел необязательных полей окна новой карты | `approved` |
| `proekty.karty-proekta.purpose.label` | `label` | Цель картирования | 30 | — | `map` | — | поле окна новой карты | `approved` |
| `proekty.karty-proekta.purpose.hint` | `hint` | Зачем нужна карта | 90 | — | `map` | — | подсказка поля цели | `approved` |
| `proekty.karty-proekta.purpose.error` | `error` | Сократите до {max} знаков | 70 | — | — | — | {max} — предел атрибута | `approved` |
| `proekty.karty-proekta.boundary-start.label` | `label` | С чего процесс начинается | 30 | — | `map` | — | поле границы процесса в окне новой карты | `approved` |
| `proekty.karty-proekta.boundary.error` | `error` | Сократите границу до {max} знаков | 70 | — | — | — | {max} — предел атрибута; ошибка полей границы | `approved` |
| `proekty.karty-proekta.boundary-end.label` | `label` | Чем процесс кончается | 30 | — | `map` | — | поле границы процесса в окне новой карты | `approved` |
| `proekty.karty-proekta.context.label` | `label` | Контекст создания | 30 | — | `map` | — | поле окна новой карты | `approved` |
| `proekty.karty-proekta.context.hint` | `hint` | Домен, цели процесса, как он идёт сейчас и что в нём мешает | 90 | — | `map` | — | подсказка поля контекста | `approved` |
| `proekty.karty-proekta.context.error` | `error` | Сократите контекст до {max} знаков | 70 | — | `map` | — | {max} — предел атрибута | `approved` |
| `proekty.karty-proekta.relation.label` | `label` | Пара или точка | 30 | — | `map` | — | поле окна новой карты | `approved` |
| `proekty.karty-proekta.relation.hint` | `hint` | Карта другой модальности — пара, или точка, которую раскроет эта карта | 90 | — | `map` | — | подсказка поля «Пара или точка» | `approved` |
| `proekty.karty-proekta.cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно без изменений | `approved` |
| `proekty.karty-proekta.add-submit.action` | `action` | Добавить | 20 | `add` | `map` | — | кнопка окна: новая карта открывается на холсте | `approved` |
| `proekty.karty-proekta.remove-confirm.confirm-title` | `confirm-title` | Удалить карту «{map}»? | 110 | `remove-map` | `map` | — | {map} — название процесса | `approved` |
| `proekty.karty-proekta.remove-confirm.confirm-body` | `confirm-body` | Карта и подготовки её встреч уйдут в архив, откуда их можно вернуть | 90 | — | `map` | — | текст окна удаления карты | `approved` |
| `proekty.karty-proekta.remove-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно удаления; фокус ставят на неё | `approved` |
| `proekty.karty-proekta.remove-submit.action` | `action` | Удалить карту | 20 | `remove-map` | `map` | — | кнопка окна удаления | `approved` |
| `proekty.proekty-zakazchikov.title.title` | `title` | Проекты заказчиков | 50 | — | `project` | — | заголовок стартового экрана | `approved` |
| `proekty.proekty-zakazchikov.active.tab` | `tab` | В работе | 20 | — | `project` | вкладки проектов | вкладка списка проектов; «в работе» — статус проекта | `approved` |
| `proekty.proekty-zakazchikov.archived.tab` | `tab` | В архиве | 20 | — | `project` | вкладки проектов | вкладка списка проектов; «в архиве» — статус проекта | `approved` |
| `karta.element.written.status` | `status` | Записано в {time} | 40 | — | `change` | строка записи | {time} — время последней записи; у панели правки | `approved` |
| `karta.element.kind.caption` | `caption` | {kind, select, point {Ключевая точка} lane {Дорожка} trigger {Триггер} event {Событие} link {Линия} barrier {Барьер} stage {Этап} zone {Серая зона} blank {Белое пятно} corridor {Коридор} map {Табличка карты} other {Элемент карты}} | 30 | — | — | — | {kind} — вид открытого элемента; над его именем в шапке панели | `approved` |
| `karta.element.close.tooltip` | `tooltip` | Закрыть | 40 | — | — | — | кнопка с иконкой в шапке панели элемента, как Esc | `approved` |
| `karta.element.edit.action` | `action` | Изменить | 20 | `edit` | `point` | — | кнопка шапки панели: правка по виду элемента | `approved` |
| `karta.element.comment.action` | `action` | Прокомментировать | 20 | `comment` | `point` | — | кнопка шапки панели, переводит к полю комментария | `approved` |
| `karta.element.loading.title` | `title` | Карта процесса | 50 | — | `map` | — | заголовок, пока карта открывается: на него ставят фокус | `approved` |
| `karta.element.loading-initial.status` | `status` | Карта открывается | 40 | `open` | `map` | — | первый показ карты | `approved` |
| `karta.element.panel.section-title` | `section-title` | Элемент карты | 50 | — | — | — | заголовок панели, пока элемент открывается: на него ставят фокус | `approved` |
| `karta.element.loading-element.status` | `status` | Элемент открывается | 40 | `open` | — | — | первый показ элемента в панели | `approved` |
| `karta.element.error-load.inline-message` | `inline-message` | Кабинет не открыл элемент: {reason}. Карта на месте, знак выбран | 100 | `open` | — | — | {reason} — причина словами, от сервера | `approved` |
| `karta.element.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: карта или элемент не открылись | `approved` |
| `karta.element.removed.section-title` | `section-title` | Элемент удалён | 50 | `remove` | — | — | заголовок панели по адресу удалённого элемента, у которого остались комментарии | `approved` |
| `karta.element.removed.body` | `body` | Его нет на карте, а комментарии к нему остаются, пока их не решат | 100 | — | `comment` | — | пояснение под заголовком; ниже — комментарии | `approved` |
| `karta.element.not-found.section-title` | `section-title` | Элемента нет на карте | 50 | — | — | — | заголовок панели: по адресу нет элемента и его комментариев | `approved` |
| `karta.element.not-found.body` | `body` | Возможно, в адресе опечатка | 100 | — | — | — | пояснение: элемента по адресу нет | `approved` |
| `karta.element.not-found-whole-map.link` | `link` | Вся карта | 40 | — | `map` | — | закрывает панель и показывает карту целиком | `approved` |
| `karta.element.partial-failure.inline-message` | `inline-message` | Кабинет не открыл {parts}. Остальное работает | 100 | `open` | — | — | {parts} — что не открылось словами, например «комментарии» | `approved` |
| `karta.element.partial-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: часть экрана не открылась | `approved` |
| `karta.element.offline.inline-message` | `inline-message` | Без связи карта только для чтения: правки не записываются, а введённое остаётся в поле до повтора | 120 | — | `map` | — | вверху окна полотна, нет связи с сервисом кабинета; правки не копятся | `approved` |
| `karta.element.offline-view.inline-message` | `inline-message` | Карта показана на {time}: новых правок агента без связи не видно | 100 | — | `map` | — | {time} — когда карту обновили последней; нет связи | `approved` |
| `karta.element.no-links.empty` | `empty` | Здесь появятся связи элемента с другими методами и частями стратегии | 120 | — | `method-link` | — | у элемента нет связей; форма новой связи — ниже | `approved` |
| `karta.element.no-comments.empty` | `empty` | Здесь появятся вопросы и сомнения | 120 | — | `comment` | — | у элемента нет комментариев; поле — ниже | `approved` |
| `karta.element.loading-refresh.status` | `status` | Элемент обновляется | 40 | — | — | — | повторный запрос: панель остаётся видимой | `approved` |
| `karta.element.writing.status` | `status` | Правка записывается | 40 | — | `change` | строка записи | ход записи правки | `approved` |
| `karta.element.not-written.status` | `status` | Правка не записана | 40 | — | `change` | строка записи | кабинет не записал правку; причина и действия — у знака | `approved` |
| `karta.element.error-action.inline-message` | `inline-message` | Кабинет не записал правку, но она не пропала — повторите | 100 | — | `change` | — | у знака: отказ записи правки, причина неизвестна; рядом «Повторить» и «Отменить правку» | `approved` |
| `karta.element.write-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет запись правки | `approved` |
| `karta.element.write-undo.action` | `action` | Отменить правку | 20 | `undo` | `change` | — | убирает незаписанную правку с карты | `approved` |
| `karta.element.error-action-panel.inline-message` | `inline-message` | Кабинет не записал правку, но введённое не пропало — повторите | 100 | — | `change` | — | вверху панели: отказ записи поля панели, фокус — на этом поле | `approved` |
| `karta.element.panel-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет запись поля панели | `approved` |
| `karta.element.locked.inline-message` | `inline-message` | Чтобы изменить это место, сначала подтвердите или отклоните правку агента | 100 | `edit` | `map` | — | у знака: место держит правка агента без ответа | `approved` |
| `karta.element.locked-open.link` | `link` | Открыть правку | 40 | `open` | `change` | — | ведёт к этой правке в списке неразобранных | `approved` |
| `karta.element.locked-panel.inline-message` | `inline-message` | Чтобы изменить это поле, сначала подтвердите или отклоните правку агента | 100 | `edit` | `map` | — | вверху панели: поле держит правка агента без ответа | `approved` |
| `karta.element.locked-panel-open.link` | `link` | Открыть правку | 40 | `open` | `change` | — | ведёт к этой правке в списке неразобранных | `approved` |
| `karta.element.read-only-stable.inline-message` | `inline-message` | Карта устойчивая, её можно только читать и комментировать. Чтобы изменить её, верните карту в работу | 120 | `reopen` | `map` | — | вверху окна полотна: устойчивая карта | `approved` |
| `karta.element.read-only-version.link` | `link` | Версия и выгрузка | 40 | — | `map` | — | ведёт на лист версии, где карту возвращают в работу | `approved` |
| `karta.element.read-only-archived.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | вверху окна полотна: карта архивного проекта | `approved` |
| `karta.element.stale.banner` | `banner` | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | — | `change` | — | {time} — когда пришла последняя правка; баннер вверху окна полотна | `approved` |
| `karta.element.stale-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка баннера: кабинет снова получает правки | `approved` |
| `karta.element.files-changed.inline-message` | `inline-message` | Файлы в стратегии изменили в обход кабинета. Перенести изменения или перезаписать файлы можно на листе версии | 120 | — | `map` | — | вверху окна полотна: сверка перед работой нашла чужое изменение файлов | `approved` |
| `karta.element.files-changed-version.link` | `link` | Открыть версию | 40 | `open` | `map` | — | ведёт на лист версии, где разница и выбор | `approved` |
| `karta.element.element-removed.toast` | `toast` | {kind, select, point {Точка удалена} lane {Дорожка удалена} trigger {Триггер удалён} event {Событие удалено} link {Линия удалена} barrier {Барьер удалён} stage {Этап удалён} zone {Серая зона удалена} corridor {Коридор удалён} other {Элемент удалён}} | 40 | `remove` | `point` | уведомления | {kind} — вид удалённого элемента; уведомление живёт до закрытия | `approved` |
| `karta.element.element-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления; то же — «Отменить» на панели правки и Ctrl+Z | `approved` |
| `karta.element.link-removed.toast` | `toast` | Связь удалена | 40 | `remove` | `method-link` | уведомления | уведомление живёт до закрытия | `approved` |
| `karta.element.link-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: связь возвращается | `approved` |
| `karta.element.comment-removed.toast` | `toast` | Комментарий удалён | 40 | `remove` | `comment` | уведомления | уведомление живёт до закрытия | `approved` |
| `karta.element.comment-removed-undo.action` | `action` | Отменить | 20 | `undo` | `comment` | — | кнопка уведомления: комментарий возвращается | `approved` |
| `karta.element.collision-kept.toast` | `toast` | Оставлена действующая, пришедшая отклонена | 60 | `reject` | `change` | уведомления | после «Подтвердить действующую»; уведомление живёт до закрытия | `approved` |
| `karta.element.collision-kept-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: столкновение возвращается | `approved` |
| `karta.element.mark-added.toast` | `toast` | Метка добавлена | 40 | `add` | `mark` | уведомления | уведомление без действия, 6 с | `approved` |
| `karta.element.mark-removed.toast` | `toast` | Метка снята | 40 | `recheck` | `mark` | уведомления | уведомление без действия, 6 с | `approved` |
| `karta.holst.written.status` | `status` | Записано в {time} | 40 | — | `change` | строка записи | {time} — время последней записи; у панели правки | `approved` |
| `karta.holst.findings-open.action` | `action` | Находки и серые зоны | 30 | — | `finding` | — | кнопка у правого края полотна, открывает свёрнутую панель находок | `approved` |
| `karta.holst.loading.title` | `title` | Карта процесса | 50 | — | `map` | — | заголовок, пока карта открывается: на него ставят фокус | `approved` |
| `karta.holst.loading-initial.status` | `status` | Карта открывается | 40 | `open` | `map` | — | первый показ карты | `approved` |
| `karta.holst.error-load.inline-message` | `inline-message` | Кабинет не открыл карту: {reason}. Проект и его карты на месте | 100 | `open` | `map` | — | {reason} — причина словами, от сервера | `approved` |
| `karta.holst.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: карта или элемент не открылись | `approved` |
| `karta.holst.error-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт, если карта не открылась | `approved` |
| `karta.holst.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок: карты по этому адресу нет | `approved` |
| `karta.holst.not-found.body` | `body` | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | — | `map` | — | пояснение: карты по этому адресу нет | `approved` |
| `karta.holst.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт, если карты нет | `approved` |
| `karta.holst.archived-deleted.title` | `title` | Карта в архиве | 50 | — | `map` | — | заголовок: карту удалили, она в архиве проекта | `approved` |
| `karta.holst.archived-deleted.body` | `body` | Карта удалена {date}, подпись: {author}. Подготовки её встреч тоже в архиве | 140 | `remove-map` | `map` | — | {date} — когда удалили, {author} — подпись у удаления | `approved` |
| `karta.holst.restore.action` | `action` | Вернуть из архива | 20 | `unarchive` | `map` | — | возвращает карту и её подготовки | `approved` |
| `karta.holst.archived-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт из архивной карты | `approved` |
| `karta.holst.empty-first-run.empty` | `empty` | Здесь появится карта процесса. Расскажите о процессе агенту или добавьте первую дорожку | 120 | `add` | `map` | — | новая карта без знаков; строку видят и участники встречи | `approved` |
| `karta.holst.loading-refresh.status` | `status` | Карта обновляется | 40 | — | `map` | — | повторный запрос: полотно остаётся видимым | `approved` |
| `karta.holst.partial-failure.inline-message` | `inline-message` | Кабинет не открыл {parts}. Остальное работает | 100 | `open` | `map` | — | {parts} — что не открылось словами, например «комментарии» | `approved` |
| `karta.holst.partial-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: часть экрана не открылась | `approved` |
| `karta.holst.writing.status` | `status` | Правка записывается | 40 | — | `change` | строка записи | ход записи правки | `approved` |
| `karta.holst.not-written.status` | `status` | Правка не записана | 40 | — | `change` | строка записи | кабинет не записал правку; причина и действия — у знака | `approved` |
| `karta.holst.error-action.inline-message` | `inline-message` | Кабинет не записал правку, но она не пропала — повторите | 100 | — | `change` | — | у знака: отказ записи правки, причина неизвестна; рядом «Повторить» и «Отменить правку» | `approved` |
| `karta.holst.write-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет запись правки | `approved` |
| `karta.holst.write-undo.action` | `action` | Отменить правку | 20 | `undo` | `change` | — | убирает незаписанную правку с карты | `approved` |
| `karta.holst.offline.inline-message` | `inline-message` | Без связи карта только для чтения: правки не записываются, а введённое остаётся в поле до повтора | 120 | — | `map` | — | вверху окна полотна, нет связи с сервисом кабинета; правки не копятся | `approved` |
| `karta.holst.offline-view.inline-message` | `inline-message` | Карта показана на {time}: новых правок агента без связи не видно | 100 | — | `map` | — | {time} — когда карту обновили последней; нет связи | `approved` |
| `karta.holst.stale.banner` | `banner` | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | — | `change` | — | {time} — когда пришла последняя правка; баннер вверху окна полотна | `approved` |
| `karta.holst.stale-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка баннера: кабинет снова получает правки | `approved` |
| `karta.holst.files-changed.inline-message` | `inline-message` | Файлы в стратегии изменили в обход кабинета. Перенести изменения или перезаписать файлы можно на листе версии | 120 | — | `map` | — | вверху окна полотна: сверка перед работой нашла чужое изменение файлов | `approved` |
| `karta.holst.files-changed-version.link` | `link` | Открыть версию | 40 | `open` | `map` | — | ведёт на лист версии, где разница и выбор | `approved` |
| `karta.holst.locked.inline-message` | `inline-message` | Чтобы изменить это место, сначала подтвердите или отклоните правку агента | 100 | `edit` | `map` | — | у знака: место держит правка агента без ответа | `approved` |
| `karta.holst.locked-open.link` | `link` | Открыть правку | 40 | `open` | `change` | — | ведёт к этой правке в списке неразобранных | `approved` |
| `karta.holst.read-only-stable.inline-message` | `inline-message` | Карта устойчивая, её можно только читать и комментировать. Чтобы изменить её, верните карту в работу | 120 | `reopen` | `map` | — | вверху окна полотна: устойчивая карта | `approved` |
| `karta.holst.read-only-version.link` | `link` | Версия и выгрузка | 40 | — | `map` | — | ведёт на лист версии, где карту возвращают в работу | `approved` |
| `karta.holst.read-only-archived.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | вверху окна полотна: карта архивного проекта | `approved` |
| `karta.holst.element-removed.toast` | `toast` | {kind, select, point {Точка удалена} lane {Дорожка удалена} trigger {Триггер удалён} event {Событие удалено} link {Линия удалена} barrier {Барьер удалён} stage {Этап удалён} zone {Серая зона удалена} corridor {Коридор удалён} other {Элемент удалён}} | 40 | `remove` | `point` | уведомления | {kind} — вид удалённого элемента; уведомление живёт до закрытия | `approved` |
| `karta.holst.element-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления; то же — «Отменить» на панели правки и Ctrl+Z | `approved` |
| `karta.holst.collision-kept.toast` | `toast` | Оставлена действующая, пришедшая отклонена | 60 | `reject` | `change` | уведомления | после «Подтвердить действующую»; уведомление живёт до закрытия | `approved` |
| `karta.holst.collision-kept-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: столкновение возвращается | `approved` |
| `karta.versiya-i-vygruzka.title.title` | `title` | Версия и выгрузка карты «{map}» | 120 | — | `map` | — | {map} — название процесса; заголовок листа | `approved` |
| `karta.versiya-i-vygruzka.to-map.link` | `link` | К карте | 40 | — | `map` | — | ссылка рядом с заголовком на холст | `approved` |
| `karta.versiya-i-vygruzka.review-changes.link` | `link` | Неразобранные правки: {count} | 40 | — | `change` | — | {count} — сколько правок агента ждёт ответа | `approved` |
| `karta.versiya-i-vygruzka.loading-initial.status` | `status` | Версия открывается | 40 | `open` | `map` | — | первый показ листа | `approved` |
| `karta.versiya-i-vygruzka.error-load.inline-message` | `inline-message` | Кабинет не открыл версию карты: {reason}. Карта на месте | 100 | `open` | `map` | — | {reason} — причина словами, от сервера | `approved` |
| `karta.versiya-i-vygruzka.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: лист не открылся | `approved` |
| `karta.versiya-i-vygruzka.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок: карты по этому адресу нет | `approved` |
| `karta.versiya-i-vygruzka.not-found.body` | `body` | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | — | `map` | — | пояснение: карты по этому адресу нет | `approved` |
| `karta.versiya-i-vygruzka.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт | `approved` |
| `karta.versiya-i-vygruzka.nothing-changed.empty` | `empty` | После прошлой версии ничего не изменилось — фиксировать нечего | 120 | — | `map` | — | правок, комментариев, меток и находок после версии нет | `approved` |
| `karta.versiya-i-vygruzka.context-changed.empty` | `empty` | Правок нет, но изменились комментарии, метки или находки — версию можно зафиксировать | 120 | `commit` | `map` | — | правок после версии нет, а файлы общего контекста изменились | `approved` |
| `karta.versiya-i-vygruzka.loading-refresh.status` | `status` | Лист обновляется | 40 | — | `map` | — | повторный запрос: лист остаётся видимым | `approved` |
| `karta.versiya-i-vygruzka.committing.status` | `status` | Версия фиксируется | 40 | — | `map` | — | ход фиксации версии | `approved` |
| `karta.versiya-i-vygruzka.version-refused.inline-message` | `inline-message` | Кабинет не зафиксировал версию: проверка карты нашла ошибки. Исправьте их и зафиксируйте снова | 120 | `commit` | `map` | — | отказ фиксации: ошибки проверки карты | `approved` |
| `karta.versiya-i-vygruzka.version-not-written.inline-message` | `inline-message` | Кабинет не записал версию в стратегию. Файлы карты целы, повторите | 100 | — | `map` | — | отказ записи версии в стратегию, причина неизвестна | `approved` |
| `karta.versiya-i-vygruzka.commit-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет фиксацию | `approved` |
| `karta.versiya-i-vygruzka.pull-failed.inline-message` | `inline-message` | Кабинет не перенёс изменения: файлы и данные кабинета прежние, повторите | 100 | `pull` | `map` | — | отказ переноса из файлов | `approved` |
| `karta.versiya-i-vygruzka.pull-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет перенос | `approved` |
| `karta.versiya-i-vygruzka.read-only.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | лист карты архивного проекта: фиксации, переноса и перезаписи нет | `approved` |
| `karta.versiya-i-vygruzka.version-done.inline-message` | `inline-message` | Версия зафиксирована | 60 | `commit` | `map` | — | итог фиксации в листе | `approved` |
| `karta.versiya-i-vygruzka.version-next.inline-message` | `inline-message` | Отправка дальше — отдельный шаг | 60 | — | `map` | — | под итогом фиксации: push делает человек вне кабинета | `approved` |
| `karta.versiya-i-vygruzka.files-overwritten.toast` | `toast` | Файлы перезаписаны | 40 | `overwrite` | `map` | уведомления | уведомление без действия, 6 с | `approved` |
| `karta.versiya-i-vygruzka.pulled.toast` | `toast` | Перенесено из файлов | 40 | `pull` | `map` | уведомления | уведомление без действия, 6 с | `approved` |
| `karta.versiya-i-vygruzka.export-done.toast` | `toast` | Выгрузка готова: {export} | 60 | `export` | `map` | уведомления | {export} — вид выгрузки словами; уведомление 6 с | `approved` |
| `karta.versiya-i-vygruzka.export-done.link` | `link` | Открыть файл | 40 | `open` | `map` | — | ссылка уведомления на готовую выгрузку | `approved` |
| `karta.blok-pod-tochkoj.title.section-title` | `section-title` | Блок под точкой | 50 | — | `point` | — | заголовок блока в панели точки | `approved` |
| `karta.blok-pod-tochkoj.channels.label` | `label` | Каналы | 30 | — | `channel` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.in.label` | `label` | Вход | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.actions.label` | `label` | Действия | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.barriers.label` | `label` | Барьеры | 30 | — | `barrier` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.means.label` | `label` | Средства | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.out.label` | `label` | Выход | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.in-default.placeholder` | `placeholder` | Выход точки «{point}» | 60 | — | `point` | — | {point} — предыдущая точка своей дорожки, имя и номер через запятую: «Выбор врача, 4» | `approved` |
| `karta.blok-pod-tochkoj.item-channel.placeholder` | `placeholder` | Канал | 30 | — | `channel` | — | выбор канала внутри пункта входа, выхода или средства | `approved` |
| `karta.blok-pod-tochkoj.item-remove.tooltip` | `tooltip` | Удалить из раздела | 40 | `remove` | `point` | — | кнопка с иконкой у пункта раздела | `approved` |
| `karta.blok-pod-tochkoj.in-add.action` | `action` | Добавить вход | 20 | `add` | `point` | — | добавляет пункт входа | `approved` |
| `karta.blok-pod-tochkoj.item-limit.error` | `error` | Сократите до {max} знаков | 70 | — | — | — | {max} — предел атрибута; общая ошибка пунктов блока | `approved` |
| `karta.blok-pod-tochkoj.barrier-text.label` | `label` | Что мешает | 30 | — | `barrier` | — | поле барьера | `approved` |
| `karta.blok-pod-tochkoj.barrier-text.error` | `error` | Укажите, что мешает | 70 | — | `barrier` | — | ошибка поля: пусто | `approved` |
| `karta.blok-pod-tochkoj.barrier-basis.label` | `label` | Основа | 30 | — | `barrier` | — | поле барьера: на чём он основан | `approved` |
| `karta.blok-pod-tochkoj.basis-research.label` | `label` | Исследование | 30 | — | `barrier` | основа барьера | вариант основы барьера | `approved` |
| `karta.blok-pod-tochkoj.basis-hypothesis.label` | `label` | Гипотеза | 30 | — | `barrier` | основа барьера | вариант основы барьера | `approved` |
| `karta.blok-pod-tochkoj.basis-assumption.label` | `label` | Допущение | 30 | — | `barrier` | основа барьера | вариант основы барьера; не статус правки агента | `approved` |
| `karta.blok-pod-tochkoj.remedies.label` | `label` | Средства снятия | 30 | — | `barrier` | — | подпись списка средств снятия барьера | `approved` |
| `karta.blok-pod-tochkoj.mark-exists.label` | `label` | Есть | 30 | — | `point` | пометка средства | пометка средства или средства снятия | `approved` |
| `karta.blok-pod-tochkoj.mark-building.label` | `label` | Строим | 30 | — | `point` | пометка средства | пометка средства — слово метода в форме первого лица | `approved` |
| `karta.blok-pod-tochkoj.mark-candidate.label` | `label` | Кандидат | 30 | — | `point` | пометка средства | пометка средства; без пометки средство снятия — кандидат | `approved` |
| `karta.blok-pod-tochkoj.remedy-add.action` | `action` | Добавить средство снятия | 30 | `add` | `barrier` | — | добавляет средство снятия барьера | `approved` |
| `karta.blok-pod-tochkoj.barrier-remove.action` | `action` | Удалить барьер | 20 | `remove` | `barrier` | — | кнопка у барьера | `approved` |
| `karta.blok-pod-tochkoj.barrier-add.action` | `action` | Добавить барьер | 20 | `add` | `barrier` | — | добавляет барьер точки | `approved` |
| `karta.blok-pod-tochkoj.means-add.action` | `action` | Добавить средство | 20 | `add` | `point` | — | добавляет пункт средств | `approved` |
| `karta.blok-pod-tochkoj.out-add.action` | `action` | Добавить выход | 20 | `add` | `point` | — | добавляет пункт выхода | `approved` |
| `karta.blok-pod-tochkoj.done.action` | `action` | Закончить правку | 20 | — | `point` | — | возвращает блок к чтению | `approved` |
| `karta.dvizhenie-po-karte.overview.tab` | `tab` | Общий вид | 20 | — | `map` | уровень подробностей | переключатель уровня: скелет из дорожек, точек и линий | `approved` |
| `karta.dvizhenie-po-karte.details.tab` | `tab` | Подробности | 20 | — | `map` | уровень подробностей | переключатель уровня: подписи и блоки под точками | `approved` |
| `karta.dvizhenie-po-karte.zoom-out.tooltip` | `tooltip` | Отдалить | 40 | `navigate` | `map` | — | кнопка с иконкой на панели вида | `approved` |
| `karta.dvizhenie-po-karte.scale.status` | `status` | {scale} % | 12 | — | `map` | — | {scale} — масштаб карты числом | `approved` |
| `karta.dvizhenie-po-karte.zoom-in.tooltip` | `tooltip` | Приблизить | 40 | `navigate` | `map` | — | кнопка с иконкой на панели вида | `approved` |
| `karta.dvizhenie-po-karte.whole-map.action` | `action` | Вся карта | 20 | `navigate` | `map` | — | вписывает карту в окно; легенда и имена дорожек остаются видны | `approved` |
| `karta.dvizhenie-po-karte.to-point.label` | `label` | К точке | 30 | — | `point` | — | поле номера точки на панели вида | `approved` |
| `karta.dvizhenie-po-karte.to-point.error` | `error` | Точки {number} на карте нет | 70 | — | `point` | — | {number} — введённый номер точки | `approved` |
| `karta.dvizhenie-po-karte.to-point.action` | `action` | Перейти | 20 | `navigate` | `point` | — | ведёт вид карты к точке с введённым номером | `approved` |
| `karta.dvizhenie-po-karte.blocks-in-details.hint` | `hint` | Блоки под точками видны в подробностях | 90 | — | `point` | — | подсказка на общем виде карты | `approved` |
| `karta.istoriya-pravok.loading-initial.status` | `status` | История правок открывается | 40 | `open` | `change` | — | первый показ истории в панели элемента | `approved` |
| `karta.istoriya-pravok.error-load.inline-message` | `inline-message` | Кабинет не открыл историю правок. Остальное работает | 100 | `open` | `change` | — | журнал правок не ответил, панель работает | `approved` |
| `karta.istoriya-pravok.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: история правок не открылась | `approved` |
| `karta.istoriya-pravok.empty-first-run.empty` | `empty` | Правок у элемента ещё нет | 120 | — | `change` | — | у элемента нет ни одной правки | `approved` |
| `karta.istoriya-pravok.title.section-title` | `section-title` | История правок: {count} | 50 | — | `change` | — | {count} — сколько правок у элемента, у таблички — у карты; раздел свёрнут до счётчика | `approved` |
| `karta.istoriya-pravok.before.label` | `label` | Было | 30 | — | `change` | было и стало | значение до правки | `approved` |
| `karta.istoriya-pravok.after.label` | `label` | Стало | 30 | — | `change` | было и стало | значение после правки | `approved` |
| `karta.istoriya-pravok.decided.label` | `label` | Ответ по правке | 30 | — | `change` | — | у правки агента: кто и когда ответил | `approved` |
| `karta.karta-processa.title.title` | `title` | Карта «{map}» | 100 | — | `map` | — | {map} — название процесса; заголовок экранов полотна | `approved` |
| `karta.karta-processa.changes.link` | `link` | Неразобранные правки: {count} | 40 | — | `change` | — | {count} — сколько правок агента ждёт ответа; ссылка в шапке карты | `approved` |
| `karta.karta-processa.version.link` | `link` | Версия и выгрузка | 40 | — | `map` | — | ссылка в шапке карты на лист версии | `approved` |
| `karta.karta-processa.open-comments.section-title` | `section-title` | Открытые комментарии: {count} | 50 | — | `comment` | — | {count} — сколько открытых комментариев на карте; раскрывает список под шапкой | `approved` |
| `karta.karta-processa.legend.section-title` | `section-title` | Легенда | 50 | — | `map` | — | заголовок легенды в левом нижнем углу окна полотна | `approved` |
| `karta.karta-processa.legend-toggle.tooltip` | `tooltip` | {state, select, open {Свернуть легенду} other {Развернуть легенду}} | 40 | — | `map` | — | {state} — развёрнута ли легенда; кнопка с иконкой у легенды | `approved` |
| `karta.karta-processa.change-mark.badge` | `badge` | Правка агента | 20 | — | `change` | отметки у знака | отметка у знака с правкой агента без ответа; видна и на показе | `approved` |
| `karta.karta-processa.recheck-mark.badge` | `badge` | Перепроверить | 20 | — | `mark` | отметки у знака | отметка у знака с меткой «перепроверить» | `approved` |
| `karta.karta-processa.pending-mark.badge` | `badge` | Не записано | 20 | — | `change` | отметки у знака | отметка у знака, правку которого кабинет не записал | `approved` |
| `karta.kommentarii-elementa.title.section-title` | `section-title` | Комментарии: {count} | 50 | — | `comment` | — | {count} — сколько комментариев у элемента | `approved` |
| `karta.kommentarii-elementa.reply.action` | `action` | Прокомментировать | 20 | `comment` | `comment` | — | кнопка у комментария: ответ встаёт в этот комментарий | `approved` |
| `karta.kommentarii-elementa.resolve.action` | `action` | Решить комментарий | 30 | `resolve` | `comment` | — | кнопка у открытого комментария | `approved` |
| `karta.kommentarii-elementa.reopen.action` | `action` | Открыть снова | 20 | `reopen-comment` | `comment` | — | кнопка у решённого комментария | `approved` |
| `karta.kommentarii-elementa.remove.tooltip` | `tooltip` | Удалить комментарий | 40 | `remove` | `comment` | — | без окна; вернуть — «Отменить» | `approved` |
| `karta.kommentarii-elementa.reply-to.caption` | `caption` | Ответ на комментарий: {author}, {time} | 70 | — | `comment` | — | {author} — подпись первой записи, {time} — когда она записана; над полем, когда отвечают | `approved` |
| `karta.kommentarii-elementa.at-point.caption` | `caption` | Комментарий встанет у точки «{point}»: у {kind, select, link {линии} other {барьера}} нет своего адреса | 100 | — | `comment` | — | {point} — имя и номер точки, {kind} — линия или барьер; над полем | `approved` |
| `karta.kommentarii-elementa.text.label` | `label` | Комментарий | 30 | — | `comment` | — | поле комментария внизу блока | `approved` |
| `karta.kommentarii-elementa.text.hint` | `hint` | Вопрос, сомнение или поправка — себе и тому, кому передадут карту | 90 | — | `comment` | — | подсказка поля комментария | `approved` |
| `karta.kommentarii-elementa.text.error` | `error` | Введите текст комментария | 70 | — | `comment` | — | ошибка поля: пусто | `approved` |
| `karta.kommentarii-elementa.comment.action` | `action` | Прокомментировать | 20 | `comment` | `point` | — | кнопка под полем комментария | `approved` |
| `karta.metki.title.section-title` | `section-title` | Метки «перепроверить» | 50 | — | `mark` | — | заголовок блока в панели элемента | `approved` |
| `karta.metki.recheck.inline-message` | `inline-message` | Перепроверить: то, на что элемент опирается, изменилось | 100 | — | `mark` | — | метка у элемента; ниже — что изменилось и что проверить, кто и когда поставил | `approved` |
| `karta.metki.recheck.action` | `action` | Снять метку | 20 | `recheck` | `mark` | — | кнопка у метки: проверили, элемент держится | `approved` |
| `karta.metki.add.section-title` | `section-title` | Добавить метку | 50 | `add` | `mark` | — | раскрывает поле новой метки, когда метки нет | `approved` |
| `karta.metki.why.label` | `label` | Что изменилось и что проверить | 40 | — | `mark` | — | поле новой метки | `approved` |
| `karta.metki.why.error` | `error` | Укажите, что изменилось и что проверить | 70 | — | `mark` | — | ошибка поля: пусто | `approved` |
| `karta.metki.add.action` | `action` | Добавить метку | 20 | `add` | `mark` | — | кнопка под полем новой метки | `approved` |
| `karta.nakhodki-i-probely.loading-initial.status` | `status` | Проверка карты идёт | 40 | — | `finding` | — | панель находок, первый показ | `approved` |
| `karta.nakhodki-i-probely.error-load.inline-message` | `inline-message` | Кабинет не открыл находки проверки. Остальное работает | 100 | `open` | `finding` | — | панель находок: проверка не ответила, карта работает | `approved` |
| `karta.nakhodki-i-probely.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения панели находок | `approved` |
| `karta.nakhodki-i-probely.empty-first-run.empty` | `empty` | Находок нет | 120 | — | `finding` | — | панель находок пуста | `approved` |
| `karta.nakhodki-i-probely.not-run.caption` | `caption` | {kind, select, check {Проверка карты ещё не запускалась} other {Смысловой аудит ещё не запускали}} | 70 | — | `finding` | — | {kind} — какой род находок ещё не запускали; под пустым состоянием | `approved` |
| `karta.nakhodki-i-probely.title.section-title` | `section-title` | Находки и серые зоны | 50 | — | `finding` | — | заголовок панели у правого края полотна | `approved` |
| `karta.nakhodki-i-probely.next-zone.action` | `action` | К следующей зоне | 20 | `navigate` | `zone` | — | ведёт вид к следующей серой зоне или белому пятну | `approved` |
| `karta.nakhodki-i-probely.collapse.tooltip` | `tooltip` | Свернуть панель | 40 | — | — | — | кнопка с иконкой в шапке панели; открывает её снова «Находки и серые зоны» | `approved` |
| `karta.nakhodki-i-probely.findings.section-title` | `section-title` | Находки проверки: {count} | 50 | — | `finding` | — | {count} — сколько находок; раздел свёрнут до счётчика | `approved` |
| `karta.nakhodki-i-probely.kind-check.badge` | `badge` | Проверка карты | 20 | — | `finding` | род находки | находка утилиты метода | `approved` |
| `karta.nakhodki-i-probely.kind-audit.badge` | `badge` | Смысловой аудит | 20 | — | `finding` | род находки | находка смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.risk.label` | `label` | Чем грозит | 30 | — | `finding` | части находки | часть находки смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.suggestion.label` | `label` | Как исправить | 30 | — | `finding` | части находки | часть находки смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.evidence.label` | `label` | Основание | 30 | — | `finding` | части находки | часть находки смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.zones.section-title` | `section-title` | Серые зоны: {count} | 50 | — | `zone` | — | {count} — сколько серых зон и белых пятен; раздел свёрнут до счётчика | `approved` |
| `karta.otvet-na-nakhodku.title.section-title` | `section-title` | Ответ на находку | 50 | `answer` | `finding` | — | заголовок блока под списком находок | `approved` |
| `karta.otvet-na-nakhodku.error-not-answered.caption` | `caption` | Ошибку ответом не закрыть, её исправляют | 70 | `answer` | `finding` | — | у ошибки проверки карты вместо ответов | `approved` |
| `karta.otvet-na-nakhodku.answer-choice.label` | `label` | Ответ | 30 | `answer` | `finding` | — | поле ответа: три варианта | `approved` |
| `karta.otvet-na-nakhodku.answer-fix.label` | `label` | Нужна правка | 30 | — | `finding` | ответ на находку | вариант ответа | `approved` |
| `karta.otvet-na-nakhodku.answer-accepted.label` | `label` | Так задумано | 30 | — | `finding` | ответ на находку | вариант ответа, нужна причина | `approved` |
| `karta.otvet-na-nakhodku.answer-false.label` | `label` | Находка ложная | 30 | — | `finding` | ответ на находку | вариант ответа, нужна причина | `approved` |
| `karta.otvet-na-nakhodku.answer-choice.error` | `error` | Выберите ответ | 70 | `answer` | `finding` | — | ошибка поля: ответ не выбран | `approved` |
| `karta.otvet-na-nakhodku.answer-why.label` | `label` | Почему | 30 | — | `finding` | — | поле причины у «Так задумано» и «Находка ложная» | `approved` |
| `karta.otvet-na-nakhodku.answer-why.error` | `error` | Напишите почему: без этого ответ не записать | 70 | `answer` | `finding` | — | ошибка поля причины | `approved` |
| `karta.otvet-na-nakhodku.answer.action` | `action` | Ответить | 20 | `answer` | `finding` | — | кнопка ответа на выбранную находку | `approved` |
| `karta.podrobnosti-elementa.findings.section-title` | `section-title` | Находки проверки: {count} | 50 | — | `finding` | — | {count} — сколько находок у элемента | `approved` |
| `karta.podrobnosti-elementa.to-findings.link` | `link` | К находкам | 40 | — | `finding` | — | закрывает панель элемента и открывает эту находку в панели находок, где на неё отвечают | `approved` |
| `karta.podrobnosti-elementa.nested-map.section-title` | `section-title` | Вложенная карта | 50 | — | `map` | — | у точки, которую раскрывает другая карта | `approved` |
| `karta.podrobnosti-elementa.source.section-title` | `section-title` | Откуда факт | 50 | — | `material` | — | материал заказчика, из которого факт; только чтение | `approved` |
| `karta.podrobnosti-elementa.passport-name.label` | `label` | Название процесса | 30 | — | `map` | паспорт карты | поле паспорта карты | `approved` |
| `karta.podrobnosti-elementa.passport-name.error` | `error` | Укажите название процесса | 70 | — | `map` | — | ошибка поля: пусто | `approved` |
| `karta.podrobnosti-elementa.passport-purpose.label` | `label` | Цель картирования | 30 | — | `map` | паспорт карты | поле паспорта карты | `approved` |
| `karta.podrobnosti-elementa.passport-limit.error` | `error` | Сократите до {max} знаков | 70 | — | — | — | {max} — предел атрибута; общая ошибка полей паспорта | `approved` |
| `karta.podrobnosti-elementa.passport-system.label` | `label` | Целевая система | 30 | — | `map` | паспорт карты | поле паспорта карты | `approved` |
| `karta.podrobnosti-elementa.passport-system.hint` | `hint` | Вся деятельность вокруг процесса, а не одно приложение | 90 | — | `map` | — | подсказка поля целевой системы | `approved` |
| `karta.podrobnosti-elementa.passport-position.label` | `label` | Мыслительная позиция | 30 | — | `map` | паспорт карты | поле паспорта карты | `approved` |
| `karta.podrobnosti-elementa.passport-position.hint` | `hint` | Чьими глазами видят процесс | 90 | — | `map` | — | подсказка поля позиции | `approved` |
| `karta.podrobnosti-elementa.passport-perspective.label` | `label` | Перспектива | 30 | — | `map` | паспорт карты | поле паспорта карты: путь героя, конвейер ценности, временной цикл | `approved` |
| `karta.podrobnosti-elementa.passport-start.label` | `label` | С чего процесс начинается | 30 | — | `map` | паспорт карты | поле границы процесса | `approved` |
| `karta.podrobnosti-elementa.passport-end.label` | `label` | Чем процесс кончается | 30 | — | `map` | паспорт карты | поле границы процесса | `approved` |
| `karta.podrobnosti-elementa.passport-context.label` | `label` | Контекст создания | 30 | — | `map` | паспорт карты | поле паспорта карты | `approved` |
| `karta.podrobnosti-elementa.passport-authors.label` | `label` | Авторы | 30 | — | `map` | паспорт карты | поле паспорта карты: автор на тег | `approved` |
| `karta.podrobnosti-elementa.passport-pair.label` | `label` | Пара | 30 | — | `map` | паспорт карты | поле паспорта: карта другой модальности того же процесса | `approved` |
| `karta.podrobnosti-elementa.passport-legend.label` | `label` | Свои знаки | 30 | — | `map` | паспорт карты | поле паспорта карты; свои знаки идут в легенду | `approved` |
| `karta.podrobnosti-elementa.passport-legend.hint` | `hint` | Свой знак и что он значит — строкой | 90 | — | `map` | — | подсказка поля своих знаков | `approved` |
| `karta.podrobnosti-elementa.passport-done.action` | `action` | Закончить правку | 20 | — | `map` | — | возвращает паспорт к чтению | `approved` |
| `karta.polnota-karty.title.section-title` | `section-title` | Полнота карты | 50 | — | `map` | — | заголовок части листа: контрольный список метода | `approved` |
| `karta.polnota-karty.promote.action` | `action` | Сделать устойчивой | 30 | `promote` | `map` | — | кнопка у черновика, открывает подтверждение | `approved` |
| `karta.polnota-karty.reopen.action` | `action` | Вернуть в работу | 30 | `reopen` | `map` | — | кнопка у устойчивой карты | `approved` |
| `karta.polnota-karty.promote-confirm.confirm-title` | `confirm-title` | Сделать карту «{map}» устойчивой? | 120 | `promote` | `map` | — | {map} — название процесса | `approved` |
| `karta.polnota-karty.promote-confirm.confirm-body` | `confirm-body` | Устойчивую карту только читают и комментируют | 110 | — | `map` | — | текст окна: что станет с картой | `approved` |
| `karta.polnota-karty.promote-back.confirm-body` | `confirm-body` | Чтобы её дополнить, верните карту в работу | 110 | `reopen` | `map` | — | текст окна: как дополнить потом | `approved` |
| `karta.polnota-karty.promote-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно | `approved` |
| `karta.polnota-karty.promote-submit.action` | `action` | Сделать устойчивой | 30 | `promote` | `map` | — | кнопка окна | `approved` |
| `karta.pravka-karty.add.action` | `action` | Добавить | 20 | `add` | `map` | — | главная кнопка панели правки, открывает меню видов элемента | `approved` |
| `karta.pravka-karty.add-lane.action` | `action` | Дорожка | 20 | `add` | `lane` | меню «Добавить» | пункт меню «Добавить» | `approved` |
| `karta.pravka-karty.add-point.action` | `action` | Точка | 20 | `add` | `point` | меню «Добавить» | пункт меню «Добавить» | `approved` |
| `karta.pravka-karty.need-lane.tooltip` | `tooltip` | Сначала добавьте дорожку | 60 | `add` | `lane` | причины недоступных пунктов | подсказка у недоступного пункта: на карте нет дорожки | `approved` |
| `karta.pravka-karty.add-trigger.action` | `action` | Триггер | 20 | `add` | `trigger` | меню «Добавить» | пункт меню «Добавить» | `approved` |
| `karta.pravka-karty.add-event.action` | `action` | Событие | 20 | `add` | `event` | меню «Добавить» | пункт меню «Добавить» | `approved` |
| `karta.pravka-karty.add-barrier.action` | `action` | Барьер | 20 | `add` | `barrier` | меню «Добавить» | пункт меню «Добавить»: барьер встаёт к выбранной точке | `approved` |
| `karta.pravka-karty.need-point.tooltip` | `tooltip` | Сначала выберите точку | 60 | — | `point` | причины недоступных пунктов | подсказка у недоступного пункта: барьеру нужна точка | `approved` |
| `karta.pravka-karty.add-stage.action` | `action` | Этап | 20 | `add` | `stage` | меню «Добавить» | пункт меню «Добавить»: этап начинается с выбранного узла | `approved` |
| `karta.pravka-karty.need-node.tooltip` | `tooltip` | Сначала выберите точку, триггер или событие | 60 | — | `stage` | причины недоступных пунктов | подсказка у недоступного пункта: этапу нужен узел | `approved` |
| `karta.pravka-karty.add-zone.action` | `action` | Серая зона | 20 | `add` | `zone` | меню «Добавить» | пункт меню «Добавить» | `approved` |
| `karta.pravka-karty.add-corridor.action` | `action` | Коридор | 20 | `add` | `corridor` | меню «Добавить» | пункт меню «Добавить»: коридор начинается с выбранного события | `approved` |
| `karta.pravka-karty.need-event.tooltip` | `tooltip` | Сначала выберите событие | 60 | — | `event` | причины недоступных пунктов | подсказка у недоступного пункта: коридору нужно событие | `approved` |
| `karta.pravka-karty.connect.tooltip` | `tooltip` | Соединить | 40 | `connect` | `point` | — | кнопка с иконкой на панели правки | `approved` |
| `karta.pravka-karty.move.tooltip` | `tooltip` | Перенести | 40 | `move` | `point` | — | кнопка с иконкой на панели правки | `approved` |
| `karta.pravka-karty.remove.tooltip` | `tooltip` | Удалить | 40 | `remove` | `point` | — | кнопка с иконкой на панели правки: элемент уходит вместе с линиями | `approved` |
| `karta.pravka-karty.undo.tooltip` | `tooltip` | Отменить | 40 | `undo` | `change` | — | кнопка с иконкой на панели правки: отменяет последнее своё действие на карте, как Ctrl+Z | `approved` |
| `karta.pravka-karty.mode-connect.status` | `status` | Выберите второй узел: нажатием или стрелками и Enter | 90 | `connect` | `point` | строка режима | режим «Соединить»; рядом — «Отмена» | `approved` |
| `karta.pravka-karty.mode-move.status` | `status` | Выберите дорожку и столбец: нажатием или стрелками и Enter | 90 | `move` | `point` | строка режима | режим «Перенести»; рядом — «Отмена» | `approved` |
| `karta.pravka-karty.mode-place.status` | `status` | Выберите место нового элемента: нажатием или стрелками и Enter | 90 | `add` | `point` | строка режима | выбор места, когда ничего не выбрано | `approved` |
| `karta.pravka-karty.mode-zone.status` | `status` | Выберите участок: первую точку, потом последнюю | 90 | `add` | `zone` | строка режима | выбор участка серой зоны | `approved` |
| `karta.pravka-karty.mode-cancel.action` | `action` | Отмена | 20 | — | — | — | выход из режима, как Esc | `approved` |
| `karta.pravka-karty.point-name.label` | `label` | Имя точки | 30 | — | `point` | — | поле у знака точки | `approved` |
| `karta.pravka-karty.point-name.error` | `error` | Укажите имя точки | 70 | — | `point` | — | ошибка поля: пусто | `approved` |
| `karta.pravka-karty.lane-name.label` | `label` | Роль | 30 | — | `lane` | — | поле у заголовка дорожки: роль, человек или машина | `approved` |
| `karta.pravka-karty.lane-name.error` | `error` | Укажите роль | 70 | — | `lane` | — | ошибка поля: пусто | `approved` |
| `karta.pravka-karty.lane-kind.label` | `label` | Актор или агент | 30 | — | `lane` | — | поле вида дорожки; агент здесь — участник процесса | `approved` |
| `karta.pravka-karty.lane-kind.hint` | `hint` | Актор волен сойти с линий, агент служит процессу | 90 | — | `lane` | — | подсказка поля вида дорожки; рядом о правках агента не пишем | `approved` |
| `karta.pravka-karty.lane-kind.error` | `error` | Выберите: актор или агент | 70 | — | `lane` | — | ошибка поля: не выбрано | `approved` |
| `karta.pravka-karty.trigger-question.label` | `label` | Вопрос триггера | 30 | — | `trigger` | — | поле у знака триггера | `approved` |
| `karta.pravka-karty.trigger-question.error` | `error` | Укажите вопрос триггера | 70 | — | `trigger` | — | ошибка поля: пусто | `approved` |
| `karta.pravka-karty.event-name.label` | `label` | Что произошло | 30 | — | `event` | — | поле у знака события | `approved` |
| `karta.pravka-karty.event-name.error` | `error` | Укажите, что произошло | 70 | — | `event` | — | ошибка поля: пусто | `approved` |
| `karta.pravka-karty.barrier-text.label` | `label` | Что мешает | 30 | — | `barrier` | — | поле у знака барьера | `approved` |
| `karta.pravka-karty.barrier-text.error` | `error` | Укажите, что мешает | 70 | — | `barrier` | — | ошибка поля: пусто | `approved` |
| `karta.pravka-karty.zone-span.label` | `label` | Участок | 30 | — | `zone` | — | поле участка серой зоны | `approved` |
| `karta.pravka-karty.zone-span.hint` | `hint` | Номера первой и последней точки через тире | 90 | — | `zone` | — | подсказка поля участка | `approved` |
| `karta.pravka-karty.zone-span.error` | `error` | Укажите номера точек этой карты, первая — не правее последней | 80 | — | `zone` | — | ошибка поля участка | `approved` |
| `karta.pravka-karty.zone-note.label` | `label` | Что неясно | 30 | — | `zone` | — | поле серой зоны | `approved` |
| `karta.pravka-karty.stage-name.label` | `label` | Имя этапа | 30 | — | `stage` | — | поле у подписи этапа | `approved` |
| `karta.pravka-karty.stage-name.error` | `error` | Укажите имя этапа | 70 | — | `stage` | — | ошибка поля: пусто | `approved` |
| `karta.pravka-karty.corridor-event.label` | `label` | Событие внутри коридора | 30 | — | `corridor` | — | поле коридора | `approved` |
| `karta.pravka-karty.corridor-event.error` | `error` | Выберите событие этой карты | 70 | — | `corridor` | — | ошибка поля: не выбрано | `approved` |
| `karta.pravka-karty.properties.tooltip` | `tooltip` | Свойства элемента | 40 | — | — | — | кнопка с иконкой у поля знака, открывает поповер свойств | `approved` |
| `karta.pravka-karty.point-properties.section-title` | `section-title` | Свойства точки | 50 | — | `point` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.point-lane.label` | `label` | Дорожка | 30 | — | `lane` | — | поле свойств точки | `approved` |
| `karta.pravka-karty.point-basis.label` | `label` | Основание | 30 | — | `point` | — | поле свойств точки: решение, изменение или встреча | `approved` |
| `karta.pravka-karty.point-control.label` | `label` | Вне контроля | 30 | — | `point` | признаки точки | переключатель свойств точки | `approved` |
| `karta.pravka-karty.point-control-reason.label` | `label` | Почему вне контроля | 30 | — | `point` | — | поле свойств точки | `approved` |
| `karta.pravka-karty.point-optional.label` | `label` | Опциональная | 30 | — | `point` | признаки точки | переключатель свойств точки | `approved` |
| `karta.pravka-karty.point-condition.label` | `label` | Когда бывает | 30 | — | `point` | — | поле свойств опциональной точки | `approved` |
| `karta.pravka-karty.point-wip.label` | `label` | В разработке | 30 | — | `point` | признаки точки | переключатель свойств точки | `approved` |
| `karta.pravka-karty.point-edge.label` | `label` | Граница | 30 | — | `point` | — | поле свойств точки: начало или конец процесса | `approved` |
| `karta.pravka-karty.point-note.label` | `label` | Уточнение | 30 | — | `point` | — | поле свойств точки | `approved` |
| `karta.pravka-karty.lane-properties.section-title` | `section-title` | Свойства дорожки | 50 | — | `lane` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.lane-form.label` | `label` | Человек или машина | 30 | — | `lane` | — | поле свойств дорожки | `approved` |
| `karta.pravka-karty.lane-external.label` | `label` | Внешний участник | 30 | — | `lane` | — | переключатель свойств дорожки | `approved` |
| `karta.pravka-karty.lane-rows.label` | `label` | Ряды | 30 | — | `lane` | — | поле свойств дорожки | `approved` |
| `karta.pravka-karty.lane-rows.hint` | `hint` | Подпись ряда — строкой | 90 | — | `lane` | — | подсказка поля рядов | `approved` |
| `karta.pravka-karty.lane-note.label` | `label` | Уточнение | 30 | — | `lane` | — | поле свойств дорожки | `approved` |
| `karta.pravka-karty.trigger-properties.section-title` | `section-title` | Свойства триггера | 50 | — | `trigger` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.trigger-lane.label` | `label` | Дорожка | 30 | — | `lane` | — | поле свойств триггера | `approved` |
| `karta.pravka-karty.trigger-note.label` | `label` | Уточнение | 30 | — | `trigger` | — | поле свойств триггера | `approved` |
| `karta.pravka-karty.event-properties.section-title` | `section-title` | Свойства события | 50 | — | `event` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.event-role.label` | `label` | Назначение | 30 | — | `event` | — | поле свойств события: старт, веха, управляющее, зарубка, внешний сигнал | `approved` |
| `karta.pravka-karty.event-lane.label` | `label` | Дорожка | 30 | — | `lane` | — | поле свойств события | `approved` |
| `karta.pravka-karty.event-attach.label` | `label` | Точка вехи | 30 | — | `event` | — | поле свойств события-вехи | `approved` |
| `karta.pravka-karty.event-source.label` | `label` | Система-источник | 30 | — | `event` | — | поле свойств внешнего сигнала | `approved` |
| `karta.pravka-karty.event-code.label` | `label` | Код сигнала | 30 | — | `event` | — | поле свойств внешнего сигнала | `approved` |
| `karta.pravka-karty.event-note.label` | `label` | Уточнение | 30 | — | `event` | — | поле свойств события | `approved` |
| `karta.pravka-karty.link-properties.section-title` | `section-title` | Свойства линии | 50 | — | `link` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.link-type.label` | `label` | Вид линии | 30 | — | `link` | — | поле свойств линии | `approved` |
| `karta.pravka-karty.link-type.error` | `error` | Взаимодействие бывает только между точками разных дорожек | 70 | — | `link` | — | ошибка поля вида линии | `approved` |
| `karta.pravka-karty.link-label.label` | `label` | Подпись линии | 30 | — | `link` | — | поле свойств линии; не путать с подписью в меню кабинета | `approved` |
| `karta.pravka-karty.link-label.error` | `error` | Сократите подпись линии до {max} знаков | 70 | — | — | — | {max} — предел атрибута | `approved` |
| `karta.pravka-karty.link-gap.label` | `label` | Штриховая | 30 | — | `link` | — | переключатель свойств линии тока: переход пока не обеспечен | `approved` |
| `karta.pravka-karty.link-back.label` | `label` | Возврат | 30 | — | `link` | — | переключатель свойств линии тока | `approved` |
| `karta.pravka-karty.link-direction.label` | `label` | Направление | 30 | — | `link` | — | поле свойств линии взаимодействия | `approved` |
| `karta.pravka-karty.link-channel.label` | `label` | Канал | 30 | — | `channel` | — | поле свойств линии взаимодействия | `approved` |
| `karta.pravka-karty.link-delay-time.label` | `label` | Задержка — сколько | 30 | — | `link` | — | поле свойств линии взаимодействия | `approved` |
| `karta.pravka-karty.link-delay-reason.label` | `label` | Задержка — почему | 30 | — | `link` | — | поле свойств линии взаимодействия | `approved` |
| `karta.pravka-karty.zone-properties.section-title` | `section-title` | Свойства серой зоны | 50 | — | `zone` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.zone-kind.label` | `label` | Вид | 30 | — | `zone` | — | поле свойств: серая зона или белое пятно | `approved` |
| `karta.pravka-karty.zone-lanes.label` | `label` | Дорожки | 30 | — | `lane` | — | поле свойств серой зоны | `approved` |
| `karta.pravka-karty.stage-properties.section-title` | `section-title` | Свойства этапа | 50 | — | `stage` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.stage-from.label` | `label` | С какого узла начинается | 30 | — | `stage` | — | поле свойств этапа | `approved` |
| `karta.pravka-karty.stage-from.error` | `error` | Выберите точку, триггер или событие этой карты | 70 | — | `stage` | — | ошибка поля: не выбрано | `approved` |
| `karta.pravka-karty.corridor-properties.section-title` | `section-title` | Свойства коридора | 50 | — | `corridor` | — | заголовок поповера свойств | `approved` |
| `karta.pravka-karty.corridor-from.label` | `label` | Начало — событие | 30 | — | `corridor` | — | поле свойств коридора | `approved` |
| `karta.pravka-karty.corridor-from.error` | `error` | Выберите событие, с которого коридор начинается | 70 | — | `corridor` | — | ошибка поля: не выбрано | `approved` |
| `karta.pravka-karty.corridor-to.label` | `label` | Конец — событие | 30 | — | `corridor` | — | поле свойств коридора; без конца коридор открыт | `approved` |
| `karta.pravka-karty.corridor-note.label` | `label` | Уточнение | 30 | — | `corridor` | — | поле свойств коридора | `approved` |
| `karta.pravka-karty.sign-menu.tooltip` | `tooltip` | Ещё | 40 | — | — | — | кнопка у знака, открывает его меню | `approved` |
| `karta.pravka-karty.sign-edit.action` | `action` | Изменить | 20 | `edit` | `point` | меню знака | пункт меню знака | `approved` |
| `karta.pravka-karty.sign-connect.action` | `action` | Соединить | 20 | `connect` | `point` | меню знака | пункт меню знака | `approved` |
| `karta.pravka-karty.sign-move.action` | `action` | Перенести | 20 | `move` | `point` | меню знака | пункт меню знака | `approved` |
| `karta.pravka-karty.lane-up.action` | `action` | Перенести выше | 20 | `move` | `lane` | меню знака | пункт меню дорожки | `approved` |
| `karta.pravka-karty.lane-down.action` | `action` | Перенести ниже | 20 | `move` | `lane` | меню знака | пункт меню дорожки | `approved` |
| `karta.pravka-karty.sign-comment.action` | `action` | Прокомментировать | 20 | `comment` | `point` | меню знака | пункт меню знака, переводит к полю комментария | `approved` |
| `karta.pravka-karty.sign-remove.action` | `action` | Удалить | 20 | `remove` | `point` | меню знака | пункт меню знака: элемент уходит вместе с линиями | `approved` |
| `karta.pravka-karty.point-lane.error` | `error` | Выберите дорожку этой карты | 70 | — | `lane` | — | ошибка поля дорожки | `approved` |
| `karta.pravka-karty.limit.error` | `error` | Сократите до {max} знаков | 70 | — | — | — | {max} — предел атрибута; общая ошибка полей правки | `approved` |
| `karta.stolknovenie-pravok.title.section-title` | `section-title` | Две правки в одном месте | 50 | — | `change` | — | заголовок выбора у знака | `approved` |
| `karta.stolknovenie-pravok.choose.hint` | `hint` | Подтвердите одну правку: останется она | 90 | `confirm` | `change` | — | пояснение выбора между действующей и пришедшей правкой | `approved` |
| `karta.stolknovenie-pravok.current.label` | `label` | Действующая | 30 | — | `change` | правки в одном месте | подпись правки, которая на карте; рядом автор и время | `approved` |
| `karta.stolknovenie-pravok.keep-current.action` | `action` | Подтвердить действующую | 30 | `reject` | `change` | — | кнопка отклоняет пришедшую правку: человек подтверждает выбранную | `approved` |
| `karta.stolknovenie-pravok.incoming.label` | `label` | Пришедшая | 30 | — | `change` | правки в одном месте | подпись правки, пришедшей со старой версией карты; рядом автор и время | `approved` |
| `karta.stolknovenie-pravok.take-incoming.action` | `action` | Подтвердить пришедшую | 30 | `confirm` | `change` | — | кнопка ставит пришедшую правку на место действующей | `approved` |
| `karta.svyazi-s-metodami.title.section-title` | `section-title` | Связи с методами: {count} | 50 | — | `method-link` | — | {count} — сколько связей у элемента | `approved` |
| `karta.svyazi-s-metodami.missing.caption` | `caption` | Запись не найдена: {method} | 70 | — | `method-link` | — | {method} — имя метода или части стратегии; записи по адресу связи нет | `approved` |
| `karta.svyazi-s-metodami.neighbour-off.caption` | `caption` | Приложение «{method}» не запущено: запись можно прочитать в стратегии заказчика | 100 | — | `method-link` | — | {method} — имя соседнего метода; род и пояснение видны здесь | `approved` |
| `karta.svyazi-s-metodami.open-neighbour.link` | `link` | Открыть в «{method}» | 40 | `open` | `method-link` | — | {method} — имя соседнего метода; ссылка открывает запись в его приложении | `approved` |
| `karta.svyazi-s-metodami.why-confirm.action` | `action` | Подтвердить пояснение | 30 | `confirm` | `method-link` | — | снимает допущение с пояснения агента | `approved` |
| `karta.svyazi-s-metodami.edit.action` | `action` | Изменить связь | 20 | `edit` | `method-link` | — | род и пояснение на месте; другой адрес — другая связь | `approved` |
| `karta.svyazi-s-metodami.ask.action` | `action` | Прокомментировать | 20 | `comment` | `point` | — | переводит к полю комментария элемента, например когда записи нет | `approved` |
| `karta.svyazi-s-metodami.remove.tooltip` | `tooltip` | Удалить связь | 40 | `remove` | `method-link` | — | кнопка с иконкой у связи; вернуть — «Отменить» | `approved` |
| `karta.svyazi-s-metodami.new.section-title` | `section-title` | Новая связь | 50 | — | `method-link` | — | раскрывает форму новой связи | `approved` |
| `karta.svyazi-s-metodami.address.label` | `label` | Адрес записи | 30 | — | `method-link` | — | поле новой связи | `approved` |
| `karta.svyazi-s-metodami.address.hint` | `hint` | Как в стратегии: код метода или части стратегии, вид и id записи | 90 | — | `method-link` | — | подсказка поля адреса | `approved` |
| `karta.svyazi-s-metodami.address.error` | `error` | Проверьте адрес: такой записи в стратегии нет | 70 | — | `method-link` | — | ошибка поля адреса: записи нет | `approved` |
| `karta.svyazi-s-metodami.address-direction.error` | `error` | Эта запись опирается на карту: связь ставят с её стороны | 70 | — | `method-link` | — | ошибка поля адреса: запись ниже по потоку держит связь сама | `approved` |
| `karta.svyazi-s-metodami.rel.label` | `label` | Род связи | 30 | — | `method-link` | — | поле новой связи: один из пяти родов | `approved` |
| `karta.svyazi-s-metodami.rel.error` | `error` | Выберите род связи | 70 | — | `method-link` | — | ошибка поля: не выбрано | `approved` |
| `karta.svyazi-s-metodami.why.label` | `label` | Почему связаны (необязательно) | 40 | — | `method-link` | — | поле пояснения связи | `approved` |
| `karta.svyazi-s-metodami.why.hint` | `hint` | Пояснение можно дописать позже, но сделать карту устойчивой без него нельзя | 90 | `promote` | `map` | — | подсказка поля пояснения | `approved` |
| `karta.svyazi-s-metodami.relate.action` | `action` | Связать | 20 | `relate` | `method-link` | — | кнопка формы новой связи | `approved` |
| `karta.versiya-karty.title.section-title` | `section-title` | Версия карты | 50 | — | `map` | — | заголовок части листа | `approved` |
| `karta.versiya-karty.last-version.label` | `label` | Последняя версия | 30 | — | `map` | — | подпись перед датой последней фиксации | `approved` |
| `karta.versiya-karty.no-version.caption` | `caption` | Версию этой карты ещё не фиксировали | 70 | — | `map` | — | у карты, которую ни разу не фиксировали | `approved` |
| `karta.versiya-karty.commit.action` | `action` | Зафиксировать версию | 30 | `commit` | `map` | — | главная кнопка листа, открывает подтверждение | `approved` |
| `karta.versiya-karty.commit-blocked.caption` | `caption` | Проверка карты нашла ошибки: исправьте их, чтобы зафиксировать версию | 90 | `commit` | `map` | — | рядом с недоступной кнопкой фиксации | `approved` |
| `karta.versiya-karty.unanswered.caption` | `caption` | Неразобранных правок агента: {count}. В версию они войдут допущениями | 90 | — | `change` | — | {count} — сколько правок агента без ответа; фиксация разбора не ждёт | `approved` |
| `karta.versiya-karty.collisions.caption` | `caption` | Столкновений: {count}. В версию войдёт действующая правка, пришедшая будет ждать ответа | 100 | — | `change` | — | {count} — сколько столкновений без выбора | `approved` |
| `karta.versiya-karty.files-changed.inline-message` | `inline-message` | Файлы в стратегии изменили в обход кабинета | 90 | — | `map` | — | сверка перед работой нашла чужое изменение файлов карты | `approved` |
| `karta.versiya-karty.diff.section-title` | `section-title` | Что изменилось в файлах | 50 | — | `map` | — | заголовок разницы между кабинетом и стратегией | `approved` |
| `karta.versiya-karty.in-cabinet.label` | `label` | В кабинете | 30 | — | `map` | разница с файлами | значение, которое записал кабинет | `approved` |
| `karta.versiya-karty.in-strategy.label` | `label` | В стратегии | 30 | — | `map` | разница с файлами | значение в файлах стратегии заказчика | `approved` |
| `karta.versiya-karty.files-choice.hint` | `hint` | Выбор за вами: без него кабинет ничего не перезапишет | 90 | `overwrite` | `map` | — | у кнопок переноса и перезаписи | `approved` |
| `karta.versiya-karty.pull.action` | `action` | Перенести из файлов | 30 | `pull` | `map` | — | разница встаёт в кабинет одной правкой; открывает подтверждение | `approved` |
| `karta.versiya-karty.overwrite.action` | `action` | Перезаписать файлы | 30 | `overwrite` | `map` | — | в файлы встаёт то, что записал кабинет; открывает подтверждение | `approved` |
| `karta.versiya-karty.changes.section-title` | `section-title` | Правки после прошлой версии: {count} | 50 | — | `change` | — | {count} — сколько правок после прошлой фиксации | `approved` |
| `karta.versiya-karty.checks.section-title` | `section-title` | Проверка карты перед фиксацией | 50 | — | `finding` | — | заголовок находок перед фиксацией | `approved` |
| `karta.versiya-karty.checks-passed.body` | `body` | Ошибок нет: версию можно зафиксировать | 100 | `commit` | `map` | — | проверка карты не нашла ошибок; предупреждения и сведения фиксации не мешают | `approved` |
| `karta.versiya-karty.commit-confirm.confirm-title` | `confirm-title` | Зафиксировать версию? | 110 | `commit` | `map` | — | заголовок окна фиксации | `approved` |
| `karta.versiya-karty.commit-confirm.confirm-body` | `confirm-body` | Файлы карты станут новой версией в стратегии заказчика, отправка дальше — отдельный шаг | 110 | — | `map` | — | текст окна фиксации — одно предложение | `approved` |
| `karta.versiya-karty.commit-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно фиксации | `approved` |
| `karta.versiya-karty.commit-submit.action` | `action` | Зафиксировать версию | 30 | `commit` | `map` | — | кнопка окна фиксации | `approved` |
| `karta.versiya-karty.pull-confirm.confirm-title` | `confirm-title` | Перенести изменения из файлов? | 110 | `pull` | `map` | — | заголовок окна переноса | `approved` |
| `karta.versiya-karty.pull-confirm.confirm-body` | `confirm-body` | Изменения из файлов встанут в кабинет одной правкой, их допущения останутся допущениями | 110 | — | `map` | — | текст окна переноса | `approved` |
| `karta.versiya-karty.pull-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно переноса | `approved` |
| `karta.versiya-karty.pull-submit.action` | `action` | Перенести из файлов | 30 | `pull` | `map` | — | кнопка окна переноса | `approved` |
| `karta.versiya-karty.overwrite-confirm.confirm-title` | `confirm-title` | Перезаписать файлы карты? | 110 | `overwrite` | `map` | — | заголовок окна перезаписи | `approved` |
| `karta.versiya-karty.overwrite-confirm.confirm-body` | `confirm-body` | Изменения в файлах уйдут, на их место встанет то, что записал кабинет | 110 | — | `map` | — | текст окна перезаписи: что исчезнет | `approved` |
| `karta.versiya-karty.overwrite-restore.confirm-body` | `confirm-body` | Вернуть их можно только из истории стратегии | 110 | — | `map` | — | текст окна перезаписи: откуда вернуть | `approved` |
| `karta.versiya-karty.overwrite-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно перезаписи; фокус ставят на неё | `approved` |
| `karta.versiya-karty.overwrite-submit.action` | `action` | Перезаписать файлы | 30 | `overwrite` | `map` | — | кнопка окна перезаписи | `approved` |
| `karta.vygruzki-karty.title.section-title` | `section-title` | Выгрузка карты | 50 | — | `export` | — | заголовок части листа: PDF, картинка или текст для людей | `approved` |
| `karta.vygruzki-karty.kind.label` | `label` | Что выгрузить | 30 | `export` | `map` | — | поле вида выгрузки | `approved` |
| `karta.vygruzki-karty.kind.hint` | `hint` | Легенда и подписи знаков словами уходят вместе с картой | 90 | — | `export` | — | подсказка поля вида выгрузки | `approved` |
| `karta.vygruzki-karty.kind.error` | `error` | Выберите, что выгрузить | 70 | `export` | `map` | — | ошибка поля: не выбрано | `approved` |
| `karta.vygruzki-karty.export.action` | `action` | Выгрузить карту | 20 | `export` | `map` | — | кнопка выгрузки | `approved` |
| `karta.vygruzki-karty.last-export.label` | `label` | Последняя выгрузка | 30 | `export` | `map` | — | постоянное место готовой выгрузки: вид и ссылка на файл | `approved` |
| `pravki.spisok-pravok.loading.title` | `title` | Карта процесса | 50 | — | `map` | — | заголовок, пока карта открывается: на него ставят фокус | `approved` |
| `pravki.spisok-pravok.loading-map.status` | `status` | Карта открывается | 40 | `open` | `map` | — | первый показ карты | `approved` |
| `pravki.spisok-pravok.panel.section-title` | `section-title` | Неразобранные правки | 50 | — | `change` | — | заголовок панели, пока список открывается или пуст | `approved` |
| `pravki.spisok-pravok.loading-initial.status` | `status` | Правки открываются | 40 | `open` | `change` | — | первый показ списка | `approved` |
| `pravki.spisok-pravok.loading-refresh.status` | `status` | Список обновляется | 40 | — | `change` | — | повторный запрос: список остаётся видимым | `approved` |
| `pravki.spisok-pravok.error-load.inline-message` | `inline-message` | Кабинет не открыл список правок: {reason}. Карта на месте | 100 | `open` | `change` | — | {reason} — причина словами, от сервера | `approved` |
| `pravki.spisok-pravok.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: список не открылся | `approved` |
| `pravki.spisok-pravok.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок: карты по этому адресу нет | `approved` |
| `pravki.spisok-pravok.not-found.body` | `body` | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | — | `map` | — | пояснение: карты по этому адресу нет | `approved` |
| `pravki.spisok-pravok.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт | `approved` |
| `pravki.spisok-pravok.empty-first-run.empty` | `empty` | Неразобранных правок нет | 120 | — | `change` | — | правок агента на ответ нет | `approved` |
| `pravki.spisok-pravok.empty-cleared.empty` | `empty` | Все правки разобраны | 120 | — | `change` | — | ответы есть на все правки и столкновения | `approved` |
| `pravki.spisok-pravok.cleared-version.link` | `link` | Версия и выгрузка | 40 | — | `map` | — | ссылка на следующее дело — лист версии | `approved` |
| `pravki.spisok-pravok.empty-filtered.empty` | `empty` | Правок с таким статусом нет | 120 | — | `change` | — | вкладка пуста, а на другой правки есть | `approved` |
| `pravki.spisok-pravok.show-assumed.action` | `action` | Показать правки агента | 30 | — | `change` | — | открывает вкладку «Правки агента» | `approved` |
| `pravki.spisok-pravok.show-collisions.action` | `action` | Показать столкновения | 30 | — | `change` | — | открывает вкладку «Столкновения» | `approved` |
| `pravki.spisok-pravok.partial-failure.inline-message` | `inline-message` | Кабинет не открыл {parts}. Остальное работает | 100 | `open` | `map` | — | {parts} — что не открылось словами | `approved` |
| `pravki.spisok-pravok.partial-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: часть экрана не открылась | `approved` |
| `pravki.spisok-pravok.error-action.inline-message` | `inline-message` | Кабинет не записал ответ по правке: она осталась в списке, повторите | 100 | — | `change` | — | отказ записи ответа, причина неизвестна | `approved` |
| `pravki.spisok-pravok.answer-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет запись ответа | `approved` |
| `pravki.spisok-pravok.rejected.toast` | `toast` | Правка отклонена | 40 | `reject` | `change` | уведомления | уведомление живёт до закрытия | `approved` |
| `pravki.spisok-pravok.rejected-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: правка снова ждёт ответа | `approved` |
| `pravki.spisok-pravok.collision-kept.toast` | `toast` | Оставлена действующая, пришедшая отклонена | 60 | `reject` | `change` | уведомления | после «Подтвердить действующую»; уведомление живёт до закрытия | `approved` |
| `pravki.spisok-pravok.collision-kept-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: столкновение возвращается | `approved` |
| `pravki.spisok-pravok.stale.banner` | `banner` | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | — | `change` | — | {time} — когда пришла последняя правка; баннер вверху окна полотна | `approved` |
| `pravki.spisok-pravok.stale-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка баннера: кабинет снова получает правки | `approved` |
| `pravki.spisok-pravok.offline.inline-message` | `inline-message` | Без связи правки агента только читают: ответ по правке кабинет не запишет | 100 | — | `change` | — | вверху окна полотна, нет связи с сервисом кабинета | `approved` |
| `pravki.spisok-pravok.read-only.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | список правок архивного проекта: ответов нет | `approved` |
| `pravki.pravki-agenta.title.section-title` | `section-title` | Неразобранные правки: {count} | 50 | — | `change` | — | {count} — сколько правок ждёт ответа; заголовок панели | `approved` |
| `pravki.pravki-agenta.undo.tooltip` | `tooltip` | Отменить последний ответ | 40 | `undo` | `change` | — | кнопка с иконкой в шапке панели, как Ctrl+Z | `approved` |
| `pravki.pravki-agenta.close.tooltip` | `tooltip` | Закрыть | 40 | — | — | — | кнопка с иконкой в шапке панели, как Esc | `approved` |
| `pravki.pravki-agenta.assumed.tab` | `tab` | Правки агента | 20 | — | `change` | вкладки правок | вкладка: правки агента допущениями | `approved` |
| `pravki.pravki-agenta.collisions.tab` | `tab` | Столкновения | 20 | — | `change` | вкладки правок | вкладка: правки, которые столкнулись с другими | `approved` |
| `pravki.pravki-agenta.details.section-title` | `section-title` | Что изменилось | 50 | — | `change` | — | заголовок подробностей выбранной правки | `approved` |
| `pravki.pravki-agenta.before.label` | `label` | Было | 30 | — | `change` | было и стало | значение до правки | `approved` |
| `pravki.pravki-agenta.after.label` | `label` | Стало | 30 | — | `change` | было и стало | значение после правки | `approved` |
| `pravki.pravki-agenta.to-element.link` | `link` | Открыть элемент | 40 | `open` | `change` | — | ведёт к элементу выбранной правки | `approved` |
| `pravki.pravki-agenta.to-prep.link` | `link` | Открыть подготовку | 40 | `open` | `prep` | — | у правки подготовки вместо элемента | `approved` |
| `pravki.pravki-agenta.signed-as.caption` | `caption` | Подтверждаете как | 30 | `confirm` | `change` | — | над кнопками ответа; рядом — подпись | `approved` |
| `pravki.pravki-agenta.reject.action` | `action` | Отклонить | 20 | `reject` | `change` | ответ по правке | элементы правки возвращаются к виду до неё | `approved` |
| `pravki.pravki-agenta.confirm-edit.action` | `action` | Подтвердить и изменить | 30 | `confirm` | `change` | ответ по правке | подтверждает правку и открывает её место для правки руками | `approved` |
| `pravki.pravki-agenta.confirm.action` | `action` | Подтвердить | 20 | `confirm` | `change` | ответ по правке | главная кнопка: формулировки правки подтверждены, выбирается следующая | `approved` |
| `pravki.pravki-agenta.collision.hint` | `hint` | Подтвердите одну правку: останется она | 90 | `confirm` | `change` | — | у столкновения вместо обычных кнопок | `approved` |
| `pravki.pravki-agenta.keep-current.action` | `action` | Подтвердить действующую | 30 | `reject` | `change` | — | отклоняет пришедшую правку | `approved` |
| `pravki.pravki-agenta.take-incoming.action` | `action` | Подтвердить пришедшую | 30 | `confirm` | `change` | — | ставит пришедшую правку на место действующей | `approved` |
| `podgotovka.podgotovka-k-vstreche.agent-changes.link` | `link` | Неразобранные правки: {count} | 40 | — | `change` | — | {count} — сколько правок агента в подготовке ждёт ответа; над листом | `approved` |
| `podgotovka.podgotovka-k-vstreche.written.status` | `status` | Записано в {time} | 40 | — | `change` | строка записи | {time} — время последней записи; над листом | `approved` |
| `podgotovka.podgotovka-k-vstreche.loading.title` | `title` | Подготовка к встрече | 50 | — | `prep` | — | заголовок, пока лист открывается: на него ставят фокус | `approved` |
| `podgotovka.podgotovka-k-vstreche.loading-initial.status` | `status` | Подготовка открывается | 40 | `open` | `prep` | — | первый показ листа | `approved` |
| `podgotovka.podgotovka-k-vstreche.error-load.inline-message` | `inline-message` | Кабинет не открыл подготовку: {reason} | 100 | `open` | `prep` | — | {reason} — причина словами, от сервера | `approved` |
| `podgotovka.podgotovka-k-vstreche.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: лист не открылся | `approved` |
| `podgotovka.podgotovka-k-vstreche.not-found.title` | `title` | Подготовка не найдена | 50 | — | `prep` | — | заголовок: подготовки по адресу нет | `approved` |
| `podgotovka.podgotovka-k-vstreche.not-found.body` | `body` | Возможно, в адресе опечатка или подготовку удалили | 100 | — | `prep` | — | пояснение: подготовки по адресу нет | `approved` |
| `podgotovka.podgotovka-k-vstreche.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт | `approved` |
| `podgotovka.podgotovka-k-vstreche.archived-deleted.title` | `title` | Подготовка в архиве | 50 | — | `prep` | — | заголовок: подготовка ушла в архив вместе со своей картой | `approved` |
| `podgotovka.podgotovka-k-vstreche.archived-deleted.body` | `body` | Карта «{map}» удалена {date}, подготовки её встреч в архиве вместе с ней | 140 | `remove-map` | `map` | — | {map} — название процесса, {date} — когда удалили | `approved` |
| `podgotovka.podgotovka-k-vstreche.restore-map.action` | `action` | Вернуть карту из архива | 30 | `unarchive` | `map` | — | возвращает карту и её подготовки | `approved` |
| `podgotovka.podgotovka-k-vstreche.archived-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт | `approved` |
| `podgotovka.podgotovka-k-vstreche.empty-first-run.empty` | `empty` | Здесь появятся приглашённые, вопросы и ход встречи. Их соберёт агент — попросите его или добавьте сами | 120 | `add` | `prep` | — | подготовка заведена, людей и вопросов в ней нет | `approved` |
| `podgotovka.podgotovka-k-vstreche.loading-refresh.status` | `status` | Лист обновляется | 40 | — | `prep` | — | повторный запрос: лист остаётся видимым | `approved` |
| `podgotovka.podgotovka-k-vstreche.writing.status` | `status` | Правка записывается | 40 | — | `change` | строка записи | ход записи правки | `approved` |
| `podgotovka.podgotovka-k-vstreche.not-written.status` | `status` | Правка не записана | 40 | — | `change` | строка записи | кабинет не записал правку; причина и действия — над листом | `approved` |
| `podgotovka.podgotovka-k-vstreche.error-action.inline-message` | `inline-message` | Кабинет не записал правку, но она не пропала — повторите | 100 | — | `change` | — | над листом: отказ записи правки, причина неизвестна; фокус — на её поле | `approved` |
| `podgotovka.podgotovka-k-vstreche.write-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет запись правки | `approved` |
| `podgotovka.podgotovka-k-vstreche.write-undo.action` | `action` | Отменить правку | 20 | `undo` | `change` | — | убирает незаписанную правку | `approved` |
| `podgotovka.podgotovka-k-vstreche.collision.inline-message` | `inline-message` | Две правки в одном месте. Подтвердите одну правку: останется она | 100 | `confirm` | `change` | — | над листом: правка столкнулась с правкой агента | `approved` |
| `podgotovka.podgotovka-k-vstreche.collision-open.link` | `link` | Открыть правку | 40 | `open` | `change` | — | ведёт к выбору во вкладке «Столкновения» списка правок | `approved` |
| `podgotovka.podgotovka-k-vstreche.export-failed.inline-message` | `inline-message` | Кабинет не собрал выгрузку «{export}»: {reason}. Подготовка осталась как была | 120 | `export` | `prep` | — | {export} — какая выгрузка, {reason} — причина словами | `approved` |
| `podgotovka.podgotovka-k-vstreche.export-ready.inline-message` | `inline-message` | Выгрузка «{export}» готова | 60 | `export` | `prep` | — | {export} — какая из двух выгрузок собралась | `approved` |
| `podgotovka.podgotovka-k-vstreche.export-retry.action` | `action` | Повторить | 20 | — | — | — | повторяет сборку выгрузки | `approved` |
| `podgotovka.podgotovka-k-vstreche.locked.inline-message` | `inline-message` | Чтобы изменить это место, сначала подтвердите или отклоните правку агента | 100 | `edit` | `prep` | — | над листом: место держит правка агента без ответа, фокус — на этой части | `approved` |
| `podgotovka.podgotovka-k-vstreche.locked-open.link` | `link` | Открыть правку | 40 | `open` | `change` | — | ведёт к этой правке в списке неразобранных | `approved` |
| `podgotovka.podgotovka-k-vstreche.stale.banner` | `banner` | Кабинет не получает новые правки с {time}: данные могли устареть | 110 | — | `change` | — | {time} — когда пришла последняя правка; баннер над листом | `approved` |
| `podgotovka.podgotovka-k-vstreche.stale-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка баннера: кабинет снова получает правки | `approved` |
| `podgotovka.podgotovka-k-vstreche.read-only.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | лист подготовки архивного проекта: правки нет, выгрузки есть | `approved` |
| `podgotovka.podgotovka-k-vstreche.attendee-removed.toast` | `toast` | Приглашённый удалён | 40 | `remove` | `attendee` | уведомления | уведомление живёт до закрытия | `approved` |
| `podgotovka.podgotovka-k-vstreche.attendee-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления; то же — «Отменить» в шапке листа | `approved` |
| `podgotovka.podgotovka-k-vstreche.question-removed.toast` | `toast` | Вопрос удалён | 40 | `remove` | `question` | уведомления | уведомление живёт до закрытия | `approved` |
| `podgotovka.podgotovka-k-vstreche.question-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления | `approved` |
| `podgotovka.podgotovka-k-vstreche.item-removed.toast` | `toast` | {list, select, agenda {Удалено из хода встречи} other {Удалено из списка «Что принести»}} | 50 | `remove` | `prep` | уведомления | пункт хода встречи или того, что принести; уведомление живёт до закрытия | `approved` |
| `podgotovka.podgotovka-k-vstreche.item-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления | `approved` |
| `podgotovka.podgotovka-k-vstreche.export-done.toast` | `toast` | Выгрузка готова: {export} | 60 | `export` | `prep` | уведомления | {export} — какая выгрузка; уведомление 6 с | `approved` |
| `podgotovka.podgotovka-k-vstreche.export-done.link` | `link` | Открыть файл | 40 | `open` | `prep` | — | ссылка уведомления на готовую выгрузку | `approved` |
| `podgotovka.podgotovka-vstrechi.title.title` | `title` | Подготовка к встрече «{meeting}» | 130 | — | `prep` | — | {meeting} — тема встречи; заголовок листа | `approved` |
| `podgotovka.podgotovka-vstrechi.map.link` | `link` | Карта «{map}» | 90 | — | `map` | — | {map} — название процесса; ссылка на карту встречи | `approved` |
| `podgotovka.podgotovka-vstrechi.other-meeting.placeholder` | `placeholder` | Другая встреча | 30 | — | `prep` | — | выбор другой подготовки этой карты | `approved` |
| `podgotovka.podgotovka-vstrechi.undo.tooltip` | `tooltip` | Отменить | 40 | `undo` | `change` | — | кнопка с иконкой в шапке листа: последнее своё действие в подготовке | `approved` |
| `podgotovka.podgotovka-vstrechi.more.tooltip` | `tooltip` | Ещё | 40 | — | — | — | кнопка меню в шапке листа | `approved` |
| `podgotovka.podgotovka-vstrechi.prep-remove.action` | `action` | Удалить подготовку | 30 | `remove` | `prep` | — | пункт меню шапки; уведомление держит «Отменить» | `approved` |
| `podgotovka.podgotovka-vstrechi.ready.action` | `action` | Отметить готовой | 30 | `ready` | `prep` | — | главная кнопка листа | `approved` |
| `podgotovka.podgotovka-vstrechi.meeting.section-title` | `section-title` | Встреча | 50 | — | `prep` | части листа подготовки | часть листа | `approved` |
| `podgotovka.podgotovka-vstrechi.open-change.link` | `link` | Открыть правку | 40 | `open` | `change` | — | у части или строки с правкой агента без ответа | `approved` |
| `podgotovka.podgotovka-vstrechi.meeting-edit.action` | `action` | Изменить встречу | 20 | `edit` | `prep` | — | превращает часть в поля на месте | `approved` |
| `podgotovka.podgotovka-vstrechi.meeting-title.label` | `label` | Название встречи | 30 | — | `prep` | — | поле части «Встреча» | `approved` |
| `podgotovka.podgotovka-vstrechi.meeting-title.error` | `error` | Укажите название встречи | 70 | — | `prep` | — | ошибка поля: пусто | `approved` |
| `podgotovka.podgotovka-vstrechi.when.label` | `label` | Когда | 30 | — | `prep` | — | поле части «Встреча» | `approved` |
| `podgotovka.podgotovka-vstrechi.when.hint` | `hint` | День и время словами — так их прочтут приглашённые | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.limit.error` | `error` | Сократите до {max} знаков | 70 | — | — | — | {max} — предел атрибута; общая ошибка полей листа | `approved` |
| `podgotovka.podgotovka-vstrechi.duration.label` | `label` | Сколько минут | 30 | — | `prep` | — | поле части «Встреча» | `approved` |
| `podgotovka.podgotovka-vstrechi.duration.hint` | `hint` | Минуты числом | 90 | — | `prep` | — | подсказка поля длительности | `approved` |
| `podgotovka.podgotovka-vstrechi.format.label` | `label` | Формат | 30 | — | `prep` | — | поле части «Встреча» | `approved` |
| `podgotovka.podgotovka-vstrechi.format-onsite.label` | `label` | Очно | 30 | — | `prep` | формат встречи | вариант формата | `approved` |
| `podgotovka.podgotovka-vstrechi.format-remote.label` | `label` | Удалённо | 30 | — | `prep` | формат встречи | вариант формата | `approved` |
| `podgotovka.podgotovka-vstrechi.facilitator.label` | `label` | Ведущий | 30 | — | `prep` | — | поле части «Встреча» | `approved` |
| `podgotovka.podgotovka-vstrechi.facilitator.hint` | `hint` | Задаёт вопросы и держит ход встречи | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.cartographer.label` | `label` | Картограф | 30 | — | `prep` | — | поле части «Встреча» | `approved` |
| `podgotovka.podgotovka-vstrechi.cartographer.hint` | `hint` | Ставит на карту точки, линии и дорожки | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.done.action` | `action` | Закончить правку | 20 | — | `prep` | — | возвращает часть листа к чтению | `approved` |
| `podgotovka.podgotovka-vstrechi.frame.section-title` | `section-title` | Рамка | 50 | — | `prep` | части листа подготовки | часть листа | `approved` |
| `podgotovka.podgotovka-vstrechi.frame-edit.action` | `action` | Изменить рамку | 20 | `edit` | `prep` | — | превращает часть в поля на месте | `approved` |
| `podgotovka.podgotovka-vstrechi.purpose.label` | `label` | Назначение встречи | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.lead.label` | `label` | Ведущий участник | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.lead.hint` | `hint` | Чья дорожка стоит наверху | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.detail.label` | `label` | Чей опыт подробно | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.detail.hint` | `hint` | Чей опыт на карте подробно, а чей — только стыками | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.depth.label` | `label` | Глубина | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.depth-overview.label` | `label` | Обзор | 30 | — | `prep` | глубина | вариант глубины | `approved` |
| `podgotovka.podgotovka-vstrechi.depth-detailed.label` | `label` | Детальная проработка | 30 | — | `prep` | глубина | вариант глубины | `approved` |
| `podgotovka.podgotovka-vstrechi.modality.label` | `label` | Модальность | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.modality-as-is.label` | `label` | Как есть | 30 | — | `map` | модальность | вариант модальности | `approved` |
| `podgotovka.podgotovka-vstrechi.modality-to-be.label` | `label` | Как будет | 30 | — | `map` | модальность | вариант модальности | `approved` |
| `podgotovka.podgotovka-vstrechi.modality-hybrid.label` | `label` | Гибрид | 30 | — | `map` | модальность | вариант модальности | `approved` |
| `podgotovka.podgotovka-vstrechi.position.label` | `label` | Мыслительная позиция | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.position.hint` | `hint` | Чьими глазами видят процесс | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.system.label` | `label` | Целевая система | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.system.hint` | `hint` | Вся деятельность вокруг процесса, а не одно приложение | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.perspective.label` | `label` | Перспектива | 30 | — | `prep` | — | поле рамки | `approved` |
| `podgotovka.podgotovka-vstrechi.perspective-path.label` | `label` | Путь героя | 30 | — | `prep` | перспектива | вариант перспективы | `approved` |
| `podgotovka.podgotovka-vstrechi.perspective-value.label` | `label` | Конвейер ценности | 30 | — | `prep` | перспектива | вариант перспективы | `approved` |
| `podgotovka.podgotovka-vstrechi.perspective-cycle.label` | `label` | Временной цикл | 30 | — | `prep` | перспектива | вариант перспективы | `approved` |
| `podgotovka.podgotovka-vstrechi.boundary-start.label` | `label` | С чего процесс начинается | 30 | — | `prep` | — | поле границы процесса | `approved` |
| `podgotovka.podgotovka-vstrechi.boundary-end.label` | `label` | Чем процесс кончается | 30 | — | `prep` | — | поле границы процесса | `approved` |
| `podgotovka.podgotovka-vstrechi.business.section-title` | `section-title` | Бизнес и предположения | 50 | — | `prep` | части листа подготовки | часть листа | `approved` |
| `podgotovka.podgotovka-vstrechi.business-edit.action` | `action` | Изменить | 20 | `edit` | `prep` | — | превращает часть «Бизнес и предположения» в поля на месте | `approved` |
| `podgotovka.podgotovka-vstrechi.business-summary.label` | `label` | Что известно о бизнесе | 30 | — | `prep` | — | поле части | `approved` |
| `podgotovka.podgotovka-vstrechi.business-facts.label` | `label` | Факты о бизнесе | 30 | — | `prep` | — | поле части | `approved` |
| `podgotovka.podgotovka-vstrechi.business-facts.hint` | `hint` | Факт на строку — с материалом, из которого он | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.business-gaps.label` | `label` | Чего о бизнесе не известно | 30 | — | `prep` | — | поле части: пробелы о бизнесе до встречи | `approved` |
| `podgotovka.podgotovka-vstrechi.business-gaps.hint` | `hint` | Чего не знают — по одному на строку | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.onion.label` | `label` | Луковица заинтересованных лиц | 30 | — | `prep` | — | поле части | `approved` |
| `podgotovka.podgotovka-vstrechi.onion.hint` | `hint` | Кольцо и кто в нём — строкой | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.hypotheses.label` | `label` | Предположения до встречи | 30 | — | `prep` | — | поле части: что предполагают до встречи и как проверить | `approved` |
| `podgotovka.podgotovka-vstrechi.hypotheses.hint` | `hint` | Предположение и как его проверить — строкой | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.attendees.section-title` | `section-title` | Кто придёт: {count} | 50 | — | `attendee` | части листа подготовки | {count} — сколько приглашённых | `approved` |
| `podgotovka.podgotovka-vstrechi.without-questions.caption` | `caption` | Ещё без вопросов: {names} | 90 | — | `attendee` | — | {names} — приглашённые, у которых нет «Что спросить» | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-edit.action` | `action` | Изменить | 20 | `edit` | `attendee` | — | у строки приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-remove.action` | `action` | Удалить | 20 | `remove` | `attendee` | — | у строки приглашённого; уведомление держит «Отменить» | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-name.label` | `label` | Кто | 30 | — | `attendee` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-role.label` | `label` | Роль в процессе | 30 | — | `attendee` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-role.error` | `error` | Укажите роль в процессе | 70 | — | `attendee` | — | ошибка поля: пусто | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-area.label` | `label` | За какой участок отвечает | 30 | — | `attendee` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-area.error` | `error` | Укажите участок процесса | 70 | — | `attendee` | — | ошибка поля: пусто | `approved` |
| `podgotovka.podgotovka-vstrechi.session-role.label` | `label` | Роль на встрече | 30 | — | `attendee` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.session-role-beneficiary.label` | `label` | Выгодополучатель | 30 | — | `attendee` | роль на встрече | вариант роли на встрече | `approved` |
| `podgotovka.podgotovka-vstrechi.session-role-expert.label` | `label` | Эксперт | 30 | — | `attendee` | роль на встрече | вариант роли на встрече | `approved` |
| `podgotovka.podgotovka-vstrechi.session-role-decider.label` | `label` | Решает, что менять | 30 | — | `attendee` | роль на встрече | роль метода «решающий» — тот, кто решает, что в процессе менять | `approved` |
| `podgotovka.podgotovka-vstrechi.session-role-designer.label` | `label` | Проектировщик | 30 | — | `attendee` | роль на встрече | вариант роли на встрече | `approved` |
| `podgotovka.podgotovka-vstrechi.session-role.hint` | `hint` | Кем он будет на встрече | 90 | — | `attendee` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-lane.label` | `label` | Дорожка | 30 | — | `lane` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-lane.hint` | `hint` | Какую дорожку карты он представляет | 90 | — | `lane` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.stakeholder.label` | `label` | Кто он в бизнесе | 30 | — | `attendee` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.stakeholder.hint` | `hint` | Каким заинтересованным лицом его видит стратегия заказчика | 90 | — | `attendee` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.ask.label` | `label` | Что спросить | 30 | — | `attendee` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.ask.hint` | `hint` | Вопрос на строку | 90 | — | `attendee` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.dig.label` | `label` | Куда копать | 30 | — | `attendee` | — | поле приглашённого | `approved` |
| `podgotovka.podgotovka-vstrechi.dig.hint` | `hint` | Направление на строку | 90 | — | `attendee` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.attendee-add.action` | `action` | Добавить приглашённого | 30 | `add` | `attendee` | — | под списком приглашённых | `approved` |
| `podgotovka.podgotovka-vstrechi.agenda.section-title` | `section-title` | Ход встречи | 50 | — | `prep` | части листа подготовки | часть листа | `approved` |
| `podgotovka.podgotovka-vstrechi.agenda-edit.action` | `action` | Изменить ход встречи | 30 | `edit` | `prep` | — | превращает часть в поля на месте | `approved` |
| `podgotovka.podgotovka-vstrechi.item-remove.tooltip` | `tooltip` | Удалить из списка | 40 | `remove` | `prep` | — | кнопка с иконкой у пункта | `approved` |
| `podgotovka.podgotovka-vstrechi.agenda-add.action` | `action` | Добавить в ход встречи | 30 | `add` | `prep` | — | под пунктами хода встречи: о чём, сколько минут и зачем | `approved` |
| `podgotovka.podgotovka-vstrechi.questions.section-title` | `section-title` | Вопросы: {count} | 50 | — | `question` | части листа подготовки | {count} — сколько вопросов | `approved` |
| `podgotovka.podgotovka-vstrechi.question-group-edit.action` | `action` | Изменить участок | 20 | `edit` | `question` | — | превращает участок вопросов в поля на месте | `approved` |
| `podgotovka.podgotovka-vstrechi.question.label` | `label` | Вопрос | 30 | — | `question` | — | поле вопроса | `approved` |
| `podgotovka.podgotovka-vstrechi.question.error` | `error` | Введите вопрос | 70 | — | `question` | — | ошибка поля: пусто | `approved` |
| `podgotovka.podgotovka-vstrechi.probes.label` | `label` | Уточнения | 30 | — | `question` | — | поле вопроса | `approved` |
| `podgotovka.podgotovka-vstrechi.probes.hint` | `hint` | Уточнение на строку | 90 | — | `question` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.why.label` | `label` | Что даст ответ | 30 | — | `question` | — | поле вопроса | `approved` |
| `podgotovka.podgotovka-vstrechi.fills.label` | `label` | Что закроет на карте | 30 | — | `question` | — | поле вопроса: части карты из списка | `approved` |
| `podgotovka.podgotovka-vstrechi.question-remove.action` | `action` | Удалить вопрос | 20 | `remove` | `question` | — | у вопроса; уведомление держит «Отменить» | `approved` |
| `podgotovka.podgotovka-vstrechi.group-title.label` | `label` | Участок процесса | 30 | — | `question` | — | поле участка вопросов | `approved` |
| `podgotovka.podgotovka-vstrechi.group-title.error` | `error` | Назовите участок процесса | 70 | — | `question` | — | ошибка поля: пусто | `approved` |
| `podgotovka.podgotovka-vstrechi.group-for.label` | `label` | Кому вопросы | 30 | — | `question` | — | поле участка: приглашённые этой подготовки | `approved` |
| `podgotovka.podgotovka-vstrechi.question-add.action` | `action` | Добавить вопрос | 20 | `add` | `question` | — | в участке вопросов | `approved` |
| `podgotovka.podgotovka-vstrechi.group-add.action` | `action` | Добавить участок | 20 | `add` | `question` | — | под участками вопросов | `approved` |
| `podgotovka.podgotovka-vstrechi.bring.section-title` | `section-title` | Что попросить принести | 50 | — | `material` | части листа подготовки | часть листа | `approved` |
| `podgotovka.podgotovka-vstrechi.bring-edit.action` | `action` | Изменить список | 20 | `edit` | `prep` | — | превращает часть в поля на месте | `approved` |
| `podgotovka.podgotovka-vstrechi.bring-add.action` | `action` | Добавить в список | 20 | `add` | `prep` | — | под пунктами того, что принести | `approved` |
| `podgotovka.podgotovka-vstrechi.talk-memo.section-title` | `section-title` | Разговор и памятка | 50 | — | `prep` | части листа подготовки | часть листа | `approved` |
| `podgotovka.podgotovka-vstrechi.talk-memo-edit.action` | `action` | Изменить | 20 | `edit` | `prep` | — | превращает часть «Разговор и памятка» в поля на месте | `approved` |
| `podgotovka.podgotovka-vstrechi.talk.label` | `label` | Как пройдёт разговор | 30 | — | `prep` | — | поле части: текст для приглашённых | `approved` |
| `podgotovka.podgotovka-vstrechi.talk.hint` | `hint` | Без своего текста выгрузка приглашённым возьмёт стандартный абзац метода | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.podgotovka-vstrechi.memo.label` | `label` | Памятка ведущему | 30 | — | `prep` | — | поле части | `approved` |
| `podgotovka.podgotovka-vstrechi.memo.hint` | `hint` | Что напомнить ведущему — по одному на строку | 90 | — | `prep` | — | подсказка поля | `approved` |
| `podgotovka.vygruzki-podgotovki.title.section-title` | `section-title` | Выгрузки к встрече | 50 | — | `export` | — | заголовок колонки выгрузок | `approved` |
| `podgotovka.vygruzki-podgotovki.not-ready.caption` | `caption` | Подготовка в работе: выгрузка возьмёт её как есть | 90 | `export` | `prep` | — | над кнопками, пока подготовку не отметили готовой | `approved` |
| `podgotovka.vygruzki-podgotovki.host.action` | `action` | Выгрузить ведущему | 30 | `export` | `prep` | выгрузки подготовки | кнопка выгрузки ведущему | `approved` |
| `podgotovka.vygruzki-podgotovki.host.caption` | `caption` | Рамка, люди, ход по минутам, вопросы с подсказками, что проверить, памятка и заготовка карты | 120 | — | `export` | — | что в выгрузке ведущему | `approved` |
| `podgotovka.vygruzki-podgotovki.last-export.label` | `label` | Последняя выгрузка | 30 | `export` | `prep` | — | постоянное место готовой выгрузки: ссылка на файл | `approved` |
| `podgotovka.vygruzki-podgotovki.attendees.action` | `action` | Выгрузить приглашённым | 30 | `export` | `prep` | выгрузки подготовки | кнопка выгрузки приглашённым | `approved` |
| `podgotovka.vygruzki-podgotovki.attendees.caption` | `caption` | Зачем встреча, кто за что отвечает, ход встречи, что подготовить и принести | 120 | — | `export` | — | что в выгрузке приглашённым | `approved` |
| `podgotovka.vygruzki-podgotovki.both.action` | `action` | Выгрузить обе | 20 | `export` | `prep` | выгрузки подготовки | собирает обе выгрузки одним заходом | `approved` |
| `obuchenie.obuchenie-i-baza.loading.title` | `title` | Обучение методу | 50 | — | `hint` | — | заголовок, пока обучение открывается: на него ставят фокус | `approved` |
| `obuchenie.obuchenie-i-baza.loading-initial.status` | `status` | Обучение открывается | 40 | `open` | `hint` | — | первый показ обучения | `approved` |
| `obuchenie.obuchenie-i-baza.loading-refresh.status` | `status` | Обучение обновляется | 40 | — | `hint` | — | повторный запрос: обучение остаётся видимым | `approved` |
| `obuchenie.obuchenie-i-baza.error-load.inline-message` | `inline-message` | Кабинет не открыл обучение: {reason} | 100 | `open` | `hint` | — | {reason} — причина словами, от сервера | `approved` |
| `obuchenie.obuchenie-i-baza.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: обучение не открылось | `approved` |
| `obuchenie.obuchenie-i-baza.test-map-failed.inline-message` | `inline-message` | Кабинет не открыл тестовую карту: {reason}. Обучение доступно и без неё | 120 | `open` | `map` | — | {reason} — причина словами; аналитик остаётся в обучении | `approved` |
| `obuchenie.obuchenie-i-baza.test-map-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: тестовая карта не открылась | `approved` |
| `obuchenie.obuchenie-metodu.title.title` | `title` | Обучение методу | 50 | — | `hint` | — | заголовок раздела | `approved` |
| `obuchenie.obuchenie-metodu.test-map.action` | `action` | Открыть тестовую карту | 30 | `open` | `map` | — | главная кнопка раздела, открывает карту на холсте | `approved` |
| `obuchenie.obuchenie-metodu.course.section-title` | `section-title` | Короткое обучение | 50 | — | `hint` | — | список уроков | `approved` |
| `obuchenie.obuchenie-metodu.course-progress.caption` | `caption` | Пройдено {done} из {total} | 70 | — | `hint` | — | {done} — сколько уроков пройдено, {total} — сколько всего | `approved` |
| `obuchenie.obuchenie-metodu.lesson-done.badge` | `badge` | Пройден | 16 | — | `hint` | — | отметка у пройденного урока | `approved` |
| `obuchenie.obuchenie-metodu.articles.section-title` | `section-title` | Статьи о методе | 50 | — | `hint` | — | список статей базы знаний | `approved` |
| `obuchenie.obuchenie-metodu.next.link` | `link` | Дальше | 40 | — | `hint` | — | к следующему уроку; урок с неё — пройден | `approved` |
