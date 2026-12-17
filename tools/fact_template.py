"""Single-image "SEMICONDUCTOR FACTS" post (no numbering) in the account owner's own design.

Usage (from tools/):  OUT_DIR=./out python3 -I fact_template.py fact.json
fact.json keys: (no number is shown; num only seeds the background) num, line1 (cyan), line2 (white), line3 (purple), body, highlight,
  benefits[3] (2-line labels, '\n' separated), bottom[4] ([icon, label]), scene
  (euv|chip|wafer|mirror|bounce|whisker|float|wires|erase|lattice|infrared|yellow|die), scene_notes{...}, tagline (2 lines '\n'), file (output name)
"""
import sys, json, math, random
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from design_helpers import *

LINEC = (70, 100, 190)
PURPLE = (170, 120, 255)


def P(v):
    return int(v * S)


def fit(text, name, maxsize, maxw):
    size = maxsize
    while size > 20 and F(name, size).getlength(text) > maxw * S:
        size -= 2
    return F(name, size), size


def note(img, x, y, text, angle=0, size=30, color=CYAN, align="left"):
    """Handwriting-style annotation (italic), optionally rotated."""
    f = F("Inter-MediumItalic.otf", size)
    lines = text.split("\n")
    w = max(f.getlength(l) for l in lines) / S
    h = len(lines) * size * 1.25
    layer = Image.new("RGBA", (P(w + 20), P(h + 20)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, l in enumerate(lines):
        lx = 10 if align == "left" else (w - f.getlength(l) / S) / 2 + 10
        d.text((P(lx), P(10 + i * size * 1.25)), l, font=f, fill=color)
    if angle:
        layer = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(layer, (P(x), P(y)), layer)


def arrow(img, pts, color=WHITE, width=3):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.line([(P(a), P(b)) for a, b in pts], fill=color + (230,), width=P(width), joint="curve")
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    for s in (2.6, -2.6):
        d.line([(P(x1), P(y1)), (P(x1 - 16 * math.cos(a + s * 0.2 * 1)), P(y1 - 16 * math.sin(a + s * 0.2 * 1)))],
               fill=color + (230,), width=P(width))
    img.paste(layer, (0, 0), layer)


# ---------------- line icons ----------------
def icon(img, kind, cx, cy, r=26, color=MUTED, w=3):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    c = color + (255,)
    L = lambda *p: d.line([(P(p[i]), P(p[i + 1])) for i in range(0, len(p), 2)], fill=c, width=P(w), joint="curve")
    box = lambda x0, y0, x1, y1, rad=6: d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(rad), outline=c, width=P(w))
    if kind == "gauge":
        d.arc([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], 180, 360, fill=c, width=P(w))
        L(cx - r, cy, cx + r, cy)
        L(cx, cy, cx + r * 0.6, cy - r * 0.6)
    elif kind == "bolt":
        L(cx + 6, cy - r, cx - 12, cy + 4, cx + 2, cy + 4, cx - 8, cy + r)
    elif kind == "chip":
        box(cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6, 5)
        for k in (-0.3, 0.3):
            L(cx + k * r, cy - r * 0.6, cx + k * r, cy - r * 0.95)
            L(cx + k * r, cy + r * 0.6, cx + k * r, cy + r * 0.95)
            L(cx - r * 0.6, cy + k * r, cx - r * 0.95, cy + k * r)
            L(cx + r * 0.6, cy + k * r, cx + r * 0.95, cy + k * r)
    elif kind == "ai":
        box(cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6, 5)
        for k in (-0.3, 0.3):
            L(cx + k * r, cy - r * 0.6, cx + k * r, cy - r * 0.95)
            L(cx + k * r, cy + r * 0.6, cx + k * r, cy + r * 0.95)
            L(cx - r * 0.6, cy + k * r, cx - r * 0.95, cy + k * r)
            L(cx + r * 0.6, cy + k * r, cx + r * 0.95, cy + k * r)
        d.text((P(cx - 13), P(cy - 14)), "AI", font=F("Inter-ExtraBold.otf", 22), fill=c)
    elif kind == "phone":
        box(cx - r * 0.45, cy - r, cx + r * 0.45, cy + r, 7)
        L(cx - 5, cy + r - 8, cx + 5, cy + r - 8)
    elif kind == "server":
        for k in (-1, 0, 1):
            y = cy + k * r * 0.62
            box(cx - r, y - r * 0.24, cx + r, y + r * 0.24, 4)
            d.ellipse([P(cx + r * 0.55), P(y - 3), P(cx + r * 0.55 + 6), P(y + 3)], fill=c)
    elif kind == "laptop":
        box(cx - r * 0.8, cy - r * 0.7, cx + r * 0.8, cy + r * 0.3, 4)
        L(cx - r, cy + r * 0.62, cx + r, cy + r * 0.62)
    elif kind == "camera":
        box(cx - r, cy - r * 0.6, cx + r, cy + r * 0.7, 7)
        d.ellipse([P(cx - r * 0.4), P(cy - r * 0.3), P(cx + r * 0.4), P(cy + r * 0.5)], outline=c, width=P(w))
    elif kind == "battery":
        box(cx - r, cy - r * 0.45, cx + r * 0.85, cy + r * 0.45, 5)
        L(cx + r * 0.85 + 4, cy - 6, cx + r * 0.85 + 4, cy + 6)
        d.rectangle([P(cx - r + 6), P(cy - r * 0.25), P(cx - 2), P(cy + r * 0.25)], fill=c)
    elif kind == "gamepad":
        box(cx - r, cy - r * 0.5, cx + r, cy + r * 0.55, 14)
        L(cx - r * 0.5, cy - 8, cx - r * 0.5, cy + 8)
        L(cx - r * 0.5 - 8, cy, cx - r * 0.5 + 8, cy)
        d.ellipse([P(cx + r * 0.35), P(cy - 6), P(cx + r * 0.35 + 8), P(cy + 2)], fill=c)
    elif kind == "wave":
        pts = [(cx - r + i * 4, cy + math.sin(i * 0.9) * r * 0.5) for i in range(int(2 * r / 4) + 1)]
        d.line([(P(a), P(b)) for a, b in pts], fill=c, width=P(w), joint="curve")
    img.paste(layer, (0, 0), layer)


# ---------------- scenes (magnified circle + hero) ----------------
CIRC = (770, 915, 205)  # cx, cy, r


def circle_frame(img, content_fn):
    cx, cy, r = CIRC
    glow(img, cx, cy, r * 1.15, CYAN, 55)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    inner = Image.new("RGBA", img.size, (6, 10, 28, 255))
    content_fn(inner)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=255)
    layer.paste(inner, (0, 0), mask)
    img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img)
    for k, a in ((0, 255), (6, 120), (12, 50)):
        d.ellipse([P(cx - r - k), P(cy - r - k), P(cx + r + k), P(cy + r + k)], outline=CYAN + (a,), width=P(3))


