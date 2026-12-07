#!/usr/bin/env bash
# install.sh — окружение утилиты sim.py скилла interface-deep-dive вне репозитория: venv в $INTERFACE_HOME/venv,
# по умолчанию ~/.cache/interface-deep-dive/venv — одно на машину для всех клонов шаблона. В репозиторий ничего не пишет.
#
#   scripts/install.sh                      # venv и пакеты requirements.txt: PyYAML и jsonschema
#   scripts/install.sh --dry-run            # план: что уже стоит и что поставится; ничего не меняет
#   scripts/install.sh --check              # сверить venv с requirements.txt, ничего не ставить; код 1 — расхождение
#   scripts/install.sh --python python3.13  # Python для venv (переменная PYTHON — то же)
#
# venv и пакеты ставит uv, если он есть, иначе python3 -m venv и pip. Python — 3.11 и новее: без --python берётся
# python3.13, python3.12, python3.11 или python3 не ниже 3.11; ниже — отказ с причиной. Идемпотентно: повторный запуск
# ставит только недостающее.
# Запуск утилиты — Python окружения и всегда с -I (файлы карт — данные, а не код):
#   ~/.cache/interface-deep-dive/venv/bin/python -I .claude/skills/interface-deep-dive/scripts/sim.py --help
# Системное, которое скрипт не ставит, а только ищет: Chromium для prep-pdf (переменная CHROME, иначе chromium,
# chromium-browser, google-chrome, google-chrome-stable) и pdftoppm из poppler-utils — отрисовать страницы PDF в PNG
# и проверить вёрстку глазами.
set -euo pipefail

SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REQ="$SCRIPTS/requirements.txt"
HOME_SET="${INTERFACE_HOME:+1}"
INTERFACE_HOME="${INTERFACE_HOME:-$HOME/.cache/interface-deep-dive}"
VENV="$INTERFACE_HOME/venv"
PY="$VENV/bin/python"
PYTHON_BASE="${PYTHON:-}"
DRY=0; CHECK=0

usage() { awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "${BASH_SOURCE[0]}"; }
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY=1 ;;
    --check) CHECK=1; DRY=1 ;;
    --python) PYTHON_BASE="${2:-}"; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "install.sh: неизвестный ключ $1 (см. --help)" >&2; exit 2 ;;
  esac
  shift
done

