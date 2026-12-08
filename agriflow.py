import math
import os
import random
import cairo

W, H = 1280, 800
PI = math.pi

CREAM = (0.961, 0.922, 0.843)
CREAM_L = (0.992, 0.973, 0.925)
CREAM_D = (0.918, 0.862, 0.745)
GREEN = (0.247, 0.357, 0.227)
GREEN_L = (0.545, 0.647, 0.376)
BROWN = (0.435, 0.290, 0.180)
BROWN_L = (0.659, 0.482, 0.318)
GOLD = (0.851, 0.639, 0.255)
GOLD_L = (0.949, 0.827, 0.490)
TERRA = (0.776, 0.365, 0.231)
SKY = (0.886, 0.925, 0.878)

INK = (0.12, 0.10, 0.07)
MUTED = (0.45, 0.40, 0.33)
SKIN = (0.80, 0.58, 0.40)
SOIL = (0.847, 0.769, 0.482)
WHITE = (1.0, 1.0, 1.0)

STAGE_COL = [GREEN, BROWN_L, GOLD, TERRA]
STAGE_NAMES = ["Produksi", "Milling", "Packaging", "Distribusi"]

STAGE_INFO = {
    0: {
        "title": "Produksi",
        "subtitle": "Petani memanen padi dari sawah",
        "steps": [
            "Padi dipanen saat bulir menguning",
            "Gabah dikumpulkan dan diikat",
            "Diangkut ke penggilingan",
        ],
        "metric_label": "PRODUKSI PADI",
        "metric_value": "XX.XXX ton",
        "metric_unit": "per kecamatan",
        "bars": [0.35, 0.50, 0.45, 0.80, 0.65],
    },
}


def setc(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -PI / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, PI / 2)
    ctx.arc(x + r, y + h - r, r, PI / 2, PI)
    ctx.arc(x + r, y + r, r, PI, 3 * PI / 2)
    ctx.close_path()


def shadow_card(ctx, x, y, w, h, r, c):
    rrect(ctx, x, y + 5, w, h, r)
    setc(ctx, (0, 0, 0), 0.13)
    ctx.fill()
    rrect(ctx, x, y, w, h, r)
    setc(ctx, c)
    ctx.fill_preserve()
    setc(ctx, CREAM_D)
    ctx.set_line_width(1.2)
    ctx.stroke()


def text(ctx, s, x, y, size=14, color=INK, bold=False, align="l"):
    ctx.select_font_face(
        "Poppins",
        cairo.FONT_SLANT_NORMAL,
        cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL
    )
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)

    if align == "c":
        x = x - (ext.width / 2 + ext.x_bearing)
    elif align == "r":
        x = x - (ext.width + ext.x_bearing)

    setc(ctx, color)
    ctx.move_to(x, y)
    ctx.show_text(s)
    ctx.new_path()


def draw_rice_stalk(ctx, x, y, h=44, bend=6, rng=None):
    if rng is not None:
        bend += (rng.random() - 0.5) * 5

    ctx.save()
    ctx.translate(x, y)
    setc(ctx, GREEN)
    ctx.set_line_width(2)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0)
    ctx.curve_to(0, -h * 0.4, bend * 0.5, -h * 0.7, bend, -h)
    ctx.stroke()

    for i in range(6):
        t = 0.45 + i * 0.10
        side = 1 if i % 2 == 0 else -1

        ctx.save()
        ctx.translate(bend * t, -h * t)
        ctx.rotate(side * 0.5)
        ctx.translate(side * 3, 0)
        ctx.scale(1, 2.2)
        ctx.arc(0, 0, 2.6, 0, 2 * PI)
        setc(ctx, GOLD)
        ctx.fill()
        ctx.restore()

    ctx.restore()


def draw_field(ctx, x, y, w, h, rows=7, per_row=34, seed=7, start=0, stop=None):
    stop = rows if stop is None else stop
    spacing = w / per_row

    for r in range(start, stop):
        rng = random.Random(seed + r)
        sc = 0.7 + 0.15 * r
        yy = y + h * (r + 1) / rows
        off = (r % 2) * spacing / 2

        for i in range(per_row + 1):
            ctx.save()
            ctx.translate(x + off + i * spacing, yy)
            ctx.scale(sc, sc)
            draw_rice_stalk(ctx, 0, 0, 40, 6, rng)
            ctx.restore()


