# texts

Тексты интерфейса кабинета (форма — `docs/projects/_template/screens/_template/texts.md`). Черновик: профиля голоса
продукта нет, поэтому строки держатся принципов опыта vision, глоссария, словаря действий, схем метода и норм
ux 07/02. Кабинет обращается на «вы», говорит коротко и без кодов. Глагол действия и имя объекта берутся из словаря и
глоссария. Где предела длины нет в ux 07/05 §4.6, он — решение сессии, пока не известны ширины компонентов
дизайн-системы.

| key | role | text | maxlen | action | object | group | context | status |
|---|---|---|---|---|---|---|---|---|
| `app.ne-najdeno.title.title` | `title` | Страница не найдена | 50 | — | — | — | заголовок служебного экрана: такого адреса в кабинете нет | `assumed` |
| `app.ne-najdeno.body.body` | `body` | Возможно, в адресе опечатка или страницы больше нет | 100 | — | — | — | пояснение служебного экрана | `assumed` |
| `app.ne-najdeno.to-projects.link` | `link` | К проектам заказчиков | 40 | — | `project` | — | выход со служебного экрана на стартовый | `assumed` |
| `app.shell.product.link` | `link` | XPM-app | 40 | — | — | — | имя продукта на верхней панели, ведёт на стартовый экран | `assumed` |
| `app.shell.help.tooltip` | `tooltip` | Помощь | 40 | — | — | — | кнопка с иконкой на верхней панели, открывает подсказку | `assumed` |
| `app.shell.help.section-title` | `section-title` | Подсказка метода | 50 | — | — | — | заголовок поповера помощи, под ним — текст из скилла метода | `assumed` |
| `app.shell.help-learning.link` | `link` | Обучение методу | 40 | — | — | — | ссылка в поповере помощи, ведёт в «Обучение» | `assumed` |
| `app.shell.account.tooltip` | `tooltip` | Меню учётной записи | 40 | — | — | — | кнопка с иконкой на верхней панели, в меню — выход | `assumed` |
| `app.shell.logout.action` | `action` | Выйти | 20 | — | — | — | единственный пункт меню учётной записи | `assumed` |
| `app.shell.service-unavailable.banner` | `banner` | Кабинет не отвечает. Проверьте, что он запущен, или попросите агента запустить его | 110 | — | — | — | баннер под верхней панелью: бэкенд кабинета не отвечает; кабинет поднимает агент | `assumed` |
| `app.shell.connection-lost.banner` | `banner` | Нет связи с кабинетом. Начатые правки хранятся в браузере и отправятся, когда связь вернётся | 110 | — | — | — | баннер под верхней панелью на всех экранах | `assumed` |
| `app.shell.session-expiry.confirm-title` | `confirm-title` | Продлить сеанс? | 50 | — | — | — | заголовок окна до окончания сеанса | `assumed` |
| `app.shell.session-expiry.confirm-body` | `confirm-body` | Через {time} понадобится войти снова, начатые правки сохранятся | 90 | — | — | — | {time} — сколько осталось до выхода, например «20 секунд»; текст окна до окончания сеанса | `assumed` |
| `app.shell.session-expiry.action` | `action` | Продлить сеанс | 20 | — | — | — | кнопка окна до окончания сеанса; продлевать можно сколько угодно раз | `assumed` |
| `proekty.proekty-zakazchikov.title.title` | `title` | Проекты заказчиков | 50 | — | `project` | — | заголовок стартового экрана | `assumed` |
| `proekty.proekty-zakazchikov.connect.action` | `action` | Подключить стратегию | 20 | `add` | `project` | — | главная кнопка стартового экрана: подключённая стратегия заказчика и есть проект | `assumed` |
| `proekty.proekty-zakazchikov.active.tab` | `tab` | В работе | 20 | — | `project` | вкладки проектов | вкладка списка проектов; «в работе» — статус проекта | `assumed` |
| `proekty.proekty-zakazchikov.archived.tab` | `tab` | В архиве | 20 | — | `project` | вкладки проектов | вкладка списка проектов; «в архиве» — статус проекта | `assumed` |
| `proekty.proekty-zakazchikov.connect-dialog.title` | `title` | Подключить стратегию | 50 | `add` | `project` | — | заголовок окна — тот же, что на кнопке, которая его открыла | `assumed` |
| `proekty.proekty-zakazchikov.path.label` | `label` | Путь к стратегии | 30 | — | — | — | поле окна подключения | `assumed` |
| `proekty.proekty-zakazchikov.path.hint` | `hint` | Где стратегия заказчика лежит на этом устройстве | 90 | — | — | — | подсказка поля пути | `assumed` |
| `proekty.proekty-zakazchikov.path.error` | `error` | Проверьте путь: стратегии по нему нет | 70 | — | — | — | ошибка поля пути | `assumed` |
| `proekty.proekty-zakazchikov.name.label` | `label` | Название проекта | 30 | — | `project` | — | поле окна подключения | `assumed` |
| `proekty.proekty-zakazchikov.name.hint` | `hint` | Обычно это имя заказчика | 90 | — | `project` | — | подсказка поля названия | `assumed` |
| `proekty.proekty-zakazchikov.name.error` | `error` | Нужно название, которого ещё нет у других проектов | 70 | — | `project` | — | ошибка поля названия: пусто или повторяет другое | `assumed` |
| `proekty.proekty-zakazchikov.cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно подключения без изменений | `assumed` |
| `proekty.proekty-zakazchikov.connect-submit.action` | `action` | Подключить | 20 | `add` | `project` | — | кнопка окна подключения | `assumed` |
| `proekty.vse-proekty.loading-initial.status` | `status` | Открываем проекты | 40 | — | `project` | — | первый показ списка проектов | `assumed` |
| `proekty.vse-proekty.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | — | — | повторный запрос: список проектов остаётся видимым | `assumed` |
| `proekty.vse-proekty.error-load.inline-message` | `inline-message` | Список проектов не открылся: {reason} | 100 | — | `project` | — | {reason} — причина словами, от сервера | `assumed` |
| `proekty.vse-proekty.reopen.action` | `action` | Открыть снова | 20 | `open` | — | — | повторяет открытие списка проектов | `assumed` |
| `proekty.vse-proekty.empty-first-run.empty` | `empty` | Здесь появятся проекты заказчиков. Чтобы завести первый, подключите стратегию заказчика | 120 | — | `project` | — | первый вход: указывает на кнопку «Подключить стратегию» в шапке | `assumed` |
| `proekty.vse-proekty.to-learning.link` | `link` | Обучение и тестовая карта | 40 | — | `map` | — | путь новичка из пустого списка проектов | `assumed` |
| `proekty.vse-proekty.no-active.empty` | `empty` | Все проекты в архиве | 120 | — | `project` | — | вкладка «В работе» пуста, а в архиве проекты есть | `assumed` |
| `proekty.vse-proekty.show-archived.action` | `action` | Проекты в архиве | 20 | — | `project` | — | открывает вкладку «В архиве» | `assumed` |
| `proekty.vse-proekty.no-archived.empty` | `empty` | В архиве проектов нет | 120 | — | `project` | — | вкладка «В архиве» пуста, а проекты в работе есть | `assumed` |
| `proekty.vse-proekty.show-active.action` | `action` | Проекты в работе | 20 | — | `project` | — | открывает вкладку «В работе» | `assumed` |
| `proekty.vse-proekty.overflow-many.status` | `status` | Показано {shown} из {total} | 40 | — | `project` | — | {shown} — сколько проектов на странице, {total} — сколько их всего на вкладке | `assumed` |
| `proekty.karty-proekta.all-projects.link` | `link` | Все проекты | 40 | — | `project` | — | возврат к списку проектов | `assumed` |
| `proekty.karty-proekta.title.title` | `title` | Карты проекта «{project}» | 80 | — | `map` | — | {project} — название проекта | `assumed` |
| `proekty.karty-proekta.add.action` | `action` | Добавить карту | 20 | `add` | `map` | — | главная кнопка экрана, открывает окно новой карты | `assumed` |
| `proekty.karty-proekta.active.tab` | `tab` | В работе | 20 | — | `map` | вкладки карт | вкладка списка карт | `assumed` |
| `proekty.karty-proekta.archived.tab` | `tab` | В архиве | 20 | — | `map` | вкладки карт | вкладка списка карт: удалённые карты, их можно вернуть | `assumed` |
| `proekty.karty-proekta.prep.link` | `link` | Подготовка к встрече | 40 | — | `prep` | — | ссылка у карты, ведёт к её подготовке | `assumed` |
| `proekty.karty-proekta.no-prep.caption` | `caption` | Подготовки ещё нет: её собирает агент | 70 | — | `prep` | — | стоит у карты вместо ссылки на подготовку | `assumed` |
| `proekty.karty-proekta.more.tooltip` | `tooltip` | Действия с картой «{map}» | 110 | — | `map` | — | {map} — название процесса; кнопка меню карты | `assumed` |
| `proekty.karty-proekta.remove.action` | `action` | Удалить карту | 20 | `remove-map` | `map` | меню карты | пункт меню карты в работе, открывает подтверждение | `assumed` |
| `proekty.karty-proekta.restore.action` | `action` | Вернуть из архива | 20 | — | `map` | меню карты | пункт меню карты в архиве; действия в словаре продукта пока нет | `assumed` |
| `proekty.karty-proekta.add-dialog.title` | `title` | Добавить карту | 50 | `add` | `map` | — | заголовок окна — тот же, что на кнопке, которая его открыла | `assumed` |
| `proekty.karty-proekta.map-name.label` | `label` | Название процесса | 30 | — | `map` | — | поле окна новой карты | `assumed` |
| `proekty.karty-proekta.map-name.error` | `error` | Нужно название процесса | 70 | — | `map` | — | ошибка поля: пусто | `assumed` |
| `proekty.karty-proekta.purpose.label` | `label` | Цель картирования | 30 | — | `map` | — | поле окна новой карты | `assumed` |
| `proekty.karty-proekta.purpose.hint` | `hint` | Необязательно: зачем нужна карта | 90 | — | `map` | — | подсказка поля цели | `assumed` |
| `proekty.karty-proekta.purpose.error` | `error` | Не больше {max} знаков | 70 | — | — | — | {max} — предел атрибута «Цель картирования» | `assumed` |
| `proekty.karty-proekta.boundary.label` | `label` | Граница | 30 | — | `map` | — | поле окна новой карты; атрибута границы в глоссарии пока нет | `assumed` |
| `proekty.karty-proekta.boundary.hint` | `hint` | Необязательно: с чего процесс начинается и чем кончается | 90 | — | `map` | — | подсказка поля границы | `assumed` |
| `proekty.karty-proekta.modality.label` | `label` | Модальность | 30 | — | `map` | — | группа переключателей окна новой карты: как есть, как будет, гибрид | `assumed` |
| `proekty.karty-proekta.modality.error` | `error` | Выберите модальность | 70 | — | `map` | — | ошибка: модальность не выбрана | `assumed` |
| `proekty.karty-proekta.relation.label` | `label` | Пара или точка | 30 | — | `map` | — | поле окна новой карты: с чем её связать | `assumed` |
| `proekty.karty-proekta.relation.hint` | `hint` | Необязательно: карта другой модальности или точка, которую раскроет эта карта | 90 | — | `map` | — | подсказка поля «Пара или точка» | `assumed` |
| `proekty.karty-proekta.cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает окно новой карты без изменений | `assumed` |
| `proekty.karty-proekta.add-submit.action` | `action` | Добавить | 20 | `add` | `map` | — | кнопка окна новой карты | `assumed` |
| `proekty.karty-proekta.remove-confirm.confirm-title` | `confirm-title` | Удалить карту «{map}»? | 110 | `remove-map` | `map` | — | {map} — название процесса; окно подтверждения | `assumed` |
| `proekty.karty-proekta.remove-confirm.confirm-body` | `confirm-body` | Карта и подготовки её встреч уйдут в архив проекта | 90 | — | `map` | — | первый абзац подтверждения: что случится | `assumed` |
| `proekty.karty-proekta.remove-restore.confirm-body` | `confirm-body` | Вернуть можно из архива | 90 | — | `map` | — | второй абзац подтверждения: как вернуть | `assumed` |
| `proekty.karty-proekta.remove-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает подтверждение, карта остаётся | `assumed` |
| `proekty.karty-proekta.remove-submit.action` | `action` | Удалить карту | 20 | `remove-map` | `map` | — | кнопка подтверждения | `assumed` |
| `proekty.karty-v-proekte.loading-initial.status` | `status` | Открываем карты | 40 | — | `map` | — | первый показ списка карт проекта | `assumed` |
| `proekty.karty-v-proekte.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | — | — | повторный запрос: список карт остаётся видимым | `assumed` |
| `proekty.karty-v-proekte.error-load.inline-message` | `inline-message` | Список карт не открылся: {reason} | 100 | — | `map` | — | {reason} — причина словами, от сервера | `assumed` |
| `proekty.karty-v-proekte.reopen.action` | `action` | Открыть снова | 20 | `open` | — | — | повторяет открытие списка карт | `assumed` |
| `proekty.karty-v-proekte.not-found.title` | `title` | Проект не найден | 50 | — | `project` | — | заголовок: проекта по этому адресу нет | `assumed` |
| `proekty.karty-v-proekte.not-found.body` | `body` | Возможно, в адресе опечатка или проект не подключён на этом устройстве | 100 | — | `project` | — | пояснение: проекта по этому адресу нет | `assumed` |
| `proekty.karty-v-proekte.not-found-to-projects.link` | `link` | К проектам заказчиков | 40 | — | `project` | — | выход к списку проектов | `assumed` |
| `proekty.karty-v-proekte.empty-first-run.empty` | `empty` | Здесь появятся карты процессов. Попросите агента завести первую или нажмите «Добавить карту» | 120 | — | `map` | — | в проекте ещё нет карт; основной путь — через агента | `assumed` |
| `proekty.karty-v-proekte.no-active.empty` | `empty` | Все карты в архиве | 120 | — | `map` | — | вкладка «В работе» пуста, а в архиве карты есть | `assumed` |
| `proekty.karty-v-proekte.show-archived.action` | `action` | Карты в архиве | 20 | — | `map` | — | открывает вкладку «В архиве» | `assumed` |
| `proekty.karty-v-proekte.no-archived.empty` | `empty` | В архиве карт нет | 120 | — | `map` | — | вкладка «В архиве» пуста, а карты в работе есть | `assumed` |
| `proekty.karty-v-proekte.show-active.action` | `action` | Карты в работе | 20 | — | `map` | — | открывает вкладку «В работе» | `assumed` |
| `proekty.karty-v-proekte.overflow-many.status` | `status` | Показано {shown} из {total} | 40 | — | `map` | — | {shown} — сколько карт на странице, {total} — сколько их всего на вкладке | `assumed` |
| `karta.karta-processa.title.title` | `title` | Карта «{map}» | 100 | — | `map` | — | {map} — название процесса; заголовок экранов полотна | `assumed` |
| `karta.karta-processa.changes.link` | `link` | Неподтверждённые правки: {count} | 40 | — | `change` | — | {count} — сколько правок ждёт решения; ссылка в шапке карты | `assumed` |
| `karta.karta-processa.version.link` | `link` | Версия и выгрузка | 40 | — | `map` | — | ссылка в шапке карты на лист версии | `assumed` |
| `karta.karta-processa.open-comments.section-title` | `section-title` | Открытые комментарии: {count} | 50 | — | `comment` | — | {count} — сколько открытых веток на карте; раскрывает список | `assumed` |
| `karta.dvizhenie-po-karte.overview.tab` | `tab` | Общий вид | 20 | — | `map` | уровень подробностей | уровень подробностей: дорожки, точки и линии | `assumed` |
| `karta.dvizhenie-po-karte.details.tab` | `tab` | Подробности | 20 | — | `map` | уровень подробностей | уровень подробностей: ещё подписи и блоки под точками | `assumed` |
| `karta.dvizhenie-po-karte.zoom-out.tooltip` | `tooltip` | Отдалить | 40 | `navigate` | `map` | — | кнопка с иконкой: масштаб на шаг меньше | `assumed` |
| `karta.dvizhenie-po-karte.zoom-in.tooltip` | `tooltip` | Приблизить | 40 | `navigate` | `map` | — | кнопка с иконкой: масштаб на шаг больше | `assumed` |
| `karta.dvizhenie-po-karte.scale.status` | `status` | {scale} % | 12 | — | `map` | — | {scale} — масштаб полотна, целое число; перед знаком % — неразрывный пробел | `assumed` |
| `karta.dvizhenie-po-karte.whole-map.action` | `action` | Вся карта | 20 | `navigate` | `map` | — | вписывает карту в окно | `assumed` |
| `karta.dvizhenie-po-karte.to-point.label` | `label` | К точке | 30 | — | `point` | — | поле: номер точки, к которой перейти | `assumed` |
| `karta.dvizhenie-po-karte.to-point.action` | `action` | Перейти | 20 | `navigate` | `point` | — | кнопка рядом с полем «К точке» | `assumed` |
| `karta.dvizhenie-po-karte.to-point.error` | `error` | Точки {number} на карте нет | 70 | — | `point` | — | {number} — введённый номер; вид карты не изменился | `assumed` |
| `karta.dvizhenie-po-karte.blocks-in-details.hint` | `hint` | Блоки под точками видны в подробностях | 90 | — | `point` | — | подсказка на общем виде карты | `assumed` |
| `karta.pravka-karty.add.action` | `action` | Добавить | 20 | `add` | `map` | — | главная кнопка экрана, открывает меню видов элемента | `assumed` |
| `karta.pravka-karty.add-lane.action` | `action` | Дорожка | 20 | `add` | `lane` | меню «Добавить» | пункт меню «Добавить»: участник процесса | `assumed` |
| `karta.pravka-karty.add-point.action` | `action` | Точка | 20 | `add` | `point` | меню «Добавить» | пункт меню «Добавить»: ключевая точка | `assumed` |
| `karta.pravka-karty.add-trigger.action` | `action` | Триггер | 20 | `add` | `trigger` | меню «Добавить» | пункт меню «Добавить»: вопрос и ветки по ответам | `assumed` |
| `karta.pravka-karty.add-event.action` | `action` | Событие | 20 | `add` | `event` | меню «Добавить» | пункт меню «Добавить»: мгновенное изменение | `assumed` |
| `karta.pravka-karty.add-barrier.action` | `action` | Барьер | 20 | `add` | `barrier` | меню «Добавить» | пункт меню «Добавить»: к выбранной точке | `assumed` |
| `karta.pravka-karty.add-stage.action` | `action` | Этап | 20 | `add` | `stage` | меню «Добавить» | пункт меню «Добавить»: начинается с выбранной точки | `assumed` |
| `karta.pravka-karty.add-zone.action` | `action` | Серая зона | 20 | `add` | `zone` | меню «Добавить» | пункт меню «Добавить»: на выбранном участке; вид «белое пятно» — в свойствах | `assumed` |
| `karta.pravka-karty.connect.tooltip` | `tooltip` | Соединить | 40 | `connect` | `point` | — | кнопка с иконкой: соединить выбранный элемент с другим линией | `assumed` |
| `karta.pravka-karty.move.tooltip` | `tooltip` | Перенести | 40 | `move` | `point` | — | кнопка с иконкой: на другую дорожку или в другой столбец | `assumed` |
| `karta.pravka-karty.remove.tooltip` | `tooltip` | Удалить | 40 | `remove` | `point` | — | кнопка с иконкой: выбранный элемент вместе с его линиями | `assumed` |
| `karta.pravka-karty.undo.tooltip` | `tooltip` | Отменить правку | 40 | — | `map` | — | кнопка с иконкой: отменяет последнюю правку | `assumed` |
| `karta.pravka-karty.point-name.label` | `label` | Имя точки | 30 | — | `point` | — | поле у знака | `assumed` |
| `karta.pravka-karty.point-name.error` | `error` | Нужно имя точки | 70 | — | `point` | — | ошибка поля: пусто, на знаке остаётся сохранённое имя | `assumed` |
| `karta.pravka-karty.lane-name.label` | `label` | Роль | 30 | — | `lane` | — | поле у заголовка дорожки: роль, а не должность и не имя | `assumed` |
| `karta.pravka-karty.lane-name.error` | `error` | Укажите роль | 70 | — | `lane` | — | ошибка поля: пусто | `assumed` |
| `karta.pravka-karty.lane-kind.label` | `label` | Актор или агент | 30 | — | `lane` | — | группа переключателей у имени дорожки | `assumed` |
| `karta.pravka-karty.lane-kind.error` | `error` | Выберите: актор или агент | 70 | — | `lane` | — | ошибка: у новой дорожки вид не выбран | `assumed` |
| `karta.pravka-karty.event-name.label` | `label` | Что произошло | 30 | — | `event` | — | поле у знака события | `assumed` |
| `karta.pravka-karty.event-name.error` | `error` | Укажите, что произошло | 70 | — | `event` | — | ошибка поля: пусто | `assumed` |
| `karta.pravka-karty.event-role.label` | `label` | Назначение | 30 | — | `event` | — | выбор у имени события: старт, веха, управляющее, зарубка или внешний сигнал | `assumed` |
| `karta.pravka-karty.event-role.error` | `error` | Выберите назначение события | 70 | — | `event` | — | ошибка: у нового события назначение не выбрано | `assumed` |
| `karta.pravka-karty.barrier-text.label` | `label` | Что мешает | 30 | — | `barrier` | — | поле у знака барьера | `assumed` |
| `karta.pravka-karty.barrier-text.error` | `error` | Укажите, что мешает | 70 | — | `barrier` | — | ошибка поля: пусто | `assumed` |
| `karta.pravka-karty.zone-note.label` | `label` | Что неясно | 30 | — | `zone` | — | поле у серой зоны | `assumed` |
| `karta.pravka-karty.zone-note.error` | `error` | Укажите, что неясно | 70 | — | `zone` | — | ошибка поля: пусто | `assumed` |
| `karta.pravka-karty.zone-span.label` | `label` | Участок | 30 | — | `zone` | — | поле у серой зоны: от какой до какой точки | `assumed` |
| `karta.pravka-karty.zone-span.hint` | `hint` | Номера первой и последней точки через тире | 90 | — | `zone` | — | подсказка поля «Участок» | `assumed` |
| `karta.pravka-karty.zone-span.error` | `error` | Проверьте номера: обе точки есть на карте, первая не правее последней | 80 | — | `zone` | — | ошибка поля «Участок» | `assumed` |
| `karta.pravka-karty.properties.tooltip` | `tooltip` | Свойства элемента | 40 | — | — | — | кнопка с иконкой у знака, открывает поповер | `assumed` |
| `karta.pravka-karty.point-properties.section-title` | `section-title` | Свойства точки | 50 | — | `point` | — | заголовок поповера свойств | `assumed` |
| `karta.pravka-karty.point-lane.label` | `label` | Дорожка | 30 | — | `lane` | — | поле в свойствах точки | `assumed` |
| `karta.pravka-karty.point-lane.error` | `error` | Выберите дорожку этой карты | 70 | — | `lane` | — | ошибка поля «Дорожка» | `assumed` |
| `karta.pravka-karty.point-control.label` | `label` | Вне контроля | 30 | — | `point` | признаки точки | переключатель в свойствах точки | `assumed` |
| `karta.pravka-karty.point-optional.label` | `label` | Опциональная | 30 | — | `point` | признаки точки | переключатель в свойствах точки | `assumed` |
| `karta.pravka-karty.lane-properties.section-title` | `section-title` | Свойства дорожки | 50 | — | `lane` | — | заголовок поповера свойств | `assumed` |
| `karta.pravka-karty.lane-form.label` | `label` | Человек или машина | 30 | — | `lane` | — | группа переключателей в свойствах дорожки | `assumed` |
| `karta.pravka-karty.lane-external.label` | `label` | Внешний участник | 30 | — | `lane` | — | переключатель в свойствах дорожки | `assumed` |
| `karta.pravka-karty.link-properties.section-title` | `section-title` | Свойства линии | 50 | — | `link` | — | заголовок поповера свойств | `assumed` |
| `karta.pravka-karty.link-type.label` | `label` | Вид линии | 30 | — | `link` | — | группа переключателей: линия тока или взаимодействие | `assumed` |
| `karta.pravka-karty.link-type.error` | `error` | Взаимодействие бывает только между точками разных дорожек | 70 | — | `link` | — | ошибка группы «Вид линии» | `assumed` |
| `karta.pravka-karty.link-label.label` | `label` | Подпись | 30 | — | `link` | — | поле в свойствах линии | `assumed` |
| `karta.pravka-karty.link-label.error` | `error` | Не больше {max} знаков | 70 | — | — | — | {max} — предел атрибута «Подпись» линии | `assumed` |
| `karta.pravka-karty.link-gap.label` | `label` | С разрывом | 30 | — | `link` | — | переключатель в свойствах линии | `assumed` |
| `karta.pravka-karty.zone-properties.section-title` | `section-title` | Свойства серой зоны | 50 | — | `zone` | — | заголовок поповера свойств | `assumed` |
| `karta.pravka-karty.zone-kind.label` | `label` | Вид | 30 | — | `zone` | — | группа переключателей: серая зона или белое пятно | `assumed` |
| `karta.pravka-karty.sign-menu.tooltip` | `tooltip` | Ещё | 40 | — | — | — | кнопка с иконкой у выбранного знака, открывает меню действий | `assumed` |
| `karta.pravka-karty.sign-edit.action` | `action` | Изменить | 20 | `edit` | `point` | меню знака | пункт меню знака | `assumed` |
| `karta.pravka-karty.sign-connect.action` | `action` | Соединить | 20 | `connect` | `point` | меню знака | пункт меню знака | `assumed` |
| `karta.pravka-karty.sign-move.action` | `action` | Перенести | 20 | `move` | `point` | меню знака | пункт меню знака | `assumed` |
| `karta.pravka-karty.lane-up.action` | `action` | Перенести выше | 20 | `move` | `lane` | меню знака | пункт меню дорожки | `assumed` |
| `karta.pravka-karty.lane-down.action` | `action` | Перенести ниже | 20 | `move` | `lane` | меню знака | пункт меню дорожки | `assumed` |
| `karta.pravka-karty.sign-comment.action` | `action` | Прокомментировать | 20 | `comment` | `point` | меню знака | пункт меню знака | `assumed` |
| `karta.pravka-karty.sign-remove.action` | `action` | Удалить | 20 | `remove` | `point` | меню знака | последний пункт меню знака, за разделителем | `assumed` |
| `karta.stolknovenie-pravok.title.section-title` | `section-title` | Две правки одного элемента | 50 | — | `change` | — | заголовок выбора между своей правкой и правкой агента | `assumed` |
| `karta.stolknovenie-pravok.choice.label` | `label` | Какую правку оставить | 30 | — | `change` | — | подпись группы из двух вариантов | `assumed` |
| `karta.stolknovenie-pravok.mine.label` | `label` | Ваша правка | 30 | — | `change` | варианты столкновения | вариант, под ним — содержание своей правки | `assumed` |
| `karta.stolknovenie-pravok.agent.label` | `label` | Правка агента | 30 | — | `change` | варианты столкновения | вариант, под ним — содержание правки агента | `assumed` |
| `karta.stolknovenie-pravok.choice.error` | `error` | Выберите одну из правок | 70 | — | `change` | — | ошибка: ничего не выбрано | `assumed` |
| `karta.stolknovenie-pravok.confirm.action` | `action` | Подтвердить выбранную | 30 | `confirm` | `change` | — | оставляет выбранную правку | `assumed` |
| `karta.nakhodki-i-probely.title.section-title` | `section-title` | Находки и серые зоны | 50 | — | `finding` | — | заголовок панели у края карты | `assumed` |
| `karta.nakhodki-i-probely.next-zone.action` | `action` | К следующей зоне | 20 | `navigate` | `zone` | — | вид карты переходит к следующей серой зоне или белому пятну | `assumed` |
| `karta.nakhodki-i-probely.findings.section-title` | `section-title` | Находки: {count} | 50 | — | `finding` | — | {count} — сколько находок проверки на карте; раскрывает список | `assumed` |
| `karta.nakhodki-i-probely.zones.section-title` | `section-title` | Серые зоны: {count} | 50 | — | `zone` | — | {count} — серые зоны и белые пятна вместе; раскрывает список | `assumed` |
| `karta.nakhodki-i-probely.loading-initial.status` | `status` | Проверяем карту | 40 | — | `finding` | — | панель ждёт находок проверки, карта уже работает | `assumed` |
| `karta.nakhodki-i-probely.error-load.inline-message` | `inline-message` | Находок не видно: {reason}. Сама карта работает | 100 | — | `finding` | — | {reason} — причина словами: проверка не ответила | `assumed` |
| `karta.nakhodki-i-probely.retry.action` | `action` | Проверить снова | 20 | — | `finding` | — | ещё раз запускает проверку карты | `assumed` |
| `karta.nakhodki-i-probely.empty-first-run.empty` | `empty` | Здесь появятся находки проверки и серые зоны. Сейчас их нет | 120 | — | `finding` | — | на карте нет ни находок, ни серых зон | `assumed` |
| `karta.holst.saved.status` | `status` | Сохранено в {time} | 40 | — | `change` | — | {time} — время последнего сохранения; постоянно у шапки карты, экран холста | `assumed` |
| `karta.holst.saving.status` | `status` | Сохраняется… | 40 | — | `change` | — | правка отправлена, ответа ещё нет, экран холста | `assumed` |
| `karta.holst.save-retry.action` | `action` | Сохранить снова | 20 | — | `change` | — | ещё раз отправляет правку, которая не сохранилась, экран холста | `assumed` |
| `karta.holst.save-undo.action` | `action` | Отменить правку | 20 | — | `map` | — | убирает правку, которая не сохранилась, экран холста | `assumed` |
| `karta.holst.offline-view.inline-message` | `inline-message` | Новых правок агента не видно: карта показана на {time} | 100 | — | `map` | — | {time} — когда карту открыли последней; нет связи, экран холста | `assumed` |
| `karta.holst.offline-pending.inline-message` | `inline-message` | {count, plural, one {# правка ждёт отправки} few {# правки ждут отправки} many {# правок ждут отправки} other {# правки ждут отправки}}. Они хранятся в этом браузере: не очищайте его, пока нет связи | 170 | — | `change` | — | {count} — сколько правок ещё не в базе; нет связи, экран холста | `assumed` |
| `karta.holst.offline-unavailable.inline-message` | `inline-message` | Подтвердить правки агента, выгрузить карту и зафиксировать версию можно, когда связь вернётся | 120 | — | — | — | чего без связи сделать нельзя, экран холста | `assumed` |
| `karta.holst.stale.banner` | `banner` | Правки агента не приходят с {time}. Карта могла устареть | 110 | — | `change` | — | {time} — когда пришло последнее обновление; баннер над полотном, экран холста | `assumed` |
| `karta.holst.stale-reopen.action` | `action` | Открыть снова | 20 | `open` | `map` | — | заново открывает карту с правками агента, экран холста | `assumed` |
| `karta.holst.locked-review.link` | `link` | Разобрать правку | 40 | — | `change` | — | ведёт к этой правке в списке неподтверждённых, экран холста | `assumed` |
| `karta.holst.loading-initial.status` | `status` | Открываем карту | 40 | `open` | `map` | — | первый показ карты на холсте | `assumed` |
| `karta.holst.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | — | — | повторный запрос комментариев и находок: полотно остаётся видимым | `assumed` |
| `karta.holst.error-load.inline-message` | `inline-message` | Карта не открылась: {reason}. Проект и его карты на месте | 100 | `open` | `map` | — | {reason} — причина словами, от сервера | `assumed` |
| `karta.holst.reopen.action` | `action` | Открыть снова | 20 | `open` | `map` | — | повторяет открытие карты | `assumed` |
| `karta.holst.error-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт, если карта не открылась | `assumed` |
| `karta.holst.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок: карты по этому адресу нет | `assumed` |
| `karta.holst.not-found.body` | `body` | Возможно, в адресе опечатка или карты больше нет в проекте | 100 | — | `map` | — | пояснение: карты по этому адресу нет | `assumed` |
| `karta.holst.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт, если карты нет | `assumed` |
| `karta.holst.archived-deleted.title` | `title` | Карта в архиве | 50 | — | `map` | — | заголовок: карту удалили, она в архиве проекта | `assumed` |
| `karta.holst.archived-deleted.body` | `body` | Карту удалили {date}. Удалил: {author}. Подготовки её встреч тоже в архиве | 140 | — | `map` | — | {date} — когда удалили, {author} — чья подпись у удаления | `assumed` |
| `karta.holst.restore.action` | `action` | Вернуть из архива | 20 | — | `map` | — | возвращает карту и её подготовки; действия в словаре продукта пока нет | `assumed` |
| `karta.holst.archived-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт из архивной карты | `assumed` |
| `karta.holst.empty-first-run.empty` | `empty` | Здесь появится карта процесса. Расскажите о процессе агенту или нажмите «Добавить» | 120 | — | `map` | — | новая карта без знаков: основной путь — через агента, руками — главной кнопкой | `assumed` |
| `karta.holst.partial-failure.inline-message` | `inline-message` | Карта открылась не вся, не хватает: {parts} | 100 | — | `map` | — | {parts} — чего не хватает словами, например «комментарии» | `assumed` |
| `karta.holst.partial-reopen.action` | `action` | Открыть недостающее | 20 | `open` | `map` | — | открывает то, чего не хватает | `assumed` |
| `karta.holst.error-action.inline-message` | `inline-message` | Не сохранено: {reason}. Правка осталась на карте | 100 | — | `change` | — | {reason} — почему правка не сохранилась | `assumed` |
| `karta.holst.locked.inline-message` | `inline-message` | Чтобы изменить этот элемент, сначала разберите правку агента | 100 | — | `change` | — | стоит у знака, у которого ждёт неразобранная правка агента | `assumed` |
| `karta.holst.read-only-stable.inline-message` | `inline-message` | Это устойчивая карта: её только читают. Чтобы править, верните карту в работу | 100 | — | `map` | — | устойчивая карта открыта на холсте | `assumed` |
| `karta.holst.read-only-version.link` | `link` | К полноте карты | 40 | — | `map` | — | ведёт на лист версии, где карту возвращают в работу | `assumed` |
| `karta.holst.read-only-archived.inline-message` | `inline-message` | Проект в архиве: его карты только читают | 100 | — | `project` | — | карта архивного проекта открыта на холсте | `assumed` |
| `karta.element.saved.status` | `status` | Сохранено в {time} | 40 | — | `change` | — | {time} — время последнего сохранения; постоянно у шапки карты, экран элемента | `assumed` |
| `karta.element.saving.status` | `status` | Сохраняется… | 40 | — | `change` | — | правка отправлена, ответа ещё нет, экран элемента | `assumed` |
| `karta.element.save-retry.action` | `action` | Сохранить снова | 20 | — | `change` | — | ещё раз отправляет правку, которая не сохранилась, экран элемента | `assumed` |
| `karta.element.save-undo.action` | `action` | Отменить правку | 20 | — | `map` | — | убирает правку, которая не сохранилась, экран элемента | `assumed` |
| `karta.element.offline-view.inline-message` | `inline-message` | Новых правок агента не видно: карта показана на {time} | 100 | — | `map` | — | {time} — когда карту открыли последней; нет связи, экран элемента | `assumed` |
| `karta.element.offline-pending.inline-message` | `inline-message` | {count, plural, one {# правка ждёт отправки} few {# правки ждут отправки} many {# правок ждут отправки} other {# правки ждут отправки}}. Они хранятся в этом браузере: не очищайте его, пока нет связи | 170 | — | `change` | — | {count} — сколько правок ещё не в базе; нет связи, экран элемента | `assumed` |
| `karta.element.offline-unavailable.inline-message` | `inline-message` | Подтвердить правки агента, выгрузить карту и зафиксировать версию можно, когда связь вернётся | 120 | — | — | — | чего без связи сделать нельзя, экран элемента | `assumed` |
| `karta.element.stale.banner` | `banner` | Правки агента не приходят с {time}. Карта могла устареть | 110 | — | `change` | — | {time} — когда пришло последнее обновление; баннер над полотном, экран элемента | `assumed` |
| `karta.element.stale-reopen.action` | `action` | Открыть снова | 20 | `open` | `map` | — | заново открывает карту с правками агента, экран элемента | `assumed` |
| `karta.element.locked-review.link` | `link` | Разобрать правку | 40 | — | `change` | — | ведёт к этой правке в списке неподтверждённых, экран элемента | `assumed` |
| `karta.element.loading-initial.status` | `status` | Открываем карту | 40 | `open` | `map` | — | первый показ полотна на экране элемента | `assumed` |
| `karta.element.loading-element.status` | `status` | Открываем элемент | 40 | `open` | — | — | первый показ панели элемента | `assumed` |
| `karta.element.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | — | — | повторный запрос: содержимое панели остаётся видимым | `assumed` |
| `karta.element.error-load.inline-message` | `inline-message` | Элемент не открылся: {reason}. Карта на месте, элемент выбран | 100 | `open` | — | — | {reason} — причина словами, от сервера | `assumed` |
| `karta.element.reopen.action` | `action` | Открыть снова | 20 | `open` | — | — | повторяет открытие элемента | `assumed` |
| `karta.element.not-found.section-title` | `section-title` | Такого элемента на карте нет | 50 | — | — | — | заголовок панели: элемента по этому адресу нет | `assumed` |
| `karta.element.not-found.body` | `body` | Возможно, его удалили или в адресе опечатка | 100 | — | — | — | пояснение: элемента по этому адресу нет | `assumed` |
| `karta.element.not-found-whole-map.link` | `link` | Вся карта | 40 | — | `map` | — | закрывает панель и показывает карту целиком | `assumed` |
| `karta.element.partial-failure.inline-message` | `inline-message` | Подробности открылись не все, не хватает: {parts} | 100 | — | — | — | {parts} — чего не хватает словами, например «вложенная карта» | `assumed` |
| `karta.element.partial-reopen.action` | `action` | Открыть недостающее | 20 | `open` | — | — | открывает недостающие подробности | `assumed` |
| `karta.element.offline-neighbour.inline-message` | `inline-message` | Приложение метода «{method}» не запущено. Род и пояснение связи видны здесь, а сущность читают в стратегии заказчика | 180 | — | `method-link` | — | {method} — название соседнего метода; стоит у связей | `assumed` |
| `karta.element.no-links.empty` | `empty` | Здесь появятся связи элемента с другими методами и слоями стратегии | 120 | — | `method-link` | — | у элемента ещё нет связей | `assumed` |
| `karta.element.no-comments.empty` | `empty` | Здесь появятся вопросы, сомнения и поправки к элементу | 120 | — | `comment` | — | у элемента ещё нет комментариев | `assumed` |
| `karta.element.error-action.inline-message` | `inline-message` | Не сохранено: {reason}. Введённое осталось на месте | 100 | — | `change` | — | {reason} — почему правка не сохранилась | `assumed` |
| `karta.element.locked.inline-message` | `inline-message` | Чтобы изменить элемент, сначала разберите правку агента | 100 | — | `change` | — | вверху панели элемента с неразобранной правкой агента | `assumed` |
| `karta.element.read-only.inline-message` | `inline-message` | Карта открыта только для чтения: {reason} | 100 | — | `map` | — | {reason} — «она устойчивая» или «проект в архиве» | `assumed` |
| `karta.podrobnosti-elementa.close.tooltip` | `tooltip` | Закрыть панель | 40 | — | — | — | кнопка с иконкой в шапке панели элемента | `assumed` |
| `karta.podrobnosti-elementa.edit.action` | `action` | Изменить | 20 | `edit` | `point` | — | включает правку элемента: имя и свойства у знака, у точки — ещё части блока | `assumed` |
| `karta.podrobnosti-elementa.comment.action` | `action` | Прокомментировать | 20 | `comment` | `point` | — | переводит к полю комментария внизу панели | `assumed` |
| `karta.podrobnosti-elementa.recheck.inline-message` | `inline-message` | Перепроверьте элемент: {why} | 100 | — | — | — | {why} — пояснение метки: что изменилось и что проверить | `assumed` |
| `karta.podrobnosti-elementa.recheck-done.action` | `action` | Снять метку | 20 | — | — | — | снимает метку «перепроверить»; действия в словаре продукта пока нет | `assumed` |
| `karta.podrobnosti-elementa.nested-map.section-title` | `section-title` | Вложенная карта | 50 | — | `map` | — | над ссылкой на карту, которая раскрывает точку | `assumed` |
| `karta.podrobnosti-elementa.source.section-title` | `section-title` | Откуда факт | 50 | — | `material` | — | над материалом заказчика, из которого пришёл факт | `assumed` |
| `karta.blok-pod-tochkoj.title.section-title` | `section-title` | Блок под точкой | 50 | — | `point` | — | заголовок части панели, есть только у точки | `assumed` |
| `karta.blok-pod-tochkoj.channels.label` | `label` | Каналы | 30 | — | `channel` | части блока под точкой | часть блока по стандарту карты | `assumed` |
| `karta.blok-pod-tochkoj.in.label` | `label` | Вход | 30 | — | `point` | части блока под точкой | часть блока по стандарту карты | `assumed` |
| `karta.blok-pod-tochkoj.in.error` | `error` | Каждый вход не длиннее {max} знаков | 70 | — | `point` | — | {max} — предел записи во «Входе» | `assumed` |
| `karta.blok-pod-tochkoj.actions.label` | `label` | Действия | 30 | — | `point` | части блока под точкой | часть блока по стандарту карты | `assumed` |
| `karta.blok-pod-tochkoj.barriers.section-title` | `section-title` | Барьеры | 50 | — | `barrier` | части блока под точкой | часть блока по стандарту карты, в чтении и в правке | `assumed` |
| `karta.blok-pod-tochkoj.barrier-text.label` | `label` | Что мешает | 30 | — | `barrier` | — | поле барьера в панели | `assumed` |
| `karta.blok-pod-tochkoj.barrier-text.error` | `error` | Укажите, что мешает | 70 | — | `barrier` | — | ошибка поля барьера: пусто | `assumed` |
| `karta.blok-pod-tochkoj.barrier-basis.label` | `label` | Основа | 30 | — | `barrier` | — | группа переключателей: на чём держится барьер | `assumed` |
| `karta.blok-pod-tochkoj.basis-research.label` | `label` | Исследование | 30 | — | `barrier` | основа барьера | значение схемы карты | `assumed` |
| `karta.blok-pod-tochkoj.basis-hypothesis.label` | `label` | Гипотеза | 30 | — | `barrier` | основа барьера | значение схемы карты | `assumed` |
| `karta.blok-pod-tochkoj.basis-assumption.label` | `label` | Допущение | 30 | — | `barrier` | основа барьера | значение схемы карты: на чём держится барьер, а не статус правки | `assumed` |
| `karta.blok-pod-tochkoj.remedy.label` | `label` | Чем снять | 30 | — | `barrier` | — | поле: средство снятия барьера | `assumed` |
| `karta.blok-pod-tochkoj.remedy.error` | `error` | Не больше {max} знаков | 70 | — | — | — | {max} — предел записи о средстве снятия | `assumed` |
| `karta.blok-pod-tochkoj.remedy-mark.label` | `label` | Пометка | 30 | — | `barrier` | — | группа переключателей: пометка средства снятия | `assumed` |
| `karta.blok-pod-tochkoj.remedy-exists.label` | `label` | Есть | 30 | — | `barrier` | пометки средств снятия | пометка нотации у средства снятия | `assumed` |
| `karta.blok-pod-tochkoj.remedy-building.label` | `label` | Строим | 30 | — | `barrier` | пометки средств снятия | пометка нотации у средства снятия | `assumed` |
| `karta.blok-pod-tochkoj.remedy-candidate.label` | `label` | Кандидат | 30 | — | `barrier` | пометки средств снятия | пометка нотации у средства снятия; стоит по умолчанию | `assumed` |
| `karta.blok-pod-tochkoj.add-remedy.action` | `action` | Добавить средство | 20 | — | `barrier` | — | ещё одно средство снятия барьера | `assumed` |
| `karta.blok-pod-tochkoj.remove-barrier.action` | `action` | Удалить барьер | 20 | `remove` | `barrier` | — | удаляет барьер вместе со средствами снятия | `assumed` |
| `karta.blok-pod-tochkoj.add-barrier.action` | `action` | Добавить барьер | 20 | `add` | `barrier` | — | новый барьер точки | `assumed` |
| `karta.blok-pod-tochkoj.means.section-title` | `section-title` | Средства | 50 | — | `point` | части блока под точкой | часть блока по стандарту карты: чем точка работает | `assumed` |
| `karta.blok-pod-tochkoj.means-item.label` | `label` | Чем работает точка | 30 | — | `point` | — | поле: средство точки | `assumed` |
| `karta.blok-pod-tochkoj.means-mark.label` | `label` | Пометка | 30 | — | `point` | — | группа переключателей: пометка средства точки | `assumed` |
| `karta.blok-pod-tochkoj.means-exists.label` | `label` | Есть | 30 | — | `point` | пометки средств точки | пометка нотации у средства точки | `assumed` |
| `karta.blok-pod-tochkoj.means-building.label` | `label` | Строим | 30 | — | `point` | пометки средств точки | пометка нотации у средства точки | `assumed` |
| `karta.blok-pod-tochkoj.means-candidate.label` | `label` | Кандидат | 30 | — | `point` | пометки средств точки | пометка нотации у средства точки | `assumed` |
| `karta.blok-pod-tochkoj.add-means.action` | `action` | Добавить средство | 20 | — | `point` | — | ещё одно средство точки | `assumed` |
| `karta.blok-pod-tochkoj.out.label` | `label` | Выход | 30 | — | `point` | части блока под точкой | часть блока по стандарту карты | `assumed` |
| `karta.blok-pod-tochkoj.out.error` | `error` | Каждый выход не длиннее {max} знаков | 70 | — | `point` | — | {max} — предел записи в «Выходе» | `assumed` |
| `karta.blok-pod-tochkoj.done.action` | `action` | Закончить правку | 20 | — | `point` | — | возвращает чтение блока; правка уже сохранена | `assumed` |
| `karta.svyazi-s-metodami.title.section-title` | `section-title` | Связи с методами: {count} | 50 | — | `method-link` | — | {count} — сколько связей у элемента | `assumed` |
| `karta.svyazi-s-metodami.missing.badge` | `badge` | Не найдена | 16 | — | `method-link` | — | метка связи: сущности по её адресу нет | `assumed` |
| `karta.svyazi-s-metodami.open-neighbour.link` | `link` | Открыть приложение метода | 40 | `open` | `method-link` | — | открывает эту сущность в приложении соседнего метода, в новой вкладке | `assumed` |
| `karta.svyazi-s-metodami.ask.action` | `action` | Оставить вопрос | 20 | — | `comment` | — | у ненайденной сущности: переводит к полю комментария | `assumed` |
| `karta.svyazi-s-metodami.new.section-title` | `section-title` | Новая связь | 50 | — | `method-link` | — | раскрывает форму новой связи | `assumed` |
| `karta.svyazi-s-metodami.address.label` | `label` | Адрес сущности | 30 | — | `method-link` | — | поле формы новой связи | `assumed` |
| `karta.svyazi-s-metodami.address.hint` | `hint` | Как в стратегии: код метода или слоя, вид и id | 90 | — | `method-link` | — | подсказка поля адреса | `assumed` |
| `karta.svyazi-s-metodami.address.error` | `error` | Проверьте адрес: такой сущности в стратегии нет | 70 | — | `method-link` | — | ошибка поля адреса | `assumed` |
| `karta.svyazi-s-metodami.rel.label` | `label` | Род связи | 30 | — | `method-link` | — | выбор из семи родов канона слоёв методов | `assumed` |
| `karta.svyazi-s-metodami.rel.error` | `error` | Выберите род связи | 70 | — | `method-link` | — | ошибка: род не выбран | `assumed` |
| `karta.svyazi-s-metodami.why.label` | `label` | Пояснение | 30 | — | `method-link` | — | поле формы новой связи | `assumed` |
| `karta.svyazi-s-metodami.why.hint` | `hint` | Почему связаны и откуда это идёт — без пояснения проверка покажет находку | 90 | — | `method-link` | — | подсказка поля: связь можно поставить и без пояснения | `assumed` |
| `karta.svyazi-s-metodami.relate.action` | `action` | Связать с методом | 20 | `relate` | `method-link` | — | ставит связь; глагола у действия в словаре продукта нет | `assumed` |
| `karta.kommentarii-elementa.title.section-title` | `section-title` | Комментарии: {count} | 50 | — | `comment` | — | {count} — сколько веток у элемента, вместе с решёнными | `assumed` |
| `karta.kommentarii-elementa.reply.action` | `action` | Ответить | 20 | — | `comment` | — | ответ в ветку: переводит к полю комментария; блока ответа на карте КРИ нет | `assumed` |
| `karta.kommentarii-elementa.resolve.action` | `action` | Решить | 20 | `resolve` | `comment` | — | решает ветку комментария | `assumed` |
| `karta.kommentarii-elementa.reopen.action` | `action` | Открыть снова | 20 | — | `comment` | — | открывает решённую ветку; действия в словаре продукта пока нет | `assumed` |
| `karta.kommentarii-elementa.remove.tooltip` | `tooltip` | Удалить комментарий | 40 | `remove` | `comment` | — | кнопка с иконкой: удаляет ветку | `assumed` |
| `karta.kommentarii-elementa.text.label` | `label` | Комментарий | 30 | — | `comment` | — | поле внизу панели | `assumed` |
| `karta.kommentarii-elementa.text.hint` | `hint` | Вопрос, сомнение или поправка — себе и тому, кому передадут карту | 90 | — | `comment` | — | подсказка поля комментария | `assumed` |
| `karta.kommentarii-elementa.text.error` | `error` | Введите текст комментария | 70 | — | `comment` | — | ошибка поля: пусто | `assumed` |
| `karta.kommentarii-elementa.comment.action` | `action` | Прокомментировать | 20 | `comment` | `point` | — | сохраняет комментарий у элемента | `assumed` |
| `karta.versiya-i-vygruzka.title.title` | `title` | Версия и выгрузка карты «{map}» | 120 | — | `map` | — | {map} — название процесса; заголовок листа | `assumed` |
| `karta.versiya-i-vygruzka.to-map.link` | `link` | К карте | 40 | — | `map` | — | ведёт на холст, на тот же участок | `assumed` |
| `karta.versiya-i-vygruzka.review-changes.link` | `link` | Разобрать правки агента | 40 | — | `change` | — | ведёт к неподтверждённым правкам | `assumed` |
| `karta.versiya-i-vygruzka.loading-initial.status` | `status` | Открываем версию | 40 | — | `map` | — | первый показ листа версии | `assumed` |
| `karta.versiya-i-vygruzka.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | `map` | — | повторный запрос, сверка со стратегией: лист остаётся видимым | `assumed` |
| `karta.versiya-i-vygruzka.saving.status` | `status` | Фиксируем версию | 40 | `commit` | `map` | — | версия фиксируется в стратегии заказчика | `assumed` |
| `karta.versiya-i-vygruzka.error-load.inline-message` | `inline-message` | Версия карты не открылась: {reason}. Карта на месте | 100 | — | `map` | — | {reason} — причина словами, от сервера | `assumed` |
| `karta.versiya-i-vygruzka.reopen.action` | `action` | Открыть снова | 20 | `open` | `map` | — | повторяет открытие листа | `assumed` |
| `karta.versiya-i-vygruzka.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок листа: карты по этому адресу нет | `assumed` |
| `karta.versiya-i-vygruzka.not-found.body` | `body` | Возможно, в адресе опечатка или карты больше нет в проекте | 100 | — | `map` | — | пояснение на листе: карты по этому адресу нет | `assumed` |
| `karta.versiya-i-vygruzka.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход с листа к списку карт | `assumed` |
| `karta.versiya-i-vygruzka.empty-first-run.empty` | `empty` | Здесь появятся правки, сделанные после версии. Сейчас их нет | 120 | — | `change` | — | фиксировать нечего: правок после версии нет | `assumed` |
| `karta.versiya-i-vygruzka.error-action.inline-message` | `inline-message` | Версия не зафиксирована: {reason}. Исправьте это и зафиксируйте версию снова | 120 | `commit` | `map` | — | {reason} — например «проверки нашли нарушения» или «в стратегии чужие изменения»; подробности — в листе | `assumed` |
| `karta.versiya-i-vygruzka.success.inline-message` | `inline-message` | Версия зафиксирована в стратегии заказчика | 100 | `commit` | `map` | — | после фиксации версии | `assumed` |
| `karta.versiya-karty.title.section-title` | `section-title` | Версия карты | 50 | — | `map` | — | заголовок первой части листа | `assumed` |
| `karta.versiya-karty.last-version.caption` | `caption` | Последняя версия: {date}, {author} | 70 | — | `map` | — | {date} — когда зафиксировали, {author} — кто | `assumed` |
| `karta.versiya-karty.commit.action` | `action` | Зафиксировать версию | 30 | `commit` | `map` | — | главная кнопка листа, открывает подтверждение | `assumed` |
| `karta.versiya-karty.commit.caption` | `caption` | {count, plural, =0 {Все правки агента разобраны} one {# правка агента не разобрана и уйдёт допущением} few {# правки агента не разобраны и уйдут допущениями} many {# правок агента не разобрано, они уйдут допущениями} other {# правки агента не разобрано, они уйдут допущениями}} | 120 | — | `change` | — | {count} — сколько правок агента не разобрано; под кнопкой фиксации | `assumed` |
| `karta.versiya-karty.foreign.inline-message` | `inline-message` | Карту в стратегии изменили мимо кабинета. Перенесите изменения в кабинет или перезапишите их | 120 | — | `map` | — | над разницей с чужими изменениями; пока выбора нет, версию не фиксируют | `assumed` |
| `karta.versiya-karty.pull.action` | `action` | Перенести из файлов | 20 | `pull` | `map` | — | переносит чужие изменения в кабинет одной правкой | `assumed` |
| `karta.versiya-karty.overwrite.action` | `action` | Перезаписать | 20 | — | `map` | — | открывает подтверждение: выгрузка заменит чужие изменения; действия в словаре продукта пока нет | `assumed` |
| `karta.versiya-karty.changes.section-title` | `section-title` | Правки после версии: {count} | 50 | — | `change` | — | {count} — сколько правок сделано после последней версии | `assumed` |
| `karta.versiya-karty.checks.section-title` | `section-title` | Проверки слоя | 50 | — | `finding` | — | заголовок части листа с находками проверок | `assumed` |
| `karta.versiya-karty.checks-passed.body` | `body` | Нарушений нет | 100 | — | `finding` | — | проверки слоя ничего не нашли | `assumed` |
| `karta.versiya-karty.commit-confirm.confirm-title` | `confirm-title` | Зафиксировать версию карты «{map}»? | 120 | `commit` | `map` | — | {map} — название процесса; окно подтверждения | `assumed` |
| `karta.versiya-karty.commit-confirm.confirm-body` | `confirm-body` | Карта, комментарии и история правок уйдут в стратегию заказчика | 90 | — | `map` | — | первый абзац подтверждения: что случится | `assumed` |
| `karta.versiya-karty.commit-push.confirm-body` | `confirm-body` | В удалённый репозиторий версия сама не уйдёт | 90 | — | `map` | — | второй абзац подтверждения: отправка дальше — отдельное решение | `assumed` |
| `karta.versiya-karty.commit-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает подтверждение фиксации, версия не фиксируется | `assumed` |
| `karta.versiya-karty.commit-submit.action` | `action` | Зафиксировать версию | 30 | `commit` | `map` | — | кнопка подтверждения фиксации | `assumed` |
| `karta.versiya-karty.overwrite-confirm.confirm-title` | `confirm-title` | Перезаписать карту в стратегии? | 50 | — | `map` | — | окно подтверждения | `assumed` |
| `karta.versiya-karty.overwrite-confirm.confirm-body` | `confirm-body` | Чужие изменения сотрутся, на их место встанет карта из кабинета | 90 | — | `map` | — | первый абзац подтверждения: что случится | `assumed` |
| `karta.versiya-karty.overwrite-restore.confirm-body` | `confirm-body` | Вернуть можно только то, что есть в истории стратегии | 90 | — | `map` | — | второй абзац: в истории git остаётся лишь то, что попало в коммит | `assumed` |
| `karta.versiya-karty.overwrite-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает подтверждение перезаписи, файлы не меняются | `assumed` |
| `karta.versiya-karty.overwrite-submit.action` | `action` | Перезаписать | 20 | — | `map` | — | кнопка подтверждения перезаписи | `assumed` |
| `karta.polnota-karty.title.section-title` | `section-title` | Полнота карты | 50 | — | `map` | — | заголовок второй части листа | `assumed` |
| `karta.polnota-karty.promote.action` | `action` | Сделать устойчивой | 20 | `promote` | `map` | — | у карты-черновика, открывает подтверждение | `assumed` |
| `karta.polnota-karty.reopen.action` | `action` | Вернуть в работу | 20 | `reopen` | `map` | — | у устойчивой карты; карта снова черновик | `assumed` |
| `karta.polnota-karty.promote-confirm.confirm-title` | `confirm-title` | Сделать карту «{map}» устойчивой? | 120 | `promote` | `map` | — | {map} — название процесса; окно подтверждения | `assumed` |
| `karta.polnota-karty.promote-confirm.confirm-body` | `confirm-body` | Карту будут только читать | 90 | — | `map` | — | первый абзац подтверждения: что случится | `assumed` |
| `karta.polnota-karty.promote-back.confirm-body` | `confirm-body` | Чтобы её дополнить, верните карту в работу | 90 | — | `map` | — | второй абзац подтверждения: как вернуться к правке | `assumed` |
| `karta.polnota-karty.promote-cancel.action` | `action` | Отмена | 20 | — | — | — | закрывает подтверждение, карта остаётся черновиком | `assumed` |
| `karta.polnota-karty.promote-submit.action` | `action` | Сделать устойчивой | 20 | `promote` | `map` | — | кнопка подтверждения | `assumed` |
| `karta.vygruzki-karty.title.section-title` | `section-title` | Выгрузка карты | 50 | — | `export` | — | заголовок третьей части листа | `assumed` |
| `karta.vygruzki-karty.kind.label` | `label` | Вид выгрузки | 30 | — | `export` | — | группа переключателей: PDF, картинка или читаемый текст | `assumed` |
| `karta.vygruzki-karty.kind.hint` | `hint` | Легенда и подписи знаков словами уходят вместе с картой | 90 | — | `export` | — | подсказка: выгрузку читают без кабинета | `assumed` |
| `karta.vygruzki-karty.kind.error` | `error` | Выберите вид выгрузки | 70 | — | `export` | — | ошибка: вид не выбран | `assumed` |
| `karta.vygruzki-karty.export.action` | `action` | Выгрузить карту | 20 | `export` | `map` | — | собирает выгрузку; о готовой говорит уведомление | `assumed` |
| `pravki.pravki-agenta.title.section-title` | `section-title` | Неподтверждённые правки: {count} | 50 | — | `change` | — | {count} — сколько правок ждёт решения; заголовок панели разбора | `assumed` |
| `pravki.pravki-agenta.close.tooltip` | `tooltip` | Закрыть список | 40 | — | — | — | кнопка с иконкой в шапке панели разбора | `assumed` |
| `pravki.pravki-agenta.all.tab` | `tab` | Все | 20 | — | `change` | вкладки правок | вкладка: правки карты и подготовок вместе | `assumed` |
| `pravki.pravki-agenta.map.tab` | `tab` | Карта | 20 | — | `map` | вкладки правок | вкладка: правки карты | `assumed` |
| `pravki.pravki-agenta.preps.tab` | `tab` | Подготовки | 20 | — | `prep` | вкладки правок | вкладка: правки подготовок к встречам по этой карте | `assumed` |
| `pravki.pravki-agenta.collision.badge` | `badge` | Столкновение | 16 | — | `change` | — | метка правки, которая сошлась с другой в одном элементе | `assumed` |
| `pravki.pravki-agenta.details.section-title` | `section-title` | Что поменялось | 50 | — | `change` | — | над подробностями выбранной правки: было и стало, кто и когда | `assumed` |
| `pravki.pravki-agenta.to-element.link` | `link` | Открыть элемент | 40 | — | — | — | у правки карты: открывает её элемент в панели | `assumed` |
| `pravki.pravki-agenta.to-prep.link` | `link` | Открыть подготовку | 40 | `open` | `prep` | — | у правки подготовки: открывает лист подготовки | `assumed` |
| `pravki.pravki-agenta.collision.body` | `body` | В элементе сошлись две правки. «Подтвердить» поставит пришедшую, «Отклонить» оставит ту, что на карте | 130 | — | `change` | — | над кнопками решения, только у столкновения | `assumed` |
| `pravki.pravki-agenta.reject.action` | `action` | Отклонить | 20 | `reject` | `change` | решение по правке | возвращает элемент к виду до правки | `assumed` |
| `pravki.pravki-agenta.confirm.action` | `action` | Подтвердить | 20 | `confirm` | `change` | решение по правке | главная кнопка разбора: правка агента становится фактом | `assumed` |
| `pravki.spisok-pravok.loading-map.status` | `status` | Открываем карту | 40 | `open` | `map` | — | первый показ полотна рядом со списком | `assumed` |
| `pravki.spisok-pravok.loading-initial.status` | `status` | Открываем правки | 40 | — | `change` | — | первый показ списка правок | `assumed` |
| `pravki.spisok-pravok.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | — | — | повторный запрос: список правок остаётся видимым | `assumed` |
| `pravki.spisok-pravok.error-load.inline-message` | `inline-message` | Список правок не открылся: {reason}. Карта на месте | 100 | — | `change` | — | {reason} — причина словами, от сервера | `assumed` |
| `pravki.spisok-pravok.reopen.action` | `action` | Открыть снова | 20 | — | — | — | повторяет открытие списка правок | `assumed` |
| `pravki.spisok-pravok.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок экрана разбора: карты по этому адресу нет | `assumed` |
| `pravki.spisok-pravok.not-found.body` | `body` | Возможно, в адресе опечатка или карты больше нет в проекте | 100 | — | `map` | — | пояснение на экране разбора: карты по этому адресу нет | `assumed` |
| `pravki.spisok-pravok.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход с экрана разбора к списку карт | `assumed` |
| `pravki.spisok-pravok.empty-first-run.empty` | `empty` | Здесь появятся правки агента в карте и подготовках. Каждую можно подтвердить или отклонить | 120 | — | `change` | — | агент ещё ничего не менял | `assumed` |
| `pravki.spisok-pravok.panel.section-title` | `section-title` | Неподтверждённые правки | 50 | — | `change` | — | заголовок пустой панели: правок ещё не было или все разобраны | `assumed` |
| `pravki.spisok-pravok.empty-cleared.empty` | `empty` | Все правки агента разобраны | 120 | — | `change` | — | список был и закончился | `assumed` |
| `pravki.spisok-pravok.cleared-version.link` | `link` | К фиксации версии | 40 | — | `map` | — | следующий ход, когда всё разобрано: ведёт на лист версии | `assumed` |
| `pravki.spisok-pravok.empty-filtered.empty` | `empty` | На этой вкладке правок нет, остальные ждут на других | 120 | — | `change` | — | выбранная вкладка пуста, а неподтверждённые правки ещё есть | `assumed` |
| `pravki.spisok-pravok.show-all.action` | `action` | Показать все правки | 20 | — | `change` | — | открывает вкладку «Все» | `assumed` |
| `pravki.spisok-pravok.partial-failure.inline-message` | `inline-message` | Карта открылась не вся, не хватает: {parts} | 100 | — | `map` | — | {parts} — чего не хватает словами; экран разбора | `assumed` |
| `pravki.spisok-pravok.partial-reopen.action` | `action` | Открыть недостающее | 20 | `open` | `map` | — | открывает недостающее на экране разбора | `assumed` |
| `pravki.spisok-pravok.error-action.inline-message` | `inline-message` | Решение не сохранено: {reason}. Правка осталась в списке, решите по ней снова | 120 | — | `change` | — | {reason} — почему решение не сохранилось; правка осталась допущением | `assumed` |
| `pravki.spisok-pravok.stale.banner` | `banner` | Новые правки агента не приходят с {time}. Список мог устареть | 110 | — | `change` | — | {time} — когда пришло последнее обновление; баннер над полотном | `assumed` |
| `pravki.spisok-pravok.stale-reopen.action` | `action` | Открыть снова | 20 | — | — | — | заново открывает список с новыми правками | `assumed` |
| `podgotovka.podgotovka-k-vstreche.agent-changes.link` | `link` | Правки агента: {count} | 40 | — | `change` | — | {count} — сколько правок подготовки ждёт решения; ссылка над листом | `assumed` |
| `podgotovka.podgotovka-k-vstreche.saved.status` | `status` | Сохранено в {time} | 40 | — | `change` | — | {time} — время последнего сохранения; постоянно над листом подготовки | `assumed` |
| `podgotovka.podgotovka-k-vstreche.saving.status` | `status` | Сохраняется… | 40 | — | `change` | — | правка подготовки отправлена, ответа ещё нет | `assumed` |
| `podgotovka.podgotovka-k-vstreche.save-retry.action` | `action` | Сохранить снова | 20 | — | `change` | — | ещё раз отправляет правку подготовки, которая не сохранилась | `assumed` |
| `podgotovka.podgotovka-k-vstreche.error-action.inline-message` | `inline-message` | Не сохранено: {reason}. Введённое осталось на месте | 100 | — | `change` | — | {reason} — почему правка подготовки не сохранилась | `assumed` |
| `podgotovka.podgotovka-k-vstreche.loading-initial.status` | `status` | Открываем подготовку | 40 | `open` | `prep` | — | первый показ листа подготовки | `assumed` |
| `podgotovka.podgotovka-k-vstreche.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | — | — | повторный запрос: лист подготовки остаётся видимым | `assumed` |
| `podgotovka.podgotovka-k-vstreche.error-load.inline-message` | `inline-message` | Подготовка не открылась: {reason} | 100 | `open` | `prep` | — | {reason} — причина словами, от сервера | `assumed` |
| `podgotovka.podgotovka-k-vstreche.reopen.action` | `action` | Открыть снова | 20 | `open` | `prep` | — | повторяет открытие подготовки | `assumed` |
| `podgotovka.podgotovka-k-vstreche.not-found.title` | `title` | Подготовка не найдена | 50 | — | `prep` | — | заголовок: подготовки по этому адресу нет | `assumed` |
| `podgotovka.podgotovka-k-vstreche.not-found.body` | `body` | Возможно, в адресе опечатка или подготовки больше нет | 100 | — | `prep` | — | пояснение: подготовки по этому адресу нет | `assumed` |
| `podgotovka.podgotovka-k-vstreche.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход из ненайденной подготовки к списку карт | `assumed` |
| `podgotovka.podgotovka-k-vstreche.empty-first-run.empty` | `empty` | Здесь появятся приглашённые, вопросы и ход встречи. Их соберёт агент, попросите его | 120 | — | `prep` | — | подготовка заведена, но ещё пуста | `assumed` |
| `podgotovka.podgotovka-k-vstreche.locked.inline-message` | `inline-message` | Чтобы изменить эту часть подготовки, сначала разберите правку агента | 100 | — | `change` | — | у части листа ждёт неразобранная правка агента | `assumed` |
| `podgotovka.podgotovka-k-vstreche.locked-review.link` | `link` | Разобрать правку | 40 | — | `change` | — | ведёт к этой правке в списке неподтверждённых, лист подготовки | `assumed` |
| `podgotovka.podgotovka-k-vstreche.export-failed.inline-message` | `inline-message` | «{export}» — выгрузка не собралась: {reason}. Подготовка осталась как была | 120 | `export` | `prep` | — | {export} — «Ведущему» или «Приглашённым», {reason} — причина словами | `assumed` |
| `podgotovka.podgotovka-k-vstreche.export-ready.inline-message` | `inline-message` | «{export}» — выгрузка готова | 100 | `export` | `prep` | — | {export} — «Ведущему» или «Приглашённым»; одна собралась, другая нет | `assumed` |
| `podgotovka.podgotovka-k-vstreche.success.inline-message` | `inline-message` | Подготовка готова. Можно собрать выгрузки ведущему и приглашённым | 100 | — | `prep` | — | после «Отметить готовой»: следующий ход | `assumed` |
| `podgotovka.vygruzki-podgotovki.title.section-title` | `section-title` | Выгрузки к встрече | 50 | — | `export` | — | заголовок колонки выгрузок | `assumed` |
| `podgotovka.vygruzki-podgotovki.host.action` | `action` | Выгрузить ведущему | 30 | `export` | `prep` | выгрузки подготовки | собирает выгрузку для ведущего | `assumed` |
| `podgotovka.vygruzki-podgotovki.host.caption` | `caption` | Рамка, люди, ход по минутам, вопросы с подсказками, что проверить, памятка и заготовка карты | 120 | — | `export` | — | под кнопкой: что войдёт в выгрузку ведущему | `assumed` |
| `podgotovka.vygruzki-podgotovki.attendees.action` | `action` | Выгрузить приглашённым | 30 | `export` | `prep` | выгрузки подготовки | собирает выгрузку, которую отдают приглашённым заранее | `assumed` |
| `podgotovka.vygruzki-podgotovki.attendees.caption` | `caption` | Зачем встреча, кто за что отвечает, ход встречи, что подготовить и принести | 120 | — | `export` | — | под кнопкой: что войдёт в выгрузку приглашённым; без гипотез, вопросов с уточнениями и памятки | `assumed` |
| `obuchenie.obuchenie-i-baza.loading-initial.status` | `status` | Открываем обучение | 40 | — | — | — | первый показ раздела обучения | `assumed` |
| `obuchenie.obuchenie-i-baza.loading-refresh.status` | `status` | Проверяем изменения | 40 | — | — | — | повторный запрос: обучение остаётся видимым | `assumed` |
| `obuchenie.obuchenie-i-baza.error-load.inline-message` | `inline-message` | Обучение не открылось: {reason} | 100 | — | — | — | {reason} — причина словами, от сервера | `assumed` |
| `obuchenie.obuchenie-i-baza.reopen.action` | `action` | Открыть снова | 20 | — | — | — | повторяет открытие обучения | `assumed` |
| `obuchenie.obuchenie-i-baza.test-map-failed.inline-message` | `inline-message` | Тестовая карта не открылась: {reason}. Обучение доступно и без неё | 120 | `open` | `map` | — | {reason} — причина словами, от сервера | `assumed` |
| `obuchenie.obuchenie-i-baza.test-map-reopen.action` | `action` | Открыть снова | 20 | `open` | `map` | — | повторяет открытие тестовой карты | `assumed` |
| `obuchenie.obuchenie-metodu.title.title` | `title` | Обучение методу | 50 | — | — | — | заголовок экрана обучения | `assumed` |
| `obuchenie.obuchenie-metodu.test-map.action` | `action` | Открыть тестовую карту | 30 | `open` | `map` | — | главная кнопка: карта, построенная по методу, открывается на холсте | `assumed` |
| `obuchenie.obuchenie-metodu.course.section-title` | `section-title` | Короткое обучение | 50 | — | — | — | над уроками; это та же инструкция, что в скилле метода | `assumed` |
| `obuchenie.obuchenie-metodu.course-progress.caption` | `caption` | Пройдено {done} из {total} | 70 | — | — | — | {done} — сколько уроков пройдено на этом устройстве, {total} — сколько всего | `assumed` |
| `obuchenie.obuchenie-metodu.lesson-done.badge` | `badge` | Пройден | 16 | — | — | — | метка у пройденного урока | `assumed` |
| `obuchenie.obuchenie-metodu.articles.section-title` | `section-title` | Статьи о методе | 50 | — | — | — | над статьями базы знаний метода | `assumed` |
| `obuchenie.obuchenie-metodu.next.link` | `link` | Дальше | 40 | — | — | — | отмечает урок пройденным и открывает следующий | `assumed` |
| `podgotovka.podgotovka-vstrechi.title.title` | `title` | Подготовка к встрече «{meeting}» | 130 | — | `prep` | — | {meeting} — название встречи; заголовок листа | `assumed` |
| `podgotovka.podgotovka-vstrechi.map.link` | `link` | Карта «{map}» | 90 | — | `map` | — | {map} — название процесса; ведёт на холст карты встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.other-meeting.placeholder` | `placeholder` | Другая встреча | 30 | — | `prep` | — | выбор из подготовок этой карты | `assumed` |
| `podgotovka.podgotovka-vstrechi.ready.action` | `action` | Отметить готовой | 30 | — | `prep` | — | главная кнопка: подготовка готова; действия в словаре продукта пока нет | `assumed` |
| `podgotovka.podgotovka-vstrechi.assumption.badge` | `badge` | Допущение | 16 | — | `change` | — | метка: эту часть или запись изменил агент, человек правку ещё не разобрал | `assumed` |
| `podgotovka.podgotovka-vstrechi.review.link` | `link` | Разобрать правку | 40 | — | `change` | — | у части или записи с правкой агента: ведёт к ней в списке неподтверждённых | `assumed` |
| `podgotovka.podgotovka-vstrechi.done.action` | `action` | Закончить правку | 20 | — | `prep` | — | возвращает чтение; правка уже сохранена | `assumed` |
| `podgotovka.podgotovka-vstrechi.meeting.section-title` | `section-title` | Встреча | 50 | — | `prep` | части листа подготовки | часть листа: когда, где и кто ведёт | `assumed` |
| `podgotovka.podgotovka-vstrechi.meeting-edit.action` | `action` | Изменить встречу | 20 | `edit` | `prep` | — | включает правку части «Встреча» | `assumed` |
| `podgotovka.podgotovka-vstrechi.meeting-title.label` | `label` | Название встречи | 30 | — | `prep` | — | поле части «Встреча» | `assumed` |
| `podgotovka.podgotovka-vstrechi.meeting-title.error` | `error` | Нужно название встречи | 70 | — | `prep` | — | ошибка поля: пусто | `assumed` |
| `podgotovka.podgotovka-vstrechi.when.label` | `label` | Когда | 30 | — | `prep` | — | поле части «Встреча» | `assumed` |
| `podgotovka.podgotovka-vstrechi.when.hint` | `hint` | День и время словами — так их прочтут приглашённые | 90 | — | `prep` | — | подсказка поля «Когда» | `assumed` |
| `podgotovka.podgotovka-vstrechi.when.error` | `error` | Не больше {max} знаков | 70 | — | — | — | {max} — предел атрибута «Когда» | `assumed` |
| `podgotovka.podgotovka-vstrechi.duration.label` | `label` | Минут на встречу | 30 | — | `prep` | — | поле части «Встреча» | `assumed` |
| `podgotovka.podgotovka-vstrechi.format.label` | `label` | Формат | 30 | — | `prep` | — | группа переключателей: как проходит встреча | `assumed` |
| `podgotovka.podgotovka-vstrechi.format-onsite.label` | `label` | Очно | 30 | — | `prep` | формат встречи | формат встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.format-remote.label` | `label` | Удалённо | 30 | — | `prep` | формат встречи | формат встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.facilitator.label` | `label` | Ведущий | 30 | — | `prep` | — | поле части «Встреча» | `assumed` |
| `podgotovka.podgotovka-vstrechi.facilitator.hint` | `hint` | Задаёт вопросы и держит ход | 90 | — | `prep` | — | подсказка поля «Ведущий», по схеме подготовки | `assumed` |
| `podgotovka.podgotovka-vstrechi.cartographer.label` | `label` | Картограф | 30 | — | `prep` | — | поле части «Встреча» | `assumed` |
| `podgotovka.podgotovka-vstrechi.cartographer.hint` | `hint` | Фиксирует точки, линии и дорожки | 90 | — | `prep` | — | подсказка поля «Картограф», по схеме подготовки | `assumed` |
| `podgotovka.podgotovka-vstrechi.frame.section-title` | `section-title` | Рамка | 50 | — | `prep` | части листа подготовки | часть листа: о чём договорились до встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.frame-edit.action` | `action` | Изменить рамку | 20 | `edit` | `prep` | — | включает правку части «Рамка» | `assumed` |
| `podgotovka.podgotovka-vstrechi.purpose.label` | `label` | Зачем карта | 30 | — | `prep` | — | поле рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.lead.label` | `label` | Ведущий участник | 30 | — | `prep` | — | поле рамки; ведущий здесь — главный участник процесса, а не тот, кто ведёт встречу | `assumed` |
| `podgotovka.podgotovka-vstrechi.lead.hint` | `hint` | Чья дорожка стоит первой и чьи точки ставят первыми | 90 | — | `prep` | — | подсказка, по схеме подготовки | `assumed` |
| `podgotovka.podgotovka-vstrechi.detail.label` | `label` | Чей опыт подробно | 30 | — | `prep` | — | поле рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.detail.hint` | `hint` | Чей опыт картируем подробно, а чей кратко, только стыками | 90 | — | `prep` | — | подсказка, по схеме подготовки | `assumed` |
| `podgotovka.podgotovka-vstrechi.depth.label` | `label` | Глубина | 30 | — | `prep` | — | группа переключателей рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.depth-overview.label` | `label` | Обзор | 30 | — | `prep` | глубина | глубина картирования | `assumed` |
| `podgotovka.podgotovka-vstrechi.depth-detailed.label` | `label` | Детальная проработка | 30 | — | `prep` | глубина | глубина картирования | `assumed` |
| `podgotovka.podgotovka-vstrechi.modality.label` | `label` | Модальность | 30 | — | `prep` | — | группа переключателей рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.modality-as-is.label` | `label` | Как есть | 30 | — | `map` | модальность | модальность карты | `assumed` |
| `podgotovka.podgotovka-vstrechi.modality-to-be.label` | `label` | Как будет | 30 | — | `map` | модальность | модальность карты | `assumed` |
| `podgotovka.podgotovka-vstrechi.modality-hybrid.label` | `label` | Гибрид | 30 | — | `map` | модальность | модальность карты | `assumed` |
| `podgotovka.podgotovka-vstrechi.position.label` | `label` | Позиция | 30 | — | `prep` | — | поле рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.position.hint` | `hint` | Чьими глазами смотрим на процесс | 90 | — | `prep` | — | подсказка, по схеме карты: мыслительная позиция | `assumed` |
| `podgotovka.podgotovka-vstrechi.system.label` | `label` | Система | 30 | — | `prep` | — | поле рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.system.hint` | `hint` | Вся деятельность вокруг процесса, а не одно приложение | 90 | — | `prep` | — | подсказка, по схеме карты: целевая система | `assumed` |
| `podgotovka.podgotovka-vstrechi.perspective.label` | `label` | Перспектива | 30 | — | `prep` | — | группа переключателей рамки: как ищут и упорядочивают точки | `assumed` |
| `podgotovka.podgotovka-vstrechi.perspective-path.label` | `label` | Путь героя | 30 | — | `prep` | перспектива | перспектива карты | `assumed` |
| `podgotovka.podgotovka-vstrechi.perspective-value.label` | `label` | Конвейер ценности | 30 | — | `prep` | перспектива | перспектива карты | `assumed` |
| `podgotovka.podgotovka-vstrechi.perspective-cycle.label` | `label` | Временной цикл | 30 | — | `prep` | перспектива | перспектива карты | `assumed` |
| `podgotovka.podgotovka-vstrechi.boundary-start.label` | `label` | С чего начинается | 30 | — | `prep` | — | граница процесса, поле рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.boundary-end.label` | `label` | Чем кончается | 30 | — | `prep` | — | граница процесса, поле рамки | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendees.section-title` | `section-title` | Кто придёт: {count} | 50 | — | `attendee` | части листа подготовки | {count} — сколько приглашённых | `assumed` |
| `podgotovka.podgotovka-vstrechi.without-questions.caption` | `caption` | Ещё без вопросов: {names} | 90 | — | `attendee` | — | {names} — приглашённые, для которых вопросов пока нет, через запятую | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-edit.action` | `action` | Изменить приглашённого | 30 | `edit` | `attendee` | — | включает правку одного приглашённого | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-remove.action` | `action` | Удалить приглашённого | 30 | `remove` | `attendee` | — | удаляет приглашённого из подготовки; вернуть можно из уведомления | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-add.action` | `action` | Добавить приглашённого | 30 | `add` | `attendee` | — | новый приглашённый | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-name.label` | `label` | Кто | 30 | — | `attendee` | — | поле приглашённого | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-name.error` | `error` | Укажите, кто придёт | 70 | — | `attendee` | — | ошибка поля: пусто | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-role.label` | `label` | Роль в процессе | 30 | — | `attendee` | — | поле приглашённого | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-role.error` | `error` | Укажите роль в процессе | 70 | — | `attendee` | — | ошибка поля: пусто | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-area.label` | `label` | За какой участок отвечает | 30 | — | `attendee` | — | поле приглашённого | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-area.error` | `error` | Укажите участок процесса | 70 | — | `attendee` | — | ошибка поля: пусто | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-lane.label` | `label` | Дорожка | 30 | — | `lane` | — | поле приглашённого | `assumed` |
| `podgotovka.podgotovka-vstrechi.attendee-lane.hint` | `hint` | Какую дорожку карты он представляет | 90 | — | `lane` | — | подсказка, по схеме подготовки | `assumed` |
| `podgotovka.podgotovka-vstrechi.session-role.label` | `label` | Роль на встрече | 30 | — | `attendee` | — | группа переключателей приглашённого | `assumed` |
| `podgotovka.podgotovka-vstrechi.ask.label` | `label` | Что спросить | 30 | — | `attendee` | — | поле приглашённого: вопросы именно к нему | `assumed` |
| `podgotovka.podgotovka-vstrechi.ask.hint` | `hint` | Каждый вопрос с нового абзаца | 90 | — | `attendee` | — | подсказка поля «Что спросить» | `assumed` |
| `podgotovka.podgotovka-vstrechi.dig.label` | `label` | Куда копать | 30 | — | `attendee` | — | поле приглашённого: куда с ним углубиться | `assumed` |
| `podgotovka.podgotovka-vstrechi.dig.hint` | `hint` | Каждое направление с нового абзаца | 90 | — | `attendee` | — | подсказка поля «Куда копать» | `assumed` |
| `podgotovka.podgotovka-vstrechi.agenda.section-title` | `section-title` | Ход встречи | 50 | — | `prep` | части листа подготовки | часть листа: по минутам | `assumed` |
| `podgotovka.podgotovka-vstrechi.agenda-edit.action` | `action` | Изменить ход встречи | 20 | `edit` | `prep` | — | включает правку части «Ход встречи» | `assumed` |
| `podgotovka.podgotovka-vstrechi.agenda-minutes.label` | `label` | Минуты | 30 | — | `prep` | — | сколько минут занимает часть встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.agenda-topic.label` | `label` | О чём | 30 | — | `prep` | — | о чём говорят в этой части встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.agenda-goal.label` | `label` | Зачем | 30 | — | `prep` | — | что должна дать эта часть встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.agenda-row-add.action` | `action` | Добавить часть | 20 | — | `prep` | — | новая часть хода встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.agenda-row-remove.action` | `action` | Удалить часть | 20 | — | `prep` | — | удаляет часть хода встречи | `assumed` |
| `podgotovka.podgotovka-vstrechi.questions.section-title` | `section-title` | Вопросы: {count} | 50 | — | `question` | части листа подготовки | {count} — сколько вопросов к встрече | `assumed` |
| `podgotovka.podgotovka-vstrechi.question-group.section-title` | `section-title` | {part}. Кому: {names} | 120 | — | `question` | — | {part} — участок процесса, {names} — кому адресованы вопросы, через запятую | `assumed` |
| `podgotovka.podgotovka-vstrechi.question-group-edit.action` | `action` | Изменить вопросы | 20 | `edit` | `question` | — | включает правку вопросов одного участка процесса | `assumed` |
| `podgotovka.podgotovka-vstrechi.group-title.label` | `label` | Участок процесса | 30 | — | `question` | — | поле группы вопросов | `assumed` |
| `podgotovka.podgotovka-vstrechi.group-for.label` | `label` | Кому вопросы | 30 | — | `question` | — | выбор приглашённых для группы вопросов | `assumed` |
| `podgotovka.podgotovka-vstrechi.group-add.action` | `action` | Добавить участок | 20 | — | `question` | — | новый участок процесса со своими вопросами | `assumed` |
| `podgotovka.podgotovka-vstrechi.question.label` | `label` | Вопрос | 30 | — | `question` | — | поле вопроса | `assumed` |
| `podgotovka.podgotovka-vstrechi.question.error` | `error` | Введите вопрос | 70 | — | `question` | — | ошибка поля: пусто | `assumed` |
| `podgotovka.podgotovka-vstrechi.probes.label` | `label` | Уточнения | 30 | — | `question` | — | поле вопроса: как копать глубже | `assumed` |
| `podgotovka.podgotovka-vstrechi.probes.hint` | `hint` | Каждое уточнение с нового абзаца | 90 | — | `question` | — | подсказка поля «Уточнения» | `assumed` |
| `podgotovka.podgotovka-vstrechi.probes.error` | `error` | Каждое уточнение не длиннее {max} знаков | 70 | — | `question` | — | {max} — предел одного уточнения | `assumed` |
| `podgotovka.podgotovka-vstrechi.why.label` | `label` | Что даст ответ | 30 | — | `question` | — | поле вопроса: зачем он карте | `assumed` |
| `podgotovka.podgotovka-vstrechi.fills.label` | `label` | Что закроет на карте | 30 | — | `question` | — | выбор частей карты, которые закроет ответ | `assumed` |
| `podgotovka.podgotovka-vstrechi.question-add.action` | `action` | Добавить вопрос | 20 | `add` | `question` | — | новый вопрос участка | `assumed` |
| `podgotovka.podgotovka-vstrechi.question-remove.action` | `action` | Удалить вопрос | 20 | `remove` | `question` | — | удаляет вопрос; вернуть можно из уведомления | `assumed` |
| `podgotovka.podgotovka-vstrechi.bring.section-title` | `section-title` | Что попросить принести | 50 | — | `material` | части листа подготовки | часть листа: материалы к встрече | `assumed` |
| `podgotovka.podgotovka-vstrechi.bring-edit.action` | `action` | Изменить список | 20 | `edit` | `prep` | — | включает правку части «Что попросить принести» | `assumed` |
| `podgotovka.podgotovka-vstrechi.bring.label` | `label` | Материалы | 30 | — | `material` | — | поле: что попросить принести | `assumed` |
| `podgotovka.podgotovka-vstrechi.bring.hint` | `hint` | Каждый материал с нового абзаца | 90 | — | `material` | — | подсказка поля «Материалы» | `assumed` |