def cone(img, x, y, to_side=-1):
    cx, cy, r = CIRC
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.polygon([(P(x), P(y)), (P(cx - r * 0.8), P(cy - r * 0.62)), (P(cx - r * 0.8), P(cy + r * 0.62))],
              fill=CYAN + (28,))
    d.line([(P(x), P(y)), (P(cx - r * 0.8), P(cy - r * 0.62))], fill=CYAN + (170,), width=P(2))
    d.line([(P(x), P(y)), (P(cx - r * 0.8), P(cy + r * 0.62))], fill=CYAN + (170,), width=P(2))
    img.paste(layer, (0, 0), layer)



def callouts(img, notes, caption, flash, scale):
    cx, cy, r = CIRC
    fact_dark_scale = bool(notes.get("scale_bg"))
    rrect(img, (700, 585, 1024, 695), 14, fill=(10, 16, 40), alpha=240, outline=(60, 80, 140), width=2)
    d = ImageDraw.Draw(img)
    text_block(d, 720, 597, notes.get("caption", caption), F("Inter-SemiBold.otf", 24), WHITE, 285, 33)
    if flash or notes.get("flash"):
        note(img, 318, 1082, notes.get("flash", flash), 0, 26, CYAN, "left")
    if (notes["scale"] if "scale" in notes else scale):
        y0, x0, x1 = cy + 138, cx - 80, cx + 80
        if fact_dark_scale:
            rrect(img, (x0 - 14, y0 - 16, x1 + 14, y0 + 44), 10, fill=(6, 10, 28), alpha=225)
        d = ImageDraw.Draw(img)
        for xx in (x0, x1):
            d.line([(P(xx), P(y0 - 7)), (P(xx), P(y0 + 7))], fill=WHITE, width=P(3))
        d.line([(P(x0), P(y0)), (P(x1), P(y0))], fill=WHITE, width=P(3))
        t = notes.get("scale", scale)
        f = F("Inter-SemiBold.otf", 22)
        d.text((P(cx) - f.getlength(t) / 2, P(y0 + 12)), t, font=f, fill=WHITE)

def scene_euv(img, notes):
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 40, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        # dark grid backdrop
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        # laser beam (violet) from the left into the plasma
        beam = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        bd = ImageDraw.Draw(beam)
        bd.polygon([(P(cx - r), P(cy - 26)), (P(cx - 30), P(cy - 6)), (P(cx - 30), P(cy + 6)), (P(cx - r), P(cy + 26))],
                   fill=VIOLET + (150,))
        beam = beam.filter(ImageFilter.GaussianBlur(P(5)))
        inner.alpha_composite(beam)
        bd2 = ImageDraw.Draw(inner)
        bd2.line([(P(cx - r), P(cy)), (P(cx - 30), P(cy))], fill=(225, 205, 255, 255), width=P(4))
        # flattened "pancake" droplet
        bd2.ellipse([P(cx - 24), P(cy - 58), P(cx - 2), P(cy + 58)], fill=(190, 205, 235, 255),
                    outline=(255, 255, 255, 255), width=P(2))
        # plasma burst
        burst = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        b = ImageDraw.Draw(burst)
        rnd = random.Random(5)
        for i in range(34):
            a = i / 34 * math.tau
            ln = rnd.randint(70, 150)
            b.line([(P(cx + 14), P(cy)), (P(cx + 14 + math.cos(a) * ln), P(cy + math.sin(a) * ln))],
                   fill=(130, 235, 255, rnd.randint(150, 230)), width=P(rnd.choice([2, 3, 4])))
        burst = burst.filter(ImageFilter.GaussianBlur(P(1.5)))
        inner.alpha_composite(burst)
        glow_layer = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow_layer)
        for rr, col, al in ((95, VIOLET, 120), (62, CYAN, 190), (34, (255, 255, 255), 255)):
            gd.ellipse([P(cx + 14 - rr), P(cy - rr), P(cx + 14 + rr), P(cy + rr)], fill=col + (al,))
        glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(P(22)))
        inner.alpha_composite(glow_layer)
        # outgoing EUV light to the right
        lg = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(lg)
        ld.polygon([(P(cx + 60), P(cy - 12)), (P(cx + r), P(cy - 70)), (P(cx + r), P(cy + 70)), (P(cx + 60), P(cy + 12))],
                   fill=CYAN + (55,))
        lg = lg.filter(ImageFilter.GaussianBlur(P(6)))
        inner.alpha_composite(lg)

    circle_frame(img, content)
    d = ImageDraw.Draw(img)
    # hero: molten tin droplet with motion trail
    for k, (dy, rad, al) in enumerate(((-120, 9, 80), (-78, 13, 130), (-38, 18, 190))):
        glow(img, hx, hy + dy, 24, CYAN, al // 4)
        d.ellipse([P(hx - rad), P(hy + dy - rad), P(hx + rad), P(hy + dy + rad)], fill=(175, 190, 215, al))
    glow(img, hx, hy, 70, CYAN, 90)
    d = ImageDraw.Draw(img)
    d.ellipse([P(hx - 30), P(hy - 30), P(hx + 30), P(hy + 30)], fill=(190, 204, 228, 255), outline=WHITE, width=P(2))
    d.ellipse([P(hx - 18), P(hy - 20), P(hx - 4), P(hy - 8)], fill=(255, 255, 255, 230))
    note(img, 62, 1000, notes.get("hero", "A tiny droplet\nof molten tin"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 975), (232, 945)], WHITE, 3)
    callouts(img, notes, "A laser pulse flattens the drop. A second one vaporizes it into plasma.", "A flash of light every\n20 millionths of a second", "13.5 nm light")


def scene_chip(img, notes):
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        rnd = random.Random(9)
        for gx in range(-9, 10):
            for gy in range(-9, 10):
                x, y = cx + gx * 34, cy + gy * 34
                col = rnd.choice([CYAN, VIOLET, (90, 120, 230)])
                h = rnd.randint(8, 22)
                d.rounded_rectangle([P(x - 9), P(y - 9), P(x + 9), P(y + 9)], radius=P(3),
                                    fill=col[:3] + (rnd.randint(70, 170),), outline=col + (230,), width=P(1))
        glow_layer = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ImageDraw.Draw(glow_layer).ellipse([P(cx - 90), P(cy - 90), P(cx + 90), P(cy + 90)], fill=CYAN + (110,))
        inner.alpha_composite(glow_layer.filter(ImageFilter.GaussianBlur(P(40))))

    circle_frame(img, content)
    glow(img, hx, hy, 90, CYAN, 70)
    d = ImageDraw.Draw(img)
    rrect(img, (hx - 46, hy - 46, hx + 46, hy + 46), 10, fill=(24, 30, 60), alpha=255, outline=CYAN + (255,), width=3)
    rrect(img, (hx - 26, hy - 26, hx + 26, hy + 26), 6, fill=(40, 50, 100), alpha=255, outline=VIOLET + (255,), width=2)
    d = ImageDraw.Draw(img)
    for i in range(-3, 4):
        for s in (-1, 1):
            d.line([(P(hx + i * 12), P(hy + s * 46)), (P(hx + i * 12), P(hy + s * 60))], fill=CYAN, width=P(3))
            d.line([(P(hx + s * 46), P(hy + i * 12)), (P(hx + s * 60), P(hy + i * 12))], fill=CYAN, width=P(3))
    note(img, 62, 1000, notes.get("hero", "A real chip is\nthis small"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 975), (232, 965)], WHITE, 3)
    callouts(img, notes, "A microscopic view of the tiny switches inside the chip.", "Billions working together\nevery second", "for scale")