def draw_gear(ctx, x, y, r, teeth=8, color=BROWN, hole_color=CREAM_L):
    ctx.save()
    ctx.translate(x, y)
    setc(ctx, color)
    ctx.arc(0, 0, r * 0.75, 0, 2 * PI)
    ctx.fill()

    for i in range(teeth):
        ctx.save()
        ctx.rotate(2 * PI * i / teeth)
        ctx.rectangle(-r * 0.14, -r, r * 0.28, r * 0.3)
        ctx.fill()
        ctx.restore()

    setc(ctx, hole_color)
    ctx.arc(0, 0, r * 0.28, 0, 2 * PI)
    ctx.fill()
    ctx.restore()


def draw_grain_dots(ctx, x, y, n=8, spread=18, color=GOLD, seed=3):
    rng = random.Random(seed)
    setc(ctx, color)

    for _ in range(n):
        ctx.save()
        ctx.translate(
            x + rng.uniform(-spread, spread),
            y + rng.uniform(-spread, spread)
        )
        ctx.rotate(rng.uniform(0, PI))
        ctx.scale(1, 1.8)
        ctx.arc(0, 0, 2.2, 0, 2 * PI)
        ctx.fill()
        ctx.restore()


def draw_sheaf(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    for k in range(-2, 3):
        ctx.save()
        ctx.rotate(k * 0.16)
        draw_rice_stalk(ctx, 0, 0, 40, 0)
        ctx.restore()

    rrect(ctx, -9, -17, 18, 6, 3)
    setc(ctx, BROWN)
    ctx.fill()
    ctx.restore()


def draw_farmer(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    setc(ctx, BROWN)
    rrect(ctx, -13, -62, 10, 62, 4)
    ctx.fill()
    rrect(ctx, 3, -62, 10, 62, 4)
    ctx.fill()

    rrect(ctx, -21, -124, 42, 66, 14)
    setc(ctx, TERRA)
    ctx.fill()

    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    setc(ctx, SKIN)
    ctx.set_line_width(9)
    ctx.move_to(17, -110)
    ctx.line_to(38, -92)
    ctx.line_to(32, -72)
    ctx.stroke()

    setc(ctx, BROWN)
    ctx.set_line_width(4)
    ctx.move_to(32, -72)
    ctx.line_to(40, -60)
    ctx.stroke()

    setc(ctx, (0.55, 0.55, 0.55))
    ctx.set_line_width(3)
    ctx.arc(52, -58, 15, PI * 0.55, PI * 1.35)
    ctx.stroke()

    setc(ctx, SKIN)
    ctx.arc(0, -138, 14, 0, 2 * PI)
    ctx.fill()

    ctx.move_to(-32, -142)
    ctx.line_to(0, -180)
    ctx.line_to(32, -142)
    ctx.close_path()
    setc(ctx, GOLD_L)
    ctx.fill_preserve()
    setc(ctx, BROWN)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def draw_sky(ctx, x0, y0, w, h):
    sky = cairo.LinearGradient(0, y0, 0, y0 + 300)
    sky.add_color_stop_rgb(0, *SKY)
    sky.add_color_stop_rgb(1, 0.93, 0.93, 0.85)
    ctx.set_source(sky)
    ctx.rectangle(x0, y0, w, h)
    ctx.fill()


def draw_hills(ctx, x0, y0, w, h):
    for base, c1, c2, end, col, a in [
        (250, (200, 190), (420, 290), 210, GREEN_L, 0.55),
        (280, (250, 240), (500, 310), 250, GREEN, 0.45),
    ]:
        ctx.move_to(x0, y0 + base)
        ctx.curve_to(
            x0 + c1[0],
            y0 + c1[1],
            x0 + c2[0],
            y0 + c2[1],
            x0 + w,
            y0 + end
        )
        ctx.line_to(x0 + w, y0 + h)
        ctx.line_to(x0, y0 + h)
        ctx.close_path()
        setc(ctx, col, a)
        ctx.fill()


def draw_cloud(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, WHITE, 0.9)

    for cx, cy, r in [(0, 0, 18), (22, -8, 22), (46, 0, 16)]:
        ctx.arc(cx, cy, r, 0, 2 * PI)
        ctx.fill()

    rrect(ctx, -16, -2, 78, 18, 9)
    ctx.fill()
    ctx.restore()


def draw_sun(ctx, x, y, r=30):
    glow = cairo.RadialGradient(x, y, r * 0.5, x, y, r * 3.2)
    glow.add_color_stop_rgba(0, GOLD_L[0], GOLD_L[1], GOLD_L[2], 0.55)
    glow.add_color_stop_rgba(1, GOLD_L[0], GOLD_L[1], GOLD_L[2], 0.0)
    ctx.set_source(glow)
    ctx.arc(x, y, r * 3.2, 0, 2 * PI)
    ctx.fill()

    setc(ctx, GOLD_L)
    ctx.set_line_width(3)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    for i in range(12):
        a = 2 * PI * i / 12
        ctx.move_to(
            x + math.cos(a) * (r + 10),
            y + math.sin(a) * (r + 10)
        )
        ctx.line_to(
            x + math.cos(a) * (r + 24),
            y + math.sin(a) * (r + 24)
        )
        ctx.stroke()

    setc(ctx, GOLD)
    ctx.arc(x, y, r, 0, 2 * PI)
    ctx.fill()


def draw_leaf(ctx, x, y, s, color, vein=CREAM_L):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.5)
    setc(ctx, color)
    ctx.move_to(0, -s)
    ctx.curve_to(s * 0.9, -s * 0.3, s * 0.6, s * 0.8, 0, s)
    ctx.curve_to(-s * 0.6, s * 0.8, -s * 0.9, -s * 0.3, 0, -s)
    ctx.fill()

    setc(ctx, vein)
    ctx.set_line_width(1.6)
    ctx.move_to(0, -s * 0.6)
    ctx.line_to(0, s * 1.1)
    ctx.stroke()
    ctx.restore()


def draw_hexbox(ctx, x, y, r, color, line=CREAM_L):
    ctx.save()
    ctx.translate(x, y)

    for i in range(6):
        a = PI / 6 + i * PI / 3
        (ctx.move_to if i == 0 else ctx.line_to)(
            math.cos(a) * r,
            math.sin(a) * r
        )

    ctx.close_path()
    setc(ctx, color)
    ctx.fill()

    setc(ctx, line)
    ctx.set_line_width(1.6)
    ctx.move_to(0, 0)
    ctx.line_to(0, r)
    ctx.move_to(0, 0)
    ctx.line_to(-r * 0.87, -r * 0.5)
    ctx.move_to(0, 0)
    ctx.line_to(r * 0.87, -r * 0.5)
    ctx.stroke()
    ctx.restore()


def draw_truck_icon(ctx, x, y, s, color):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, color)
    ctx.rectangle(-15, -8, 18, 14)
    ctx.fill()
    ctx.rectangle(5, -3, 10, 9)
    ctx.fill()
    ctx.arc(-8, 8, 3.5, 0, 2 * PI)
    ctx.fill()
    ctx.arc(8, 8, 3.5, 0, 2 * PI)
    ctx.fill()
    ctx.restore()


