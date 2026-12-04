"""Intel Foundry 9x-reticle EMIB-T packaging carousel (4 Dec 2026). Sources: Seoul Economic Daily, BigGo Finance (Intel, TrendForce), Kotak Neo."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "INTEL FOUNDRY  •  4 DEC 2026"
BOX_H = 224

def footer(d):
    d.text((72 * S, (H - 96) * S), HANDLE, font=F("Inter-Bold.otf", 28), fill=WHITE)
    t = "SWIPE  →"; f = F("Inter-Bold.otf", 26)
    d.text((W * S - 72 * S - f.getlength(t), (H - 94) * S), t, font=f, fill=CYAN)


def label(d, x, y, text, size, fill, weight="SemiBold", anchor="la", maxw=936):
    f = F(f"Inter-{weight}.otf", size)
    assert f.getlength(text) / S <= maxw, text
    d.text((x * S, y * S), text, font=f, fill=fill, anchor=anchor)


def base(idx, seed, head, tag, title, accent):
    img = gradient()
    glow(img, 950, 220, 320, accent, 50); traces(img, seed, 26)
    d = ImageDraw.Draw(img)
    chrome(img, d, idx, label=LABEL)
    label(d, 72, 150, head, 104, accent, "ExtraBold")
    f_tag = F("Inter-Bold.otf", 28); tw = f_tag.getlength(tag) / S
    rrect(img, (72, 292, 72 + tw + 56, 346), 27, fill=accent, alpha=36, outline=accent + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 303 * S), tag, font=f_tag, fill=accent)
    y = text_block(d, 72, 388, title, F("Inter-ExtraBold.otf", 56), WHITE, 936, 70) + 10
    return img, d, y


def box(img, y, why_label, why, accent):
    top = max(y + 24, 970); bot = top + BOX_H
    assert bot < H - 120, (why_label, bot)
    rrect(img, (72, top, W - 72, bot), 28, fill=PANEL, alpha=235, outline=(48, 62, 118), width=2)
    rrect(img, (72, top, 84, bot), 6, fill=accent)
    d = ImageDraw.Draw(img)
    d.text((112 * S, (top + 26) * S), why_label, font=F("Inter-Bold.otf", 26), fill=accent)
    end = text_block(d, 112, top + 70, why, F("Inter-SemiBold.otf", 33), WHITE, 856, 47)
    assert end <= bot - 6, (why_label, end, bot)


def vbars(img, top, base_y, items, vmax, bw=210):
    """items: (value, value_label, name, sub, colour, is_forecast). Bars share a zero baseline."""
    n = len(items); slot = 936 / n
    for i, (v, vl, name, sub, col, fc) in enumerate(items):
        cx = 72 + slot * (i + 0.5)
        h = (base_y - top - 60) * v / vmax
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        box_ = [(cx - bw / 2) * S, (base_y - h) * S, (cx + bw / 2) * S, base_y * S]
        ld.rounded_rectangle(box_, radius=8 * S, fill=col + ((120,) if fc else (255,)),
                             outline=col + (255,), width=3 * S, corners=(True, True, False, False))
        img.paste(layer, (0, 0), layer)
        d = ImageDraw.Draw(img)
        label(d, cx, base_y - h - 14, vl, 46, WHITE, "ExtraBold", "ms", slot)
        label(d, cx, base_y + 38, name, 30, WHITE, "Bold", "ms", slot - 8)
        label(d, cx, base_y + 76, sub, 26, MUTED, "Medium", "ms", slot - 8)
    ImageDraw.Draw(img).line([(72 * S, base_y * S), (1008 * S, base_y * S)], fill=(90, 106, 160), width=2 * S)


def hbars(img, y, items, vmax, rowh, namew=210, barmax=470):
    """items: (name, value, right_label, colour)."""
    x0 = 72 + namew
    for name, v, rl, col in items:
        d = ImageDraw.Draw(img)
        label(d, 72, y + rowh / 2, name, 32, WHITE, "SemiBold", "lm", namew - 12)
        w = max(barmax * v / vmax, 3)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([x0 * S, (y + rowh / 2 - 17) * S, (x0 + w) * S, (y + rowh / 2 + 17) * S],
                             radius=min(6, w / 2) * S, fill=col + (255,), corners=(False, True, True, False))
        img.paste(layer, (0, 0), layer)
        d = ImageDraw.Draw(img)
        label(d, x0 + w + 18, y + rowh / 2, rl, 32, WHITE, "Bold", "lm", 1008 - x0 - w - 18)
        y += rowh
    return y


def rows(img, y, items, h, gap, bigw, bigsize, textsize=32):
    for big, small, col in items:
        rrect(img, (72, y, W - 72, y + h), 24, fill=PANEL, alpha=235, outline=(48, 62, 118), width=2)
        rrect(img, (72, y, 84, y + h), 6, fill=col)
        d = ImageDraw.Draw(img)
        label(d, 112, y + h / 2, big, bigsize, col, "ExtraBold", "lm", bigw)
        x = 112 + bigw + 24
        f = F("Inter-SemiBold.otf", textsize)
        lines = wrap(small, f, W - 96 - x)
        lh = textsize + 12
        assert len(lines) * lh <= h - 12, (small, lines)
        ty = y + h / 2 - (len(lines) - 1) * lh / 2
        for ln in lines:
            d.text((x * S, ty * S), ln, font=f, fill=WHITE, anchor="lm")
            ty += lh
        y += h + gap
    return y



def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 1501, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  ADVANCED PACKAGING"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 72, 256, "Intel's giant AI package:", 72, WHITE, "ExtraBold")
    label(d, 66, 350, "9x", 230, CYAN, "ExtraBold")
    label(d, 72, 605, "the reticle limit", 76, WHITE, "ExtraBold")
    y = text_block(d, 72, 726, "Initial production has begun, with HBM from all three big memory makers certified.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 860, y
    chip_graphic(img, 540, 1065, 250)
    d = ImageDraw.Draw(img)
    footer(d)
    finish(img, "slide_01.png")


def happened(idx):
    img, d, y = base(idx, 1502, "NEWS", "WHAT HAPPENED", "Intel's packaging update", CYAN)
    y = text_block(d, 72, y, "Media roundtable, 4 Dec 2026.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    y = rows(img, y + 20, [
        ("HBM", "Memory from Samsung, SK hynix and Micron certified", CYAN),
        ("9x", "Initial production of 9-reticle AI packages has started", GOLD),
        ("2027", "Full-scale production planned. First customer (not named) has taped out", VIOLET),
    ], 120, 12, 180, 50, 31)
    box(img, y - 18, "TERM: TAPE-OUT",
        "The moment a finished chip design is released to manufacturing.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def size(idx):
    img, d, y = base(idx, 1503, "120 mm", "HOW BIG IS IT?", "A package about 120 x 120 mm", GOLD)
    y = text_block(d, 72, y, "Versus about 80 x 80 mm for 4-5 reticle packages. Squares drawn to scale.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    base_y, k = 850, 2.3
    top = base_y - 120 * k
    assert top > y + 6, (top, y)
    for x, side, col, name in [(130, 80, CYAN, "~80 mm"), (590, 120, GOLD, "~120 mm")]:
        w = side * k
        rrect(img, (x, base_y - w, x + w, base_y), 14, fill=col, alpha=70, outline=col + (255,), width=3)
        d = ImageDraw.Draw(img)
        label(d, x + w / 2, base_y - w / 2, name, 34, WHITE, "ExtraBold", "mm")
    label(d, 230, 896, "4-5 reticles", 30, MUTED, "Bold", "ms")
    label(d, 740, 896, "9 reticles", 30, MUTED, "Bold", "ms")
    box(img, 896, "TERM: RETICLE LIMIT",
        "The largest area a lithography tool can pattern in one exposure: about 26 x 33 mm, or 858 mm².", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def emib(idx):
    img, d, y = base(idx, 1504, "EMIB-T", "VLSI TERM OF THE DAY", "Small silicon bridges join big dies", VIOLET)
    y = rows(img, y + 14, [
        ("EMIB", "Embedded Multi-die Interconnect Bridge: small silicon pieces set into the package, only where dies meet", CYAN),
        ("+ T", "Adds through-silicon vias (TSVs), vertical wires that feed power up from below", GOLD),
    ], 190, 18, 160, 46, 31)
    box(img, y + 20, "BRIDGE COUNT",
        "The 9-reticle package uses more than 20 EMIB-T bridges, versus about 10-12 in typical packages.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def hbm(idx):
    img, d, y = base(idx, 1505, "3 of 3", "HBM SUPPLIERS", "All three HBM makers are certified", CYAN)
    y = rows(img, y + 14, [
        ("1", "Samsung Electronics", CYAN),
        ("2", "SK hynix", GOLD),
        ("3", "Micron", VIOLET),
    ], 104, 14, 80, 56, 40)
    d = ImageDraw.Draw(img)
    y = text_block(d, 72, y + 8, "HBM is stacked DRAM placed right beside the processor.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    box(img, y, "WHY IT MATTERS",
        "Packaging must be verified to work with the memory it carries. Three options widen the supply choice.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def rival(idx):
    img, d, y = base(idx, 1506, "vs TSMC", "THE COMPETITION", "Package size in mass production", GOLD)
    y = text_block(d, 72, y, "Reticle multiples. TSMC: CoWoS. Intel: company claim, early volumes.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    vbars(img, y + 20, 810, [
        (5.5, "5.5x", "TSMC CoWoS", "mass production", CYAN, False),
        (9, "9x", "Intel EMIB-T", "initial mass production", GOLD, False),
    ], 9, bw=250)
    box(img, 920, "KEEP IN MIND",
        "TSMC's 9x is still in development. TrendForce puts its 5.5x yields above 98%. Size is not the only test.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def nxt(idx):
    img, d, y = base(idx, 1507, "NEXT", "WHAT TO WATCH", "Bigger packages, bigger tests", CYAN)
    y = rows(img, y + 14, [
        ("$2.7B", "Planned Intel packaging investment in Penang, Malaysia, 2027-2028", GOLD),
        ("240 mm", "An even larger quarter-panel package is in development", CYAN),
        ("Risks", "Yields, winning customers, TSMC competition and HBM shortages", VIOLET),
    ], 130, 16, 210, 48, 31)
    box(img, y + 8, "FOR VLSI ENGINEERS",
        "Design now extends into the package: die-to-die links, power delivery, heat and warpage.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def cta(idx):
    img = gradient()
    glow(img, 540, 520, 520, VIOLET, 85); glow(img, 200, 1150, 360, CYAN, 60)
    traces(img, 21, 44); chip_graphic(img, 540, 330, 230)
    d = ImageDraw.Draw(img)
    chrome(img, d, idx, label="WANT MORE?")
    y = text_block(d, 72, 570, "Get the chip news", F("Inter-ExtraBold.otf", 84), WHITE, 936, 96)
    y = text_block(d, 72, y, "before everyone else.", F("Inter-ExtraBold.otf", 84), CYAN, 936, 96)
    text_block(d, 72, y + 22, "A new semiconductor + VLSI post every day, explained simply.",
               F("Inter-Medium.otf", 38), MUTED, 900, 54)
    rrect(img, (72, 940, W - 72, 1060), 60, fill=CYAN)
    d = ImageDraw.Draw(img)
    t = "FOLLOW " + HANDLE; f = F("Inter-ExtraBold.otf", 44)
    d.text(((W * S - f.getlength(t)) / 2, 970 * S), t, font=f, fill=BG1)
    d.text((72 * S, 1100 * S), "Follow @semiconductorunicorn to get more posts.", font=F("Inter-SemiBold.otf", 32), fill=WHITE)
    d.text((72 * S, 1150 * S), "Save this post  •  Send it to a friend who loves chips", font=F("Inter-Medium.otf", 30), fill=MUTED)
    finish(img, f"slide_{idx:02d}.png")


cover(); happened(2); size(3); emib(4); hbm(5); rival(6); nxt(7); cta(8)
print("ok")