def scene_wafer(img, notes):
    cx, cy, r = CIRC

    def content(inner):
        d = ImageDraw.Draw(inner)
        wr = r * 0.92
        d.ellipse([P(cx - wr), P(cy - wr), P(cx + wr), P(cy + wr)], fill=(110, 125, 165, 255), outline=(220, 230, 255, 255), width=P(4))
        step = 46
        if notes.get("single"):  # one huge square = wafer-scale chip
            sq = wr * 0.68
            d.rectangle([P(cx - sq), P(cy - sq), P(cx + sq), P(cy + sq)], fill=(70, 95, 200, 255), outline=(150, 190, 255, 255), width=P(3))
            for k in range(-5, 6):
                d.line([(P(cx + k * sq / 5.5), P(cy - sq)), (P(cx + k * sq / 5.5), P(cy + sq))], fill=(110, 150, 240, 120), width=P(1))
                d.line([(P(cx - sq), P(cy + k * sq / 5.5)), (P(cx + sq), P(cy + k * sq / 5.5))], fill=(110, 150, 240, 120), width=P(1))
        for gx in (() if notes.get("single") else range(-8, 9)):
            for gy in range(-8, 9):
                x, y = cx + gx * step, cy + gy * step
                if math.hypot(x - cx, y - cy) < wr - 30:
                    d.rectangle([P(x - 19), P(y - 19), P(x + 19), P(y + 19)], fill=(70, 95, 200, 255), outline=(150, 190, 255, 255), width=P(1))
        g = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse([P(cx - 150), P(cy - 170), P(cx + 30), P(cy + 10)], fill=(255, 255, 255, 70))
        inner.alpha_composite(g.filter(ImageFilter.GaussianBlur(P(30))))

    circle_frame(img, content)
    callouts(img, notes, "A silicon wafer is cut into hundreds of chips.", "", "")
    note(img, 100, 930, notes.get("hero", "Each square is\none chip"), -4, 30, WHITE, "center")
    arrow(img, notes.get("arrow", [(250, 940), (400, 885), (622, 872)]), WHITE, 3)


def scene_mirror(img, notes):
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 40, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        # glossy mirror surface below a near-perfect flat line, with one tiny bump
        sy = cy + 40
        surf = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(surf)
        pts = [(P(cx - r), P(sy))]
        for xx in range(-int(r), int(r) + 1, 2):
            bump = 14 * math.exp(-(xx / 14.0) ** 2)
            pts.append((P(cx + xx), P(sy - bump)))
        pts += [(P(cx + r), P(sy)), (P(cx + r), P(cy + r)), (P(cx - r), P(cy + r))]
        sd.polygon(pts, fill=(60, 90, 170, 255))
        surf = surf.filter(ImageFilter.GaussianBlur(P(0.6)))
        inner.alpha_composite(surf)
        d2 = ImageDraw.Draw(inner)
        line = [(P(cx + xx), P(sy - 14 * math.exp(-(xx / 14.0) ** 2))) for xx in range(-int(r), int(r) + 1, 2)]
        d2.line(line, fill=CYAN + (255,), width=P(3))
        # bump height marker
        d2.line([(P(cx + 60), P(sy - 14)), (P(cx + 60), P(sy))], fill=WHITE + (255,), width=P(2))
        for yy in (sy - 14, sy):
            d2.line([(P(cx + 52), P(yy)), (P(cx + 68), P(yy))], fill=WHITE + (255,), width=P(2))
        d2.line([(P(cx + 14), P(sy - 14)), (P(cx + 60), P(sy - 14))], fill=(255, 255, 255, 120), width=P(1))
        f = F("Inter-Bold.otf", 24)
        d2.text((P(cx + 76), P(sy - 40)), "0.1 mm", font=f, fill=WHITE)
        d2.text((P(cx - 125), P(cy - 125)), "Mirror enlarged\nto the size\nof Germany", font=F("Inter-SemiBold.otf", 24), fill=(200, 215, 245), spacing=P(6))
        glow_layer = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow_layer)
        gd.ellipse([P(cx - 60), P(sy - 40), P(cx + 60), P(sy + 20)], fill=CYAN + (60,))
        glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(P(18)))
        inner.alpha_composite(glow_layer)

    circle_frame(img, content)
    d = ImageDraw.Draw(img)
    # hero: round EUV mirror disc
    glow(img, hx, hy, 80, CYAN, 90)
    d = ImageDraw.Draw(img)
    d.ellipse([P(hx - 44), P(hy - 44), P(hx + 44), P(hy + 44)], fill=(150, 175, 225, 255), outline=WHITE, width=P(2))
    d.ellipse([P(hx - 30), P(hy - 34), P(hx - 6), P(hy - 12)], fill=(255, 255, 255, 215))
    d.ellipse([P(hx - 44), P(hy - 44), P(hx + 44), P(hy + 44)], outline=CYAN, width=P(3))
    note(img, 62, 1000, notes.get("hero", "An EUV mirror\nin a chip tool"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 985), (232, 955)], WHITE, 3)
    callouts(img, notes, "Smoothest mirrors ever made, built by ZEISS for ASML EUV machines.", notes.get("flash", ""), notes.get("scale", ""))


