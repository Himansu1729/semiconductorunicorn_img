"""Marvell Q3 FY2027 results carousel (reported 1 Dec 2026). Figures from Marvell release, cross-checked with press coverage."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "MARVELL Q3 FY27  •  1 DEC 2026"
BOX_H = 224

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
    traces(img, 1301, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  1 DEC 2026"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 72, 256, "Marvell revenue:", 84, WHITE, "ExtraBold")
    label(d, 66, 358, "+52%", 190, CYAN, "ExtraBold", maxw=950)
    label(d, 72, 575, "in one year", 84, WHITE, "ExtraBold")
    y = text_block(d, 72, 706, "Record $3.155B quarter, driven by AI data centers. And the outlook went up again.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 860, y
    chip_graphic(img, 540, 1065, 250)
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



TOT = 3155; DC = 2650; COMM = 505
assert TOT == DC + COMM and round(100 * DC / TOT) == 84


def result(idx):
    img, d, y = base(idx, 1302, "$3.155B", "THE QUARTER", "Record revenue for Marvell", CYAN)
    y = text_block(d, 72, y, "Fiscal Q3 2027, quarter ended 31 Oct 2026. Up 52% vs a year ago, up 15% vs last quarter.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    y = rows(img, y + 20, [
        ("$3.155B", "Net revenue, a company record", CYAN),
        ("+52%", "Growth year over year", GOLD),
        ("$1.11", "Non-GAAP earnings per share", VIOLET),
    ], 116, 14, 230, 56, 31)
    box(img, y, "TERM: NON-GAAP",
        "Earnings adjusted to leave out some costs, such as stock pay and deal charges. GAAP EPS was $0.75.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def datacenter(idx):
    img, d, y = base(idx, 1303, "+75%", "THE ENGINE: DATA CENTER", "AI infrastructure is 84% of sales", GOLD)
    vbars(img, y + 6, 800, [
        (DC, "$2.65B", "Data center", "+75% YoY", GOLD, False),
        (COMM, "$505M", "Comms + other", "-9% YoY", CYAN, False),
    ], DC, bw=260)
    box(img, 850, "TERM: DATA CENTER (MARVELL)",
        "Chips and links inside AI and cloud data centers: custom silicon, networking and optical connectivity.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def guidance(idx):
    img, d, y = base(idx, 1304, "$3.9B", "NEXT QUARTER GUIDANCE", "Q4 guide: about $3.9B", VIOLET)
    y = text_block(d, 72, y, "A company forecast, plus or minus 5%. Not a result.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    y = rows(img, y + 20, [
        ("+24%", "Midpoint vs Q3 revenue (our math)", GOLD),
        ("$1.47", "Non-GAAP EPS guide, plus or minus $0.09", CYAN),
        ("2x+", "Data center expected to more than double YoY", VIOLET),
    ], 116, 14, 190, 56, 31)
    box(img, y, "TERM: GUIDANCE",
        "A forecast a company gives for its next quarter. It can be missed or beaten.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def lumentum(idx):
    img, d, y = base(idx, 1305, "LITE", "THE LUMENTUM DEAL", "A bigger bet on optical links", CYAN)
    y = rows(img, y + 14, [
        ("All-stock", "Deal agreed 1 Nov 2026 to acquire Lumentum", CYAN),
        ("1 Dec", "Marvell filed its S-4 registration statement", GOLD),
        ("2027", "Now hoped to close by end of calendar 2027", VIOLET),
    ], 116, 14, 210, 44, 31)
    d = ImageDraw.Draw(img)
    y = text_block(d, 72, y + 10, "Still needs shareholder and regulatory approval. Earlier timing was first half of 2028.",
                   F("Inter-Medium.otf", 32), MUTED, 936, 46)
    box(img, y - 4, "TERM: ELECTRO-OPTICS",
        "Parts that turn electrical signals into light and back, so data moves between racks faster and with less power.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def outlook(idx):
    img, d, y = base(idx, 1306, "FY28", "WHAT'S NEXT", "Revenue outlook raised again", GOLD)
    y = text_block(d, 72, y, "Marvell says it is raising its fiscal 2028 revenue outlook above what it said at its 6 Oct Investor Day.",
                   F("Inter-Medium.otf", 36), WHITE, 936, 52)
    y = text_block(d, 72, y + 18, "CEO Matt Murphy: AI-related bookings remain exceptionally strong.",
                   F("Inter-SemiBold.otf", 36), GOLD, 936, 52)
    box(img, y + 20, "KEEP IN MIND",
        "Outlooks are company expectations. Custom AI silicon demand depends on cloud customers' spending plans.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def why(idx):
    img, d, y = base(idx, 1307, "WHY?", "WHY IT MATTERS FOR ENGINEERS", "AI is pulling more than GPUs", VIOLET)
    y = rows(img, y + 14, [
        ("Custom", "Cloud giants want their own AI accelerators, which need design teams", CYAN),
        ("Links", "Moving data between chips and racks is now a bottleneck", GOLD),
        ("Optics", "Light-based links are moving closer to the chip", VIOLET),
    ], 130, 14, 190, 40, 30)
    box(img, y + 6, "TERM: ASIC",
        "A chip designed for one job, like an AI workload, instead of general use. Marvell designs them with customers.", VIOLET)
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
result(2)
datacenter(3)
guidance(4)
lumentum(5)
outlook(6)
why(7)
cta(8)
print("ok")
