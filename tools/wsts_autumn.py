"""WSTS Autumn 2026 forecast carousel (released 1 Dec 2026). US$ figures from the WSTS release table."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 9
LABEL = "WSTS FORECAST  •  1 DEC 2026"
BOX_H = 224

# US$ millions: (2025 actual, 2026 forecast, 2027 forecast)
TOTALS = (795640, 1803240, 2598558)
MEMORY = (230042, 1023261, 1534825)
MEM_SHARE = round(100 * MEMORY[1] / TOTALS[1])
MEM_OF_ADDED = round(100 * (MEMORY[1] - MEMORY[0]) / (TOTALS[1] - TOTALS[0]))
assert (MEM_SHARE, MEM_OF_ADDED) == (57, 79)


def footer(d):
    d.text((72 * S, (H - 96) * S), HANDLE, font=F("Inter-Bold.otf", 28), fill=WHITE)
    t = "SWIPE  →"; f = F("Inter-Bold.otf", 26)
    d.text((W * S - 72 * S - f.getlength(t), (H - 94) * S), t, font=f, fill=CYAN)


def label(d, x, y, text, size, fill, weight="SemiBold", anchor="la", maxw=936):
    f = F(f"Inter-{weight}.otf", size)
    assert f.getlength(text) / S <= maxw, text
    d.text((x * S, y * S), text, font=f, fill=fill, anchor=anchor)


def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 1201, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  1 DEC 2026"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 72, 256, "Chip sales forecast:", 84, WHITE, "ExtraBold")
    label(d, 66, 358, "$1.8 trillion", 158, CYAN, "ExtraBold", maxw=950)
    label(d, 72, 548, "in 2026", 84, WHITE, "ExtraBold")
    y = text_block(d, 72, 686, "The new WSTS autumn outlook: more than double 2025. Here is what drives it.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 850, y
    chip_graphic(img, 540, 1045, 260)
    d = ImageDraw.Draw(img)
    footer(d)
    finish(img, "slide_01.png")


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


def big_picture(idx):
    img, d, y = base(idx, 1202, "2.3×", "THE BIG PICTURE", "From $796 billion to $1.8 trillion in one year", CYAN)
    y = text_block(d, 72, y, "World chip sales per WSTS. 2026: +127%.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    vbars(img, y + 20, 850, [
        (TOTALS[0], "$796B", "2025", "actual", CYAN, False),
        (TOTALS[1], "$1.80T", "2026", "forecast", CYAN, True),
        (TOTALS[2], "$2.60T", "2027", "forecast", CYAN, True),
    ], TOTALS[2])
    box(img, 950, "TERM: WSTS",
        "World Semiconductor Trade Statistics: an industry body that tracks chip sales and publishes market forecasts.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def revision(idx):
    img, d, y = base(idx, 1203, "+$292B", "THE UPGRADE", "The 2026 forecast jumped again", GOLD)
    y = text_block(d, 72, y, "Approximate WSTS totals for full-year 2026, at three points this year.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    vbars(img, y + 24, 850, [
        (1511, "~$1.51T", "Spring", "forecast", GOLD, True),
        (1655, "$1.655T", "Q2 update", "August", GOLD, True),
        (1803, "$1.80T", "Autumn", "1 December", GOLD, True),
    ], 1803)
    box(img, 950, "WHAT CHANGED",
        "The new figure is about $292 billion above spring. WSTS cites exceptionally strong results in Q1 to Q3.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def memory(idx):
    img, d, y = base(idx, 1204, "+345%", "THE ENGINE: MEMORY", "Memory passes $1 trillion for the first time", CYAN)
    vbars(img, y + 6, 745, [
        (MEMORY[0], "$230B", "2025", "actual", CYAN, False),
        (MEMORY[1], "$1.02T", "2026", "forecast", CYAN, True),
        (MEMORY[2], "$1.53T", "2027", "forecast", CYAN, True),
    ], MEMORY[2])
    d = ImageDraw.Draw(img)
    y = text_block(d, 72, 856, f"Memory is about {MEM_OF_ADDED}% of the dollars added in 2026, and {MEM_SHARE}% of the total (our math).",
                   F("Inter-SemiBold.otf", 33), GOLD, 936, 47)
    box(img, y - 6, "TERM: HBM (HIGH-BANDWIDTH MEMORY)",
        "DRAM dies stacked vertically, linked by through-silicon vias and placed close to the processor.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def products(idx):
    img, d, y = base(idx, 1205, "7 groups", "2026 BY PRODUCT", "All grow, at very different speeds", VIOLET)
    label(d, 72, y, "Forecast growth 2026 vs 2025  (and 2026 sales)", 30, MUTED, "Medium")
    y = hbars(img, y + 50, [
        ("Memory", 344.8, "+345%  ($1.02T)", GOLD),
        ("Logic", 55.1, "+55%  ($464B)", CYAN),
        ("Micro", 26.5, "+27%  ($107B)", CYAN),
        ("Analog", 19.9, "+20%  ($104B)", CYAN),
        ("Discrete", 16.0, "+16%  ($36B)", CYAN),
        ("Opto", 10.8, "+11%  ($48B)", CYAN),
        ("Sensors", 0.6, "~+1%  ($21B)", CYAN),
    ], 344.8, 62, namew=190, barmax=440)
    box(img, y, "TERM: LOGIC vs MICRO",
        "WSTS groups microprocessors and microcontrollers under Micro. Logic is counted as its own group.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def regions(idx):
    img, d, y = base(idx, 1206, "+160%", "2026 BY REGION", "The Americas grow fastest", CYAN)
    label(d, 72, y + 6, "Forecast 2026 sales  (growth vs 2025)", 30, MUTED, "Medium")
    y = hbars(img, y + 66, [
        ("Asia Pacific", 966828, "$967B  (+120%)", CYAN),
        ("Americas", 666497, "$666B  (+160%)", CYAN),
        ("Europe", 101195, "$101B  (+85%)", CYAN),
        ("Japan", 68721, "$69B  (+54%)", CYAN),
    ], 966828, 92, namew=240, barmax=420)
    d = ImageDraw.Draw(img)
    y = text_block(d, 72, y + 24, "Asia Pacific stays the largest market by value.",
                   F("Inter-SemiBold.otf", 34), WHITE, 936, 48)
    box(img, y, "READ IT RIGHT",
        "Regional figures track where chips are sold, not where they are designed or manufactured.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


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


def why(idx):
    img, d, y = base(idx, 1207, "WHY?", "WHY IT MATTERS", "AI demand, plus higher prices", GOLD)
    y = rows(img, y + 14, [
        ("Memory", "AI infrastructure needs high-bandwidth, high-capacity memory", CYAN),
        ("Price", "Memory average selling prices rose significantly", GOLD),
        ("Logic", "Investment in AI accelerators, data centers and advanced computing", VIOLET),
    ], 116, 14, 200, 44, 31)
    d = ImageDraw.Draw(img)
    y = text_block(d, 72, y + 10, "Reasons as given by WSTS. Dollar growth is not the same as growth in chips shipped.",
                   F("Inter-Medium.otf", 32), MUTED, 936, 46)
    box(img, y - 4, "TERM: ASP (AVERAGE SELLING PRICE)",
        "Revenue divided by units sold. Sales can rise because of more units, higher prices, or both.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def outlook(idx):
    img, d, y = base(idx, 1208, "2027", "WHAT'S NEXT", "WSTS sees $2.6 trillion, up 44%", VIOLET)
    y = rows(img, y + 14, [
        ("+50%", "Memory: more than $1.5 trillion", GOLD),
        ("+49%", "Logic: approaching $700 billion", CYAN),
        ("+33%", "Micro: the next fastest group", VIOLET),
        ("7–12%", "Analog, discrete, opto and sensors", CYAN),
    ], 90, 10, 210, 46, 31)
    d = ImageDraw.Draw(img)
    y = text_block(d, 72, y + 6, "All regions are forecast to grow, from 35% (Europe) to 49% (Americas).",
                   F("Inter-Medium.otf", 30), MUTED, 936, 44)
    box(img, y - 6, "KEEP IN MIND",
        "These are forecasts, not results. WSTS has revised its 2026 number sharply upward during this year.", VIOLET)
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


cover()
big_picture(2)
revision(3)
memory(4)
products(5)
regions(6)
why(7)
outlook(8)
cta(9)
print("ok")
