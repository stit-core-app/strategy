---
ran-on: all
files-read: 5 реестров периметра + 2 файла jobs/ + README (свод) + services-реестры 1 проекта (service.md, platform.md, Resources и Messaging паспорта backend) + ветка state infrastructure/ (10 заметок)
records-checked: 30
totals: { error: 0, warning: 0, hint: 0 }
---

# Reasoning trace

Прогон по `references/rules.md` чтением и разбором таблиц. Проверено: серверы — 3, рантаймы — 3, общие ресурсы — 0,
джобы — 2, строки размещения — 10; проект `app` — 1 сервис, 3 ресурса платформы, 2 ресурса паспорта, 3 продюсера
`Messaging`; ссылки `runtime.servers` — 3, `job.target` — 3; свод периметра — 3 сервера, 3 рантайма, 10 юнитов.

## Правила структуры (R-STRUCT-*)
- R-STRUCT-001 «дубли slug»: в `server.md`, `runtime.md`, `job.md` дублей нет; в `placement.md` пары `unit` + `runtime`
  уникальны — у каждого юнита проекта по строке в `local` и в `on-server`, у джоб — по строке в `copies`.
- R-STRUCT-002 «enum»: виды сред — `compose`, окружения — `prod`, префиксы `unit` и статусы — из списков.
- R-STRUCT-003 «runtime.servers»: `analyst-computer`, `app-server`, `copies-server` — в `server.md`.
- R-STRUCT-004 «placement.runtime»: `local`, `on-server`, `copies` — в `runtime.md`.
- R-STRUCT-005 «сервис»: `service:app/backend` — в `projects/app/services/service.md`.
- R-STRUCT-006 «own-ресурс»: `entry`, `cabinet`, `events-broker` — строки `platform.md` проекта `app` с `own`.
- R-STRUCT-007 «shared-ресурс»: размещений `shared-platform:` нет.
- R-STRUCT-008 «shared:<slug> без записи»: потребностей `shared:` у проекта нет.
- R-STRUCT-009 «stable с blocker»: записей `stable` нет, пометок `**blocker**` и `**жду аналитика**` в state нет.
- R-STRUCT-010 «job в пустоту»: `job:db-copy`, `job:restore-check` — в `job.md`; цели `service:app/backend` и
  `runtime:copies` резолвятся.
- R-STRUCT-011 «джоба: реестр ↔ файлы»: два файла `jobs/` — две строки реестра; `kind: job`, семь секций, `trigger`
  («раз в сутки», «раз в неделю») и `target` совпадают с реестром.

## Правила семантики (R-SEM-*)
- R-SEM-001 «IP, hostname, ОС, секреты, механика»: адресов, имён систем, доступов, реплик и версий в строках данных,
  файлах джоб и своде нет. «Docker» в назначении сервера и заметке размещения — вид установки, тот же, что `compose` в
  `runtime.md`; `age` у копии базы — технология шифрования, ключа в файле нет; «менеджер паролей» — место ключа, не
  сам ключ; ёмкость серверов и срок хранения копий («7 дневных, 4 недельные и 3 месячные») — смыслом, как требует
  канон слоя.
- R-SEM-002 «shared-сирота»: общих ресурсов нет.
- R-SEM-003 «два проекта с own одной технологии»: проект один.
- R-SEM-004 «stable-джоба без Verify»: джобы `draft`, у обеих `Verify` заполнен.
- R-SEM-005 «topic без продюсера»: у джоб триггеры — расписание.

## Правила coverage (R-COV-*)
- R-COV-001 «сервис без prod»: `service:app/backend` — в двух рантаймах `prod`.
- R-COV-002 «ресурс без placement»: три `own`-ресурса проекта размещены в `local` и `on-server`.
- R-COV-003 «сервер без рантайма»: на каждом сервере по рантайму.
- R-COV-004 «пустой рантайм»: в каждом рантайме есть юниты.
- R-COV-005 «джоба без placement»: обе джобы — в `copies`.
- R-COV-006 «stateful без бэкапа»: `app-db` (`postgres`) и `app-data` (`filesystem`) сервиса `backend` покрыты целью
  `service:app/backend` джоб `db-copy` и `restore-check`. Что копия не берёт, записано решениями: базу на компьютере
  аналитика не бэкапим — источник истины git форков стратегии (заметка `placement/service--app--backend.md`); папку
  данных приложения на сервере не копируем — файлы проектов собираются из базы, выгрузки собирают снова (заметки
  `job/db-copy.md`, `placement/service--app--backend.md`, `Notes` джобы); хранилище шины не бэкапим — события остаются
  в служебной очереди базы (заметка `placement/platform--app--events-broker.md`).

## Свод периметра
- Свод `README.md § Topology` повторяет `placement.md`: три сервера, в каждом свой рантайм, в `local` и `on-server` —
  `entry`, `cabinet`, `backend`, `events-broker`, в `copies` — две джобы.

## Дефекты проверки
- Разбора таблиц у скилла нет; проверку вёл разбор, написанный для прогона (бэклог шаблона
  `audits-without-utility.md`).
