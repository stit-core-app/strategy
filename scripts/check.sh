#!/usr/bin/env bash
# check.sh — единый проверочный контур (гейт) шаблона business-strategy-template:
# мультиагентные симлинки и настройки, равенство VERSION, install.sh --check,
# selftest и --selftest всех 5 утилит методов, fsd.py, refcheck.py, fixture_gen.py,
# sync_check.py all, smoke.py --validate и accept.py (без браузера).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

pick_py() {
  local d cand
  for d in "${DDD_HOME:-}" "${METHOD_HOME:-}" \
           "$HOME/.cache/design-deep-dive" \
           "$HOME/.cache/method-context" \
           "$HOME/.cache/xpm-deep-dive" \
           "$HOME/.cache/hypothesis-map-deep-dive" \
           "$HOME/.cache/swot-deep-dive" \
           "$HOME/.cache/interface-deep-dive"; do
    [ -z "$d" ] && continue
    cand="$d/venv/bin/python"
    if [ -x "$cand" ]; then
      printf '%s\n' "$cand"
      return 0
    fi
  done
  command -v python3
}

PY="$(pick_py)"
MAINT=".claude/skills/design-deep-dive/scripts/maint"

echo "== [1/7] Мультиагентная обвязка, .claude/settings.json и VERSION"
python3 -I - <<'PYEOF'
import json
import os
import re
import sys
from pathlib import Path

errs = []
root = Path(".")

st = root / ".claude" / "settings.json"
if not st.is_file():
    errs.append("нет .claude/settings.json")
else:
    data = json.loads(st.read_text(encoding="utf-8"))
    if not (data.get("permissions") or {}).get("deny"):
        errs.append(".claude/settings.json: пустой permissions.deny")

ag = root / "AGENTS.md"
if not (ag.is_symlink() and os.readlink(ag) == "CLAUDE.md" and ag.exists()):
    errs.append("AGENTS.md должен быть симлинком на CLAUDE.md")

v1 = (root / "VERSION").read_text(encoding="utf-8").strip() if (root / "VERSION").is_file() else ""
v2 = (root / ".claude/skills/design-deep-dive/VERSION").read_text(encoding="utf-8").strip()
if not re.match(r"^\d+\.\d+\.\d+$", v1) or v1 != v2:
    errs.append(f"расхождение или неверный формат версий: VERSION={v1!r}, design-deep-dive/VERSION={v2!r}")

for sub in ("rules", "skills"):
    cdir = root / ".claude" / sub
    adir = root / ".agents" / sub
    citems = sorted(p.name for p in cdir.iterdir() if not p.name.startswith("."))
    aitems = sorted(p.name for p in adir.iterdir() if not p.name.startswith(".")) if adir.is_dir() else []
    for miss in sorted(set(citems) - set(aitems)):
        errs.append(f"нет симлинка .agents/{sub}/{miss}")
    for p in (adir.iterdir() if adir.is_dir() else []):
        if p.is_symlink() and not p.exists():
            errs.append(f"битый симлинк {p} -> {os.readlink(p)}")

if errs:
    for e in errs:
        print(f"ОШИБКА: {e}", file=sys.stderr)
    sys.exit(1)
print(f"OK   симлинки .agents/*, settings.json и VERSION ({v1})")
PYEOF

echo "== [2/7] Проверка install.sh --check (включая честный отказ без venv)"
for sk in xpm-deep-dive hypothesis-map-deep-dive swot-deep-dive interface-deep-dive; do
  ".claude/skills/$sk/scripts/install.sh" --check >/dev/null
done
TMP_EMPTY="$(mktemp -d)"
trap 'rmdir "$TMP_EMPTY"' EXIT
if XPM_HOME="$TMP_EMPTY/none" .claude/skills/xpm-deep-dive/scripts/install.sh --check >/dev/null 2>&1; then
  echo "ОШИБКА: install.sh --check вернул 0 при отсутствующем окружении" >&2
  exit 1
fi
echo "OK   install.sh --check всех 4 утилит методов"

echo "== [3/7] Самопроверка 5 утилит методов (selftest и --selftest)"
for m in \
  .claude/skills/method-context/scripts/context.py \
  .claude/skills/xpm-deep-dive/scripts/xpm.py \
  .claude/skills/hypothesis-map-deep-dive/scripts/hm.py \
  .claude/skills/swot-deep-dive/scripts/swot.py \
  .claude/skills/interface-deep-dive/scripts/sim.py; do
  echo "-- $m"
  python3 -I "$m" selftest
  python3 -I "$m" --selftest >/dev/null
done

echo "== [4/7] Самопроверка fsd.py и refcheck.py"
"$PY" .claude/skills/design-deep-dive/scripts/project/fsd.py --selftest
python3 -I "$MAINT/refcheck.py" --selftest
ROADMAP_ARG=()
[ -f ROADMAP.md ] && ROADMAP_ARG=(ROADMAP.md)
python3 -I "$MAINT/refcheck.py" --strict \
  README.md CLAUDE.md CONTRIBUTING.md "${ROADMAP_ARG[@]}" \
  docs/README.md docs/getting-started.md docs/reference/ecosystem.md \
  client-onboarding/*.md .claude/rules/*.md \
  .claude/skills/*/SKILL.md .claude/skills/*-deep-dive/scripts/README.md

echo "== [5/7] Фикстуры (fixture_gen.py)"
"$PY" "$MAINT/fixture_gen.py" --selftest
"$PY" "$MAINT/fixture_gen.py" build --all --check

echo "== [6/7] Синхронность генераторов, копий, описаний и версий (sync_check.py all)"
"$PY" "$MAINT/sync_check.py" --selftest
"$PY" "$MAINT/sync_check.py" all
"$PY" .claude/skills/design-deep-dive/scripts/tests/smoke.py --validate

echo "== [7/7] Приёмка рабочего дерева (accept.py)"
"$PY" "$MAINT/accept.py" --selftest
"$PY" "$MAINT/accept.py" --base HEAD

echo "OK: business-strategy-template v$(tr -d '[:space:]' < VERSION)"