def scene_bounce(img, notes):
    """Light bouncing off a row of mirrors, fading at each bounce (EUV optics loss)."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)
    pcts = notes.get("pcts", ["100%", "70%", "49%", "34%", "...", "2%"])

    def content(inner):
        d = ImageDraw.Draw(inner)
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        n = len(pcts)
        xs = [cx - 125 + i * (250 / (n - 1)) for i in range(n)]
        ys = [cy - 70 if i % 2 == 0 else cy + 70 for i in range(n)]
        layer = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for i in range(n - 1):
            a = int(255 * (0.7 ** i)) if i < n - 2 else 40
            ld.line([(P(xs[i]), P(ys[i])), (P(xs[i + 1]), P(ys[i + 1]))], fill=CYAN + (max(a, 40),),
                    width=P(max(9 * (0.8 ** i), 2.5)))
        inner.alpha_composite(layer.filter(ImageFilter.GaussianBlur(P(1.2))))
        d = ImageDraw.Draw(inner)
        f = F("Inter-Bold.otf", 22)
        for i in range(n):
            if i not in (0,):
                d.rounded_rectangle([P(xs[i] - 17), P(ys[i] + (6 if i % 2 == 0 else -14)),
                                     P(xs[i] + 17), P(ys[i] + (14 if i % 2 == 0 else -6))], radius=P(3),
                                    fill=(150, 175, 225, 255))
            ty = ys[i] - 42 if i % 2 == 0 else ys[i] + 22
            tw = f.getlength(pcts[i]) / S
            d.text((P(xs[i] - tw / 2), P(ty)), pcts[i], font=f, fill=WHITE if i < n - 1 else CYAN)

    circle_frame(img, content)
    glow(img, hx, hy, 80, CYAN, 90)
    d = ImageDraw.Draw(img)
    d.ellipse([P(hx - 44), P(hy - 44), P(hx + 44), P(hy + 44)], fill=(150, 175, 225, 255), outline=WHITE, width=P(2))
    d.ellipse([P(hx - 30), P(hy - 34), P(hx - 6), P(hy - 12)], fill=(255, 255, 255, 215))
    d.ellipse([P(hx - 44), P(hy - 44), P(hx + 44), P(hy + 44)], outline=CYAN, width=P(3))
    note(img, 62, 1000, notes.get("hero", "One EUV mirror\nof about a dozen"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 985), (232, 955)], WHITE, 3)
    callouts(img, notes, "Each mirror absorbs about 30% of the light. The losses add up.", "", "")


def scene_whisker(img, notes):
    """Tin whisker growing from one plated lead until it touches its neighbour."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        # two tin-plated terminals
        for x0, x1 in ((cx - r, cx - 105), (cx + 105, cx + r)):
            d.rectangle([P(x0), P(cy - 100), P(x1), P(cy + 100)], fill=(120, 138, 175, 255),
                        outline=(220, 230, 255, 255), width=P(3))
        # short stubs sprouting from both faces
        rnd = random.Random(11)
        for side, x in ((1, cx - 105), (-1, cx + 105)):
            for yy in (-78, -44, 38, 72):
                ln = rnd.randint(18, 55)
                d.line([(P(x), P(cy + yy)), (P(x + side * ln * 0.55), P(cy + yy + rnd.randint(-16, 16))),
                        (P(x + side * ln), P(cy + yy + rnd.randint(-22, 22)))],
                       fill=(205, 218, 245, 255), width=P(3), joint="curve")
        spark = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(spark)
        sx, sy = cx + 105, cy - 4
        for rr, col, al in ((48, VIOLET, 150), (24, CYAN, 220), (10, (255, 255, 255), 255)):
            sd.ellipse([P(sx - rr), P(sy - rr), P(sx + rr), P(sy + rr)], fill=col + (al,))
        inner.alpha_composite(spark.filter(ImageFilter.GaussianBlur(P(9))))
        # the long whisker that bridges the gap
        d2 = ImageDraw.Draw(inner)
        d2.line([(P(cx - 105), P(cy + 8)), (P(cx - 52), P(cy - 6)), (P(cx - 8), P(cy + 14)),
                 (P(cx + 46), P(cy - 14)), (P(sx), P(sy))], fill=(255, 255, 255, 255), width=P(5), joint="curve")

    circle_frame(img, content)
    # hero: chip package with metal leads and a few hairs
    glow(img, hx, hy, 90, CYAN, 70)
    d = ImageDraw.Draw(img)
    for i in range(-2, 3):
        for s in (-1, 1):
            d.line([(P(hx + s * 38), P(hy + i * 18)), (P(hx + s * 66), P(hy + i * 18))], fill=(200, 212, 240), width=P(6))
    rrect(img, (hx - 40, hy - 52, hx + 40, hy + 52), 8, fill=(24, 30, 60), alpha=255, outline=CYAN + (255,), width=3)
    d = ImageDraw.Draw(img)
    d.ellipse([P(hx - 28), P(hy - 40), P(hx - 18), P(hy - 30)], fill=VIOLET)
    for x0, y0, x1, y1 in ((hx + 56, hy - 18, hx + 61, hy), (hx - 58, hy + 18, hx - 50, hy + 36),
                           (hx + 62, hy + 18, hx + 76, hy + 7), (hx - 62, hy - 36, hx - 72, hy - 52)):
        d.line([(P(x0), P(y0)), (P(x1), P(y1))], fill=WHITE, width=P(2))
    note(img, 62, 1000, notes.get("hero", "Tin-plated\nchip leads"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (200, 985), (205, 955)], WHITE, 3)
    callouts(img, notes, "A conductive tin whisker bridges two terminals.", "", "")


