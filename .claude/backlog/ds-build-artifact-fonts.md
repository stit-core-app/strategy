# Сборка ДС не пишет файлы шрифта в tokens.json артефакта

- **Где:** `design-deep-dive`, этап `design-system`, утилита `scripts/project/ds_build.py` (`artifact_tokens`,
  `_type_family`), правило R-FRESH-001
- **Версия шаблона:** 0.5.0
- **Кто столкнулся:** агент
- **Что мешает:** у продукта есть принятые строки манифеста шрифтов (`design/_assets/manifest.yaml`, поле `font`), а
  `ds_build build` пишет в `type` артефакта только `families` и `groups`. Тип Design System подключает шрифт строками
  `type.fonts[]` (`family`, `file`, `weight`, `style`, `unicodeRange`) и файлами `fonts/`, база
  (`kb/claude-design/05-design-artifacts/01` §3) ждёт их там же. Дописать `type.fonts` в `tokens.json` исходников
  нельзя: файл производный и равен сборке байт в байт (R-FRESH-001).
- **Как обошли:** `tokens.json` исходников — сборка как есть; для публикации — копия, где к сборке добавлены
  `type.fonts[]` из строк манифеста шрифтов, файлы `fonts/` уходят из `design/_assets/fonts/` в вызове публикации.
  Заметка state ДС называет это, чтобы сверка живой версии не приняла `type.fonts` за правку редактора.
- **Что помогло бы:** `ds_build build` пишет `type.fonts[]` по принятым строкам манифеста продукта с `font` (путь
  `fonts/<имя файла>`, `unicodeRange` — из поля строки), а протокол синхронизации называет, откуда публикуются
  `fonts/`; поле `unicode_range` строки — в схеме манифеста ассетов (сейчас заметка проекта).
