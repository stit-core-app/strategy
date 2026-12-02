---
kind: use-case
slug: UploadStrategyFiles
ref: docs/projects/app/services/backend/domains/exchange/use-cases/UploadStrategyFiles.md
---

## Доменные решения
- На сервере нет клона стратегии, у проекта там своя папка в папке данных приложения; агент приносит в неё файлы карт
  и реестр материалов из клона, а дальше работает обычная загрузка из файлов — без отдельной ветки обмена для
  сервера — решено.
- Допущение агента: функция держится на возможности API «Вынести карты на сервер» (`agent-api:upload-to-server`), а
  обратный путь — `ExportMapFiles` — на «Забрать карты с сервера» (`agent-api:download-from-server`).