def scene_float(img, notes):
    """A solid silicon chunk floating on its own melt, mostly submerged."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        sy = cy - 22  # melt surface
        # solid chunk: only about a tenth of it stands above the surface
        chunk = [(cx - 76, sy - 4), (cx - 40, sy - 17), (cx + 34, sy - 15), (cx + 80, sy - 2),
                 (cx + 66, sy + 76), (cx + 8, sy + 100), (cx - 62, sy + 70)]
        d.polygon([(P(a), P(b)) for a, b in chunk], fill=(175, 190, 218, 255))
        # translucent melt over the submerged part
        melt = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        md = ImageDraw.Draw(melt)
        md.rectangle([P(cx - r), P(sy), P(cx + r), P(cy + r)], fill=(105, 75, 215, 150))
        inner.alpha_composite(melt)
        g_layer = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ImageDraw.Draw(g_layer).ellipse([P(cx - 170), P(sy - 26), P(cx + 170), P(sy + 30)], fill=CYAN + (60,))
        inner.alpha_composite(g_layer.filter(ImageFilter.GaussianBlur(P(18))))
        d = ImageDraw.Draw(inner)
        d.line([(P(a), P(b)) for a, b in chunk + chunk[:1]], fill=(255, 255, 255, 255), width=P(3), joint="curve")
        for a, b in (((cx - 40, sy - 17), (cx - 12, sy + 36)), ((cx + 34, sy - 15), (cx - 12, sy + 36)),
                     ((cx - 12, sy + 36), (cx + 8, sy + 100))):
            d.line([(P(a[0]), P(a[1])), (P(b[0]), P(b[1]))], fill=(235, 242, 255, 170), width=P(2))
        # surface line, broken where the chunk pokes through
        for x0, x1 in ((cx - r, cx - 75), (cx + 78, cx + r)):
            d.line([(P(x0), P(sy)), (P(x1), P(sy))], fill=CYAN + (255,), width=P(4))
        f = F("Inter-SemiBold.otf", 23)
        for t, yy, col in ((notes.get("top", "Solid: about 2.3 g/cm\u00b3"), sy - 92, WHITE),
                           (notes.get("low", "Melt: about 2.5 g/cm\u00b3"), sy + 130, CYAN)):
            tw = f.getlength(t) / S
            d.text((P(cx - tw / 2), P(yy)), t, font=f, fill=col)

    circle_frame(img, content)
    # hero: a faceted piece of solid silicon
    glow(img, hx, hy, 90, CYAN, 80)
    d = ImageDraw.Draw(img)
    rock = [(hx - 50, hy - 8), (hx - 22, hy - 44), (hx + 28, hy - 38), (hx + 52, hy + 2),
            (hx + 30, hy + 40), (hx - 26, hy + 44)]
    d.polygon([(P(a), P(b)) for a, b in rock], fill=(120, 138, 175))
    d.polygon([(P(a), P(b)) for a, b in (rock[0], rock[1], rock[2], (hx - 2, hy - 2))], fill=(180, 195, 228))
    d.line([(P(a), P(b)) for a, b in rock + rock[:1]], fill=WHITE, width=P(2), joint="curve")
    for k in (0, 2, 3, 5):
        d.line([(P(hx - 2), P(hy - 2)), (P(rock[k][0]), P(rock[k][1]))], fill=(225, 235, 255), width=P(1.5))
    note(img, 62, 1000, notes.get("hero", "A chunk of\nsolid silicon"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 985), (232, 955)], WHITE, 3)
    callouts(img, notes, "Solid silicon floats on its own melt.", "", "")


def scene_wires(img, notes):
    """Cross-section of a chip: transistors at the bottom, metal wiring layers stacked above."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        base = cy + 92
        # silicon with a row of tiny transistors
        d.rectangle([P(cx - r), P(base), P(cx + r), P(cy + r)], fill=(55, 68, 112, 255))
        d.line([(P(cx - r), P(base)), (P(cx + r), P(base))], fill=(220, 230, 255, 255), width=P(2))
        for x in range(cx - 176, cx + 177, 32):
            d.rounded_rectangle([P(x - 8), P(base - 13), P(x + 8), P(base + 3)], radius=P(3), fill=CYAN + (255,))
        # wiring layers, thin and dense near the bottom, wide and sparse at the top
        layers = ((base - 30, 8, 24), (base - 50, 9, 30), (base - 73, 11, 40), (base - 100, 14, 54),
                  (base - 133, 18, 76), (base - 175, 26, 112))
        rnd = random.Random(21)
        below = base - 13
        for i, (y, h, step) in enumerate(layers):
            col = (190, 130, 255) if i % 2 else (110, 200, 255)
            xs = list(range(cx - 224 + (i * 11) % step, cx + 224, step))
            for x in xs:  # vias down to the layer below
                d.rectangle([P(x - 2), P(y), P(x + 2), P(below)], fill=(205, 218, 245, 190))
            if i % 2:  # long wires seen from the side
                x = cx - r
                while x < cx + r:
                    ln = rnd.randint(step, step * 3)
                    d.rounded_rectangle([P(x), P(y - h / 2), P(x + ln - 10), P(y + h / 2)], radius=P(3), fill=col + (255,))
                    x += ln
            else:  # wires seen end-on
                for x in xs:
                    w = step * 0.32
                    d.rounded_rectangle([P(x - w), P(y - h / 2), P(x + w), P(y + h / 2)], radius=P(3), fill=col + (255,))
            below = y
        f = F("Inter-SemiBold.otf", 23)
        for t, yy, col in ((notes.get("top", "Wiring layers"), cy - 142, WHITE),
                           (notes.get("low", "Transistors"), base + 18, CYAN)):
            tw = f.getlength(t) / S
            d.text((P(cx - tw / 2), P(yy)), t, font=f, fill=col)

    circle_frame(img, content)
    glow(img, hx, hy, 90, CYAN, 70)
    d = ImageDraw.Draw(img)
    rrect(img, (hx - 46, hy - 46, hx + 46, hy + 46), 10, fill=(24, 30, 60), alpha=255, outline=CYAN + (255,), width=3)
    rrect(img, (hx - 26, hy - 26, hx + 26, hy + 26), 6, fill=(40, 50, 100), alpha=255, outline=VIOLET + (255,), width=2)
    d = ImageDraw.Draw(img)
    for i in range(-3, 4):
        for s in (-1, 1):
            d.line([(P(hx + i * 12), P(hy + s * 46)), (P(hx + i * 12), P(hy + s * 60))], fill=CYAN, width=P(3))
            d.line([(P(hx + s * 46), P(hy + i * 12)), (P(hx + s * 60), P(hy + i * 12))], fill=CYAN, width=P(3))
    note(img, 62, 1000, notes.get("hero", "A chip the size\nof a fingernail"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 975), (232, 965)], WHITE, 3)
    callouts(img, notes, "Simplified side view: layers of wires over transistors.", "", "")