def draw_stage_icon(ctx, idx, x, y, active):
    col = STAGE_COL[idx]
    fg = WHITE if active else col
    bg = col if active else CREAM_L

    if idx == 0:
        draw_leaf(ctx, x, y, 13, fg, bg)
    elif idx == 1:
        draw_gear(ctx, x, y, 14, 8, fg, bg)
    elif idx == 2:
        draw_hexbox(ctx, x, y, 14, fg, bg)
    else:
        draw_truck_icon(ctx, x, y, 1.1, fg)


def draw_header(ctx, active_nav=0):
    setc(ctx, GREEN)
    ctx.arc(64, 52, 22, 0, 2 * PI)
    ctx.fill()
    draw_leaf(ctx, 64, 52, 11, WHITE, GREEN)
    text(ctx, "AgriFlow", 96, 50, 24, INK, True)
    text(ctx, "Visualisasi rantai pasok beras     |     Kab. Jember", 96, 70, 11, MUTED)

    items = ["Beranda", "Tentang Data", "Panduan"]
    centers = [905, 1030, 1150]

    for i, (label, cx) in enumerate(zip(items, centers)):
        if i == active_nav:
            rrect(ctx, cx - 52, 36, 104, 32, 16)
            setc(ctx, GREEN)
            ctx.fill()
            text(ctx, label, cx, 57, 13, WHITE, True, "c")
        else:
            text(ctx, label, cx, 57, 13, MUTED, False, "c")


