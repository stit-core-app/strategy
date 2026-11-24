---
# иллюстрация: каркас демо-кабинета фикстуры cabinet-fsd-defects — для самопроверок утилит скилла, не данные проекта
slug: service-shell
name: 'Каркас служебных экранов'
description: 'Шапка без навигации и основное содержимое для служебных экранов'
slots:
  main: { required: true, accepts: 'block | tree', landmark: main }
status: stable
---

# service-shell

Каркас служебных экранов: шапка без навигации по разделам и основное содержимое.

```yaml
tree:
  - layout:stack:
      - ui:TopBar
      - layout:stack fills=$main
```
