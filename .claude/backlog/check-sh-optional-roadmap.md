# `scripts/check.sh` требует `ROADMAP.md`, который в форках шаблона отсутствует

- **Где:** `scripts/check.sh` (вызов `refcheck.py --strict`), `.claude/skills/design-deep-dive/scripts/maint/data/notlinks.tsv`
- **Версия шаблона:** 2.7.0
- **Кто столкнулся:** агент
- **Что мешает:** `ROADMAP.md` описывает план развития самого шаблона `business-strategy-template`, поэтому в форке `<org>/strategy` его удаляют. При этом `scripts/check.sh` передаёт `ROADMAP.md` безусловным аргументом в `refcheck.py --strict` (код выхода 2: «нет файла — `ROADMAP.md`»), а ссылки `` `ROADMAP.md` `` в `CLAUDE.md`, `CONTRIBUTING.md` и `.claude/rules/method-layers.md` без записи в `notlinks.tsv` считаются битыми.
- **Как обошли:** в форке `ROADMAP.md` передаётся в `refcheck.py` только при наличии файла (`[ -f ROADMAP.md ]`), а в `notlinks.tsv` добавлена строка `neighbor ROADMAP.md`.
- **Что помогло бы:** перенести эти две строки в сам шаблон `business-strategy-template`, чтобы `make check` из коробки проходил и в шаблоне с `ROADMAP.md`, и в любом форке без него.