def draw_stepper(ctx, active):
    xs = [280, 507, 733, 960]
    cy = 660
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    for i in range(3):
        if i < active:
            setc(ctx, GREEN)
            ctx.set_dash([])
            ctx.set_line_width(3)
        else:
            setc(ctx, CREAM_D)
            ctx.set_dash([2, 8])
            ctx.set_line_width(3)

        ctx.move_to(xs[i] + 42, cy)
        ctx.line_to(xs[i + 1] - 42, cy)
        ctx.stroke()

    ctx.set_dash([])

    for i, x in enumerate(xs):
        col = STAGE_COL[i]
        is_active = i == active

        if is_active:
            setc(ctx, col, 0.25)
            ctx.arc(x, cy, 40, 0, 2 * PI)
            ctx.fill()

        ctx.arc(x, cy, 30, 0, 2 * PI)
        setc(ctx, col if is_active else CREAM_L)
        ctx.fill_preserve()
        setc(ctx, col)
        ctx.set_line_width(3)
        ctx.stroke()

        draw_stage_icon(ctx, i, x, cy, is_active)

        setc(ctx, INK)
        ctx.arc(x + 23, cy - 23, 9, 0, 2 * PI)
        ctx.fill()
        text(ctx, str(i + 1), x + 23, cy - 19, 11, WHITE, True, "c")
        text(
            ctx,
            STAGE_NAMES[i],
            x,
            cy + 56,
            13,
            INK if is_active else MUTED,
            is_active,
            "c"
        )

    text(ctx, "Klik bulatan untuk berpindah tahap", W / 2, 765, 11, MUTED, False, "c")


def draw_info_panel(ctx, idx):
    info = STAGE_INFO[idx]
    col = STAGE_COL[idx]
    px, py, pw, ph = 830, 100, 410, 470

    shadow_card(ctx, px, py, pw, ph, 24, CREAM_L)
    lx = px + 30

    rrect(ctx, lx, py + 28, 92, 22, 11)
    setc(ctx, col)
    ctx.fill()

    text(ctx, f"TAHAP {idx + 1} / 4", lx + 46, py + 43, 10, WHITE, True, "c")
    text(ctx, info["title"], lx, py + 96, 34, INK, True)
    text(ctx, info["subtitle"], lx, py + 122, 14, MUTED)

    setc(ctx, CREAM_D)
    ctx.set_line_width(1.2)
    ctx.move_to(lx, py + 140)
    ctx.line_to(px + pw - 30, py + 140)
    ctx.stroke()

    for i, s in enumerate(info["steps"]):
        yy = py + 176 + i * 34
        setc(ctx, CREAM_D)
        ctx.arc(lx + 10, yy - 5, 10, 0, 2 * PI)
        ctx.fill()
        text(ctx, str(i + 1), lx + 10, yy - 1, 11, INK, True, "c")
        text(ctx, s, lx + 32, yy, 14, INK)

    bx, by, bw, bh = lx, py + 272, 350, 100
    rrect(ctx, bx, by, bw, bh, 16)
    setc(ctx, (0.97, 0.94, 0.86))
    ctx.fill_preserve()
    setc(ctx, CREAM_D)
    ctx.stroke()

    text(ctx, info["metric_label"], bx + 20, by + 24, 10, MUTED, True)
    text(ctx, info["metric_value"], bx + 20, by + 62, 28, col, True)
    text(ctx, info["metric_unit"], bx + 20, by + 82, 11, MUTED)

    for i, v in enumerate(info["bars"]):
        bh_ = 8 + v * 44
        rrect(ctx, bx + 230 + i * 20, by + 84 - bh_, 11, bh_, 3)
        setc(ctx, col, 0.35 + 0.13 * i)
        ctx.fill()

    text(ctx, "* data contoh, akan diganti data BPS / Satu Data Jember", lx, py + 392, 10, MUTED)

    rrect(ctx, lx, py + 408, 190, 40, 20)
    setc(ctx, col)
    ctx.fill()
    ctx.move_to(lx + 26, py + 420)
    ctx.line_to(lx + 26, py + 436)
    ctx.line_to(lx + 40, py + 428)
    ctx.close_path()
    setc(ctx, WHITE)
    ctx.fill()
    text(ctx, "Putar animasi", lx + 52, py + 434, 14, WHITE, True)


