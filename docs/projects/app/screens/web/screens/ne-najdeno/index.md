---
slug: ne-najdeno
name: 'Адрес не найден'
description: 'Служебный экран для адреса вне реестра маршрутов с путём к проектам заказчиков'
type: service
object: —
main-task: —
key-action: —
zone: —
place: —
shell: osnovnoj
blocks: —
stories: —
carriers: [analitik]
route: '*'
params: —
access: authenticated
indexed: false
viewport: desktop
transitions-to-screen:
  - {to: vse-proekty, trigger: 'ссылка «К проектам заказчиков»', keeps: '—', back: 'назад в браузере'}
status: draft
---

# ne-najdeno

Служебный экран маршрута вне реестра (системный сценарий ux 13/04 §22, строка 4): каркас на месте, в основном
содержимом — что случилось и путь к проектам заказчиков. Проекта и карты по адресу нет, поэтому переключателя карты
в шапке нет.
Маршрута вне реестра и объекта, которого нет по адресу, не путать: нет карты, элемента или подготовки по верному
маршруту — состояние `not-found` своего экрана.

```yaml
slot-fills:
  main:
    - layout:stack align=center gap=md:
        - text:app.ne-najdeno.title.title
        - text:app.ne-najdeno.body.body
        - ui:Link:
            - text:app.ne-najdeno.to-projects.link
  overlay: —

states:
  loading-initial: 'не применимо: служебный экран статичный — приходит вместе с каркасом'
  error-load: 'не применимо: служебный экран не грузит данных'
```
