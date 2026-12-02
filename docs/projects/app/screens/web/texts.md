# texts

Тексты интерфейса кабинета (форма — `docs/projects/_template/screens/_template/texts.md`). Строки держатся голоса продукта
(`docs/projects/app/voice.product.yaml`), общих строк приложений методов, глоссария, словаря действий и норм
ux 07/02: кабинет обращается на «вы», говорит коротко, без кодов и без «мы», о записи — ровно то, что есть. Глагол
действия и имя объекта берутся из словаря и глоссария. Где предела длины нет в ux 07/05 §4.6, он — решение сессии,
пока не известны ширины компонентов дизайн-системы.

Строки проходят линтер (`copy_lint.py texts.md --voice voice.product.yaml`) без ошибок и утверждены владельцем заранее:
«Я тексты все заранее утверждаю, все тексты норм. Я их даже смотреть не буду, всё утверждаю» — слово владельца в окне
оркестратора, 30.11, 02:10, заранее, без просмотра строк. Строка, которую поправили, снова проходит линтер и остаётся
утверждённой (`approved`): так решил владелец.

| key | role | text | maxlen | action | object | group | context | status |
|---|---|---|---|---|---|---|---|---|
| `app.ne-najdeno.title.title` | `title` | Страница не найдена | 50 | — | — | — | заголовок служебного экрана: такого адреса в кабинете нет | `approved` |
| `app.ne-najdeno.body.body` | `body` | Возможно, в адресе опечатка или страницы больше нет | 100 | — | — | — | пояснение служебного экрана | `approved` |
| `app.ne-najdeno.to-projects.link` | `link` | К проектам заказчиков | 40 | — | `project` | — | выход со служебного экрана на стартовый | `approved` |
| `app.vhod.title.title` | `title` | Вход | 30 | — | — | — | заголовок экрана входа: почта и пароль единственного пользователя кабинета | `approved` |
| `app.vhod.email.label` | `label` | Почта | 20 | — | — | поля входа | подпись поля почты на экране входа | `approved` |
| `app.vhod.password.label` | `label` | Пароль | 20 | — | — | поля входа | подпись поля пароля на экране входа | `approved` |
| `app.vhod.submit.action` | `action` | Войти | 20 | — | — | — | кнопка экрана входа | `approved` |
| `app.vhod.submitting.status` | `status` | Вход… | 20 | — | — | — | надпись на кнопке входа, пока кабинет проверяет почту и пароль; кнопка недоступна | `approved` |
| `app.vhod.email-empty.error` | `error` | Введите почту | 60 | — | — | ошибки полей входа | под полем почты: поле пустое | `approved` |
| `app.vhod.email-format.error` | `error` | Введите почту целиком: с «@» и доменом | 60 | — | — | ошибки полей входа | под полем почты: в адресе нет «@» или части после неё; домен без точки и кириллицу кабинет принимает | `approved` |
| `app.vhod.password-empty.error` | `error` | Введите пароль | 60 | — | — | ошибки полей входа | под полем пароля: поле пустое | `approved` |
| `app.vhod.wrong-credentials.inline-message` | `inline-message` | Почта или пароль не подошли. Проверьте раскладку и Caps Lock | 80 | — | — | — | над кнопкой входа: кабинет не принял пару почты и пароля; какое из двух не подошло, не говорит | `approved` |
| `app.seans-zakonchilsya.title.title` | `title` | Сеанс закончился | 50 | — | — | — | заголовок служебного экрана: сеанс входа истёк, данные экрана не показываются | `approved` |
| `app.seans-zakonchilsya.body.body` | `body` | Войдите заново — откроется этот же экран | 100 | — | — | — | пояснение служебного экрана: после входа кабинет возвращает на адрес, с которого ушёл | `approved` |
| `app.seans-zakonchilsya.login.action` | `action` | Войти | 20 | — | — | — | кнопка служебного экрана: ведёт на вход | `approved` |
| `app.shell.projects.link` | `link` | Проекты | 20 | — | `project` | — | первая крошка в шапке на каждом экране: ведёт к проектам заказчиков; на их списке — текущая крошка | `approved` |
| `app.metody.label.aria` | `aria` | Метод: | 20 | — | — | — | скрытое начало имени кнопки метода для экранного чтеца; дальше в имени — код и полное имя открытого метода | `approved` |
| `app.metody.kpo-code.action` | `action` | КПО | 10 | — | — | коды методов | код метода: на кнопке в шапке и в пункте меню методов | `approved` |
| `app.metody.kri-code.action` | `action` | КРИ | 10 | — | — | коды методов | код метода: на кнопке в шапке и в пункте меню методов | `approved` |
| `app.metody.kg-code.action` | `action` | КГ | 10 | — | — | коды методов | код метода: на кнопке в шапке и в пункте меню методов | `approved` |
| `app.metody.swot-code.action` | `action` | SWOT | 10 | — | — | коды методов | код метода: на кнопке в шапке и в пункте меню методов | `approved` |
| `app.metody.kpo-name.action` | `action` | Карта процесса-опыта | 40 | — | — | имена методов | полное имя метода рядом с кодом: на кнопке в шапке и в пункте меню; на `xs` на кнопке — только для экранного чтеца | `approved` |
| `app.metody.kri-name.action` | `action` | Карта реализации историй | 40 | — | — | имена методов | полное имя метода рядом с кодом: на кнопке в шапке и в пункте меню; на `xs` на кнопке — только для экранного чтеца | `approved` |
| `app.metody.kg-name.action` | `action` | Карта гипотез | 40 | — | — | имена методов | полное имя метода рядом с кодом: на кнопке в шапке и в пункте меню; на `xs` на кнопке — только для экранного чтеца | `approved` |
| `app.metody.swot-name.action` | `action` | LinkedSWOT | 40 | — | — | имена методов | полное имя метода рядом с кодом: на кнопке в шапке и в пункте меню; на `xs` на кнопке — только для экранного чтеца | `approved` |
| `app.metody.not-ready.badge` | `badge` | в разработке | 20 | — | — | — | у пункта метода в меню методов, пока метод не подключён к кабинету; пункт недоступен | `approved` |
| `app.metody.not-ready.tooltip` | `tooltip` | Метод ещё не подключён к кабинету | 60 | — | — | — | подсказка недоступного пункта метода: наведение и нажатие показывают причину | `approved` |
| `app.shell.all-maps.action` | `action` | Все карты проекта | 30 | — | `map` | меню карты в крошках | последний пункт меню быстрого выбора в крошке карты: открывает карты проекта | `approved` |
| `app.shell.crumbs.aria` | `aria` | Путь | 20 | — | — | — | имя крошек в шапке для экранного чтеца | `approved` |
| `app.shell.map-switch.aria` | `aria` | Карта: | 20 | — | `map` | — | скрытая часть имени переключателя карты, дальше видно имя карты и статус; вместо крошек; слово владельца 30.11, 20:43 (шапка проще) | `approved` |
| `app.shell.map-switch.read-only.status` | `status` | только чтение | 20 | — | `map` | — | в шапке после имени карты вместо статуса, у карты «Как работать со stit-core»; слово владельца 30.11, 23:19 (Х64) | `approved` |
| `app.shell.project-switch.aria` | `aria` | Проект: | 20 | — | `project` | — | то же на листе карт проекта, когда карта не открыта; слово владельца 30.11, 20:43 (шапка проще) | `approved` |
| `app.shell.theme.aria` | `aria` | Оформление | 30 | — | — | — | имя переключателя оформления в шапке для экранного чтеца | `approved` |
| `app.shell.theme-light.tab` | `tab` | Светлое | 20 | — | — | оформление | пункт переключателя оформления в шапке | `approved` |
| `app.shell.theme-dark.tab` | `tab` | Тёмное | 20 | — | — | оформление | пункт переключателя оформления в шапке | `approved` |
| `app.shell.theme-system.tab` | `tab` | Как в системе | 20 | — | — | оформление | пункт переключателя оформления: как в настройках системы; выбран, пока человек не выбрал другое | `approved` |
| `app.shell.theme-cycle.tooltip` | `tooltip` | Оформление: {state, select, system {как в системе} light {светлое} other {тёмное}} | 40 | — | — | — | одна кнопка с иконкой вместо трёх, она же имя для чтеца: нажатия по кругу — противоположное тому, что на экране, другое, снова «как в системе»; сначала — «как в системе»; слово владельца 30.11, 20:43 (шапка проще) | `approved` |
| `app.shell.help.link` | `link` | Помощь | 20 | — | `hint` | — | ссылка в шапке на статью базы знаний о текущем экране; одна на все экраны | `approved` |
| `app.shell.help.tooltip` | `tooltip` | Помощь | 40 | — | — | — | кнопка со знаком вопроса вместо подписи, она же имя для чтеца; ведёт на статью базы знаний; слово владельца 30.11, 20:43 (шапка проще) | `approved` |
| `app.shell.nav.aria` | `aria` | Разделы | 20 | — | — | — | имя левой панели для экранного чтеца | `approved` |
| `app.shell.nav-map.nav` | `nav` | Карта | 20 | — | `map` | левая панель | пункт левой панели: открытая карта, а без неё — карты проекта; в рельсе — подсказкой у иконки | `approved` |
| `app.shell.nav-changes.nav` | `nav` | Правки | 20 | — | `change` | левая панель | пункт левой панели: неразобранные правки открытой карты | `approved` |
| `app.shell.nav-changes.badge` | `badge` | {count} | 10 | — | `change` | — | {count} — сколько неразобранных правок у открытой карты, со столкновениями; правок нет — счётчика нет | `approved` |
| `app.shell.nav-files.nav` | `nav` | Файлы | 20 | — | — | левая панель | пункт левой панели: подготовки к встречам и выгрузки открытой карты | `approved` |
| `app.shell.nav-knowledge.nav` | `nav` | База знаний | 20 | — | `hint` | левая панель | пункт левой панели: обучение методу и работе с агентом | `approved` |
| `app.shell.nav-toggle.tooltip` | `tooltip` | {state, select, open {Свернуть панель разделов} other {Развернуть панель разделов}} | 40 | — | — | — | {state} — левая панель развёрнута с подписями или свёрнута в рельс иконок; кнопка внизу панели | `approved` |
| `app.shell.side-toggle.tooltip` | `tooltip` | {state, select, open {Скрыть панель} other {Показать панель}} | 40 | — | — | — | {state} — правая панель видна или спрятана к правому краю; кнопка внизу панели, зеркальная кнопке левой; спрятанная панель не теряет выбор и набранное; слова владельца 30.11, 20:31 и 20:33 (панель на всю высоту) | `approved` |
| `app.shell.side-show.aria` | `aria` | Показать панель: {name} | 120 | — | — | — | имя той же кнопки для чтеца, когда панель спрятана; {name} — имя и номер знака или «Находки и серые зоны»; на кнопке видны знак и номер; слова владельца 30.11, 20:31 и 20:33 (панель на всю высоту) | `approved` |
| `app.shell.account.tooltip` | `tooltip` | Меню кабинета | 40 | — | — | — | кнопка с иконкой на верхней панели: в меню подпись и выход | `approved` |
| `app.shell.account.nav` | `nav` | Профиль | 20 | — | — | левая панель | внизу левой панели, открывает меню с подписью и выходом; в узкой панели это подсказка и имя для чтеца; слово владельца 30.11, 21:16 (профиль внизу слева) | `approved` |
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
| `app.shell.toast-close.tooltip` | `tooltip` | Закрыть | 40 | — | — | — | кнопка с иконкой в уведомлении (малая IconButton Toast), у уведомления, которое живёт до закрытия, — единственный способ его убрать | `approved` |
| `app.shell.back-to-list.aria` | `aria` | Назад: {name} | 60 | — | — | — | имя «←» над панелью для чтеца; {name} — список, к которому он возвращает; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `app.demo.not-ready.toast` | `toast` | В макете этого экрана пока нет | 60 | — | — | — | только в макете: уведомление внизу листа на клик, у которого в макете нет доски; второй клик тем же местом его убирает; в коде кабинета строки нет | `approved` |
| `app.demo.no-action.toast` | `toast` | В макете этого действия пока нет | 60 | — | — | — | только в макете: уведомление на клик по команде, которой в макете ещё нет; гаснет само через 6 с | `approved` |
| `app.demo.sample.caption` | `caption` | Пример | 20 | — | — | — | только в макете: нарисованная страница PDF | `approved` |
| `app.demo.not-on-map.caption` | `caption` | В макете на карте только этап «Анализы и итог» | 60 | — | — | — | только в макете: у раскрытой строки «Что разобрать», если её места нет на показанном участке | `approved` |
| `app.demo.no-edit.toast` | `toast` | В макете эту карту только смотрят. Правки — на карте «{map}» | 100 | — | — | — | только в макете: нажатие на правку на любой карте, кроме основной; {map} — название основной карты; слово владельца 30.11, 21:59 (одна оболочка); решение КПО 30.11 (одна строка для всех таких карт) | `approved` |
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
| `proekty.karty-v-proekte.search-empty.empty` | `empty` | Карт с таким названием нет | 120 | — | `map` | — | поиск по названию процесса ничего не нашёл на открытой вкладке | `approved` |
| `proekty.karty-v-proekte.search-reset.action` | `action` | Сбросить поиск | 30 | — | — | — | кнопка в пустом результате поиска: снова все карты вкладки | `approved` |
| `proekty.karty-v-proekte.overflow-many.status` | `status` | Показано {shown} из {total} | 40 | — | `map` | — | {shown} — сколько карт на странице, {total} — сколько всего | `approved` |
| `proekty.karty-v-proekte.read-only.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | карты архивного проекта: правки, удаления и новых карт нет | `approved` |
| `proekty.karty-v-proekte.read-only-projects.link` | `link` | К проектам заказчиков | 40 | — | `project` | — | ссылка у сообщения об архивном проекте | `approved` |
| `proekty.karty-v-proekte.error-action.inline-message` | `inline-message` | {op, select, unarchive {Кабинет не вернул карту из архива} other {Кабинет не удалил карту}} — повторите | 100 | `remove-map` | `map` | — | {op} — что не записалось: удаление или возврат; карта остаётся на своей вкладке | `approved` |
| `proekty.karty-v-proekte.action-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: удаление или возврат карты не записались | `approved` |
| `proekty.karty-v-proekte.map-archived.toast` | `toast` | Карта «{map}» удалена, она в архиве | 60 | `remove-map` | `map` | — | {map} — название процесса; уведомление живёт до закрытия | `approved` |
| `proekty.karty-v-proekte.map-archived-return.action` | `action` | Вернуть из архива | 20 | `unarchive` | `map` | — | кнопка уведомления; то же — в меню карты на вкладке «В архиве» | `approved` |
| `proekty.vse-proekty.loading.title` | `title` | Проекты заказчиков | 50 | — | `project` | — | заголовок экрана, пока список открывается: на него ставят фокус | `approved` |
| `proekty.vse-proekty.loading-initial.status` | `status` | Проекты открываются | 40 | `open` | `project` | — | первый показ списка проектов | `approved` |
| `proekty.vse-proekty.loading-refresh.status` | `status` | Список обновляется | 40 | — | `project` | — | повторный запрос: список проектов остаётся видимым | `approved` |
| `proekty.vse-proekty.error-load.inline-message` | `inline-message` | Кабинет не открыл список проектов: {reason} | 100 | `open` | `project` | — | {reason} — причина словами, от сервера | `approved` |
| `proekty.vse-proekty.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: список проектов не открылся | `approved` |
| `proekty.vse-proekty.empty-first-run.empty` | `empty` | Здесь появятся проекты заказчиков. Проект подключает агент — попросите его подключить стратегию заказчика | 120 | — | `project` | — | первый вход: проектов нет, а подключает их агент | `approved` |
| `proekty.vse-proekty.to-learning.link` | `link` | База знаний и тестовая карта | 40 | — | `map` | — | ссылка в пустом списке проектов в базу знаний | `approved` |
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
| `proekty.karty-proekta.title.title` | `title` | Карты проекта «{project}» | 80 | — | `map` | — | {project} — имя заказчика; заголовок экрана | `approved` |
| `proekty.karty-proekta.add.action` | `action` | Добавить карту | 20 | `add` | `map` | — | главная кнопка экрана, открывает окно новой карты | `approved` |
| `proekty.karty-proekta.active.tab` | `tab` | В работе | 20 | — | `map` | вкладки карт | вкладка списка карт | `approved` |
| `proekty.karty-proekta.archived.tab` | `tab` | В архиве | 20 | — | `map` | вкладки карт | вкладка списка карт: удалённые карты | `approved` |
| `proekty.karty-proekta.search.placeholder` | `placeholder` | Найти карту | 30 | — | `map` | — | поле поиска над карточками карт: ищет по названию процесса | `approved` |
| `proekty.karty-proekta.last-change.caption` | `caption` | Последняя правка: {date} | 40 | — | `change` | — | {date} — когда карту правили последний раз; в карточке карты | `approved` |
| `proekty.karty-proekta.changes.link` | `link` | Неразобранные правки: {count} | 40 | — | `change` | — | {count} — сколько правок агента ждёт ответа; ссылка в карточке карты, правок нет — ссылки нет | `approved` |
| `proekty.karty-proekta.files-only.caption` | `caption` | Карта есть только в файлах стратегии. Перенести её в кабинет можно на листе версии | 100 | `pull` | `map` | — | карта, начатая файлами: в кабинете её ещё нет | `approved` |
| `proekty.karty-proekta.more.tooltip` | `tooltip` | Действия с картой «{map}» | 110 | — | `map` | — | {map} — название процесса; кнопка меню в строке карты | `approved` |
| `proekty.karty-proekta.status.tooltip` | `tooltip` | {status, select, stable {Карту только читают и комментируют} other {Карта собирает поправки, её уточняют}} | 40 | — | `map` | — | {status} — черновик или устойчивая; у статуса в карточке карты; слово владельца 30.11, 18:45 | `approved` |
| `proekty.karty-proekta.modality.tooltip` | `tooltip` | {modality, select, tobe {Целевая конфигурация процесса} hybrid {Из «как есть» собирают «как будет»} other {Реальное положение дел и опыт}} | 40 | — | `map` | — | {modality} — модальность карты: tobe — «как будет», hybrid — гибрид, other — «как есть»; у модальности в карточке карты; слово владельца 30.11, 18:45 | `approved` |
| `proekty.karty-proekta.archived.tooltip` | `tooltip` | Удалённые карты с их подготовками | 40 | — | `map` | — | у вкладки «В архиве»; слово владельца 30.11, 18:45 | `approved` |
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
| `proekty.karty-proekta.map-empty.empty` | `empty` | Карта пока пустая | 40 | — | `map` | — | в карточке на «Картах проекта» вместо снимка карты, когда на карте ещё нет ни одного знака; спокойный вид без кнопки: карту открывают нажатием на карточку; слово владельца 30.11, 22:37 (превью — снимок самой карты) | `approved` |
| `proekty.proekty-zakazchikov.title.title` | `title` | Проекты заказчиков | 50 | — | `project` | — | заголовок стартового экрана | `approved` |
| `proekty.proekty-zakazchikov.active.tab` | `tab` | В работе | 20 | — | `project` | вкладки проектов | вкладка списка проектов; «в работе» — статус проекта | `approved` |
| `proekty.proekty-zakazchikov.archived.tab` | `tab` | В архиве | 20 | — | `project` | вкладки проектов | вкладка списка проектов; «в архиве» — статус проекта | `approved` |
| `karta.element.written.status` | `status` | Записано в {time} | 40 | — | `change` | строка записи | {time} — время последней записи; у панели правки | `approved` |
| `karta.element.kind.caption` | `caption` | {kind, select, point {Ключевая точка} lane {Дорожка} trigger {Триггер} event {Событие} link {Линия} barrier {Барьер} stage {Этап} zone {Серая зона} blank {Белое пятно} corridor {Коридор} map {Табличка карты} other {Элемент карты}} | 30 | — | — | — | {kind} — вид открытого элемента; над его именем в шапке панели | `approved` |
| `karta.element.close.tooltip` | `tooltip` | Закрыть | 40 | — | — | — | кнопка с иконкой в шапке панели элемента, как Esc | `approved` |
| `karta.element.edit.action` | `action` | Изменить | 20 | `edit` | `point` | — | кнопка шапки панели: правка по виду элемента | `approved` |
| `karta.element.comment.action` | `action` | К комментариям | 20 | — | `point` | — | кнопка шапки панели, переводит к полю комментария; записывает «Прокомментировать» под полем; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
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
| `karta.element.read-only-version.link` | `link` | Версия карты | 40 | — | `map` | — | ведёт на лист версии, где карту возвращают в работу | `approved` |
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
| `karta.element.mark-removed.toast` | `toast` | Метка снята | 40 | `recheck` | `mark` | уведомления | уведомление с «Отменить», до закрытия; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.element.mark-removed-undo.action` | `action` | Отменить | 20 | `undo` | `mark` | — | кнопка уведомления: метка возвращается; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.holst.written.status` | `status` | Записано в {time} | 40 | — | `change` | строка записи | {time} — время последней записи; у панели правки | `approved` |
| `karta.holst.findings-open.action` | `action` | Что разобрать | 30 | — | — | — | тот же значок, когда чисел нет; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.holst.comments-open.tooltip` | `tooltip` | Открытые комментарии: {count} | 60 | — | `comment` | — | кнопка с иконкой и числом на нижней панели, она же имя для чтеца; список открывается над кнопкой, второй клик закрывает; слово владельца 30.11, 19:59 (кнопки внизу иконками) | `approved` |
| `karta.holst.version-open.tooltip` | `tooltip` | Версия карты | 40 | — | `map` | — | кнопка с иконкой на нижней панели, ведёт на лист версии; слово владельца 30.11, 19:59 (кнопки внизу иконками) | `approved` |
| `karta.holst.findings-open.tooltip` | `tooltip` | Что разобрать. Правки: {changes}, находки: {findings}, зоны и пятна: {zones} | 80 | — | — | — | значок с суммой на островке, он же имя кнопки; {zones} — серые зоны и белые пятна вместе | `approved` |
| `karta.holst.legend-open.tooltip` | `tooltip` | Легенда | 40 | — | `map` | — | кнопка с иконкой на нижней панели; легенда открывается над кнопкой, второй клик закрывает; слово владельца 30.11, 19:59 (кнопки внизу иконками) | `approved` |
| `karta.holst.summary-open.tooltip` | `tooltip` | Описание карты | 40 | — | `map` | — | кнопка с иконкой на островке рядом с «Легендой»; описание открывается над кнопкой, второй клик закрывает; слово владельца 30.11, 20:43 (модальность как легенда) | `approved` |
| `karta.holst.summary-close.tooltip` | `tooltip` | Закрыть | 40 | — | — | — | крестик окна описания карты; слово владельца 30.11, 21:16 (описание красивым окном) | `approved` |
| `karta.holst.more.tooltip` | `tooltip` | Ещё: комментарии, что разобрать, описание, легенда | 60 | — | — | — | кнопка с иконкой вместо иконок сведений, когда островку мало места; она же имя для чтеца; открывает меню; слова владельца 30.11, 20:31 и 20:33 (панель на всю высоту) | `approved` |
| `karta.holst.more-no-comments.tooltip` | `tooltip` | Ещё: что разобрать, описание, легенда | 60 | — | — | — | та же кнопка «Ещё» на карте без комментариев (например, «Как работать со stit-core», Х64): не называет того, чего у карты нет; версия — внутри описания (Х66) | `approved` |
| `karta.holst.tools.aria` | `aria` | Инструменты карты | 30 | — | `map` | — | имя островка для чтеца: одна остановка Tab, внутри стрелки; слова владельца 30.11, 20:31 и 20:33 (панель на всю высоту) | `approved` |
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
| `karta.holst.read-only-version.link` | `link` | Версия карты | 40 | — | `map` | — | ведёт на лист версии, где карту возвращают в работу | `approved` |
| `karta.holst.read-only-archived.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | вверху окна полотна: карта архивного проекта | `approved` |
| `karta.holst.read-only-guide.inline-message` | `inline-message` | Карта объясняет, как работать со stit-core, поэтому её только читают: править и комментировать её нельзя | 120 | — | `map` | — | вверху окна полотна карты «Как работать со stit-core»; слово владельца 30.11, 23:19 (Х64) | `approved` |
| `karta.holst.read-only-guide.tooltip` | `tooltip` | Карту только читают: она объясняет, как работать со stit-core | 80 | — | `map` | — | у недоступных полей и кнопок правки карты «Как работать со stit-core»; слово владельца 30.11, 23:19 (Х64) | `approved` |
| `karta.holst.element-removed.toast` | `toast` | {kind, select, point {Точка удалена} lane {Дорожка удалена} trigger {Триггер удалён} event {Событие удалено} link {Линия удалена} barrier {Барьер удалён} stage {Этап удалён} zone {Серая зона удалена} corridor {Коридор удалён} other {Элемент удалён}} | 40 | `remove` | `point` | уведомления | {kind} — вид удалённого элемента; уведомление живёт до закрытия | `approved` |
| `karta.holst.element-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления; то же — «Отменить» на панели правки и Ctrl+Z | `approved` |
| `karta.holst.collision-kept.toast` | `toast` | Оставлена действующая, пришедшая отклонена | 60 | `reject` | `change` | уведомления | после «Подтвердить действующую»; уведомление живёт до закрытия | `approved` |
| `karta.holst.collision-kept-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: столкновение возвращается | `approved` |
| `karta.holst.mark-open.aria` | `aria` | {mark}: {name} | 220 | — | — | — | имя нажимаемой отметки у знака для чтеца: {mark} — слова отметки (у комментариев «Комментарии, {count}»), {name} — имя знака; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.versiya-i-vygruzka.title.title` | `title` | Версия карты «{map}» | 120 | — | `map` | — | {map} — название процесса; заголовок листа | `approved` |
| `karta.versiya-i-vygruzka.crumb.nav` | `nav` | Версия карты | 30 | — | `map` | — | последняя крошка в шапке на листе версии | `approved` |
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
| `karta.blok-pod-tochkoj.title.section-title` | `section-title` | Блок под точкой | 50 | — | `point` | — | заголовок блока в панели точки | `approved` |
| `karta.blok-pod-tochkoj.channels.label` | `label` | Каналы | 30 | — | `channel` | разделы блока под точкой | раздел блока в правой панели точки; на карте каналы — строкой под именем точки | `approved` |
| `karta.blok-pod-tochkoj.in.label` | `label` | Вход | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.actions.label` | `label` | Действия | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.barriers.label` | `label` | Барьеры | 30 | — | `barrier` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.means.label` | `label` | Средства | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.out.label` | `label` | Выход | 30 | — | `point` | разделы блока под точкой | раздел блока под точкой | `approved` |
| `karta.blok-pod-tochkoj.table.label` | `label` | Таблица решений | 30 | — | `point` | — | раздел блока под точкой и панели триггера; панель знака карты-примера, 30.11 | `approved` |
| `karta.blok-pod-tochkoj.table-verdict.label` | `label` | Вердикт | 30 | — | `point` | — | последний столбец таблицы решений у точки; панель знака карты-примера, 30.11 | `approved` |
| `karta.blok-pod-tochkoj.table-to.label` | `label` | Куда | 30 | — | `trigger` | — | последний столбец таблицы решений у триггера: узел, куда ведёт строка; панель знака карты-примера, 30.11 | `approved` |
| `karta.blok-pod-tochkoj.feelings.label` | `label` | Чувства | 30 | — | `point` | — | раздел блока под точкой; панель знака карты-примера, 30.11 | `approved` |
| `karta.blok-pod-tochkoj.insights.label` | `label` | Инсайты | 30 | — | `point` | — | раздел блока под точкой; панель знака карты-примера, 30.11 | `approved` |
| `karta.blok-pod-tochkoj.ideas.label` | `label` | Идеи | 30 | — | `point` | — | раздел блока под точкой; панель знака карты-примера, 30.11 | `approved` |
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
| `karta.blok-pod-tochkoj.channels-add.action` | `action` | Добавить канал | 20 | `add` | `channel` | — | «+» раздела «Каналы»; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.blok-pod-tochkoj.actions-add.action` | `action` | Добавить действие | 20 | `add` | `point` | — | «+» раздела «Действия»; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.blok-pod-tochkoj.item-mark.placeholder` | `placeholder` | Пометка | 20 | — | `point` | пометка средства | выбор пометки внутри средства, пока она не выбрана; то же имя у чтеца; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.blok-pod-tochkoj.thoughts.label` | `label` | Мысли | 30 | — | `point` | — | раздел блока под точкой, только чтение; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.blok-pod-tochkoj.item-thing.caption` | `caption` | вещь | 10 | — | `point` | — | пункт входа или выхода — вещь; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.blok-pod-tochkoj.item-remove.aria` | `aria` | Удалить из раздела: {item} | 220 | `remove` | `point` | — | имя кнопки у пункта для чтеца; {item} — его текст; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.blok-pod-tochkoj.barrier-remove.aria` | `aria` | Удалить барьер: {barrier} | 220 | `remove` | `barrier` | — | имя кнопки у барьера для чтеца; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.dvizhenie-po-karte.overview.tab` | `tab` | Общий вид | 20 | — | `map` | уровень подробностей | переключатель уровня: скелет из дорожек, точек и линий | `approved` |
| `karta.dvizhenie-po-karte.details.tab` | `tab` | Подробности | 20 | — | `map` | уровень подробностей | переключатель уровня: подписи и блоки под точками | `approved` |
| `karta.dvizhenie-po-karte.details-switch.label` | `label` | Подробности | 20 | — | `map` | — | маленький переключатель (Switch) на нижней панели вместо пары «Общий вид» — «Подробности»: включён по умолчанию — подписи и блоки под точками, выключен — дорожки, точки и линии; масштаб его не трогает; слово владельца 30.11, 19:16: «маленький переключатель, чтобы он так много места не занимал» | `approved` |
| `karta.dvizhenie-po-karte.details-switch.tooltip` | `tooltip` | Описания под знаками и тексты зон. Выключите — карта сожмётся, останутся имена (Ctrl+Q или Alt+Q) | 100 | — | `map` | — | подсказка при наведении и фокусе на переключатель «Подробности»; клавиши — ещё и в `aria-keyshortcuts` (`Control+Q Alt+Q`), Alt+Q — запасное: в Firefox на Linux Ctrl+Q закрывает браузер; слово владельца 30.11, 19:16: «маленький переключатель, чтобы он так много места не занимал»; 1.12, 19:51: «давай Ctrl Q — это на то, чтобы… подробности» | `approved` |
| `karta.dvizhenie-po-karte.zoom-out.tooltip` | `tooltip` | Отдалить | 40 | `navigate` | `map` | — | кнопка с иконкой на панели вида | `approved` |
| `karta.dvizhenie-po-karte.zoom-out-limit.tooltip` | `tooltip` | Это самый мелкий масштаб — {scale} % | 60 | — | `map` | — | подсказка у недоступной «Отдалить» на нижнем пределе; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.dvizhenie-po-karte.scale.status` | `status` | {scale} % | 12 | — | `map` | — | {scale} — масштаб карты числом | `approved` |
| `karta.dvizhenie-po-karte.zoom-in.tooltip` | `tooltip` | Приблизить | 40 | `navigate` | `map` | — | кнопка с иконкой на панели вида | `approved` |
| `karta.dvizhenie-po-karte.zoom-in-limit.tooltip` | `tooltip` | Это самый крупный масштаб — {scale} % | 60 | — | `map` | — | подсказка у недоступной «Приблизить» на верхнем пределе; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.dvizhenie-po-karte.whole-map.action` | `action` | Вся карта | 20 | `navigate` | `map` | — | вписывает карту в окно; легенда и имена дорожек остаются видны | `approved` |
| `karta.dvizhenie-po-karte.to-point.label` | `label` | К точке | 30 | — | `point` | — | поле номера точки на панели вида | `approved` |
| `karta.dvizhenie-po-karte.to-point.error` | `error` | Точки {number} на карте нет | 70 | — | `point` | — | {number} — введённый номер точки | `approved` |
| `karta.dvizhenie-po-karte.to-point.action` | `action` | Перейти | 20 | `navigate` | `point` | — | ведёт вид карты к точке с введённым номером | `approved` |
| `karta.dvizhenie-po-karte.blocks-in-details.hint` | `hint` | Блоки под точками видны в подробностях | 90 | — | `point` | — | подсказка на общем виде карты | `approved` |
| `karta.dvizhenie-po-karte.zen-toggle.aria` | `aria` | Только карта | 30 | — | `map` | — | имя кнопки дзен-режима на островке для чтеца (иконка без слова); включён режим или нет, говорит `aria-pressed`, поэтому имя одно; слово владельца 30.11, 21:40 (дзен-режим) | `approved` |
| `karta.dvizhenie-po-karte.zen-toggle.tooltip` | `tooltip` | {state, select, on {Показать шапку и разделы (Esc)} other {Только карта}} | 40 | — | `map` | — | подсказка той же кнопки: {state} — режим включён или нет; слово владельца 30.11, 21:40 (дзен-режим) | `approved` |
| `karta.istoriya-pravok.loading-initial.status` | `status` | История правок открывается | 40 | `open` | `change` | — | первый показ истории в панели элемента | `approved` |
| `karta.istoriya-pravok.error-load.inline-message` | `inline-message` | Кабинет не открыл историю правок. Остальное работает | 100 | `open` | `change` | — | журнал правок не ответил, панель работает | `approved` |
| `karta.istoriya-pravok.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: история правок не открылась | `approved` |
| `karta.istoriya-pravok.empty-first-run.empty` | `empty` | Правок у элемента ещё нет | 120 | — | `change` | — | у элемента нет ни одной правки | `approved` |
| `karta.istoriya-pravok.title.section-title` | `section-title` | История правок: {count} | 50 | — | `change` | — | {count} — сколько правок у элемента, у таблички — у карты; раздел свёрнут до счётчика | `approved` |
| `karta.istoriya-pravok.before.label` | `label` | Было | 30 | — | `change` | было и стало | значение до правки | `approved` |
| `karta.istoriya-pravok.after.label` | `label` | Стало | 30 | — | `change` | было и стало | значение после правки | `approved` |
| `karta.istoriya-pravok.decided.label` | `label` | Ответ по правке | 30 | — | `change` | — | у правки агента: кто и когда ответил | `approved` |
| `karta.istoriya-pravok.link-claim.caption` | `caption` | Пояснение связи | 30 | — | `method-link` | — | поле в истории: пояснение подтвердили; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.istoriya-pravok.item-channel.caption` | `caption` | {section}: канал | 40 | — | `channel` | — | поле в истории: канал пункта; {section} — раздел блока; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.istoriya-pravok.item-mark.caption` | `caption` | {section}: пометка | 40 | — | `point` | — | поле в истории: пометка средства; {section} — раздел блока; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.karta-processa.title.title` | `title` | Карта «{map}» | 100 | — | `map` | — | {map} — название процесса; заголовок экранов полотна | `approved` |
| `karta.karta-processa.version.link` | `link` | Версия карты | 40 | — | `map` | — | ссылка в описании карты на лист версии | `approved` |
| `karta.karta-processa.purpose.label` | `label` | Цель картирования | 30 | — | `map` | — | поле описания карты над ней | `approved` |
| `karta.karta-processa.modality.label` | `label` | Модальность | 30 | — | `map` | — | поле описания карты над ней | `approved` |
| `karta.karta-processa.boundary.label` | `label` | Граница | 30 | — | `map` | — | поле описания карты: с чего процесс начинается и чем кончается | `approved` |
| `karta.karta-processa.summary-toggle.tooltip` | `tooltip` | {state, select, open {Свернуть описание} other {Развернуть описание}} | 40 | — | `map` | — | {state} — описание карты развёрнуто или свёрнуто до строки с названием и статусом | `approved` |
| `karta.karta-processa.summary-hide.tooltip` | `tooltip` | Убрать описание | 40 | — | `map` | — | кнопка в первой строке описания карты: описание уходит, карте — больше места | `approved` |
| `karta.karta-processa.summary-show.tooltip` | `tooltip` | Показать описание карты | 40 | — | `map` | — | кнопка у левого верхнего угла окна полотна, когда описание убрано | `approved` |
| `karta.karta-processa.open-comments.section-title` | `section-title` | Открытые комментарии: {count} | 50 | — | `comment` | — | {count} — сколько открытых комментариев на карте; раскрывает список под шапкой | `approved` |
| `karta.karta-processa.legend.section-title` | `section-title` | Легенда | 50 | — | `map` | — | заголовок вида «Легенда» правой панели; под ним — знаки карты, каналы и раздел «Клавиши» | `approved` |
| `karta.karta-processa.legend-channel.label` | `label` | канал точки | 40 | — | `channel` | легенда: каналы | строка легенды (вид «Легенда» правой панели): образец — плашка со значком и словом, как под именем точки | `approved` |
| `karta.karta-processa.legend-channel.tooltip` | `tooltip` | Канал точки — значок и слово. Плашки стоят под именем точки в обоих видах, полное имя — в подсказке плашки | 140 | — | `channel` | — | подсказка на обеих клетках строки легенды «канал точки», как у знаков | `approved` |
| `karta.karta-processa.legend-channel-in.label` | `label` | вход | 40 | — | `channel` | легенда: каналы | строка легенды: образец — горящая плашка со значком «Вход» | `approved` |
| `karta.karta-processa.legend-channel-out.label` | `label` | выход | 40 | — | `channel` | легенда: каналы | строка легенды: образец — горящая плашка со значком «Выход» | `approved` |
| `karta.karta-processa.legend-channel-both.label` | `label` | вход и выход | 40 | — | `channel` | легенда: каналы | строка легенды: образец — горящая плашка со значками «Вход» и «Выход» | `approved` |
| `karta.karta-processa.legend-channel-tmp.label` | `label` | временная плашка | 40 | — | `channel` | легенда: каналы | строка легенды: образец — горящая плашка в конце строки; пока точка выбрана, у точки или соседа появляется канал, которого нет среди её каналов | `approved` |
| `karta.karta-processa.legend-channel-lit.tooltip` | `tooltip` | Плашка горит, пока точка выбрана: у неё — каналы входа и выхода, у соседей — каналы передачи. Временная — канала нет среди каналов точки | 140 | — | `channel` | — | подсказка на клетках четырёх строк легенды о горящих плашках (вход, выход, оба, временная) | `approved` |
| `karta.karta-processa.legend-keys.section-title` | `section-title` | Клавиши | 30 | — | `map` | — | заголовок раздела под легендой знаков в виде «Легенда» правой панели: клавиши холста, только те, что есть в коде | `approved` |
| `karta.karta-processa.legend-key-arrows.label` | `label` | Стрелки | 20 | — | — | клавиши: имена | клавиши строки раздела «Клавиши»; фокус на знаке карты | `approved` |
| `karta.karta-processa.legend-key-arrows.caption` | `caption` | перейти к соседнему знаку: вправо и влево — по дорожке, вверх и вниз — на соседнюю | 120 | — | `point` | клавиши: что делают | что делает: signKey — вправо и влево ближайший знак своей дорожки, вверх и вниз — ближайший столбец соседней | `approved` |
| `karta.karta-processa.legend-key-enter.label` | `label` | Enter | 20 | — | — | клавиши: имена | клавиша строки; на знаке работает и пробел (кнопка) | `approved` |
| `karta.karta-processa.legend-key-enter.caption` | `caption` | выбрать знак и открыть его панель, ещё раз — снять выбор | 120 | — | `point` | клавиши: что делают | pick(): Enter показывает панель, даже скрытую; второе нажатие на выбранном при видимой панели снимает выбор; в режиме «Соединить» выбирает концы линии | `approved` |
| `karta.karta-processa.legend-key-menu.label` | `label` | Shift+F10 | 20 | — | — | клавиши: имена | клавиша строки; так же — клавиша меню | `approved` |
| `karta.karta-processa.legend-key-menu.caption` | `caption` | открыть меню знака; в нём стрелки, Home и End, Tab закрывает | 120 | — | `point` | клавиши: что делают | Shift+F10 и ContextMenu на знаке — меню знака (у знаков, где оно есть) | `approved` |
| `karta.karta-processa.legend-key-delete.label` | `label` | Delete | 20 | — | — | клавиши: имена | клавиша строки | `approved` |
| `karta.karta-processa.legend-key-delete.caption` | `caption` | удалить выбранный знак | 120 | `delete` | `point` | клавиши: что делают | removeSel(): не в поле, без Ctrl, Alt и Shift | `approved` |
| `karta.karta-processa.legend-key-undo.label` | `label` | Ctrl+Z | 20 | — | — | клавиши: имена | клавиша строки; на Mac — и Cmd+Z (код берёт Ctrl или Cmd) | `approved` |
| `karta.karta-processa.legend-key-undo.caption` | `caption` | отменить последнюю правку карты; в поле — сначала незаписанный текст | 120 | `undo` | `change` | клавиши: что делают | undo(): фокус где угодно на экране карты | `approved` |
| `karta.karta-processa.legend-key-esc.label` | `label` | Esc | 20 | — | — | клавиши: имена | клавиша строки | `approved` |
| `karta.karta-processa.legend-key-esc.caption` | `caption` | закрыть по шагам: меню, карточку, режим, поле, строку, список, панель, выбор | 140 | — | `map` | клавиши: что делают | onKey: Esc делает первое подходящее изнутри наружу — карточка, меню, «Добавить», поповер, панель, режим, поле панели, строка разбора, список справа, панель, выбор | `approved` |
| `karta.karta-processa.legend-key-details.label` | `label` | Ctrl+Q, Alt+Q | 20 | — | — | клавиши: имена | клавиши строки, как в подсказке переключателя «Подробности» | `approved` |
| `karta.karta-processa.legend-key-details.caption` | `caption` | убрать или вернуть подробности — описания под знаками | 120 | — | `map` | клавиши: что делают | putQ(): фокус на карте или на островке, не в поле и не при открытом меню | `approved` |
| `karta.karta-processa.legend-key-search.label` | `label` | / | 20 | — | — | клавиши: имена | клавиша строки; в русской раскладке на ней точка — код принимает и её | `approved` |
| `karta.karta-processa.legend-key-search.caption` | `caption` | открыть поиск по карте | 120 | `search` | `map` | клавиши: что делают | psShow(): фокус на холсте, знаке, линии или подписи; не в поле и не в режиме | `approved` |
| `karta.karta-processa.legend-key-zoom.label` | `label` | + − 0 | 20 | — | — | клавиши: имена | клавиши строки: «+» и «=», «−» и «_», «0» | `approved` |
| `karta.karta-processa.legend-key-zoom.caption` | `caption` | сделать карту крупнее, мельче или показать целиком | 120 | — | `map` | клавиши: что делают | zoomBtn(±1) и fitMap(): не в поле, без Ctrl и Alt | `approved` |
| `karta.karta-processa.legend-key-island.label` | `label` | Tab, стрелки | 20 | — | — | клавиши: имена | клавиши строки об островке | `approved` |
| `karta.karta-processa.legend-key-island.caption` | `caption` | пройти по кнопкам островка: стрелки, Home и End; в меню Tab закрывает | 140 | — | `map` | клавиши: что делают | rove() и tools(): у островка одна остановка Tab; меню «Добавить» и «Ещё» — стрелки, Home, End | `approved` |
| `karta.karta-processa.legend-key-lists.label` | `label` | ↑ ↓ Home End | 20 | — | — | клавиши: имена | клавиши строки о списках справа; строку можно не брать — она не про холст | `approved` |
| `karta.karta-processa.legend-key-lists.caption` | `caption` | перейти между строками в списках правой панели; Esc сворачивает строку | 120 | — | `map` | клавиши: что делают | rzKeys() и поиск: «Что разобрать», комментарии, найденное | `approved` |
| `karta.karta-processa.legend-toggle.tooltip` | `tooltip` | {state, select, open {Свернуть легенду} other {Развернуть легенду}} | 40 | — | `map` | — | {state} — развёрнута ли легенда; кнопка с иконкой у легенды | `approved` |
| `karta.karta-processa.change-mark.badge` | `badge` | Правка агента | 20 | — | `change` | отметки у знака | отметка у знака с правкой агента без ответа; видна и на показе | `approved` |
| `karta.karta-processa.recheck-mark.badge` | `badge` | Перепроверить | 20 | — | `mark` | отметки у знака | отметка у знака с меткой «перепроверить» | `approved` |
| `karta.karta-processa.pending-mark.badge` | `badge` | Не записано | 20 | — | `change` | отметки у знака | отметка у знака, правку которого кабинет не записал | `approved` |
| `karta.karta-processa.sign-point.tooltip` | `tooltip` | Ключевая точка — участник решает, что-то меняется или участники встречаются | 100 | — | `point` | — | подсказка при наведении и фокусе: залитый круг на ряду дорожки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-point-outside.tooltip` | `tooltip` | Точка вне контроля — на ближайшем шаге на неё не влияют. Почему — первой строкой под ней | 100 | — | `point` | — | подсказка при наведении и фокусе: круг без заливки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-point-optional.tooltip` | `tooltip` | Опциональная точка — бывает не всегда, «шляпка» её обходит. Когда бывает — под точкой | 100 | — | `point` | — | подсказка при наведении и фокусе: точка с дугой-«шляпкой» над ней; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-point-joint.tooltip` | `tooltip` | Совместная точка — с участником без своей дорожки, он назван над точкой | 100 | — | `point` | — | подсказка при наведении и фокусе: пиктограммы и «+ Имя» над точкой; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-wip.tooltip` | `tooltip` | В разработке — этот узел ещё прорабатывают | 100 | — | — | — | подсказка при наведении и фокусе: кольцо вокруг знака; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-trigger.tooltip` | `tooltip` | Триггер — развилка: по ответу на вопрос поток идёт по одной или нескольким веткам | 100 | — | `trigger` | — | подсказка при наведении и фокусе: большой ромб; вопрос — на месте подписи; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-trigger-table.tooltip` | `tooltip` | Таблица решений — каждая строка ведёт поток в свой узел | 100 | — | `trigger` | — | подсказка при наведении и фокусе: таблица справа от ромба триггера; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-event-start.tooltip` | `tooltip` | Старт — событие, с которого начинается цепочка | 100 | — | `event` | — | подсказка при наведении и фокусе: малый ромб в начале цепочки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-event-milestone.tooltip` | `tooltip` | Веха — ориентир по результату. Ножка ведёт к точке, где он получен | 100 | — | `event` | — | подсказка при наведении и фокусе: малый ромб в ряду вех с точечной ножкой вниз; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-event-control.tooltip` | `tooltip` | Управляющее событие — запускает одну или несколько цепочек | 100 | — | `event` | — | подсказка при наведении и фокусе: малый ромб на ряду после точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-event-signal.tooltip` | `tooltip` | Внешний сигнал — событие за границей системы. Источник и код — под именем | 100 | — | `event` | — | подсказка при наведении и фокусе: малый ромб с источником и кодом серым; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-event-notch.tooltip` | `tooltip` | Зарубка — результат, который пока не проектируют | 100 | — | `event` | — | подсказка при наведении и фокусе: малый ромб на дорожке без точек; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-event.tooltip` | `tooltip` | Событие — мгновенное изменение: старт, веха, управляющее событие, зарубка или внешний сигнал | 100 | — | `event` | — | подсказка при наведении и фокусе: общий знак события — в легенде и в статье Базы знаний; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-edge-start.tooltip` | `tooltip` | Начало — здесь процесс входит в карту | 100 | — | — | — | подсказка при наведении и фокусе: стрелка границы входит в узел слева; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-edge-continue.tooltip` | `tooltip` | Продолжение — карта обрезана, процесс идёт дальше | 100 | — | — | — | подсказка при наведении и фокусе: стрелка границы выходит из узла вправо; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.sign-custom.tooltip` | `tooltip` | Свой знак карты: {meaning} | 100 | — | `map` | — | подсказка при наведении и фокусе: {meaning} — смысл знака из легенды карты; знак — из «Своих знаков» паспорта; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-flow-solid.tooltip` | `tooltip` | Сплошная линия тока — переход обеспечен, ничто не держит поток | 100 | — | `link` | — | подсказка при наведении и фокусе: сплошная линия между узлами; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-flow-dashed.tooltip` | `tooltip` | Штриховая линия тока — переход пока не обеспечен: может прерваться или затянуться | 100 | — | `link` | — | подсказка при наведении и фокусе: штриховая линия; что держит — в её подписи; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-handover.tooltip` | `tooltip` | Передача хода без встречи — участник закончил свою часть, следующий продолжает у себя | 100 | — | `link` | — | подсказка при наведении и фокусе: линия тока уходит в чужую дорожку со скруглёнными изломами; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-back.tooltip` | `tooltip` | Возврат — поток идёт назад, и ранняя точка проходит так же, как в первый раз | 100 | — | `link` | — | подсказка при наведении и фокусе: дуга над рядом со стрелкой в раннюю точку; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-parallel.tooltip` | `tooltip` | Параллельные ветки — поток идёт по ним разом, без развилки | 100 | — | `link` | — | подсказка при наведении и фокусе: скруглённые ответвления вниз без ромба; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-whisker.tooltip` | `tooltip` | Вход вне основного сценария — ещё один старт, который ведёт прямо в эту точку | 100 | — | `link` | — | подсказка при наведении и фокусе: точечная дуга-«ус», вливается в линию перед точкой; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-interaction-sync.tooltip` | `tooltip` | Взаимодействие — участники в одной ситуации одновременно: встреча, звонок, приём | 100 | — | `link` | — | подсказка при наведении и фокусе: точечная вертикаль без стрелок; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-interaction-directed.tooltip` | `tooltip` | Направленное взаимодействие — передача сигнала, вещи или документа. Стрелка — у получателя | 100 | — | `link` | — | подсказка при наведении и фокусе: точечная вертикаль со стрелкой; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-interaction-delay.tooltip` | `tooltip` | Взаимодействие с задержкой — получатель получает позже. Время и причина — на линии | 100 | — | `link` | — | подсказка при наведении и фокусе: точечная наклонная линия; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.area-grey-zone.tooltip` | `tooltip` | Серая зона — понимание мутное. Пока она есть, карта не закончена | 100 | — | `zone` | — | подсказка при наведении и фокусе: полупрозрачная серая плашка; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.area-blank.tooltip` | `tooltip` | Белое пятно — понимания нет. Пока оно есть, карта не закончена | 100 | — | `zone` | — | подсказка при наведении и фокусе: штриховой контур с «?» в центре; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.area-corridor.tooltip` | `tooltip` | Коридор — между двумя событиями в любой момент возможны отмена, отказ или возврат | 100 | — | `corridor` | — | подсказка при наведении и фокусе: светлая полоса в ряду вех; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.area-stage.tooltip` | `tooltip` | Этап — отрезок процесса: начинается своим первым узлом и длится до следующего этапа | 100 | — | `stage` | — | подсказка при наведении и фокусе: подпись прописными над дорожками; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.area-lane.tooltip` | `tooltip` | Дорожка участника. Каждая следующая обслуживает ту, что выше | 100 | — | `lane` | — | подсказка при наведении и фокусе: заголовок дорожки слева; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-channels.tooltip` | `tooltip` | Каналы — русла, по которым идут люди, вещи и информация | 100 | — | `channel` | — | подсказка при наведении и фокусе: заголовок раздела «Каналы» в блоке правой панели точки; на карте каналы — строкой под именем точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-in.tooltip` | `tooltip` | Вход — данные и вещи, которые есть до точки | 100 | — | `point` | — | подсказка при наведении и фокусе: заголовок раздела в блоке под точкой и в блоке правой панели точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-actions.tooltip` | `tooltip` | Действия — что участник делает в точке | 100 | — | `point` | — | подсказка при наведении и фокусе: заголовок раздела в блоке под точкой и в блоке правой панели точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-barriers.tooltip` | `tooltip` | Барьер — что мешает участнику в этой точке. После «→» — средство его снять | 100 | — | `barrier` | — | подсказка при наведении и фокусе: заголовок раздела в блоке под точкой и в блоке правой панели точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-means.tooltip` | `tooltip` | Средства — чем точка работает: инструменты, системы, оснащение | 100 | — | `point` | — | подсказка при наведении и фокусе: заголовок раздела в блоке под точкой и в блоке правой панели точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-out.tooltip` | `tooltip` | Выход — что получается в точке: данные, вещи, решение или состояние человека | 100 | — | `point` | — | подсказка при наведении и фокусе: заголовок раздела в блоке под точкой и в блоке правой панели точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-means-status.tooltip` | `tooltip` | {status, select, ready {Есть — уже работает} building {Строим — решено построить} other {Кандидат — предложено, не решено}} | 100 | — | `point` | — | подсказка при наведении и фокусе: {status} — пометка средства: есть, строим или кандидат; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-whisker-event.tooltip` | `tooltip` | Ус к событию — событие наступает по итогу этой точки и запускает свои цепочки | 100 | — | `link` | — | подсказка при наведении: точечная дуга без стрелки от точки к управляющему событию или внешнему сигналу; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.line-channel.tooltip` | `tooltip` | Канал перехода — русло, по которому идут люди, вещи или информация | 100 | — | `channel` | — | подсказка при наведении: имя канала мелко серым вдоль линии; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.node-channel.tooltip` | `tooltip` | Канал: {channel} | 140 | — | `channel` | — | подсказка при наведении у плашки канала под именем точки, в обоих видах; с клавиатуры и чтецу каналы — в описании знака и в разделе «Каналы» правой панели точки; {channel} — полное имя канала, а с пояснением — «имя — пояснение»; слово владельца 1.12: подписи каналов облегчают чтение карты | `approved` |
| `karta.karta-processa.node-channels.aria` | `aria` | Каналы: {channels} | 200 | — | `channel` | — | описание знака точки для чтеца (aria-description), в обоих видах; {channels} — полные имена каналов через запятую | `approved` |
| `karta.karta-processa.node-channel-in.tooltip` | `tooltip` | Вход по каналу: {channel} | 140 | — | `channel` | — | подсказка при наведении у подсвеченной плашки канала, по которому приходит вход, — у выбранной точки и её соседей, в «Подробностях»; {channel} — имя канала, с пояснением — «имя — пояснение»; слово владельца 1.12: каналы, по которым приходит и уходит информация, подсвечиваются; вход и выход не пишем — только каналы | `approved` |
| `karta.karta-processa.node-channel-out.tooltip` | `tooltip` | Выход по каналу: {channel} | 140 | — | `channel` | — | подсказка при наведении у подсвеченной плашки канала, по которому уходит выход, — у выбранной точки и её соседей, в «Подробностях»; {channel} — имя канала, с пояснением — «имя — пояснение» | `approved` |
| `karta.karta-processa.node-channels-in.aria` | `aria` | Вход по каналам: {channels} | 200 | — | `channel` | — | добавка к описанию знака для чтеца, пока точка выбрана или соседствует с выбранной и у неё подсвечены каналы входа; {channels} — имена через запятую | `approved` |
| `karta.karta-processa.node-channels-out.aria` | `aria` | Выход по каналам: {channels} | 200 | — | `channel` | — | добавка к описанию знака для чтеца, пока точка выбрана или соседствует с выбранной и у неё подсвечены каналы выхода; {channels} — имена через запятую | `approved` |
| `karta.karta-processa.block-condition.tooltip` | `tooltip` | Когда бывает — при каком условии проходят опциональную точку | 100 | — | `point` | — | подсказка при наведении: заголовок раздела в блоке под опциональной точкой; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-outside.tooltip` | `tooltip` | Вне контроля — почему на точку не влияют на ближайшем шаге | 100 | — | `point` | — | подсказка при наведении: заголовок раздела в блоке под точкой вне контроля; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-table.tooltip` | `tooltip` | Таблица решений — какие условия к какому вердикту ведут. Поток из точки идёт одной линией | 100 | — | `point` | — | подсказка при наведении: заголовок раздела «Таблица решений» в блоке под точкой; при наведении и фокусе — в блоке правой панели триггера; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-thoughts.tooltip` | `tooltip` | Мысли — что участник думает в этой точке, его словами | 100 | — | `point` | — | подсказка при наведении: заголовок раздела в блоке под точкой; при наведении и фокусе — у заголовка раздела в блоке правой панели точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-feelings.tooltip` | `tooltip` | Чувства — что участник чувствует в этой точке | 100 | — | `point` | — | подсказка при наведении: заголовок раздела в блоке под точкой; при наведении и фокусе — у заголовка раздела в блоке правой панели точки; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-insights.tooltip` | `tooltip` | Инсайты — что команда поняла о точке на сессии | 100 | — | `point` | — | подсказка при наведении: заголовок раздела в блоке под точкой; при наведении и фокусе — у заголовка раздела в блоке правой панели точки; на примере его нет; слово владельца 30.11, 18:45 | `approved` |
| `karta.karta-processa.block-ideas.tooltip` | `tooltip` | Идеи — что можно изменить в этой точке | 100 | — | `point` | — | подсказка при наведении: заголовок раздела в блоке под точкой; при наведении и фокусе — у заголовка раздела в блоке правой панели точки; на примере его нет; слово владельца 30.11, 18:45 | `approved` |
| `karta.kommentarii-elementa.title.section-title` | `section-title` | Комментарии: {count} | 50 | — | `comment` | — | {count} — сколько комментариев у элемента | `approved` |
| `karta.kommentarii-elementa.reply.action` | `action` | Ответить | 20 | — | `comment` | — | кнопка у комментария: над полем «Ответ на комментарий», курсор в поле; записывает «Прокомментировать» под полем; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.kommentarii-elementa.resolve.action` | `action` | Решить комментарий | 30 | `resolve` | `comment` | — | кнопка у открытого комментария | `approved` |
| `karta.kommentarii-elementa.reopen.action` | `action` | Открыть снова | 20 | `reopen-comment` | `comment` | — | кнопка у решённого комментария | `approved` |
| `karta.kommentarii-elementa.remove.tooltip` | `tooltip` | Удалить комментарий | 40 | `remove` | `comment` | — | без окна; вернуть — «Отменить» | `approved` |
| `karta.kommentarii-elementa.reply-to.caption` | `caption` | Ответ на комментарий: {author}, {time} | 70 | — | `comment` | — | {author} — подпись первой записи, {time} — когда она записана; над полем, когда отвечают | `approved` |
| `karta.kommentarii-elementa.reply-cancel.action` | `action` | Отмена | 20 | — | `comment` | — | кнопка у строки «Ответ на комментарий»: поле снова для нового комментария, введённое остаётся; то же делает Esc; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.kommentarii-elementa.at-point.caption` | `caption` | Комментарий встанет у точки «{point}»: у {kind, select, link {линии} other {барьера}} нет своего адреса | 100 | — | `comment` | — | {point} — имя и номер точки, {kind} — линия или барьер; над полем | `approved` |
| `karta.kommentarii-elementa.text.label` | `label` | Комментарий | 30 | — | `comment` | — | поле комментария внизу блока | `approved` |
| `karta.kommentarii-elementa.text.hint` | `hint` | Вопрос, сомнение или поправка — себе и тому, кому передадут карту | 90 | — | `comment` | — | подсказка поля комментария | `approved` |
| `karta.kommentarii-elementa.text.error` | `error` | Введите текст комментария | 70 | — | `comment` | — | ошибка поля: пусто | `approved` |
| `karta.kommentarii-elementa.comment.action` | `action` | Прокомментировать | 20 | `comment` | `point` | — | кнопка под полем комментария | `approved` |
| `karta.kommentarii-elementa.at-sign.caption` | `caption` | Комментарий встанет у {sign, select, event {события} trigger {триггера} other {точки}} «{point}»: у {kind, select, link {линии} other {барьера}} нет своего адреса | 100 | — | `comment` | — | {sign} — вид знака, {point} — его имя и номер; заменит `at-point.caption`, где всегда «у точки»; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.kommentarii-elementa.status-open.caption` | `caption` | открыт | 12 | — | `comment` | — | метка открытого комментария в панели элемента; слово владельца 30.11, 22:41 (правая панель как в образце) | `approved` |
| `karta.kommentarii-elementa.status-done.caption` | `caption` | решён: {author}, {time} | 50 | — | `comment` | — | метка решённого комментария в панели элемента; {author} — кто решил, {time} — когда; слово владельца 30.11, 22:41 (правая панель как в образце) | `approved` |
| `karta.kommentarii-karty.title.section-title` | `section-title` | Комментарии карты | 40 | — | `comment` | — | заголовок правой панели под иконкой комментариев на островке; он же подпись «←» над панелью элемента, открытой из списка; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.kommentarii-karty.open.section-title` | `section-title` | Открытые: {count} | 40 | — | `comment` | — | {count} — открытые треды карты; первый раздел списка, открыт; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.kommentarii-karty.done.section-title` | `section-title` | Решённые: {count} | 40 | — | `comment` | — | {count} — решённые треды; раздел есть, только если они есть, сначала свёрнут; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.kommentarii-karty.empty.empty` | `empty` | Комментариев нет. Вопрос или сомнение оставляют у элемента: выберите знак и откройте «Комментарии» | 120 | — | `comment` | — | на карте нет ни одного треда; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.kommentarii-karty.open-empty.empty` | `empty` | Открытых нет: все решены | 60 | — | `comment` | — | раздел «Открытые» пуст, решённые есть; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.kommentarii-karty.replies.caption` | `caption` | {count, plural, one {# ответ} few {# ответа} many {# ответов} other {# ответа}} | 20 | — | `comment` | — | в строке треда после автора и времени, если на него ответили; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.metki.title.section-title` | `section-title` | Метки «перепроверить» | 50 | — | `mark` | — | заголовок блока в панели элемента | `approved` |
| `karta.metki.recheck.inline-message` | `inline-message` | Перепроверить: то, на что элемент опирается, изменилось | 100 | — | `mark` | — | метка у элемента; ниже — что изменилось и что проверить, кто и когда поставил | `approved` |
| `karta.metki.recheck.action` | `action` | Снять метку | 20 | `recheck` | `mark` | — | кнопка у метки: проверили, элемент держится | `approved` |
| `karta.metki.add.section-title` | `section-title` | Добавить метку | 50 | `add` | `mark` | — | раскрывает поле новой метки, когда метки нет | `approved` |
| `karta.metki.why.label` | `label` | Что изменилось и что проверить | 40 | — | `mark` | — | поле новой метки | `approved` |
| `karta.metki.why.error` | `error` | Укажите, что изменилось и что проверить | 70 | — | `mark` | — | ошибка поля: пусто | `approved` |
| `karta.metki.add.action` | `action` | Добавить метку | 20 | `add` | `mark` | — | кнопка под полем новой метки | `approved` |
| `karta.metki.no-mark.empty` | `empty` | Метки нет | 60 | — | `mark` | — | в разделе меток, когда метки нет; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.nakhodki-i-probely.loading-initial.status` | `status` | Проверка карты идёт | 40 | — | `finding` | — | панель находок, первый показ | `approved` |
| `karta.nakhodki-i-probely.error-load.inline-message` | `inline-message` | Кабинет не открыл находки проверки. Остальное работает | 100 | `open` | `finding` | — | панель находок: проверка не ответила, карта работает | `approved` |
| `karta.nakhodki-i-probely.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения панели находок | `approved` |
| `karta.nakhodki-i-probely.empty-first-run.empty` | `empty` | Находок нет | 120 | — | `finding` | — | панель находок пуста | `approved` |
| `karta.nakhodki-i-probely.not-run.caption` | `caption` | {kind, select, check {Проверка карты ещё не запускалась} other {Смысловой аудит ещё не запускали}} | 70 | — | `finding` | — | {kind} — какой род находок ещё не запускали; под пустым состоянием | `approved` |
| `karta.nakhodki-i-probely.title.section-title` | `section-title` | Что разобрать | 50 | — | — | — | заголовок правой панели под значком с суммой; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.nakhodki-i-probely.next-zone.action` | `action` | К следующей зоне | 20 | `navigate` | `zone` | — | ведёт вид к следующей серой зоне или белому пятну | `approved` |
| `karta.nakhodki-i-probely.zone-position.status` | `status` | Зона {position} из {count} | 40 | — | `zone` | — | у «К следующей зоне» после перехода; после последней — снова первая; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.nakhodki-i-probely.spot-zone.caption` | `caption` | {kind} · {position} из {count} | 40 | — | `zone` | — | ярлык у рамки места на карте, пока открыт разбор зоны: {kind} — «Серая зона» или «Белое пятно», {position} — которая по порядку, {count} — сколько серых зон и белых пятен на карте; рядом «×»; слово владельца 01.12, 00:15 (проще понять, стиль оставить) | `approved` |
| `karta.nakhodki-i-probely.spot-off.tooltip` | `tooltip` | Снять подсветку | 40 | — | `zone` | — | «×» на ярлыке у рамки места: рамка уходит, справа снова список; то же — Esc; слово владельца 01.12, 00:15 | `approved` |
| `karta.nakhodki-i-probely.no-zones.tooltip` | `tooltip` | Серых зон и белых пятен на карте нет | 60 | — | `zone` | — | подсказка у недоступной «К следующей зоне»; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.nakhodki-i-probely.collapse.tooltip` | `tooltip` | Свернуть панель | 40 | — | — | — | кнопка с иконкой в шапке панели; открывает её снова «Находки и серые зоны» | `approved` |
| `karta.nakhodki-i-probely.findings.section-title` | `section-title` | Находки проверки: {count} | 50 | — | `finding` | — | {count} — сколько находок; раздел свёрнут до счётчика | `approved` |
| `karta.nakhodki-i-probely.kind-check.badge` | `badge` | Проверка карты | 20 | — | `finding` | род находки | находка утилиты метода | `approved` |
| `karta.nakhodki-i-probely.kind-audit.badge` | `badge` | Смысловой аудит | 20 | — | `finding` | род находки | находка смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.risk.label` | `label` | Чем грозит | 30 | — | `finding` | части находки | часть находки смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.suggestion.label` | `label` | Как исправить | 30 | — | `finding` | части находки | часть находки смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.evidence.label` | `label` | Основание | 30 | — | `finding` | части находки | часть находки смыслового аудита | `approved` |
| `karta.nakhodki-i-probely.zones.section-title` | `section-title` | Серые зоны и белые пятна: {count} | 50 | — | `zone` | — | {count} — сколько серых зон и белых пятен; слово владельца 01.12, 00:15: два белых пятна стояли под «Серыми зонами» | `approved` |
| `karta.nakhodki-i-probely.changes.section-title` | `section-title` | Неразобранные правки: {count} | 50 | — | `change` | — | {count} — правки без ответа; первый раздел панели; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.nakhodki-i-probely.zones-empty.empty` | `empty` | Серых зон и белых пятен на карте нет | 120 | — | `zone` | — | пустой раздел зон; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.nakhodki-i-probely.ask-who.label` | `label` | Кого спросить | 30 | — | `zone` | — | раскрытая зона: роли из подготовки к встрече; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.nakhodki-i-probely.ask-what.label` | `label` | Что спросить | 30 | — | `zone` | — | раскрытая зона: вопросы из подготовки к встрече; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.nakhodki-i-probely.zone-span.caption` | `caption` | от {fromKind, select, trigger {триггера} event {события} other {точки}} {from} до {toKind, select, trigger {триггера} event {события} other {точки}} {to} | 60 | — | `zone` | — | участок серой зоны или белого пятна — после вида через запятую: в строке «Что разобрать», в шапке её разбора и в имени для чтеца; {fromKind} и {toKind} — вид узла, {from} и {to} — номера | `approved` |
| `karta.nakhodki-i-probely.zone-point.caption` | `caption` | у {kind, select, trigger {триггера} event {события} other {точки}} {point} | 40 | — | `zone` | — | то же место, когда участок начинается и кончается одним узлом: «Белое пятно, у точки 1»; {kind} — вид узла, {point} — его номер | `approved` |
| `karta.nakhodki-i-probely.zone-close.label` | `label` | Как закрыть | 30 | — | `zone` | — | последняя строка разбора серой зоны и белого пятна (Х71) | `approved` |
| `karta.nakhodki-i-probely.zone-close.caption` | `caption` | Выясните это на встрече, допишите карту и уберите зону | 90 | — | `zone` | — | значение строки «Как закрыть» (Х71); то же советует проверка метода XPM-F06 | `approved` |
| `karta.nakhodki-i-probely.ask-what.hint` | `hint` | Вопрос на строку | 60 | — | `zone` | — | под полем «Что спросить» у новой зоны при правке; так же в подготовке встречи | `approved` |
| `karta.nakhodki-i-probely.empty.empty` | `empty` | Разбирать нечего: правок агента без ответа, находок и серых зон нет | 120 | — | — | — | «Что разобрать» пусто целиком; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.nakhodki-i-probely.open-element.action` | `action` | Открыть элемент | 30 | `open` | — | — | шапка разбора строки — знак, имя и номер одной кнопкой: открывает панель элемента со «← Что разобрать»; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.otvet-na-nakhodku.title.section-title` | `section-title` | Ответ на находку | 50 | `answer` | `finding` | — | заголовок блока под списком находок | `approved` |
| `karta.otvet-na-nakhodku.error-not-answered.caption` | `caption` | Ошибку ответом не закрыть, её исправляют | 70 | `answer` | `finding` | — | у ошибки проверки карты вместо ответов | `approved` |
| `karta.otvet-na-nakhodku.act-only.caption` | `caption` | Ответ не нужен: сделайте это, и находка уйдёт | 70 | — | `finding` | — | вместо ответов у находки проверки, которую закрывает правка или подтверждение, а не решение; стоит под тем, как её исправить; канон общего контекста, «Находка аудита»; слово владельца 30.11, 20:46 (всё неразобранное под одним значком) | `approved` |
| `karta.otvet-na-nakhodku.answer-choice.label` | `label` | Ответ | 30 | `answer` | `finding` | — | поле ответа: три варианта | `approved` |
| `karta.otvet-na-nakhodku.answer-fix.label` | `label` | Нужна правка | 30 | — | `finding` | ответ на находку | вариант ответа | `approved` |
| `karta.otvet-na-nakhodku.answer-accepted.label` | `label` | Так задумано | 30 | — | `finding` | ответ на находку | вариант ответа, нужна причина | `approved` |
| `karta.otvet-na-nakhodku.answer-false.label` | `label` | Находка ложная | 30 | — | `finding` | ответ на находку | вариант ответа, нужна причина | `approved` |
| `karta.otvet-na-nakhodku.answer-choice.error` | `error` | Выберите ответ | 70 | `answer` | `finding` | — | ошибка поля: ответ не выбран | `approved` |
| `karta.otvet-na-nakhodku.answer-why.label` | `label` | Почему | 30 | — | `finding` | — | поле причины у «Так задумано» и «Находка ложная» | `approved` |
| `karta.otvet-na-nakhodku.answer-why.error` | `error` | Напишите почему: без этого ответ не записать | 70 | `answer` | `finding` | — | ошибка поля причины | `approved` |
| `karta.otvet-na-nakhodku.answer.action` | `action` | Ответить | 20 | `answer` | `finding` | — | кнопка ответа на выбранную находку | `approved` |
| `karta.otvet-na-nakhodku.answer-undo.action` | `action` | Отменить | 20 | `undo` | `finding` | — | на месте «Ответить», той же ширины: находка снова ждёт ответа, введённое цело; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.podrobnosti-elementa.findings.section-title` | `section-title` | Находки проверки: {count} | 50 | — | `finding` | — | {count} — сколько находок у элемента | `approved` |
| `karta.podrobnosti-elementa.to-findings.link` | `link` | К находкам | 40 | — | `finding` | — | закрывает панель элемента и открывает эту находку в панели находок, где на неё отвечают | `approved` |
| `karta.podrobnosti-elementa.properties.section-title` | `section-title` | Свойства | 50 | — | `point` | — | раздел панели элемента: поля всегда открыты для правки; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.row.label` | `label` | Ряд | 30 | — | `point` | — | поле знака: ряд дорожки, в котором он стоит; панель знака карты-примера, 30.11 | `approved` |
| `karta.podrobnosti-elementa.joint.label` | `label` | Ещё участвуют | 30 | — | `point` | — | поле совместной точки: участники без своей дорожки; панель знака карты-примера, 30.11 | `approved` |
| `karta.podrobnosti-elementa.flag-on.caption` | `caption` | да | 10 | — | `point` | — | значение включённого свойства при чтении, например «В разработке»; панель знака карты-примера, 30.11 | `approved` |
| `karta.podrobnosti-elementa.lines.section-title` | `section-title` | Линии: {count} | 50 | — | `link` | — | раздел панели элемента: линии знака с образцом линии и знаком на другом конце; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.lines-from.label` | `label` | Откуда | 30 | — | `link` | — | группа линий тока, которые приходят к знаку; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.lines-to.label` | `label` | Куда | 30 | — | `link` | — | группа линий тока, которые выходят из знака; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.lines-contact.label` | `label` | Взаимодействия | 30 | — | `link` | — | группа линий взаимодействия с точками других дорожек; слово владельца 30.11, 20:21 (панель как в Фигме); ещё — заголовок соседних ролей в «Точках» дорожки (сверка панели, 01.12) | `approved` |
| `karta.podrobnosti-elementa.no-lines.empty` | `empty` | Линий пока нет. Добавить линию — «Соединить» в меню «Ещё» | 120 | `connect` | `link` | — | в разделе линий, когда у знака их нет; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.no-lines-read.empty` | `empty` | Линий нет | 120 | — | `link` | — | в разделе линий, когда у знака их нет, а править его нельзя: карта только для чтения или знак вне показанного участка | `approved` |
| `karta.podrobnosti-elementa.width.tooltip` | `tooltip` | Потяните, чтобы изменить ширину. Двойное нажатие вернёт обычную | 100 | — | — | — | подсказка у левого края панели; клавишами — стрелки; слова владельца 30.11, 18:58 и 20:21 | `approved` |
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
| `karta.podrobnosti-elementa.lane-points.section-title` | `section-title` | Точки: {count} | 50 | — | `lane` | — | раздел панели дорожки: список её точек, {count} — сколько их, нажатие выбирает точку; слово владельца 30.11, 21:39 (дорожка по клику) | `approved` |
| `karta.podrobnosti-elementa.width.aria` | `aria` | Ширина панели | 40 | — | — | — | имя ручки у левого края правой панели для чтеца; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.content.aria` | `aria` | Подробности элемента | 40 | — | — | — | имя прокручиваемой части правой панели для чтеца; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.line-open.aria` | `aria` | Свойства линии: {from} → {to} | 220 | — | `link` | — | имя образца линии в разделе «Линии» для чтеца; {from} и {to} — имя и номер знака; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.podrobnosti-elementa.flag-off.caption` | `caption` | нет | 8 | — | — | — | значение выключенного переключателя в «Истории правок»: было или стало; слово владельца 30.11, 22:41 (правая панель как в образце) | `approved` |
| `karta.podrobnosti-elementa.open-lane.tooltip` | `tooltip` | Открыть дорожку | 40 | `open` | `lane` | — | строка под именем в шапке панели знака: плитка и имя его дорожки, нажатие открывает панель дорожки; сверка панели, 30.11 | `approved` |
| `karta.podrobnosti-elementa.open-lane.aria` | `aria` | Открыть дорожку: {name} | 80 | `open` | `lane` | — | имя той же кнопки для чтеца; {name} — имя роли | `approved` |
| `karta.podrobnosti-elementa.not-filled.caption` | `caption` | Не заполнено | 20 | — | — | — | начало строки пустых полей в конце «Свойств» и пустых подразделов «Блока под точкой»; дальше плашки с «+»: плашка открывает поле или включает признак; при чтении — имена текстом | `approved` |
| `karta.podrobnosti-elementa.fill.tooltip` | `tooltip` | Заполнить: {label} | 60 | — | — | — | подсказка плашки пустого поля в строке «Не заполнено»: плашка открывает поле, правка — в нём; {label} — подпись поля | `approved` |
| `karta.podrobnosti-elementa.switch-on.tooltip` | `tooltip` | Включить: {label} | 60 | — | — | — | подсказка плашки неотмеченного признака в строке «Не заполнено» («Вне контроля», «Опциональная», «В разработке», «Внешний участник», «Штриховая», «Возврат»): нажатие включает его; {label} — подпись признака | `approved` |
| `karta.podrobnosti-elementa.lane-point-barriers.aria` | `aria` | Барьеры: {count} | 30 | — | `barrier` | — | часть имени точки для чтеца в списке точек дорожки; {count} — сколько у точки барьеров, на экране — квадрат и число | `approved` |
| `karta.podrobnosti-elementa.lane-point-finding.aria` | `aria` | Есть находка | 30 | — | `finding` | — | часть имени точки для чтеца в списке точек дорожки: у точки есть находка проверки, на экране — значок тяжести | `approved` |
| `karta.podrobnosti-elementa.lane-point-comments.aria` | `aria` | Открытые комментарии: {count} | 40 | — | `comment` | — | часть имени точки для чтеца в списке точек дорожки; {count} — сколько открытых комментариев, на экране — значок и число | `approved` |
| `karta.podrobnosti-elementa.lane-contact.caption` | `caption` | Линии взаимодействия: {count} | 30 | — | `link` | — | в «Точках» дорожки под «Взаимодействия»: у соседней роли — сколько линий взаимодействия между её точками и точками этой дорожки; дальше через «·» — каналы этих линий | `approved` |
| `karta.podrobnosti-elementa.row-channel.caption` | `caption` | канал: {channel} | 40 | — | `channel` | — | у ряда дорожки при чтении, в скобках после имени ряда, когда у ряда записан канал; z1, уже в выпуске 2 | `approved` |
| `karta.podrobnosti-elementa.properties-jump.tooltip` | `tooltip` | Свойства: {count} | 30 | — | `point` | — | кнопка «Свойства» справа в строке роли под именем; ведёт к разделу «Свойства»; {count} — сколько свойств заполнено; подсказка и имя для чтеца; одобрено КПО 01.12, 00:27 (z6) | `approved` |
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
| `karta.pravka-karty.connect-about.tooltip` | `tooltip` | Соединить: укажите два узла, линию карта проложит сама | 100 | `connect` | `point` | — | подсказка кнопки «Соединить» на нижней панели при наведении и фокусе; имя кнопки — connect.tooltip; слово владельца 30.11, 19:15 (нижняя панель) и 19:00 (отклики) | `approved` |
| `karta.pravka-karty.move.tooltip` | `tooltip` | Перенести | 40 | `move` | `point` | — | кнопка с иконкой на панели правки | `approved` |
| `karta.pravka-karty.move-about.tooltip` | `tooltip` | Перенести: укажите дорожку и столбец, линии пойдут следом | 100 | `move` | `point` | — | подсказка кнопки «Перенести» на нижней панели при наведении и фокусе; имя кнопки — move.tooltip; слово владельца 30.11, 19:15 (нижняя панель) и 19:00 (отклики) | `approved` |
| `karta.pravka-karty.remove.tooltip` | `tooltip` | Удалить | 40 | `remove` | `point` | — | кнопка с иконкой на панели правки: элемент уходит вместе с линиями | `approved` |
| `karta.pravka-karty.undo.tooltip` | `tooltip` | Отменить | 40 | `undo` | `change` | — | кнопка с иконкой на панели правки: отменяет последнее своё действие на карте, как Ctrl+Z | `approved` |
| `karta.pravka-karty.nothing-to-undo.tooltip` | `tooltip` | Отменять пока нечего | 60 | — | `change` | причины недоступных пунктов | подсказка у недоступной кнопки «Отменить»: своих действий на карте ещё нет; слово владельца 30.11, 19:15 (нижняя панель) и 19:00 (отклики) | `approved` |
| `karta.pravka-karty.mode-connect.status` | `status` | Выберите второй узел: нажатием или стрелками и Enter | 90 | `connect` | `point` | строка режима | режим «Соединить»; рядом — «Отмена» | `approved` |
| `karta.pravka-karty.mode-connect-first.status` | `status` | Выберите первый узел: нажатием или стрелками и Enter | 90 | — | `point` | строка режима | режим «Соединить», когда ничего не выбрано; следом — mode-connect.status; слово владельца 30.11, 19:15 (нижняя панель) и 19:00 (отклики) | `approved` |
| `karta.pravka-karty.mode-move.status` | `status` | Выберите дорожку и столбец: нажатием или стрелками и Enter | 90 | `move` | `point` | строка режима | режим «Перенести»; рядом — «Отмена» | `approved` |
| `karta.pravka-karty.mode-move-first.status` | `status` | Выберите, что перенести: нажатием или стрелками и Enter | 90 | `move` | `point` | строка режима | режим «Перенести», когда ничего не выбрано; следом — mode-move.status; слово владельца 30.11, 19:15 (нижняя панель) и 19:00 (отклики) | `approved` |
| `karta.pravka-karty.mode-place.status` | `status` | Выберите место нового элемента: нажатием или стрелками и Enter | 90 | `add` | `point` | строка режима | выбор места, когда ничего не выбрано | `approved` |
| `karta.pravka-karty.mode-zone-first.status` | `status` | Выберите первую точку участка: нажатием или стрелками и Enter | 90 | — | `zone` | строка режима | выбор участка серой зоны, пока не выбрана первая точка; рядом — «Отмена» | `approved` |
| `karta.pravka-karty.mode-zone.status` | `status` | Выберите последнюю точку участка: нажатием или стрелками и Enter | 90 | `add` | `zone` | строка режима | выбор участка серой зоны, первая точка выбрана (решение 7а); рядом — «Отмена» | `approved` |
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
| `karta.pravka-karty.sign-comment.action` | `action` | К комментариям | 20 | — | `point` | меню знака | пункт меню знака, открывает панель и переводит к полю комментария; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.pravka-karty.sign-remove.action` | `action` | Удалить | 20 | `remove` | `point` | меню знака | пункт меню знака: элемент уходит вместе с линиями | `approved` |
| `karta.pravka-karty.point-lane.error` | `error` | Выберите дорожку этой карты | 70 | — | `lane` | — | ошибка поля дорожки | `approved` |
| `karta.pravka-karty.limit.error` | `error` | Сократите до {max} знаков | 70 | — | — | — | {max} — предел атрибута; общая ошибка полей правки | `approved` |
| `karta.pravka-karty.undo-keys.tooltip` | `tooltip` | Отменить (Ctrl+Z) | 40 | `undo` | `change` | — | подсказка кнопки «Отменить» на островке, когда есть что отменить; имя для чтеца — «Отменить», клавиши ещё и в `aria-keyshortcuts`; слово владельца 30.11, 21:32 (Ctrl+Z отменяет) | `approved` |
| `karta.pravka-karty.not-set.label` | `label` | Не указано | 20 | — | — | — | пустое значение поля с выбором и первый пункт его списка; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.pravka-karty.lane-note.placeholder` | `placeholder` | Кто это — одной строкой | 40 | — | `lane` | — | пустое поле уточнения дорожки под её именем в панели, им же и правят; строки «Уточнение» в «Свойствах» дорожки больше нет | `approved` |
| `karta.pravka-karty.need-points.tooltip` | `tooltip` | Сначала добавьте точку | 60 | `add` | `point` | причины недоступных пунктов | подсказка у недоступного пункта «Серая зона»: на карте нет точек | `approved` |
| `karta.pravka-karty.stage-exists.tooltip` | `tooltip` | С этого столбца уже начинается этап | 60 | — | `stage` | причины недоступных пунктов | подсказка у недоступного пункта «Этап»: у столбца выбранного узла подпись этапа уже есть (решение 21) | `approved` |
| `karta.pravka-karty.corridor-event.empty` | `empty` | Других событий на карте нет — сначала добавьте событие | 120 | `add` | `event` | — | под полем «Событие внутри коридора» в панели: выбирать не из чего | `approved` |
| `karta.pravka-karty.corridor-to.hint` | `hint` | Без конца коридор открыт | 90 | — | `corridor` | — | подсказка под пустым полем «Конец — событие» в панели | `approved` |
| `karta.stolknovenie-pravok.title.section-title` | `section-title` | Две правки в одном месте | 50 | — | `change` | — | заголовок выбора у знака на карте и колонки столкновения на листе правок | `approved` |
| `karta.stolknovenie-pravok.choose.hint` | `hint` | Подтвердите одну правку: останется она | 90 | `confirm` | `change` | — | пояснение выбора между действующей и пришедшей правкой | `approved` |
| `karta.stolknovenie-pravok.before.label` | `label` | Было | 20 | — | `change` | правки в одном месте | значение места до обеих правок | `approved` |
| `karta.stolknovenie-pravok.current.label` | `label` | Действующая | 30 | — | `change` | правки в одном месте | подпись правки, которая на карте; рядом автор и время | `approved` |
| `karta.stolknovenie-pravok.keep-current.action` | `action` | Подтвердить действующую | 30 | `reject` | `change` | — | кнопка отклоняет пришедшую правку: человек подтверждает выбранную | `approved` |
| `karta.stolknovenie-pravok.incoming.label` | `label` | Пришедшая | 30 | — | `change` | правки в одном месте | подпись правки, пришедшей со старой версией карты; рядом автор и время | `approved` |
| `karta.stolknovenie-pravok.take-incoming.action` | `action` | Подтвердить пришедшую | 30 | `confirm` | `change` | — | кнопка ставит пришедшую правку на место действующей | `approved` |
| `karta.stolknovenie-pravok.before.tooltip` | `tooltip` | Значение до обеих правок | 40 | — | `change` | — | у подписи «Было» в столкновении; слово владельца 30.11, 18:45 | `approved` |
| `karta.stolknovenie-pravok.current.tooltip` | `tooltip` | Правка, которая сейчас на карте | 40 | — | `change` | — | у подписи «Действующая»; слово владельца 30.11, 18:45 | `approved` |
| `karta.stolknovenie-pravok.incoming.tooltip` | `tooltip` | Пришла со старой версией карты | 40 | — | `change` | — | у подписи «Пришедшая»; слово владельца 30.11, 18:45 | `approved` |
| `karta.stolknovenie-pravok.result.status` | `status` | {result, select, kept {Оставлена действующая} other {Оставлена пришедшая}} | 40 | — | `change` | — | на месте пояснения выбора после ответа в столкновении; слово владельца 30.11, 18:43 (повторный клик) | `approved` |
| `karta.stolknovenie-pravok.answer-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | на месте нажатой кнопки выбора: столкновение снова ждёт выбора; слово владельца 30.11, 18:43 (повторный клик) | `approved` |
| `karta.svyazi-s-metodami.title.section-title` | `section-title` | Связи с методами: {count} | 50 | — | `method-link` | — | {count} — сколько связей у элемента | `approved` |
| `karta.svyazi-s-metodami.missing.caption` | `caption` | Запись не найдена: {method} | 70 | — | `method-link` | — | {method} — имя метода или части стратегии; записи по адресу связи нет | `approved` |
| `karta.svyazi-s-metodami.neighbour-off.caption` | `caption` | Приложение «{method}» не запущено: запись можно прочитать в стратегии заказчика | 100 | — | `method-link` | — | {method} — имя соседнего метода; род и пояснение видны здесь | `approved` |
| `karta.svyazi-s-metodami.open-neighbour.link` | `link` | Открыть в «{method}» | 40 | `open` | `method-link` | — | {method} — имя соседнего метода; ссылка открывает запись в его приложении | `approved` |
| `karta.svyazi-s-metodami.why-confirm.action` | `action` | Подтвердить пояснение | 30 | `confirm` | `method-link` | — | снимает допущение с пояснения агента | `approved` |
| `karta.svyazi-s-metodami.edit.action` | `action` | Изменить связь | 20 | `edit` | `method-link` | — | род и пояснение на месте; другой адрес — другая связь | `approved` |
| `karta.svyazi-s-metodami.edit-done.action` | `action` | Закончить правку | 20 | — | `method-link` | — | на месте «Изменить связь», пока род и пояснение — поля; возвращает чтение; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
| `karta.svyazi-s-metodami.ask.action` | `action` | К комментариям | 20 | — | `point` | — | переводит к полю комментария элемента, например когда записи нет; перепись откликов, слово владельца 30.11, 19:00 (все состояния, клики, отклики) | `approved` |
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
| `karta.svyazi-s-metodami.record.caption` | `caption` | {method}, {kind, select, stakeholder {стейкхолдер} segment {сегмент} job {работа} segment_problem {трение} hypothesis {гипотеза} goal {цель} business_problem {проблема бизнеса} offering {продукт или услуга} channel {канал} material {материал} other {запись}} | 60 | — | `method-link` | — | под именем или адресом записи: метод и вид; {kind} — вид из адреса, дефис заменён на «_»; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.svyazi-s-metodami.remove.aria` | `aria` | Удалить связь: {name} | 160 | `remove` | `method-link` | — | имя кнопки у связи для чтеца; {name} — имя и id записи или её адрес; слово владельца 30.11, 20:21 (панель как в Фигме) | `approved` |
| `karta.svyazi-s-metodami.claim-origin.caption` | `caption` | откуда: {origin} | 40 | — | `method-link` | — | в статусе пояснения связи после «кем и когда», через «·»: откуда формулировка — слова, материал, эксперт или агент; z1, уже в выпуске 2 | `approved` |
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
| `karta.vygruzki-karty.title.section-title` | `section-title` | Выгрузки | 50 | — | `export` | — | заголовок раздела «Выгрузки» в файлах карты: только PDF и картинка карты для людей | `approved` |
| `karta.vygruzki-karty.about.caption` | `caption` | Чтобы показать карту тем, у кого нет кабинета | 100 | — | `map` | — | под заголовком раздела выгрузок; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `karta.vygruzki-karty.kind.label` | `label` | Что выгрузить | 30 | `export` | `map` | — | поле окна выгрузки: карта или подготовка; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `karta.vygruzki-karty.kind-pdf.label` | `label` | PDF | 20 | — | `export` | вид выгрузки | вариант вида выгрузки карты | `approved` |
| `karta.vygruzki-karty.kind-pdf.hint` | `hint` | Для печати и пересылки | 60 | — | `map` | — | под вариантом «PDF»; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `karta.vygruzki-karty.kind-image.label` | `label` | Картинка | 20 | — | `export` | вид выгрузки | вариант вида выгрузки карты | `approved` |
| `karta.vygruzki-karty.kind-image.hint` | `hint` | Для письма или презентации | 60 | — | `map` | — | под вариантом «Картинка»; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `karta.vygruzki-karty.kind.hint` | `hint` | Легенда и подписи знаков словами уходят вместе с картой | 90 | — | `export` | — | подсказка поля вида выгрузки | `approved` |
| `karta.vygruzki-karty.kind.error` | `error` | Выберите, что выгрузить | 70 | `export` | `map` | — | ошибка поля: не выбрано | `approved` |
| `karta.vygruzki-karty.export.action` | `action` | Выгрузить карту | 20 | `export` | `map` | — | кнопка выгрузки | `approved` |
| `karta.vygruzki-karty.last-export.label` | `label` | Последняя выгрузка | 30 | `export` | `map` | — | постоянное место готовой выгрузки: вид и ссылка на файл | `approved` |
| `karta.vygruzki-karty.exporting.status` | `status` | {what, select, prep {Подготовка выгружается} other {Карта выгружается}} | 40 | `export` | — | — | в окне выгрузки на месте слов о том, что получится; окно закрыли — рядом с кнопкой «Выгрузить»; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `karta.vygruzki-karty.export-image.action` | `action` | Выгрузить картинку | 20 | `export` | `map` | — | кнопка над проводником, рядом с «Выгрузить карту» (PDF); слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `karta.vygruzki-karty.export.tooltip` | `tooltip` | PDF для печати и пересылки | 40 | — | `map` | — | подсказка «Выгрузить карту»; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `karta.vygruzki-karty.export-image.tooltip` | `tooltip` | Для письма или презентации | 40 | — | `map` | — | подсказка «Выгрузить картинку»; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `karta.vygruzki-karty.open.action` | `action` | Выгрузить | 20 | `export` | — | — | кнопка вверху «Файлов»: нажатие открывает окно выгрузки, второе закрывает; слово владельца 30.11, 21:55 (одна кнопка) | `approved` |
| `karta.vygruzki-karty.run.action` | `action` | Выгрузить | 20 | `export` | — | — | кнопка в окне выгрузки: собирает выбранное; пока собирается, на месте подписи ожидание; слово владельца 30.11, 21:55 (одна кнопка) | `approved` |
| `karta.vygruzki-karty.what-map.label` | `label` | Карта | 20 | — | `map` | что выгрузить | вариант в окне выгрузки, под ним название карты; слово владельца 30.11, 21:55 (одна кнопка) | `approved` |
| `karta.vygruzki-karty.what-prep.label` | `label` | Подготовка | 20 | — | `prep` | что выгрузить | вариант в окне выгрузки, под ним название подготовки; слово владельца 30.11, 21:55 (одна кнопка) | `approved` |
| `karta.vygruzki-karty.format.label` | `label` | Формат | 20 | — | `export` | — | поле окна выгрузки: PDF или картинка; слово владельца 30.11, 21:55 (одна кнопка) | `approved` |
| `karta.vygruzki-karty.light.label` | `label` | Светлая для печати | 30 | — | `export` | — | отметка в окне выгрузки; выключена — выгрузка тёмная, как в кабинете; слово владельца 30.11, 21:58 (печать светлой) | `approved` |
| `karta.vygruzki-karty.result-pdf.caption` | `caption` | PDF карты «{name}», {tone, select, light {светлый} other {тёмный}} | 160 | — | `export` | что получится | в окне выгрузки над кнопкой, когда выбрана карта; {name} — название карты; слово владельца 30.11, 21:55 (одна кнопка); решение КПО 30.11, 22:33 (подготовка ведущему или приглашённым) | `approved` |
| `karta.vygruzki-karty.result-image.caption` | `caption` | Картинка карты «{name}», {tone, select, light {светлая} other {тёмная}} | 160 | — | `export` | что получится | то же для картинки карты; слово владельца 30.11, 21:55 (одна кнопка); решение КПО 30.11, 22:33 (подготовка ведущему или приглашённым) | `approved` |
| `karta.vygruzki-karty.export-name.caption` | `caption` | {kind, select, image {картинка} other {PDF}} {what, select, host {подготовки для ведущего} attendees {подготовки для приглашённых} other {карты}} | 40 | — | `export` | — | слова для {export} в «Выгрузка готова: {export}» и в сообщении, что выгрузка не собралась; слово владельца 30.11, 21:55 (одна кнопка); решение КПО 30.11, 22:33 (подготовка ведущему или приглашённым) | `approved` |
| `karta.vygruzki-karty.for.label` | `label` | Кому | 20 | — | `prep` | — | поле окна выгрузки, только когда выбрана подготовка; сначала выбрано «Приглашённым»: подсказки ведущего не уйдут случайно; решение КПО 30.11, 22:33 (подсказки ведущего не уходят приглашённым) | `approved` |
| `karta.vygruzki-karty.for-attendees.label` | `label` | Приглашённым | 20 | — | `prep` | кому | вариант поля «Кому»; пояснение под ним — `podgotovka.vygruzki-podgotovki.attendees.caption`; решение КПО 30.11, 22:33 (подсказки ведущего не уходят приглашённым) | `approved` |
| `karta.vygruzki-karty.for-host.label` | `label` | Ведущему | 20 | — | `prep` | кому | вариант поля «Кому»; пояснение под ним — `podgotovka.vygruzki-podgotovki.host.caption`; решение КПО 30.11, 22:33 (подсказки ведущего не уходят приглашённым) | `approved` |
| `karta.vygruzki-karty.result-prep-pdf.caption` | `caption` | PDF подготовки «{name}» {for, select, host {для ведущего} other {для приглашённых}}, {tone, select, light {светлый} other {тёмный}} | 180 | — | `export` | что получится | в окне выгрузки над кнопкой, когда выбрана подготовка; {name} — название подготовки; решение КПО 30.11, 22:33 (подсказки ведущего не уходят приглашённым) | `approved` |
| `karta.vygruzki-karty.result-prep-image.caption` | `caption` | Картинка подготовки «{name}» {for, select, host {для ведущего} other {для приглашённых}}, {tone, select, light {светлая} other {тёмная}} | 180 | — | `export` | что получится | то же для картинки подготовки; решение КПО 30.11, 22:33 (подсказки ведущего не уходят приглашённым) | `approved` |
| `karta.opisanie-karty.version.label` | `label` | Версия | 20 | — | `map` | — | описание карты справа: строка версии над паспортом (Х66); слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.opisanie-karty.version-current.caption` | `caption` | Текущая — {status} | 40 | — | `map` | — | {status} — статус карты словом: «черновик», «устойчивая»; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.opisanie-karty.versions.action` | `action` | Другие версии | 30 | — | `map` | — | список зафиксированных версий: выбирают здесь (Х66); слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.opisanie-karty.versions-none.tooltip` | `tooltip` | Зафиксированных версий пока нет | 60 | — | `map` | — | почему «Другие версии» недоступна; слово владельца 30.11, 22:51 и 23:27 (комментарии, «Что разобрать», описание и легенда — справа) | `approved` |
| `karta.poisk-po-karte.title.section-title` | `section-title` | Поиск по карте | 50 | — | `map` | — | имя вида правой панели и имя лупы на островке для чтеца; Х7, Х66, № 19 | `approved` |
| `karta.poisk-po-karte.open.tooltip` | `tooltip` | Поиск по карте (/) | 40 | — | `map` | — | подсказка лупы — первой в «Движении по карте»: клавиша «/» открывает вид и ставит курсор в поле | `approved` |
| `karta.poisk-po-karte.back.action` | `action` | Поиск | 20 | — | — | — | «←» над панелью элемента и над разбором зоны, открытыми из поиска: возвращает к тем же результатам | `approved` |
| `karta.poisk-po-karte.field.aria` | `aria` | Найти на карте | 30 | — | `map` | — | имя поля поиска для чтеца | `approved` |
| `karta.poisk-po-karte.field.placeholder` | `placeholder` | Слово или номер точки | 30 | — | `point` | — | поле поиска по карте, пока оно пустое | `approved` |
| `karta.poisk-po-karte.clear.tooltip` | `tooltip` | Очистить | 40 | — | — | — | крестик в поле поиска, когда в нём есть текст; имя для чтеца — то же | `approved` |
| `karta.poisk-po-karte.start.empty` | `empty` | Введите слово, его часть или номер точки. Поиск идёт по именам и полям точек, событий, дорожек, линий и зон | 120 | — | `map` | — | вид поиска, пока запрос пустой или в нём одна буква: что можно искать | `approved` |
| `karta.poisk-po-karte.none.empty` | `empty` | По запросу «{query}» ничего не нашлось. Попробуйте часть слова или номер точки | 120 | — | `point` | — | вид поиска: совпадений нет; {query} — запрос; то же — для чтеца | `approved` |
| `karta.poisk-po-karte.busy.status` | `status` | Идёт поиск | 30 | — | — | — | вид поиска, только если прошлый поиск шёл дольше 150 мс; то же — для чтеца | `approved` |
| `karta.poisk-po-karte.found.status` | `status` | Нашлось: {count} | 30 | — | — | — | для чтеца: сколько результатов; на экране число — в шапке вида | `approved` |
| `karta.poisk-po-karte.more.caption` | `caption` | И ещё: {fields} | 160 | — | — | — | под строкой результата: другие поля с совпадением, через запятую; {fields} — их подписи | `approved` |
| `pravki.spisok-pravok.loading.title` | `title` | Неразобранные правки | 50 | — | `change` | — | заголовок листа правок, пока он открывается: на него ставят фокус | `approved` |
| `pravki.spisok-pravok.crumb.nav` | `nav` | Правки | 20 | — | `change` | — | последняя крошка в шапке на листе правок | `approved` |
| `pravki.spisok-pravok.loading-initial.status` | `status` | Правки открываются | 40 | `open` | `change` | — | первый показ списка | `approved` |
| `pravki.spisok-pravok.loading-refresh.status` | `status` | Список обновляется | 40 | — | `change` | — | повторный запрос: список остаётся видимым | `approved` |
| `pravki.spisok-pravok.error-load.inline-message` | `inline-message` | Кабинет не открыл список правок: {reason}. Карта на месте | 100 | `open` | `change` | — | {reason} — причина словами, от сервера | `approved` |
| `pravki.spisok-pravok.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: список не открылся | `approved` |
| `pravki.spisok-pravok.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок: карты по этому адресу нет | `approved` |
| `pravki.spisok-pravok.not-found.body` | `body` | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | — | `map` | — | пояснение: карты по этому адресу нет | `approved` |
| `pravki.spisok-pravok.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к списку карт | `approved` |
| `pravki.spisok-pravok.empty-first-run.empty` | `empty` | Неразобранных правок нет | 120 | — | `change` | — | правок агента на ответ нет | `approved` |
| `pravki.spisok-pravok.empty-cleared.empty` | `empty` | Все правки разобраны | 120 | — | `change` | — | ответы есть на все правки и столкновения | `approved` |
| `pravki.spisok-pravok.cleared-version.link` | `link` | Версия карты | 40 | — | `map` | — | ссылка на следующее дело — лист версии | `approved` |
| `pravki.spisok-pravok.empty-filtered.empty` | `empty` | Правок с таким статусом нет | 120 | — | `change` | — | под отбором пусто, а другие правки есть | `approved` |
| `pravki.spisok-pravok.show-all.action` | `action` | Показать все правки | 30 | — | `change` | — | кнопка в пустом отборе: открывает отбор «Все» | `approved` |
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
| `pravki.pravki-agenta.title.title` | `title` | Неразобранные правки: {count} | 50 | — | `change` | — | {count} — сколько правок ждёт ответа, со столкновениями; заголовок листа правок | `approved` |
| `pravki.pravki-agenta.undo.tooltip` | `tooltip` | Отменить последний ответ | 40 | `undo` | `change` | — | кнопка с иконкой над списком правок, как Ctrl+Z | `approved` |
| `pravki.pravki-agenta.undo-empty.tooltip` | `tooltip` | Сначала ответьте на правку | 40 | — | `change` | — | у недоступной кнопки «Отменить последний ответ», пока ответов нет; слово владельца 30.11, 19:00 (все состояния и отклики) | `approved` |
| `pravki.pravki-agenta.all.tab` | `tab` | Все | 20 | — | `change` | отбор правок | пункт отбора над списком: все неразобранные правки | `approved` |
| `pravki.pravki-agenta.assumed.tab` | `tab` | Допущения | 20 | — | `change` | отбор правок | пункт отбора над списком: правки агента без ответа | `approved` |
| `pravki.pravki-agenta.collisions.tab` | `tab` | Столкновения | 20 | — | `change` | отбор правок | пункт отбора над списком: правки, которые столкнулись с другими | `approved` |
| `pravki.pravki-agenta.details.section-title` | `section-title` | Правка {n} | 50 | — | `change` | — | {n} — номер правки в журнале карты; заголовок разбора выбранной правки | `approved` |
| `pravki.pravki-agenta.who.label` | `label` | Кто | 20 | — | `change` | — | подпись в разборе правки: подпись человека или «агент» | `approved` |
| `pravki.pravki-agenta.when.label` | `label` | Когда | 20 | — | `change` | — | подпись в разборе правки: когда правку внесли | `approved` |
| `pravki.pravki-agenta.where.column-header` | `column-header` | Где | 20 | — | `change` | — | колонка таблицы разбора: элемент карты или часть подготовки и поле | `approved` |
| `pravki.pravki-agenta.before.column-header` | `column-header` | Было | 20 | — | `change` | — | колонка таблицы разбора: значение до правки | `approved` |
| `pravki.pravki-agenta.after.column-header` | `column-header` | Стало | 20 | — | `change` | — | колонка таблицы разбора: значение после правки | `approved` |
| `pravki.pravki-agenta.signed-as.caption` | `caption` | Подтверждаете как | 30 | `confirm` | `change` | — | над кнопками ответа; рядом — подпись | `approved` |
| `pravki.pravki-agenta.reject.action` | `action` | Отклонить | 20 | `reject` | `change` | ответ по правке | элементы правки возвращаются к виду до неё | `approved` |
| `pravki.pravki-agenta.confirm-edit.action` | `action` | Подтвердить и изменить | 30 | `confirm` | `change` | ответ по правке | подтверждает правку и открывает её место для правки руками | `approved` |
| `pravki.pravki-agenta.confirm.action` | `action` | Подтвердить | 20 | `confirm` | `change` | ответ по правке | главная кнопка: формулировки правки подтверждены, выбирается следующая | `approved` |
| `pravki.pravki-agenta.to-record.link` | `link` | Открыть запись | 30 | `open` | `change` | — | ссылка в разборе к месту правки — элементу на карте или части листа подготовки; слово — из образца Карты реализации историй, одно на все методы | `approved` |
| `pravki.pravki-agenta.when.caption` | `caption` | {day, select, today {сегодня, {time}} other {{date}, {time}}} | 30 | — | `change` | — | когда агент внёс правку: сегодня — словом, раньше — дата; в строке списка и в разборе | `approved` |
| `pravki.pravki-agenta.where.label` | `label` | Где | 10 | — | — | — | подпись в разборе правки: путь к месту правки на карте | `approved` |
| `pravki.pravki-agenta.path.caption` | `caption` | {map} › {stage} › {element} | 160 | — | — | — | путь к месту правки: карта, этап, элемент; у вложенного элемента — ещё через «›» | `approved` |
| `pravki.pravki-agenta.element.caption` | `caption` | {kind, select, point {Точка {n} «{name}»} barrier {Барьер «{name}»} means {Средство «{name}»} other {{name}}} | 90 | — | — | — | вид и имя элемента в пути и в строке списка; у точки — номер | `approved` |
| `pravki.pravki-agenta.show-on-map.link` | `link` | Открыть на карте | 30 | `open` | `map` | — | в строке «Где»: открывает холст, на нём выбран элемент правки | `approved` |
| `pravki.pravki-agenta.field.label` | `label` | Поле | 10 | — | — | — | подпись в разборе: какое поле элемента меняет правка; значения — подписи блока под точкой: Вход, Барьеры, Средства, Средства снятия | `approved` |
| `pravki.pravki-agenta.field-mark.caption` | `caption` | Пометка | 20 | — | — | — | значение «Поле» у правки пометки средства (есть, строим, кандидат) | `approved` |
| `pravki.pravki-agenta.source.label` | `label` | Откуда | 10 | — | — | — | подпись в разборе: откуда агент взял правку | `approved` |
| `pravki.pravki-agenta.source.link` | `link` | Запись встречи [{time}] | 40 | — | `material` | — | {time} — место в записи встречи, где это сказано; ведёт к этому месту; вместо кнопки «Открыть запись» | `approved` |
| `pravki.pravki-agenta.added.status` | `status` | Добавлено | 16 | `add` | — | — | пометка словом на карточке элемента, который правка добавляет на карту; без плашки | `approved` |
| `pravki.pravki-agenta.removed.status` | `status` | Удалено | 16 | `remove` | — | — | пометка словом на карточке элемента, который правка убирает с карты; без плашки | `approved` |
| `pravki.pravki-agenta.added-text.aria` | `aria` | добавлено: | 20 | — | — | — | скрытое начало подсвеченного в «Стало» для экранного чтеца | `approved` |
| `pravki.pravki-agenta.removed-text.aria` | `aria` | удалено: | 20 | — | — | — | скрытое начало зачёркнутого в «Было» для экранного чтеца | `approved` |
| `pravki.pravki-agenta.assumed.tooltip` | `tooltip` | Агент предложил сам — ждёт вашего «да» | 40 | — | `change` | — | у статуса «допущение» в строке списка и в заголовке разбора; слово владельца 30.11, 18:45 | `approved` |
| `pravki.pravki-agenta.collision.tooltip` | `tooltip` | Две правки в одном месте — выберите одну | 40 | — | `change` | — | у плашки «столкновение» в строке списка и в заголовке разбора; слово владельца 30.11, 18:45 | `approved` |
| `pravki.pravki-agenta.source.tooltip` | `tooltip` | Место в записи встречи, где это сказано | 40 | — | `material` | — | у ссылки «Запись встречи [время]» в строке «Откуда»; слово владельца 30.11, 18:45 | `approved` |
| `pravki.pravki-agenta.added-mark.tooltip` | `tooltip` | Добавлено этой правкой | 40 | — | `change` | — | у подсвеченного мёдом в «Стало»; слово владельца 30.11, 18:45 | `approved` |
| `pravki.pravki-agenta.removed-mark.tooltip` | `tooltip` | Удалено этой правкой | 40 | — | `change` | — | у зачёркнутого в «Было»; слово владельца 30.11, 18:45 | `approved` |
| `pravki.pravki-agenta.confirm-edit.tooltip` | `tooltip` | Подтвердить и сразу изменить руками | 40 | — | `change` | — | у кнопки «Подтвердить и изменить»; слово владельца 30.11, 18:45 | `approved` |
| `pravki.pravki-agenta.reject.tooltip` | `tooltip` | Место вернётся к виду до правки | 40 | — | `change` | — | у кнопки «Отклонить»; слово владельца 30.11, 18:45 | `approved` |
| `pravki.pravki-agenta.none-selected.empty` | `empty` | Выберите правку в списке | 60 | — | `change` | — | разбор, когда правка не выбрана: второй клик по выбранной строке снимает выбор; слово владельца 30.11, 18:43 | `approved` |
| `pravki.pravki-agenta.result.status` | `status` | {result, select, rejected {отклонена} other {подтверждена}} | 20 | — | `change` | — | результат ответа в заголовке разбора, на месте статуса правки; у столкновения — с точки зрения пришедшей правки: оставили действующую — «отклонена»; слово владельца 30.11, 18:43 (повторный клик) | `approved` |
| `pravki.pravki-agenta.answer-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | на месте нажатой кнопки ответа, той же ширины: правка снова ждёт ответа и возвращается в список; слово владельца 30.11, 18:43 (повторный клик) | `approved` |
| `pravki.pravki-agenta.next.action` | `action` | Следующая правка | 30 | — | `change` | — | в заголовке разбора после ответа: открывает следующую неразобранную правку; правок не осталось — кнопки нет; слово владельца 30.11, 18:43 (повторный клик) | `approved` |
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
| `podgotovka.podgotovka-vstrechi.agenda-minutes.caption` | `caption` | {minutes, plural, one {# минута} few {# минуты} many {# минут} other {# минуты}} | 30 | — | `prep` | — | у пункта хода встречи: сколько он длится; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `podgotovka.vygruzki-podgotovki.title.section-title` | `section-title` | Выгрузки к встрече | 50 | — | `export` | — | заголовок колонки выгрузок | `approved` |
| `podgotovka.vygruzki-podgotovki.not-ready.caption` | `caption` | Подготовка в работе: выгрузка возьмёт её как есть | 90 | `export` | `prep` | — | над кнопками, пока подготовку не отметили готовой | `approved` |
| `podgotovka.vygruzki-podgotovki.host.action` | `action` | Выгрузить ведущему | 30 | `export` | `prep` | выгрузки подготовки | кнопка выгрузки ведущему | `approved` |
| `podgotovka.vygruzki-podgotovki.host.caption` | `caption` | Рамка, люди, ход по минутам, вопросы с подсказками, что проверить, памятка и заготовка карты | 120 | — | `export` | — | что в выгрузке ведущему | `approved` |
| `podgotovka.vygruzki-podgotovki.last-export.label` | `label` | Последняя выгрузка | 30 | `export` | `prep` | — | постоянное место готовой выгрузки: ссылка на файл | `approved` |
| `podgotovka.vygruzki-podgotovki.attendees.action` | `action` | Выгрузить приглашённым | 30 | `export` | `prep` | выгрузки подготовки | кнопка выгрузки приглашённым | `approved` |
| `podgotovka.vygruzki-podgotovki.attendees.caption` | `caption` | Зачем встреча, кто за что отвечает, ход встречи, что подготовить и принести | 120 | — | `export` | — | что в выгрузке приглашённым | `approved` |
| `podgotovka.vygruzki-podgotovki.both.action` | `action` | Выгрузить обе | 20 | `export` | `prep` | выгрузки подготовки | собирает обе выгрузки одним заходом | `approved` |
| `fajly.fajly-karty.crumb.nav` | `nav` | Файлы | 20 | — | — | — | последняя крошка в шапке на листе файлов карты | `approved` |
| `fajly.fajly-karty.title.title` | `title` | Файлы карты «{map}» | 80 | — | `map` | — | {map} — название процесса; заголовок листа файлов | `approved` |
| `fajly.fajly-karty.files.section-title` | `section-title` | Файлы карты в стратегии | 50 | — | `map` | — | строка листа файлов: файлы слоя карты в стратегии заказчика — не выгрузка | `approved` |
| `fajly.fajly-karty.files-written.status` | `status` | Записано в {time} | 40 | — | `map` | — | справа в шапке, как на карте; {time} — когда кабинет последний раз записал файлы карты; слово владельца 30.11, 21:55 | `approved` |
| `fajly.fajly-karty.files-written.caption` | `caption` | Карта и её текст для чтения: кабинет записывает их в стратегию после каждой правки | 100 | — | `map` | — | под строкой о файлах карты: версией их делает фиксация на листе версии; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.fajly-karty.version.link` | `link` | Версия карты | 30 | — | `map` | — | ссылка у строки о файлах карты на лист версии | `approved` |
| `fajly.fajly-karty.loading-initial.status` | `status` | Файлы открываются | 40 | `open` | `map` | — | первый показ листа файлов | `approved` |
| `fajly.fajly-karty.loading-refresh.status` | `status` | Лист обновляется | 40 | — | `map` | — | повторный запрос: лист файлов остаётся видимым | `approved` |
| `fajly.fajly-karty.error-load.inline-message` | `inline-message` | Кабинет не открыл файлы карты: {reason}. Карта на месте | 100 | `open` | `map` | — | {reason} — причина словами, от сервера | `approved` |
| `fajly.fajly-karty.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: лист файлов не открылся | `approved` |
| `fajly.fajly-karty.not-found.title` | `title` | Карта не найдена | 50 | — | `map` | — | заголовок: карты по адресу нет | `approved` |
| `fajly.fajly-karty.not-found.body` | `body` | Возможно, в адресе опечатка или карты нет в этом проекте | 100 | — | `map` | — | пояснение: карты по адресу нет | `approved` |
| `fajly.fajly-karty.not-found-to-maps.link` | `link` | К картам проекта | 40 | — | `map` | — | выход к картам проекта | `approved` |
| `fajly.fajly-karty.no-prep.empty` | `empty` | Здесь появятся подготовки к встречам по этой карте. Их собирает агент — попросите его подготовить встречу | 120 | — | `prep` | — | у карты нет ни одной подготовки; подготовку собирает агент | `approved` |
| `fajly.fajly-karty.export-failed.inline-message` | `inline-message` | Кабинет не собрал выгрузку «{export}»: {reason}. Карта осталась как была | 120 | `export` | `export` | — | {export} — вид выгрузки: PDF или картинка; {reason} — причина словами | `approved` |
| `fajly.fajly-karty.export-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: выгрузка не собралась | `approved` |
| `fajly.fajly-karty.files-changed.inline-message` | `inline-message` | Файлы в стратегии изменили в обход кабинета. Перенести изменения или перезаписать файлы можно на листе версии | 120 | — | `map` | — | файлы карты изменили мимо кабинета; разница и выбор — на листе версии | `approved` |
| `fajly.fajly-karty.files-changed-version.link` | `link` | Открыть версию | 30 | `open` | `map` | — | ссылка у сообщения о файлах на лист версии | `approved` |
| `fajly.fajly-karty.read-only.inline-message` | `inline-message` | Проект в архиве, его можно только читать. Вернуть из архива можно в списке проектов | 120 | `archive` | `project` | — | файлы архивного проекта: подготовки читают, выгрузки собирают | `approved` |
| `fajly.fajly-karty.export-done.toast` | `toast` | Выгрузка готова: {export} | 60 | `export` | `export` | — | {export} — вид выгрузки: PDF или картинка; уведомление 6 с | `approved` |
| `fajly.fajly-karty.export-done.link` | `link` | Открыть файл | 30 | `open` | `export` | — | ссылка в уведомлении на готовую выгрузку | `approved` |
| `fajly.fajly-karty.prep-removed.toast` | `toast` | Подготовка «{meeting}» удалена | 60 | `remove` | `prep` | — | {meeting} — тема встречи; уведомление живёт до закрытия | `approved` |
| `fajly.fajly-karty.prep-removed-undo.action` | `action` | Отменить | 20 | `undo` | `change` | — | кнопка уведомления: подготовка возвращается | `approved` |
| `fajly.fajly-karty.prep-open.action` | `action` | Открыть подготовку | 20 | `open` | `prep` | — | кнопка над проводником; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.fajly-karty.prep-open.tooltip` | `tooltip` | Приглашённые, ход встречи и вопросы | 40 | — | `prep` | — | подсказка этой кнопки; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.fajly-karty.prep-open-empty.tooltip` | `tooltip` | Подготовки ещё нет, её собирает агент | 40 | — | `prep` | — | почему в окне выгрузки недоступна «Подготовка»; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `fajly.podgotovki-karty.preps.section-title` | `section-title` | Подготовка к встрече | 50 | — | `prep` | — | раздел файлов карты: подготовки её встреч | `approved` |
| `fajly.podgotovki-karty.questions.section-title` | `section-title` | Вопросы к встрече | 50 | — | `question` | — | раздел файлов карты: вопросы к каждой встрече отдельной строкой | `approved` |
| `fajly.podgotovki-karty.questions.caption` | `caption` | Вопросы — раздел подготовки: строка открывает его на листе подготовки | 100 | — | `question` | — | под заголовком раздела: своего файла у вопросов нет | `approved` |
| `fajly.podgotovki-karty.questions-count.caption` | `caption` | {count, plural, one {# вопрос} few {# вопроса} many {# вопросов} other {# вопроса}} | 30 | — | `question` | — | {count} — сколько вопросов в подготовке встречи | `approved` |
| `fajly.podgotovki-karty.meetings.section-title` | `section-title` | Встречи по карте | 50 | — | `prep` | — | раздел файлов карты: у каждой встречи её тема — один раз, под ней строки «Подготовка» и «Вопросы»; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.podgotovki-karty.meetings.caption` | `caption` | Подготовку собирает агент, её можно открыть и изменить | 100 | — | `prep` | — | под заголовком раздела встреч; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.podgotovki-karty.prep-row.label` | `label` | Подготовка к встрече | 30 | — | `prep` | — | строка у встречи: вся строка открывает лист подготовки; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.podgotovki-karty.prep-row.caption` | `caption` | Приглашённые и ход встречи | 60 | — | `prep` | — | под подписью строки; рядом — статус подготовки словом; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.podgotovki-karty.questions-row.label` | `label` | Вопросы к встрече | 30 | — | `question` | — | строка у встречи: вся строка открывает лист подготовки на вопросах; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.podgotovki-karty.questions-row.caption` | `caption` | Что спросить на встрече | 60 | — | `question` | — | под подписью строки; рядом — сколько вопросов; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.podgotovki-karty.after-meeting.link` | `link` | Как отдать агенту расшифровку | 50 | — | `hint` | — | под встречами: ведёт на статью Базы знаний; слово владельца 30.11, 20:04 (страница файлов понятнее) | `approved` |
| `fajly.provodnik-karty.tree.aria` | `aria` | Файлы карты | 20 | — | — | — | имя дерева для чтеца; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.folder-map.label` | `label` | Карта | 30 | — | `map` | папки | папка файлов карты (`docs/xpm/<карта>/`); слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.folder-toggle.tooltip` | `tooltip` | {state, select, open {Свернуть} other {Раскрыть}} | 40 | — | — | — | стрелка у папки; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.col-name.label` | `label` | Имя | 20 | — | — | — | заголовок столбца списка; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.col-about.label` | `label` | Что это | 20 | — | — | — | заголовок столбца списка; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.written.label` | `label` | Записан | 20 | — | — | — | столбец списка и строка просмотра: день и время; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-map.caption` | `caption` | Карта: дорожки, знаки, линии и описания | 60 | — | `map` | файлы | у `map.yaml`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-text.caption` | `caption` | Карта текстом, для чтения | 60 | — | `map` | файлы | у `map.md`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-comments.caption` | `caption` | Комментарии к карте | 60 | — | `comment` | файлы | у `map.comments.yaml`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-changes.caption` | `caption` | История правок карты | 60 | — | `change` | файлы | у `map.changes.yaml`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-marks.caption` | `caption` | Метки «перепроверить» | 60 | — | `mark` | файлы | у `map.marks.yaml`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-findings.caption` | `caption` | Находки проверки и ответы на них | 60 | — | `finding` | файлы | у `map.findings.yaml`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-prep.caption` | `caption` | Приглашённые, ход встречи и вопросы | 60 | — | `prep` | файлы | у `prep.yaml`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-exports.caption` | `caption` | PDF и картинки карты и подготовки | 60 | — | `export` | файлы | у «Выгрузок» в списке; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `fajly.provodnik-karty.place.label` | `label` | Где лежит | 20 | — | — | просмотр | путь в стратегии; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.written-by.label` | `label` | Кто записывает | 30 | — | — | просмотр | подпись в просмотре; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.by-cabinet.caption` | `caption` | Кабинет, после каждой правки | 60 | — | — | просмотр | карта, комментарии, правки, метки; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.by-build.caption` | `caption` | Кабинет, вместе с картой | 60 | — | — | просмотр | `map.md`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.by-findings.caption` | `caption` | Кабинет, после проверки и ваших ответов | 60 | — | — | просмотр | находки; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.by-agent.caption` | `caption` | Агент, вы можете изменить | 60 | — | — | просмотр | `prep.yaml`; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.by-export.caption` | `caption` | Кабинет, по кнопке «Выгрузить» | 60 | — | — | просмотр | PDF и картинки; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `fajly.provodnik-karty.preview.aria` | `aria` | Просмотр файла | 30 | — | — | — | имя правой части; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.preview-empty.empty` | `empty` | Нажмите на файл, и он откроется здесь | 120 | — | — | — | файл не выбран; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.file-loading.status` | `status` | Файл открывается | 40 | `open` | — | — | просмотр, пока файл читается; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.file-error.inline-message` | `inline-message` | Кабинет не открыл файл: {reason}. Сам файл на месте | 100 | `open` | — | — | просмотр: файл не открылся; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.file-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у этого сообщения; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.folder-empty.empty` | `empty` | Здесь пока нет файлов | 120 | — | — | — | пустая папка; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.no-exports.empty` | `empty` | PDF и картинки карты и подготовки делает агент. Попросите его — он сделает и светлые для печати | 120 | — | `export` | — | «Выгрузки» пусты: кнопки и окна выгрузки в кабинете нет, PDF и картинки делает агент по просьбе; слово владельца 30.11, 22:52 (выгрузки делают скиллы) | `approved` |
| `fajly.provodnik-karty.zoom.tooltip` | `tooltip` | {state, select, full {Показать целиком} other {Показать крупно}} | 40 | — | `map` | — | карта в просмотре PDF и картинки: нажатие показывает её в полный размер, второе — целиком; слово владельца 30.11, 20:47 (файлы проводником) | `approved` |
| `fajly.provodnik-karty.about-export.caption` | `caption` | {what, select, host {Подготовка для ведущего} attendees {Подготовка для приглашённых} other {Карта}}, {tone, select, light {светлая} other {тёмная}} | 60 | — | `export` | файлы | у выгрузки в списке и в просмотре; слово владельца 30.11, 21:55 (одна кнопка); решение КПО 30.11, 22:33 (подготовка ведущему или приглашённым) | `approved` |
| `fajly.provodnik-karty.view.aria` | `aria` | Как показать файл | 30 | — | — | — | имя переключателя над содержимым файла для чтеца; слово владельца 30.11, 21:55 (предпросмотр) | `approved` |
| `fajly.provodnik-karty.view-look.tab` | `tab` | {file, select, prep {Подготовка} other {Карта}} | 20 | — | — | вид файла | у `map.yaml` и `map.md` — картинка карты, у `prep.yaml` — лист подготовки словами; слово владельца 30.11, 21:55 (предпросмотр) | `approved` |
| `fajly.provodnik-karty.view-file.tab` | `tab` | {file, select, text {Текст} other {Файл}} | 20 | — | — | вид файла | сам файл: у `map.md` — текст, у YAML — файл как есть; слово владельца 30.11, 21:55 (предпросмотр) | `approved` |
| `fajly.provodnik-karty.map-picture.aria` | `aria` | Карта «{map}» | 100 | — | `map` | — | имя картинки карты для чтеца; {map} — название процесса; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `fajly.provodnik-karty.big.tooltip` | `tooltip` | Открыть крупно | 40 | `open` | — | — | иконка справа вверху просмотра и сама картинка карты: открывают файл в окне почти во весь экран; слово владельца 30.11, 21:55 (предпросмотр) | `approved` |
| `fajly.provodnik-karty.big-close.tooltip` | `tooltip` | Закрыть | 40 | — | — | — | крестик вверху справа в окне с файлом; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `fajly.provodnik-karty.big-map.hint` | `hint` | Масштаб — колёсико или щипок, двойное нажатие — вся карта | 90 | — | `map` | — | вверху окна с картинкой карты; слово владельца 30.11, 21:55 (выгрузка одной кнопкой и просмотр) | `approved` |
| `fajly.provodnik-karty.copy-path.tooltip` | `tooltip` | Скопировать полный путь | 40 | — | — | — | кнопка-иконка у пути: над списком файлов, у «Где лежит» и в большом окне (у имени файла); на странице путь от стратегии, в буфер обмена — полный; слово владельца 30.11, 22:40 (полный путь) | `approved` |
| `fajly.provodnik-karty.copy-path.status` | `status` | Скопировано | 40 | — | — | — | рядом с этой кнопкой, пока на ней галочка, около двух секунд; слово владельца 30.11, 22:40 (полный путь) | `approved` |
| `fajly.provodnik-karty.copy-path.inline-message` | `inline-message` | Браузер не дал скопировать. Выделите полный путь и скопируйте сами | 100 | — | — | — | браузер не пустил к буферу обмена; под сообщением — полный путь, его можно выделить; слово владельца 30.11, 22:40 (полный путь) | `approved` |
| `obuchenie.obuchenie-i-baza.loading.title` | `title` | База знаний | 50 | — | `hint` | — | заголовок, пока база знаний открывается: на него ставят фокус | `approved` |
| `obuchenie.obuchenie-i-baza.crumb.nav` | `nav` | База знаний | 30 | — | `hint` | — | единственная крошка базы знаний: своих проекта и карты у раздела нет | `approved` |
| `obuchenie.obuchenie-i-baza.loading-initial.status` | `status` | Статьи открываются | 40 | `open` | `hint` | — | первый показ базы знаний | `approved` |
| `obuchenie.obuchenie-i-baza.loading-refresh.status` | `status` | Статьи обновляются | 40 | — | `hint` | — | повторный запрос: база знаний остаётся видимой | `approved` |
| `obuchenie.obuchenie-i-baza.error-load.inline-message` | `inline-message` | Кабинет не открыл базу знаний: {reason} | 100 | `open` | `hint` | — | {reason} — причина словами, от сервера | `approved` |
| `obuchenie.obuchenie-i-baza.retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: база знаний не открылась | `approved` |
| `obuchenie.obuchenie-i-baza.test-map-failed.inline-message` | `inline-message` | Кабинет не открыл тестовую карту: {reason}. База знаний доступна и без неё | 120 | `open` | `map` | — | {reason} — причина словами; аналитик остаётся в базе знаний | `approved` |
| `obuchenie.obuchenie-i-baza.test-map-retry.action` | `action` | Повторить | 20 | — | — | — | кнопка у сообщения: тестовая карта не открылась | `approved` |
| `obuchenie.obuchenie-metodu.title.title` | `title` | База знаний | 50 | — | `hint` | — | заголовок раздела | `approved` |
| `obuchenie.obuchenie-metodu.test-map.action` | `action` | Открыть тестовую карту | 30 | `open` | `map` | — | главная кнопка базы знаний, открывает тестовую карту на холсте | `approved` |
| `obuchenie.obuchenie-metodu.start.section-title` | `section-title` | Начать за {minutes, plural, one {# минуту} few {# минуты} many {# минут} other {# минуты}} | 40 | — | `hint` | — | {minutes} — сумма времени чтения статей раздела: что за метод, как читать карту, как работать с правками агента | `approved` |
| `obuchenie.obuchenie-metodu.method.section-title` | `section-title` | Метод | 30 | — | `hint` | разделы базы знаний | раздел оглавления: суть метода по автору и легенда нотации | `approved` |
| `obuchenie.obuchenie-metodu.meeting.section-title` | `section-title` | Встреча | 30 | — | `hint` | разделы базы знаний | раздел оглавления: как готовиться к встрече и вести её, вопросы к встрече | `approved` |
| `obuchenie.obuchenie-metodu.agent.section-title` | `section-title` | Агент | 30 | — | `hint` | разделы базы знаний | раздел оглавления: как агент вносит правки, как их подтверждать, как отдать ему расшифровку встречи | `approved` |
| `obuchenie.obuchenie-metodu.glossary.section-title` | `section-title` | Словарь | 30 | — | `hint` | разделы базы знаний | раздел оглавления: слова метода и кабинета | `approved` |
| `obuchenie.obuchenie-metodu.course-progress.caption` | `caption` | Пройдено {done} из {total} | 70 | — | `hint` | — | {done} — сколько статей раздела «Начать за 15 минут» пройдено, {total} — сколько их всего | `approved` |
| `obuchenie.obuchenie-metodu.lesson-done.badge` | `badge` | Пройден | 16 | — | `hint` | — | отметка у пройденной статьи раздела «Начать за 15 минут» | `approved` |
| `obuchenie.obuchenie-metodu.read-time.caption` | `caption` | {minutes, plural, one {# минута} few {# минуты} many {# минут} other {# минуты}} чтения | 30 | — | `hint` | — | {minutes} — время чтения открытой статьи, под её названием | `approved` |
| `obuchenie.obuchenie-metodu.next.link` | `link` | Дальше | 40 | — | `hint` | — | к следующей статье; статья, с которой нажали, — пройдена | `approved` |
| `obuchenie.obuchenie-metodu.in-article.section-title` | `section-title` | В этой статье | 30 | — | — | — | заголовок колонки справа от статьи: разделы статьи, текущий отмечен; на 1440 и шире | `approved` |
| `obuchenie.obuchenie-metodu.figure-lanes.caption` | `caption` | Пример «Запись к врачу»: первая дорожка — пациент, за ним администратор, врач и лаборатория | 140 | — | `hint` | — | подпись под рисунком к «Дорожкам»: дорожки примера, остальное приглушено; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-points.caption` | `caption` | Пример «Запись к врачу»: точки записи в том порядке, в каком идёт процесс | 140 | — | `hint` | — | подпись под рисунком к «Ключевым точкам»: точки 3–6 с именами, линии приглушены; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-under.caption` | `caption` | Что записано под точкой 4: барьер администратора и средство, которое может его снять | 140 | — | `hint` | — | подпись под рисунком к «Под каждой точкой»; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-lines.caption` | `caption` | Пример «Запись к врачу»: пациент не всегда дозванивается, с администратором говорит по телефону, а слот проверяют развилкой | 140 | — | `hint` | — | подпись под рисунком к «Линиям»: виды линий и развилка, точки приглушены; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-legend.caption` | `caption` | Знаки карты. Легенда на карте показывает те, что на ней есть | 140 | — | `hint` | — | подпись под легендой знаков у пункта о кружках; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-lanes.aria` | `aria` | Четыре дорожки по порядку: пациент, администратор, врач, лаборатория. Точки и линии на них приглушены | 300 | — | `hint` | — | имя рисунка к «Дорожкам» для экранного чтеца; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-points.aria` | `aria` | Точки записи к врачу по порядку. У пациента — «Дозвон в клинику, 3» и «Подтверждение записи, 6». У администратора — «Подбор врача и слота, 4» и «Внесение записи в расписание, 5». Линии между ними приглушены | 300 | — | `hint` | — | имя рисунка к «Ключевым точкам» для экранного чтеца; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-lines.aria` | `aria` | Линии на дорожках пациента и администратора. Сплошная ведёт к «Дозвону в клинику, 3», от неё — штриховая «не всегда дозванивается». Линия точками — разговор с администратором. От «Подбора врача и слота, 4» сплошная идёт к ромбу развилки «Слот ещё свободен?» и дальше по «Да». Точки приглушены | 300 | — | `hint` | — | имя рисунка к «Линиям» для экранного чтеца; статья «Что такое карта — за минуту», пример — вымышленная клиника из `xpm-deep-dive` | `approved` |
| `obuchenie.obuchenie-metodu.figure-axes.caption` | `caption` | Пример «Запись к врачу»: этапы «Обращение» и «Запись», дорожки пациента и администратора, ряды пациента | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-point-signs.caption` | `caption` | Четыре знака точек: ключевой, опциональной, вне контроля и той, за которой карта обрезана | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-trigger-table.caption` | `caption` | Триггер с таблицей решений: каждая строка ведёт в свою точку | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-milestone.caption` | `caption` | Веха «Запись создана»: ножка ведёт к точке, где получен результат | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-flow.caption` | `caption` | Линия тока: возврат, передача хода без встречи и параллельные ветки | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-interaction.caption` | `caption` | Взаимодействие: звонок, СМС со стрелкой у получателя и письмо с задержкой | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-barrier.caption` | `caption` | Барьер точки 2 с пометкой «гипотеза» и два средства снятия: «кандидат» и «есть» | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-corridor.caption` | `caption` | Коридор: от «Запись создана» до «Пациент пришёл» запись могут отменить в любой момент | 140 | — | `hint` | — | подпись под рисунком; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-skeleton.caption` | `caption` | Скелет примера «Запись к врачу»: точки пациента по порядку, триггеры и линии тока между ними | 140 | — | `hint` | — | подпись под рисунком; статья «Как строится карта», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-one-point.caption` | `caption` | Точка 4: три действия администратора собраны в одной точке | 140 | — | `hint` | — | подпись под рисунком; статья «Как строится карта», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-open.caption` | `caption` | Конец примера: серая зона и белое пятно с вопросами, на которые ответа пока нет | 140 | — | `hint` | — | подпись под рисунком; статья «Как строится карта», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-waves.caption` | `caption` | Один фрагмент примера в трёх волнах: скелет, другие участники и их встречи, подробности | 140 | — | `hint` | — | подпись под рисунком; статья «Как отдать агенту расшифровку», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-quote.caption` | `caption` | Барьер точки 4 и место в расшифровке, где о нём говорит старший администратор | 140 | — | `hint` | — | подпись под рисунком; статья «Как отдать агенту расшифровку», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-whole.caption` | `caption` | Вся карта «Запись к врачу»: штриховые линии показывают, где пациент ждёт или может уйти | 140 | — | `hint` | — | подпись под рисунком; статья «Зачем метод», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-axes.aria` | `aria` | Левый верхний угол карты: этапы «Обращение» и «Запись», дорожки «Пациент» и «Администратор», у пациента ряды «САЙТ» и «ТЕЛЕФОН». Точки и линии приглушены | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-point-signs.aria` | `aria` | Четыре точки крупно. Залитая — «Подбор врача и слота, 4». Со «шляпкой» и условием — «Напоминание о визите, 7». Без заливки и с причиной — «Анализ проб, 13». Со стрелкой вправо — «Освобождение слота, 8» | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-trigger-table.aria` | `aria` | Ромб «Нужны анализы?» с таблицей. Анализы не нужны — к точке «Рекомендации на руках, 17». Нужны по полису ОМС — к «Сдаче анализов, 12.1». Нужны платно — к «Оплате анализов, 11» | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-milestone.aria` | `aria` | Ряд вех над дорожкой пациента. От события «Запись создана» точечная ножка ведёт к точке «Подтверждение записи, 6». Остальное приглушено | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-flow.aria` | `aria` | Три фрагмента. Ветка «Нет» возвращает от «Слот ещё свободен?» к точке 4. Передача хода «карта пациента» — от точки 9.1 к точке 10. Параллельные ветки — от события «Результат загружен» к точкам 13.1 и 14 | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-interaction.aria` | `aria` | Три взаимодействия. Звонок между точками 3 и 4 — без стрелок. СМС «подтверждение» от точки 5 — со стрелкой у точки 6. Письмо от точки 13.1 к точке 16 — наклонная линия с задержкой «до суток» | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-barrier.aria` | `aria` | Блок под точкой «Выбор врача и времени, 2». Барьер «Удобного времени до работы и после неё нет», гипотеза. Средства: лист ожидания с уведомлением — кандидат, запись в соседнюю клинику сети — есть. Остальное приглушено | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-corridor.aria` | `aria` | Светлая полоса между событиями «Запись создана» и «Пациент пришёл». На ней событие «Запись отменена», от него линия тока к точке «Освобождение слота, 8». Остальное приглушено | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Нотация карты», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-skeleton.aria` | `aria` | Дорожка пациента от точки «Хочу к врачу!, 1» до точки «Рекомендации на руках, 17», с триггерами и линиями тока. Другие дорожки и взаимодействия приглушены | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Как строится карта», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-one-point.aria` | `aria` | Точка «Подбор врача и слота, 4» и её действия: расспрос о жалобе, поиск окна в МИС, согласование времени с пациентом. Остальное приглушено | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Как строится карта», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-open.aria` | `aria` | Серая зона — от точки «Сверка результатов, 14» до точки «Разбор результатов, 15». Белое пятно — от неё до точки «Рекомендации на руках, 17». У каждой зоны свой вопрос. Остальное приглушено | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Как строится карта», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-waves.aria` | `aria` | Три кадра. Первый — точки пациента 3 и 6 и штриховая линия между ними. Второй добавляет администратора, точки 4 и 5, триггер «Слот ещё свободен?» и взаимодействия. Третий — подробности под точками | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Как отдать агенту расшифровку», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-quote.aria` | `aria` | Точка «Подбор врача и слота, 4» с барьером «Пока ищу окно, на линии копятся звонки». Рядом — место в расшифровке: 52:10, старший администратор. Остальное приглушено | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Как отдать агенту расшифровку», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.figure-whole.aria` | `aria` | Четыре дорожки и пять этапов. Ярко — штриховые линии пациента с подписями: от 3 к 6, от 6 к 7.1, от 7.1 к 9 и от 12.1 к 16. Остальное приглушено | 300 | — | `hint` | — | имя рисунка для экранного чтеца; статья «Зачем метод», пример — вымышленная клиника из xpm-deep-dive | `approved` |
| `obuchenie.obuchenie-metodu.point-channels.body` | `body` | Под именем точки — плашки её каналов: значок и слово. Они видны в обоих видах, и без подробностей тоже. Выберите точку — загорятся каналы её входа и выхода, а у соседей — каналы, по которым идёт передача | 300 | — | `channel` | — | База знаний, раздел «Метод», подраздел «Точки»: новый абзац после абзаца об имени и номере точки | `approved` |
| `obuchenie.obuchenie-metodu.figure-channels.caption` | `caption` | Точка 16 и её канал «Почта». Во второй копии точка выбрана: «Почта» горит как вход, у соседа — временной плашкой выхода | 140 | — | `hint` | — | подпись под рисунком к абзацу о каналах (если рисунок берём) | `approved` |
| `obuchenie.obuchenie-metodu.figure-channels.aria` | `aria` | Две копии точки «Получение результата, 16». Под именем — плашка «Почта» со значком конверта. Во второй точка выбрана, плашка ярче и со значком «Вход». У точки «Передача результата пациенту, 13.1» — временная плашка «Почта» со значком «Выход» | 300 | — | `hint` | — | описание рисунка для чтеца (если рисунок берём) | `approved` |
