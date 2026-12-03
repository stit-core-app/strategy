---
kind: aggregate
slug: Project
ref: docs/projects/app/services/backend/domains/project/Project.md
---

## Открытые вопросы
- Ключи встроенных проектов `stit-core` и `clinic` занимают организации с теми же именами: подключение форка
  организации `stit-core` или `clinic` получает отказ 409 `PROJECT_BUILTIN` (`ConnectProject`, `ErrBuiltInProject`) —
  один проект на организацию на устройстве. Известное ограничение (решение КПО); как его снять, не решено.

## Доменные решения
- Встроенных проектов два — «stit-core» (`stit-core`) и «Сеть клиник» (`clinic`); в архив они не уходят, путь не
  меняют и не отключаются — решено (слово владельца, решение КПО).