def scene_erase(img, notes):
    """One bit as a double well: resetting pushes the state into the 0 well and releases heat."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        base = cy + 62
        # double-well energy curve: two valleys with a barrier between them
        wy = lambda xx: base - 78 * ((xx / 98.0) ** 2 - 1) ** 2
        pts = [(cx + xx, wy(xx)) for xx in range(-160, 161, 2)]
        d.line([(P(a), P(b)) for a, b in pts], fill=(205, 218, 245, 255), width=P(5), joint="curve")
        for x, filled in ((cx + 98, False), (cx - 98, True)):
            y = base - 21
            if filled:
                halo = Image.new("RGBA", inner.size, (0, 0, 0, 0))
                ImageDraw.Draw(halo).ellipse([P(x - 38), P(y - 38), P(x + 38), P(y + 38)], fill=CYAN + (170,))
                inner.alpha_composite(halo.filter(ImageFilter.GaussianBlur(P(14))))
                d = ImageDraw.Draw(inner)
            d.ellipse([P(x - 18), P(y - 18), P(x + 18), P(y + 18)],
                      fill=CYAN + (255,) if filled else (14, 20, 46, 255),
                      outline=(255, 255, 255, 255) if filled else VIOLET + (255,), width=P(3))
        # dashed hop from the 1 well over the barrier into the 0 well
        arc = [(cx + 98 - 196 * t, base - 46 - 62 * math.sin(math.pi * t)) for t in (i / 40 for i in range(41))]
        for i in range(0, 39, 4):
            d.line([(P(a), P(b)) for a, b in arc[i:i + 3]], fill=WHITE + (255,), width=P(3))
        (x0, y0), (x1, y1) = arc[-3], arc[-1]
        a = math.atan2(y1 - y0, x1 - x0)
        d.polygon([(P(x1 + 6 * math.cos(a)), P(y1 + 6 * math.sin(a))),
                   (P(x1 - 12 * math.cos(a - 0.55)), P(y1 - 12 * math.sin(a - 0.55))),
                   (P(x1 - 12 * math.cos(a + 0.55)), P(y1 - 12 * math.sin(a + 0.55)))], fill=WHITE + (255,))
        # wavy heat lines leaving the bit
        for k in (-34, 0, 34):
            wave = [(cx + k + 7 * math.sin(i * 0.42), cy - 66 - i * 2) for i in range(31)]
            d.line([(P(a), P(b)) for a, b in wave], fill=VIOLET + (255,), width=P(4), joint="curve")
        f = F("Inter-SemiBold.otf", 23)
        for t, x, yy, col in ((notes.get("top", "Heat out"), cx, cy - 164, WHITE),
                              (notes.get("left", "State 0"), cx - 98, base + 24, CYAN),
                              (notes.get("right", "State 1"), cx + 98, base + 24, VIOLET),
                              (notes.get("low", "One-bit memory"), cx, base + 74, (200, 215, 245))):
            tw = f.getlength(t) / S
            d.text((P(x - tw / 2), P(yy)), t, font=f, fill=col)

    circle_frame(img, content)
    # hero: a single memory cell holding one bit
    glow(img, hx, hy, 90, CYAN, 70)
    d = ImageDraw.Draw(img)
    rrect(img, (hx - 48, hy - 48, hx + 48, hy + 48), 12, fill=(24, 30, 60), alpha=255, outline=CYAN + (255,), width=3)
    d = ImageDraw.Draw(img)
    f = F("Inter-ExtraBold.otf", 58)
    d.text((P(hx) - f.getlength("1") / 2, P(hy - 36)), "1", font=f, fill=WHITE)
    note(img, 62, 1000, notes.get("hero", "One bit of\ninformation"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 975), (232, 965)], WHITE, 3)
    callouts(img, notes, "Reset a bit: whether it held 0 or 1, it ends up as 0.", "", "")


def scene_lattice(img, notes):
    """Silicon lattice with bonded atoms and a single free electron."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        pos = [(cx + i * 62, cy - 12 + j * 62) for i in range(-4, 5) for j in range(-4, 5)]
        for x, y in pos:
            for dx, dy in ((62, 0), (0, 62)):
                d.line([(P(x), P(y)), (P(x + dx), P(y + dy))], fill=(70, 95, 175, 255), width=P(4))
        alt = notes.get("alt")  # compound crystal: two alternating atom types, e.g. ("Si", "C")
        for x, y in pos:
            d.ellipse([P(x - 13), P(y - 13), P(x + 13), P(y + 13)], fill=(40, 52, 105, 255),
                      outline=(170, 190, 235, 255), width=P(3))
        if alt:
            af = F("Inter-Bold.otf", 18)
            for x, y in pos:
                k = ((x - cx) // 62 + (y - cy + 12) // 62) % 2
                col = VIOLET if k else CYAN
                d.ellipse([P(x - 19), P(y - 19), P(x + 19), P(y + 19)], fill=(14, 20, 46, 255), outline=col + (255,), width=P(3))
                d.text((P(x) - af.getlength(alt[k]) / 2, P(y - 11)), alt[k], font=af, fill=WHITE)
        ex, ey = cx + 31, cy - 43
        heat = notes.get("heat")  # heat ripples instead of a free electron
        halo = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse([P(ex - 36), P(ey - 36), P(ex + 36), P(ey + 36)], fill=CYAN + (0 if heat or alt else 200,))
        inner.alpha_composite(halo.filter(ImageFilter.GaussianBlur(P(13))))
        d = ImageDraw.Draw(inner)
        if heat:
            for k in (-62, 0, 62):
                wave = [(P(cx - 150 + i * 5), P(cy - 12 + k + 9 * math.sin(i * 0.55))) for i in range(61)]
                d.line(wave, fill=VIOLET + (255,), width=P(4), joint="curve")
        for k, a in (() if heat or alt else ((3, 70), (2, 120), (1, 180))):
            tx, ty = ex - k * 22, ey + k * 7
            d.ellipse([P(tx - 5), P(ty - 5), P(tx + 5), P(ty + 5)], fill=CYAN + (a,))
        if not (heat or alt):
            d.ellipse([P(ex - 11), P(ey - 11), P(ex + 11), P(ey + 11)], fill=CYAN + (255,), outline=(255, 255, 255, 255), width=P(3))
        f = F("Inter-SemiBold.otf", 22)
        for t, yy, col in ((notes.get("top", "Free electron"), cy - 160, CYAN),
                           (notes.get("low", "Silicon lattice"), cy + 140, WHITE)):
            tw = f.getlength(t) / S
            d.rounded_rectangle([P(cx - tw / 2 - 12), P(yy - 6), P(cx + tw / 2 + 12), P(yy + 33)], radius=P(8), fill=(6, 10, 28, 235))
            d.text((P(cx - tw / 2), P(yy)), t, font=f, fill=col)

    circle_frame(img, content)
    # hero: a pure crystal block
    glow(img, hx, hy, 90, CYAN, 70)
    rrect(img, (hx - 48, hy - 48, hx + 48, hy + 48), 12, fill=(24, 30, 60), alpha=255, outline=CYAN + (255,), width=3)
    d = ImageDraw.Draw(img)
    f = F("Inter-ExtraBold.otf", 50)
    d.text((P(hx) - f.getlength(notes.get("symbol", "Si")) / 2, P(hy - 32)), notes.get("symbol", "Si"), font=f, fill=WHITE)
    note(img, 62, 1000, notes.get("hero", "Pure silicon\nat 300 K"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 975), (232, 965)], WHITE, 3)
    callouts(img, notes, "Heat shakes a few electrons loose from their bonds.", "", "")