say()  { printf '%s\n' "$*"; }
step() { printf '\n== %s\n' "$*"; }
run()  { if [ "$DRY" = 1 ]; then printf '  (план) %s\n' "$*"; else printf '  + %s\n' "$*"; "$@"; fi; }
ERR=0
fail() { printf '  ОШИБКА: %s\n' "$*" >&2; ERR=1; }
py_ver() { "$1" -c 'import sys; print("%d.%d" % sys.version_info[:2])' 2>/dev/null || true; }
py_ok()  { "$1" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' 2>/dev/null; }
pick_python() {  # явный --python или PYTHON; иначе python3.13, python3.12, python3.11, python3 не ниже 3.11
  if [ -n "$PYTHON_BASE" ]; then printf '%s\n' "$PYTHON_BASE"; return 0; fi
  local c
  for c in python3.13 python3.12 python3.11 python3; do
    if command -v "$c" >/dev/null 2>&1 && py_ok "$c"; then printf '%s\n' "$c"; return 0; fi
  done
}
missing_in() {  # пакеты requirements.txt, которых нет в указанном Python окружения или у которых другая версия
  "$1" -I - "$REQ" <<'PYEOF'
import re, sys
from importlib import metadata
miss = []
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.split("#", 1)[0].strip()
    if not line:
        continue
    spec, _, marker = line.partition(";")
    if marker.strip():
        m = re.match(r'python_version\s*<\s*"(\d+)\.(\d+)"', marker.strip())
        if m and sys.version_info[:2] >= (int(m.group(1)), int(m.group(2))):
            continue
    name, _, ver = spec.strip().partition("==")
    try:
        have = metadata.version(name)
        if ver and have != ver:
            miss.append(f"{name} {have} → {ver}")
    except metadata.PackageNotFoundError:
        miss.append(f"{name}=={ver} (нет)")
print("\n".join(miss))
PYEOF
}
missing() { missing_in "$PY"; }
find_shared_py() {  # без явного INTERFACE_HOME — любое готовое окружение утилит шаблона в ~/.cache/ со всеми пакетами
  [ -n "$HOME_SET" ] && return 1
  local d cand
  for d in method-context interface-deep-dive xpm-deep-dive hypothesis-map-deep-dive swot-deep-dive design-deep-dive; do
    cand="$HOME/.cache/$d/venv/bin/python"
    [ "$cand" = "$PY" ] && continue
    if [ -x "$cand" ] && py_ok "$cand" && [ -z "$(missing_in "$cand")" ]; then
      printf '%s\n' "$cand"
      return 0
    fi
  done
  return 1
}

UV="$(command -v uv || true)"
say "скрипты:        $SCRIPTS"
say "INTERFACE_HOME: $INTERFACE_HOME$([ "$DRY" = 1 ] && echo '   (без изменений: --dry-run или --check)')"
say "установка:      $([ -n "$UV" ] && echo "uv ($UV)" || echo 'python3 -m venv и pip')"

# ------------------------------------------------------------------ venv
step "Python: venv"
if [ -x "$PY" ]; then
  say "  venv есть: $VENV ($("$PY" -c 'import sys; print(sys.version.split()[0])'))"
  if ! py_ok "$PY"; then
    fail "venv на Python $(py_ver "$PY"): нужен 3.11 и новее — удалите $VENV и запустите install.sh снова"
  fi
else
  SHARED_PY="$(find_shared_py || true)"
  if [ -n "$SHARED_PY" ]; then
    SHARED_VENV="$(readlink -f "${SHARED_PY%/bin/python}")"
    if [ "$CHECK" = 1 ]; then
      PY="$SHARED_PY"
      say "  своего venv нет ($VENV); используется общее окружение: $SHARED_VENV ($("$PY" -c 'import sys; print(sys.version.split()[0])'))"
    else
      say "  общее окружение готово: $SHARED_VENV — связываем $VENV без дублирования"
      run mkdir -p "$INTERFACE_HOME"
      run ln -sfn "$SHARED_VENV" "$VENV"
      [ "$DRY" = 1 ] && PY="$SHARED_PY"
    fi
  elif [ "$CHECK" = 1 ]; then
    fail "venv нет: $VENV (и готовых общих окружений в ~/.cache/*-deep-dive/venv не найдено) — поставьте окружение: install.sh"
  else
    BASE="$(pick_python)"
    if [ -z "$BASE" ]; then
      fail "нет Python 3.11 и новее (python3 — $(py_ver python3 || echo нет)): поставьте python3.13 или укажите --python"
    elif ! command -v "$BASE" >/dev/null 2>&1; then
      fail "нет $BASE (--python или PYTHON)"
    elif ! py_ok "$BASE"; then
      fail "$BASE — Python $(py_ver "$BASE"): нужен 3.11 и новее — укажите --python python3.13"
    else
      BASE_PATH="$(command -v "$BASE")"
      say "  Python для venv: $BASE_PATH ($(py_ver "$BASE"))"
      run mkdir -p "$INTERFACE_HOME"
      [ -L "$VENV" ] && [ ! -e "$VENV" ] && run rm -f "$VENV"
      if [ -n "$UV" ]; then
        run "$UV" venv --quiet --python "$BASE_PATH" "$VENV"
      else
        run "$BASE_PATH" -m venv "$VENV"
      fi
    fi
  fi
fi

# ------------------------------------------------------------------ пакеты
step "пакеты: $(grep -cvE '^[[:space:]]*(#|$)' "$REQ") строк requirements.txt"
if [ "$ERR" = 1 ]; then
  say "  пропуск: окружение не готово"
elif [ -x "$PY" ]; then
  miss="$(missing)"
  if [ -z "$miss" ]; then
    say "  все пакеты стоят"
  else
    say "  не хватает или другая версия:"; printf '%s\n' "$miss" | sed 's/^/    /'
    if [ "$CHECK" = 1 ]; then
      ERR=1
    elif [ -n "$UV" ]; then
      run "$UV" pip install --quiet --python "$PY" -r "$REQ"
    else
      run "$PY" -m pip install --disable-pip-version-check -q -r "$REQ"
    fi
  fi
else
  if [ "$CHECK" = 1 ]; then
    fail "venv нет: $VENV — поставьте окружение: install.sh"
  elif [ -n "$UV" ]; then run "$UV" pip install --quiet --python "$PY" -r "$REQ"
  else run "$PY" -m pip install --disable-pip-version-check -q -r "$REQ"; fi
fi
if [ "$DRY" = 0 ] && [ "$ERR" = 0 ] && [ -x "$PY" ]; then
  miss="$(missing)"
  if [ -n "$miss" ]; then fail "после установки не хватает: $(printf '%s' "$miss" | tr '\n' ';')"; fi
fi

# ------------------------------------------------------------------ системное (только проверка)
step "системное (скрипт не ставит)"
chrome=""
if [ -n "${CHROME:-}" ]; then
  chrome="$(command -v "$CHROME" 2>/dev/null || { [ -x "$CHROME" ] && printf '%s' "$CHROME"; } || true)"
  [ -n "$chrome" ] || say "  CHROME=$CHROME — такой программы нет"
fi
if [ -z "$chrome" ]; then
  for b in chromium chromium-browser google-chrome google-chrome-stable; do
    chrome="$(command -v "$b" || true)"; [ -n "$chrome" ] && break
  done
fi
if [ -n "$chrome" ]; then say "  есть Chromium: $chrome"; else say "  нет  Chromium (prep-pdf; путь — переменная CHROME)"; fi
p="$(command -v pdftoppm || true)"
if [ -n "$p" ]; then say "  есть pdftoppm: $p"; else say "  нет  pdftoppm (poppler-utils — страницы PDF в PNG для проверки вёрстки)"; fi

say ""
if [ "$ERR" = 0 ]; then
  say "готово$([ "$DRY" = 1 ] && echo ' (ничего не менялось)')"
  say "запуск: $PY -I $SCRIPTS/sim.py --help"
else
  say "есть ошибки (выше)"; exit 1
fi
