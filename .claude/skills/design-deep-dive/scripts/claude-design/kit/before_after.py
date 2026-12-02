#!/usr/bin/env python3
"""kit/before_after.py — лист «Было | Стало» к правке облика или поведения: одно-два места крупно, изменённое обведено.

Норма показа — `.claude/rules/guiding.md` §1 «Рамка шага»: кадры «было» и «стало» рядом, сверху одна строка — что
изменилось и куда смотреть; целые кадры — только по просьбе человека. Кадры снимают одним окном с одного места, до
правки и после: `shot.py` (кадры без меток), `../mockup_checks.py page --shots` или снимок браузера; поведение — кадрами
одного состояния (наведение, раскрытие, тот же миг движения). Браузер утилите не нужен.

Использование:
  python3 before_after.py --was БЫЛО.png --now СТАЛО.png --title "что изменилось и куда смотреть" [--out ЛИСТ.png]
  --mark x0,y0,x1,y1   обводка по рамке изменённого элемента в пикселях кадра — getBoundingClientRect, умноженный на
                       масштаб снимка; ключ повтором — второе место
  --crop x0,y0,x1,y1   вырез вместо найденного: место на кадре, которое показать
  --selftest           самопроверка на синтетических кадрах

Без --mark утилита сама находит, где кадры различаются, вырезает место с полями, увеличивает и обводит; мелкие отличия
одного места обводит одной рамкой. Два места далеко друг от друга — два выреза, ряд на место. Отличия по всему кадру —
рамка больше трети кадра, если это не два местных места, — отказ: сдвинулась раскладка или кадры из разных сборок, и
обводку задают по рамке элемента (--mark). Пишет только лист; печатает места, вырезы и размер листа.
Выход — --out, без него `$DDD_HOME/out/claude-design/before-after/<кадр «стало»>.png`.
Коды выхода: 0 — лист собран; 2 — ошибка вызова или окружения: кадр не читается, кадры разного размера без --mark,
больше двух мест в --mark, строка не помещается в ширину листа, нет шрифта с кириллицей; 3 — отличий нет;
4 — изменение не местное.
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "lib"))
import kbpaths  # noqa: E402

SHEET_W = 1440            # ширина листа
GUTTER = 32               # поле листа
GAP = 24                  # между кадрами и рядами
LINE = SHEET_W - 2 * GUTTER
MAX_PANEL_H = 1000        # предел высоты кадра на листе
ZOOM = 3.0                # предел увеличения места
NONLOCAL = 1 / 3          # доля кадра, сверх которой изменение не местное
WIDE = 2.4                # место шире этого отношения сторон — кадры друг под другом
BG, PANEL, TEXT, MUTED = (30, 30, 32), (44, 44, 48), (240, 240, 236), (170, 170, 166)
ACCENT, WAS_MARK, HALO = (255, 149, 0), (150, 150, 146), (20, 20, 22)
# Шрифты с кириллицей: Pillow ищет имя файла в системных папках шрифтов (Linux, macOS, Windows).
FONTS = (("DejaVuSans.ttf", "DejaVuSans-Bold.ttf"), ("NotoSans-Regular.ttf", "NotoSans-Bold.ttf"),
         ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf"), ("Arial.ttf", "Arial Bold.ttf"),
         ("arial.ttf", "arialbd.ttf"))


def fonts(strict=True):
    """(шрифт(размер, полужирный), имя): системный шрифт с кириллицей; нет его — (None, None) или, без strict,
    шрифт Pillow по умолчанию — им собирается самопроверка, кириллицы в нём нет."""
    for regular, bold in FONTS:
        try:
            ImageFont.truetype(regular, 12), ImageFont.truetype(bold, 12)
        except OSError:
            continue
        return (lambda size, b=False: ImageFont.truetype(bold if b else regular, size)), regular
    if strict:
        return None, None
    return (lambda size, b=False: ImageFont.load_default(size)), "шрифт Pillow по умолчанию"


def box(text):
    try:
        v = [round(float(x)) for x in text.split(",")]
    except ValueError:
        v = []
    if len(v) != 4 or v[2] <= v[0] or v[3] <= v[1]:
        raise argparse.ArgumentTypeError("нужно x0,y0,x1,y1, где x1 > x0 и y1 > y0")
    return tuple(v)


def area(b):
    return (b[2] - b[0]) * (b[3] - b[1])


def overlaps(a, b):
    return a[2] > b[0] and a[0] < b[2] and a[3] > b[1] and a[1] < b[3]


def union(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


def find_changes(was, now, cell=12, thr=28, gap=2):
    """Места, где кадры различаются: клетки сетки с заметной разницей, сведённые в связные группы, крупные первыми."""
    diff = ImageChops.difference(was.convert("RGB"), now.convert("RGB")).convert("L")
    diff = diff.point(lambda v: 255 if v > thr else 0)
    w, h = diff.size
    gw, gh = -(-w // cell), -(-h // cell)
    grid = Image.new("L", (gw * cell, gh * cell), 0)
    grid.paste(diff, (0, 0))
    px = grid.resize((gw, gh), Image.Resampling.BOX).load()
    on = {(x, y) for y in range(gh) for x in range(gw) if px[x, y] > 8}
    groups, seen = [], set()
    for start in sorted(on):
        if start in seen:
            continue
        seen.add(start)
        stack, cells = [start], []
        while stack:
            x, y = stack.pop()
            cells.append((x, y))
            for dx in range(-gap, gap + 1):
                for dy in range(-gap, gap + 1):
                    n = (x + dx, y + dy)
                    if n in on and n not in seen:
                        seen.add(n)
                        stack.append(n)
        xs, ys = [c[0] for c in cells], [c[1] for c in cells]
        groups.append((len(cells), (min(xs) * cell, min(ys) * cell,
                                    min(w, (max(xs) + 1) * cell), min(h, (max(ys) + 1) * cell))))
    groups.sort(key=lambda g: (-g[0], g[1]))
    return [b for _, b in groups]


def around(b, w, h, margin=80, min_w=420, min_h=240):
    """Вырез вокруг мест: поля, наименьший размер, сдвиг внутрь кадра."""
    x0, y0, x1, y1 = b[0] - margin, b[1] - margin, b[2] + margin, b[3] + margin
    if x1 - x0 < min_w:
        c = (x0 + x1) // 2
        x0, x1 = c - min_w // 2, c + min_w // 2
    if y1 - y0 < min_h:
        c = (y0 + y1) // 2
        y0, y1 = c - min_h // 2, c + min_h // 2
    dx = max(0, -x0) - max(0, x1 - w)
    dy = max(0, -y0) - max(0, y1 - h)
    return max(0, x0 + dx), max(0, y0 + dy), min(w, x1 + dx), min(h, y1 + dy)


def is_wide(crop):
    return (crop[2] - crop[0]) / max(1, crop[3] - crop[1]) > WIDE


def zoom(crop):
    """Увеличение выреза на листе: кадры рядом — колонка в пол-листа, широкое место — во всю ширину."""
    pw = LINE - 2 if is_wide(crop) else (LINE - GAP) // 2 - 2
    return min(ZOOM, pw / max(1, crop[2] - crop[0]), MAX_PANEL_H / max(1, crop[3] - crop[1]))


def cut(img, crop):
    """Вырез кадра; часть за краем кадра — цветом панели: кадр «было» бывает короче кадра «стало»."""
    out = Image.new("RGB", (crop[2] - crop[0], crop[3] - crop[1]), PANEL)
    src = img.convert("RGB")
    x0, y0, x1, y1 = max(0, crop[0]), max(0, crop[1]), min(src.width, crop[2]), min(src.height, crop[3])
    if x1 > x0 and y1 > y0:
        out.paste(src.crop((x0, y0, x1, y1)), (x0 - crop[0], y0 - crop[1]))
    return out


def panel(img, crop, marks, numbered, color, label, label_color, font):
    """Кадр на листе: вырез с увеличением, обводки мест (номер — когда мест два) и подпись над кадром."""
    k = zoom(crop)
    part = cut(img, crop)
    part = part.resize((max(1, round(part.width * k)), max(1, round(part.height * k))), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(part)
    f_label = font(17, True)
    for i, m in marks:
        r = [round((m[0] - crop[0]) * k) - 6, round((m[1] - crop[1]) * k) - 6,
             round((m[2] - crop[0]) * k) + 6, round((m[3] - crop[1]) * k) + 6]
        d.rounded_rectangle([r[0] - 2, r[1] - 2, r[2] + 2, r[3] + 2], radius=10, outline=HALO, width=7)
        d.rounded_rectangle(r, radius=8, outline=color, width=3)
        if numbered:
            cx, cy = max(15, r[0]), max(15, r[1])
            d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=color, outline=HALO, width=2)
            d.text((cx, cy), str(i), fill=HALO, font=f_label, anchor="mm")
    head = 40
    out = Image.new("RGB", (part.width + 2, part.height + head + 2), PANEL)
    ImageDraw.Draw(out).text((14, head // 2), label, fill=label_color, font=f_label, anchor="lm")
    out.paste(part, (1, head + 1))
    return out


def choose(was, now, crop):
    """Места без --mark: (код, места, сколько нашлось, сообщение отказа)."""
    w, h = now.size
    groups = find_changes(was, now)
    if crop:
        groups = [g for g in groups if overlaps(g, crop)]
    if not groups:
        return 3, [], 0, "отличий нет" + (" в вырезе" if crop else "") + ": проверьте, те ли кадры"
    whole = union(groups)
    local = NONLOCAL * w * h
    if crop or area(whole) <= local:
        return 0, (groups if len(groups) <= 2 else [whole]), len(groups), ""
    if len(groups) == 2 and all(area(g) <= local for g in groups):
        return 0, groups, 2, ""
    share = area(whole) / (w * h)
    return 4, [], len(groups), (f"изменение не местное: мест отличий — {len(groups)}, их рамка — {share:.0%} кадра "
                                f"(сдвинулась раскладка или кадры из разных сборок); задайте --mark по рамке "
                                f"изменённого элемента и, если нужно, --crop")


def rows_for(marks, crop, w, h):
    """Вырезы листа [(вырез, [(номер, место)])]: общий, когда места рядом и он не мельчит, иначе ряд на место."""
    numbered = list(enumerate(marks, 1))
    if crop:
        return [(tuple(crop), [(i, m) for i, m in numbered if overlaps(m, crop)])]
    joint = around(union(marks), w, h)
    if len(marks) == 1 or (area(union(marks)) <= NONLOCAL * w * h and zoom(joint) >= 1):
        return [(joint, numbered)]
    return [(around(m, w, h), [(i, m)]) for i, m in numbered]


def build(was_path, now_path, title, out=None, marks=None, crop=None, strict_font=True):
    """Лист «Было | Стало». Возвращает (код выхода, сведения): места, сколько нашлось, вырезы и их раскладку, размер
    листа, путь листа и сообщение отказа."""
    info = {"marks": [], "found": None, "rows": [], "size": None, "out": None, "font": None, "message": ""}
    font, info["font"] = fonts(strict_font)
    if font is None:
        info["message"] = "нет шрифта с кириллицей (DejaVu, Noto, Liberation или Arial): поставьте один из них"
        return 2, info
    try:
        was, now = Image.open(was_path), Image.open(now_path)
        was.load()
        now.load()
    except (OSError, ValueError) as e:
        info["message"] = f"кадр не читается: {e}"
        return 2, info
    marks = list(marks or [])
    if len(marks) > 2:
        info["message"] = "на листе одно-два места: остальные — отдельным листом"
        return 2, info
    if not marks:
        if was.size != now.size:
            info["message"] = ("кадры разного размера: снимите оба одним окном с одного места или задайте --mark по "
                               "рамке изменённого элемента (и, если нужно, --crop)")
            return 2, info
        code, marks, info["found"], info["message"] = choose(was, now, crop)
        if code:
            return code, info
    size = 26
    f_title = font(size, True)
    while f_title.getlength(title) > LINE and size > 20:
        size -= 2
        f_title = font(size, True)
    if f_title.getlength(title) > LINE:
        info["message"] = "строка сверху не помещается в ширину листа: сократите до «что изменилось и куда смотреть»"
        return 2, info
    w, h = now.size
    rows = rows_for(marks, crop, w, h)
    numbered = len(marks) > 1
    placed, y = [], GUTTER + size + 24
    for rcrop, rmarks in rows:
        p_was = panel(was, rcrop, rmarks, numbered, WAS_MARK, "Было", MUTED, font)
        p_now = panel(now, rcrop, rmarks, numbered, ACCENT, "Стало", ACCENT, font)
        if is_wide(rcrop):
            placed += [(p_was, ((SHEET_W - p_was.width) // 2, y)),
                       (p_now, ((SHEET_W - p_now.width) // 2, y + p_was.height + GAP))]
            y += p_was.height + GAP + p_now.height + GAP
        else:
            x0 = (SHEET_W - p_was.width - GAP - p_now.width) // 2
            placed += [(p_was, (x0, y)), (p_now, (x0 + p_was.width + GAP, y))]
            y += max(p_was.height, p_now.height) + GAP
        info["rows"].append((rcrop, "друг под другом" if is_wide(rcrop) else "рядом"))
    sheet = Image.new("RGB", (SHEET_W, y - GAP + GUTTER), BG)
    ImageDraw.Draw(sheet).text((GUTTER, GUTTER), title, fill=TEXT, font=f_title)
    for img, xy in placed:
        sheet.paste(img, xy)
    target = Path(out) if out else kbpaths.out("claude-design", "before-after") / f"{Path(now_path).stem}.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(target, optimize=True)
    info.update(marks=marks, size=sheet.size, out=str(target))
    return 0, info


def selftest():
    """Синтетические кадры вымышленной страницы записи: правка в одном месте, два места рядом и далеко, широкое место,
    отличия по всему кадру, отказы вызова."""
    ok = True

    def check(name, got, want=True):
        nonlocal ok
        good = got == want
        ok &= good
        print(f"{'OK  ' if good else 'FAIL'} {name}" + ("" if good else f": {got!r} (ожидалось {want!r})"))

    def page(size=(1280, 800), button=(60, 60, 64), extra=(), dark=False):
        img = Image.new("RGB", size, (20, 20, 24) if dark else (246, 244, 240))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, size[0], 80], fill=(226, 222, 214))
        d.rectangle([1080, 20, 1240, 60], fill=button)
        for i in range(6):
            d.rectangle([80, 160 + i * 70, 760, 190 + i * 70], fill=(200, 196, 188))
        for rect, color in extra:
            d.rectangle(rect, fill=color)
        return img

    badge = ((1000, 28, 1040, 52), (30, 110, 200))           # рядом с кнопкой
    footer = ((80, 700, 240, 740), (30, 110, 200))           # далеко от кнопки
    banner = ((40, 560, 1240, 620), (40, 90, 160))           # широкое место
    orange = (230, 80, 20)
    with tempfile.TemporaryDirectory(prefix="before-after-") as tmp:
        t = Path(tmp)

        def save(name, img):
            img.save(t / name)
            return t / name

        base = save("base.png", page())
        btn = save("button.png", page(button=orange))
        near = save("near.png", page(button=orange, extra=[badge]))
        far = save("far.png", page(button=orange, extra=[footer]))
        wide = save("wide.png", page(extra=[banner]))
        three = save("three.png", page(button=orange, extra=[footer, banner]))
        dark = save("dark.png", page(dark=True))
        tall = save("tall.png", page(size=(1280, 900), button=orange))
        bad = t / "not-a-frame.png"
        bad.write_text("не картинка", encoding="utf-8")
        title = "Кнопка «Записаться» в шапке стала заметнее: смотрите правый верхний угол"

        def run(now, was=base, **kw):
            return build(was, now, kw.pop("title", title), out=t / "sheet.png", strict_font=False, **kw)

        code, info = run(btn)
        m = info["marks"][0] if info["marks"] else (0, 0, 0, 0)
        check("правка в одном месте: лист собран, одно место, один ряд рядом",
              (code, len(info["marks"]), [r[1] for r in info["rows"]]), (0, 1, ["рядом"]))
        check("место накрывает кнопку", m[0] <= 1080 and m[1] <= 20 and m[2] >= 1240 and m[3] >= 60)
        check("место без лишнего: шире кнопки не больше чем на клетку сетки с каждой стороны",
              m[2] - m[0] <= 160 + 24 and m[3] - m[1] <= 40 + 24)
        check("лист шириной 1440 записан",
              (info["size"][0] if info["size"] else None, Path(info["out"] or t).is_file()), (1440, True))
        code, info = run(near)
        check("два места рядом: один вырез с двумя номерами", (code, len(info["marks"]), len(info["rows"])), (0, 2, 1))
        code, info = run(far)
        check("два места далеко: ряд на место", (code, len(info["marks"]), len(info["rows"])), (0, 2, 2))
        code, info = run(wide)
        check("широкое место: кадры друг под другом", (code, [r[1] for r in info["rows"]]), (0, ["друг под другом"]))
        code, info = run(three)
        check("три места по всему кадру: отказ «не местное», код 4", (code, info["found"]), (4, 3))
        code, info = run(dark)
        check("отличается весь кадр: код 4", code, 4)
        code, info = run(base)
        check("одинаковые кадры: отличий нет, код 3", code, 3)
        code, info = run(tall)
        check("разный размер без --mark: код 2", code, 2)
        code, info = run(tall, marks=[(1080, 20, 1240, 60)])
        check("разный размер с --mark: лист собран", (code, len(info["marks"])), (0, 1))
        code, info = run(three, marks=[(1080, 20, 1240, 60), (80, 700, 240, 740), (40, 560, 1240, 620)])
        check("три места в --mark: код 2", code, 2)
        code, info = run(btn, crop=(900, 0, 1280, 200))
        check("--crop: вырез из ключа", (code, [r[0] for r in info["rows"]]), (0, [(900, 0, 1280, 200)]))
        code, info = run(btn, title="что изменилось " * 30)
        check("строка длиннее листа: код 2", code, 2)
        code, info = run(btn, was=bad)
        check("кадр не читается: код 2", code, 2)
        check("рамка ключа x0,y0,x1,y1", box("10,20,30,40"), (10, 20, 30, 40))
        try:
            box("30,20,10,40")
            check("перевёрнутая рамка ключа — ошибка вызова", False)
        except argparse.ArgumentTypeError:
            check("перевёрнутая рамка ключа — ошибка вызова", True)
    font, name = fonts(strict=True)
    print(f"{'OK  ' if font else 'NOTE'} шрифт с кириллицей для листа: "
          f"{name or 'не найден — лист не соберётся (код 2)'}")
    print("selftest:", "OK" if ok else "FAIL")
    return 0 if ok else 1


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] in (["--selftest"], ["selftest"]):
        return selftest()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--was", required=True, help="кадр до правки (PNG)")
    ap.add_argument("--now", required=True, help="кадр после правки, снятый тем же окном с того же места")
    ap.add_argument("--title", required=True, help="одна строка сверху: что изменилось и куда смотреть")
    ap.add_argument("--out", help="файл листа; по умолчанию — $DDD_HOME/out/claude-design/before-after/")
    ap.add_argument("--mark", type=box, action="append", default=[], help="рамка изменённого элемента, x0,y0,x1,y1")
    ap.add_argument("--crop", type=box, help="вырез вместо найденного, x0,y0,x1,y1")
    ap.add_argument("--selftest", action="store_true", help="самопроверка на синтетических кадрах")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    code, info = build(a.was, a.now, a.title, a.out, a.mark, a.crop)
    if code:
        print(f"before_after: {info['message']}", file=sys.stderr)
        return code
    found = f" (нашлось {info['found']})" if info["found"] is not None else ""
    print(f"мест: {len(info['marks'])}{found}")
    for i, m in enumerate(info["marks"], 1):
        print(f"  {i}: {m[0]},{m[1]} – {m[2]},{m[3]} ({m[2] - m[0]}×{m[3] - m[1]} px)")
    for c, layout in info["rows"]:
        print(f"вырез: {c[0]},{c[1]} – {c[2]},{c[3]}, кадры {layout}")
    print(f"лист {info['size'][0]}×{info['size'][1]}: {info['out']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