def scene_infrared(img, notes):
    """Silicon slab cross-section: visible light stops at the face, infrared goes through."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        d.rectangle([P(cx - 32), P(cy - 140), P(cx + 32), P(cy + 140)], fill=(100, 114, 150, 255),
                    outline=(220, 230, 255, 255), width=P(3))
        warm, ir = (255, 190, 90), (255, 90, 130)
        f = F("Inter-SemiBold.otf", 22)
        for y, col, end in ((cy - 55, warm, cx - 34), (cy + 55, ir, cx + 160)):
            beam = Image.new("RGBA", inner.size, (0, 0, 0, 0))
            ImageDraw.Draw(beam).line([(P(cx - r), P(y)), (P(end), P(y))], fill=col + (190,), width=P(18))
            inner.alpha_composite(beam.filter(ImageFilter.GaussianBlur(P(7))))
            d = ImageDraw.Draw(inner)
            d.line([(P(cx - r), P(y)), (P(end), P(y))], fill=col + (255,), width=P(6))
        d.polygon([(P(cx + 176), P(cy + 55)), (P(cx + 150), P(cy + 39)), (P(cx + 150), P(cy + 71))], fill=ir + (255,))
        d.line([(P(cx - 34), P(cy - 78)), (P(cx - 34), P(cy - 32))], fill=WHITE + (255,), width=P(5))
        d.text((P(cx - 165), P(cy - 100)), "Visible", font=f, fill=warm)
        d.text((P(cx - 165), P(cy + 78)), "Infrared", font=f, fill=ir)
        d.text((P(cx + 46), P(cy + 78)), "Passes", font=f, fill=WHITE)
        d.text((P(cx - f.getlength("Silicon") / S / 2), P(cy + 150)), "Silicon", font=f, fill=WHITE)

    circle_frame(img, content)
    # hero: a polished wafer, mirror-grey to the eye
    glow(img, hx, hy, 85, CYAN, 70)
    d = ImageDraw.Draw(img)
    d.ellipse([P(hx - 48), P(hy - 48), P(hx + 48), P(hy + 48)], fill=(135, 146, 172, 255), outline=WHITE, width=P(2))
    d.ellipse([P(hx - 32), P(hy - 36), P(hx - 6), P(hy - 14)], fill=(235, 240, 250, 215))
    note(img, 62, 1000, notes.get("hero", "Looks like a\ngrey mirror"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 985), (232, 958)], WHITE, 3)
    callouts(img, notes, "Visible light is stopped at the surface. Infrared can go through.", "", "")


def scene_yellow(img, notes):
    """Visible spectrum with everything below 500 nm blocked by the litho-room filter."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        for g in range(-8, 9):
            d.line([(P(cx + g * 40), P(cy - r)), (P(cx + g * 40), P(cy + r))], fill=(30, 44, 90, 90), width=P(1))
            d.line([(P(cx - r), P(cy + g * 40)), (P(cx + r), P(cy + g * 40))], fill=(30, 44, 90, 90), width=P(1))
        x0, x1, top, bot = cx - 162, cx + 162, cy - 40, cy + 40
        stops = ((400, (125, 60, 220)), (450, (40, 80, 255)), (500, (0, 210, 190)), (540, (90, 220, 60)),
                 (580, (255, 225, 40)), (620, (255, 140, 30)), (700, (210, 30, 40)))
        xof = lambda nm: x0 + (nm - 400) / 300 * (x1 - x0)
        for px in range(P(x0), P(x1)):
            nm = 400 + (px / S - x0) / (x1 - x0) * 300
            for (a, ca), (b, cb) in zip(stops, stops[1:]):
                if a <= nm <= b:
                    t = (nm - a) / (b - a)
                    col = tuple(int(u + (v - u) * t) for u, v in zip(ca, cb))
                    d.line([(px, P(top)), (px, P(bot))], fill=col + (255,))
                    break
        cut = xof(500)
        shade = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ImageDraw.Draw(shade).rectangle([P(x0), P(top), P(cut), P(bot)], fill=(6, 10, 28, 185))
        inner.alpha_composite(shade)
        d = ImageDraw.Draw(inner)
        for k in range(int(x0), int(cut) - 30, 22):
            d.line([(P(k), P(bot)), (P(k + 30), P(top))], fill=(170, 185, 225, 170), width=P(2))
        d.line([(P(cut), P(top - 26)), (P(cut), P(bot + 26))], fill=WHITE + (255,), width=P(4))
        f = F("Inter-SemiBold.otf", 22)
        small = F("Inter-Medium.otf", 18)
        for t, x, yy, fo, col in (("Blocked", (x0 + cut) / 2, cy - 76, f, WHITE),
                                  ("Passes", (cut + x1) / 2, cy - 76, f, (255, 225, 90)),
                                  ("400", x0 + 14, bot + 14, small, MUTED),
                                  ("500 nm", cut, bot + 34, f, WHITE),
                                  ("700", x1 - 14, bot + 14, small, MUTED),
                                  ("UV + blue", (x0 + cut) / 2, cy - 132, small, (190, 160, 255)),
                                  ("Visible light (nm)", cx, cy + 128, small, (200, 215, 245))):
            tw = fo.getlength(t) / S
            d.text((P(x - tw / 2), P(yy)), t, font=fo, fill=col)

    circle_frame(img, content)
    # hero: a resist-coated wafer under a warm lamp glow
    glow(img, hx, hy, 95, (255, 200, 60), 110)
    d = ImageDraw.Draw(img)
    d.ellipse([P(hx - 48), P(hy - 48), P(hx + 48), P(hy + 48)], fill=(190, 120, 70, 255), outline=(255, 225, 120), width=P(3))
    d.ellipse([P(hx - 32), P(hy - 36), P(hx - 6), P(hy - 14)], fill=(255, 235, 190, 215))
    note(img, 62, 1000, notes.get("hero", "A wafer coated\nin photoresist"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (215, 985), (232, 958)], WHITE, 3)
    callouts(img, notes, "The room filter removes the colours the resist can feel.", "", "")