def draw_scene_produksi(ctx, x0, y0, w, h):
    ctx.save()
    rrect(ctx, x0, y0, w, h, 24)
    ctx.clip()

    draw_sky(ctx, x0, y0, w, h)
    draw_sun(ctx, x0 + w * 0.72, y0 + 85, 28)
    draw_cloud(ctx, x0 + 60, y0 + 70, 1.0)
    draw_cloud(ctx, x0 + 330, y0 + 55, 0.8)
    draw_hills(ctx, x0, y0, w, h)

    setc(ctx, SOIL)
    ctx.rectangle(x0, y0 + 290, w, h - 290)
    ctx.fill()

    fx, fy, fw, fh = x0, y0 + 280, w, 190

    draw_field(ctx, fx, fy, fw, fh, rows=7, per_row=34, start=0, stop=5)
    draw_farmer(ctx, x0 + w * 0.45, y0 + 420, 1.0)
    draw_field(ctx, fx, fy, fw, fh, rows=7, per_row=34, start=5, stop=7)
    draw_sheaf(ctx, x0 + w * 0.64, y0 + 440, 1.0)
    draw_sheaf(ctx, x0 + w * 0.76, y0 + 425, 0.85)

    ctx.restore()

    rrect(ctx, x0, y0, w, h, 24)
    setc(ctx, CREAM_D)
    ctx.set_line_width(1.5)
    ctx.stroke()


SCENES = {0: draw_scene_produksi}


def render_stage(ctx, idx=0):
    setc(ctx, CREAM)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    draw_header(ctx)

    scene = SCENES.get(idx)

    if scene:
        scene(ctx, 40, 100, 760, 470)
    else:
        shadow_card(ctx, 40, 100, 760, 470, 24, CREAM_L)
        text(ctx, "Segera hadir", 420, 340, 24, MUTED, True, "c")

    if idx in STAGE_INFO:
        draw_info_panel(ctx, idx)

    draw_stepper(ctx, idx)


def export(idx=0, outdir="assets"):
    os.makedirs(outdir, exist_ok=True)
    name = f"{idx + 1:02d}_{STAGE_NAMES[idx].lower()}"

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    render_stage(ctx, idx)
    surf.write_to_png(os.path.join(outdir, name + ".png"))

    svg = cairo.SVGSurface(os.path.join(outdir, name + ".svg"), W, H)
    ctx = cairo.Context(svg)
    render_stage(ctx, idx)
    svg.finish()

    print("tersimpan:", os.path.join(outdir, name + ".png / .svg"))


def export_scene(idx=0, outdir="assets"):
    scene = SCENES.get(idx)

    if scene is None:
        return

    os.makedirs(outdir, exist_ok=True)
    w, h = 760, 470
    base = os.path.join(outdir, f"scene_{STAGE_NAMES[idx].lower()}")

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    scene(ctx, 0, 0, w, h)
    surf.write_to_png(base + ".png")

    svg = cairo.SVGSurface(os.path.join(outdir, f"scene_{STAGE_NAMES[idx].lower()}.svg"), w, h)
    scene(cairo.Context(svg), 0, 0, w, h)
    svg.finish()

    print("tersimpan:", base + ".png / .svg")


if __name__ == "__main__":
    export(0)
    export_scene(0)