def scene_die(img, notes):
    """Stylised die layout with the designer's initials in one corner."""
    cx, cy, r = CIRC
    hx, hy = 250, 905
    cone(img, hx + 50, hy)

    def content(inner):
        d = ImageDraw.Draw(inner)
        x0, y0, x1, y1 = cx - 138, cy - 128, cx + 138, cy + 148
        d.rectangle([P(x0), P(y0), P(x1), P(y1)], fill=(30, 40, 84, 255), outline=(220, 230, 255, 255), width=P(3))
        for k in range(8):  # bond pads around the edge
            t = x0 + 22 + k * 33
            for px, py in ((t, y0 + 12), (t, y1 - 12), (x0 + 12, t), (x1 - 12, t)):
                if not (px > cx + 20 and py > cy + 60):
                    d.rectangle([P(px - 7), P(py - 7), P(px + 7), P(py + 7)], fill=(190, 204, 232, 255))
        rnd = random.Random(4)
        for bx0, by0, bx1, by1 in ((-112, -112, -8, -30), (4, -112, 112, -52), (-112, -18, -40, 112),
                                   (-28, -18, 40, 46), (52, -40, 112, 46), (-28, 58, 24, 112)):
            col = rnd.choice([CYAN, VIOLET, (90, 120, 230)])
            d.rectangle([P(cx + bx0), P(cy + by0), P(cx + bx1), P(cy + by1)], fill=col + (55,), outline=col + (230,), width=P(2))
            for yy in range(by0 + 8, by1 - 4, 9):
                d.line([(P(cx + bx0 + 6), P(cy + yy)), (P(cx + bx1 - rnd.randint(6, 30)), P(cy + yy))], fill=col + (170,), width=P(2))
        halo = Image.new("RGBA", inner.size, (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse([P(cx + 26), P(cy + 48), P(cx + 144), P(cy + 138)], fill=CYAN + (170,))
        inner.alpha_composite(halo.filter(ImageFilter.GaussianBlur(P(18))))
        d = ImageDraw.Draw(inner)
        d.rounded_rectangle([P(cx + 38), P(cy + 64), P(cx + 130), P(cy + 124)], radius=P(8), fill=(6, 10, 28, 255), outline=WHITE + (255,), width=P(3))
        f = F("Inter-ExtraBold.otf", 40)
        d.text((P(cx + 84) - f.getlength("F.F.") / 2, P(cy + 70)), "F.F.", font=f, fill=WHITE)
        f = F("Inter-SemiBold.otf", 20)
        t = "Simplified die layout"
        d.text((P(cx) - f.getlength(t) / 2, P(cy - 165)), t, font=f, fill=(200, 215, 245))

    circle_frame(img, content)
    # hero: a 16-pin dual in-line package
    glow(img, hx, hy, 90, CYAN, 70)
    d = ImageDraw.Draw(img)
    for i in range(8):
        for s in (-1, 1):
            d.line([(P(hx + s * 30), P(hy - 49 + i * 14)), (P(hx + s * 50), P(hy - 49 + i * 14))], fill=(200, 212, 240), width=P(6))
    rrect(img, (hx - 34, hy - 62, hx + 34, hy + 62), 8, fill=(24, 30, 60), alpha=255, outline=CYAN + (255,), width=3)
    d = ImageDraw.Draw(img)
    d.arc([P(hx - 10), P(hy - 71), P(hx + 10), P(hy - 51)], 0, 180, fill=CYAN, width=P(3))
    f = F("Inter-Bold.otf", 22)
    d.text((P(hx) - f.getlength("4004") / 2, P(hy - 14)), "4004", font=f, fill=WHITE)
    note(img, 62, 1000, notes.get("hero", "Intel 4004,\nreleased 1971"), -4, 29, WHITE, "center")
    arrow(img, [(185, 1010), (205, 995), (212, 970)], WHITE, 3)
    callouts(img, notes, "The designer's initials sit in one corner of the chip.", "", "")


SCENES = {"die": scene_die, "yellow": scene_yellow, "infrared": scene_infrared, "lattice": scene_lattice, "erase": scene_erase, "wires": scene_wires, "float": scene_float, "whisker": scene_whisker, "bounce": scene_bounce, "euv": scene_euv, "chip": scene_chip, "wafer": scene_wafer, "mirror": scene_mirror}


def build(fact):
    img = gradient()
    glow(img, 900, 200, 380, VIOLET, 55)
    glow(img, 140, 1150, 420, CYAN, 45)
    traces(img, fact["num"] * 7 + 3, 22)
    d = ImageDraw.Draw(img)
    M = 56
    # header
    f_h = F("Inter-SemiBold.otf", 24)
    x = M
    d.text((P(x), P(36)), "SEMICONDUCTOR ", font=f_h, fill=MUTED)
    x += f_h.getlength("SEMICONDUCTOR ") / S
    d.text((P(x), P(36)), "FACTS", font=F("Inter-Bold.otf", 26), fill=CYAN)
    for i, t in enumerate(("SMALL CHIPS.", "A BRIGHTER TOMORROW.")):
        f = F("Inter-SemiBold.otf", 17)
        d.text((W * S - P(M) - f.getlength(t), P(30 + i * 22)), t, font=f, fill=CYAN)
    d.line([(P(M), P(86)), (P(W - M), P(86))], fill=(40, 52, 96), width=P(1.5))
    # headline
    y = 108
    for key, name, mx, mw, col, lh in (("line1", "Inter-Black.otf", 160, 610, CYAN, 1.0),
                                       ("line2", "Inter-Black.otf", 130, 610, WHITE, 1.0),
                                       ("line3", "Inter-ExtraBold.otf", 84, 960, PURPLE, 1.0)):
        f, sz = fit(fact[key], name, mx, mw)
        d.text((P(M), P(y)), fact[key], font=f, fill=col)
        y += int(sz * 1.02) + (16 if key == 'line1' else 4)
    # benefits column
    for i, (lab, ic) in enumerate(zip(fact["benefits"], ("gauge", "bolt", "chip"))):
        by = 135 + i * 78
        icon(img, ic, 790, by + 8, 21, MUTED, 3)
        d = ImageDraw.Draw(img)
        for j, ln in enumerate(lab.split("\n")):
            d.text((P(840), P(by - 8 + j * 22)), ln, font=F("Inter-SemiBold.otf", 17), fill=MUTED)
    # body with highlighted phrase
    y += 18
    body_f = F("Inter-Medium.otf", 30)
    hl = fact.get("highlight", "")
    words = fact["body"].split(" ")
    x, maxw = M, 600
    hl_words = set(hl.split(" ")) if hl else set()
    # simple word-wrap that colours highlight words
    cur_x, cur_y = M, y
    hl_f = F("Inter-Bold.otf", 30)
    seen_hl = False
    for w in words:
        in_hl = w.strip(".,—") in hl_words and hl and hl in fact["body"]
        f = hl_f if in_hl else body_f
        wl = f.getlength(w + " ") / S
        if cur_x + wl - M > maxw:
            cur_x = M
            cur_y += 44
        d.text((P(cur_x), P(cur_y)), w, font=f, fill=CYAN if in_hl else (214, 224, 245))
        cur_x += wl
    # scene
    SCENES[fact.get("scene", "chip")](img, fact.get("scene_notes", {}))
    # bottom icon row
    for i, (ic, lab) in enumerate(fact["bottom"]):
        bx = 86 + i * 150
        icon(img, ic, bx, 1186, 26, MUTED, 3)
        d = ImageDraw.Draw(img)
        for j, ln in enumerate(lab.split("\n")):
            lw = F("Inter-SemiBold.otf", 15).getlength(ln) / S
            d.text((P(bx - lw / 2), P(1224 + j * 19)), ln, font=F("Inter-SemiBold.otf", 15), fill=MUTED)
    d = ImageDraw.Draw(img)
    d.line([(P(M), P(1166 - 56)), (P(W - M), P(1166 - 56))], fill=(0, 0, 0, 0), width=1)
    # footer
    d.line([(P(M), P(1268)), (P(W - M), P(1268))], fill=(40, 52, 96), width=P(1.5))
    rrect(img, (M, 1288, M + 44, 1332), 8, fill=VIOLET, alpha=90, outline=VIOLET + (255,), width=2)
    icon(img, "chip", M + 22, 1310, 14, WHITE, 2.5)
    d = ImageDraw.Draw(img)
    d.text((P(M + 58), P(1282)), HANDLE, font=F("Inter-ExtraBold.otf", 27), fill=WHITE)
    d.text((P(M + 58), P(1318)), "SEMICONDUCTOR FACTS FOR A BRIGHTER TOMORROW.", font=F("Inter-Medium.otf", 15), fill=MUTED)
    tl = fact.get("tagline", "TINY TRANSISTORS.\nHUGE IMPACT.").split("\n")
    d.line([(P(W - M - 330), P(1290)), (P(W - M - 330), P(1332))], fill=CYAN, width=P(3))
    d.text((P(W - M - 314), P(1284)), tl[0], font=F("Inter-Bold.otf", 22), fill=WHITE)
    d.text((P(W - M - 314), P(1312)), tl[1], font=F("Inter-ExtraBold.otf", 22), fill=PURPLE)
    finish(img, fact.get("file", "fact.png"))


if __name__ == "__main__":
    build(json.load(open(sys.argv[1])))
    print("ok")
