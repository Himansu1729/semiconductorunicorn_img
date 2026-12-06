"""Rapidus phased 2nm rollout carousel (6 Dec 2026). Sources: SemiEngineering week in review (4 Dec), N Globe (4 Dec, citing Reuters/Nikkei/Bloomberg/Jiji), VLSI Korea."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "RAPIDUS  •  3 DEC 2026"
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
    traces(img, 1701, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  FOUNDRY"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 72, 256, "Rapidus splits its", 72, WHITE, "ExtraBold")
    label(d, 66, 350, "2nm", 220, CYAN, "ExtraBold")
    label(d, 72, 600, "rollout in two", 86, WHITE, "ExtraBold")
    y = text_block(d, 72, 726, "Auto and industrial chips stay on track. The top AI chips slip a year or more.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 860, y
    chip_graphic(img, 540, 1065, 250)
    d = ImageDraw.Draw(img)
    footer(d)
    finish(img, "slide_01.png")


def happened(idx):
    img, d, y = base(idx, 1702, "NEWS", "WHAT HAPPENED", "One 2nm plan becomes two", CYAN)
    y = rows(img, y + 14, [
        ("Phase 1", "Standard logic for auto and industrial: still aimed at late fiscal 2027", CYAN),
        ("Phase 2", "Ultra-high-performance AI chips: fiscal 2028 or later, per reports", GOLD),
        ("Status", "Reported 3 Dec. No formal filing seen yet, and the H2 FY2027 target stands", VIOLET),
    ], 140, 14, 180, 46, 30)
    box(img, y + 6, "FISCAL YEAR NOTE",
        "Japan's fiscal 2027 ends March 2028. Fiscal 2028 runs April 2028 to March 2029.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def timeline(idx):
    img, d, y = base(idx, 1703, "FY2028", "THE TIMELINE", "How the plan moved", GOLD)
    y = rows(img, y + 14, [
        ("10 Nov", "Bloomberg: working SRAM cells not yet produced, months behind", CYAN),
        ("11 Nov", "Jiji Press: a slip to fiscal 2028 is being considered", CYAN),
        ("13 Nov", "Rapidus's president says late 2027 or early 2028 is still the plan", GOLD),
        ("3 Dec", "Reports of a phased rollout, with AI chips pushed to FY2028 or later", VIOLET),
    ], 104, 12, 170, 44, 30)
    box(img, y + 8, "KEEP IN MIND",
        "Much of this comes from press reports. Rapidus has not published the new schedule itself.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def why(idx):
    img, d, y = base(idx, 1704, "WHY?", "REASONS REPORTED", "Three hurdles behind the slip", VIOLET)
    y = rows(img, y + 14, [
        ("Specs", "AI customers keep raising power and density needs, so design kits change", CYAN),
        ("SRAM", "Pilot wafers struggled to get consistent yield on dense SRAM cells", GOLD),
        ("Fab", "Hardware integration at the Chitose pilot fab hit hurdles", VIOLET),
    ], 140, 14, 190, 46, 30)
    box(img, y + 6, "WHY IT MATTERS",
        "The first customers get a usable 2nm node sooner, while the hardest AI designs wait.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def context(idx):
    img, d, y = base(idx, 1705, "2022", "BACKGROUND", "Japan's bet on domestic 2nm", CYAN)
    y = rows(img, y + 14, [
        ("2022", "Founded by eight Japanese companies, including Toyota, NTT, Kioxia and Sony", CYAN),
        ("IBM", "Uses a 2nm gate-all-around design licensed from IBM", GOLD),
        ("TSMC", "Began 2nm-class mass production in late 2025, so the gap in time to market is real", VIOLET),
    ], 140, 14, 170, 50, 30)
    box(img, y + 6, "GOAL",
        "A second leading-edge source for Japan and its customers, outside Taiwan and Korea.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def sram(idx):
    img, d, y = base(idx, 1706, "SRAM", "VLSI TERM OF THE DAY", "Why SRAM yield matters", GOLD)
    y = rows(img, y + 14, [
        ("SRAM", "Fast on-chip memory built from transistors. It is used for caches", CYAN),
        ("Dense", "Cells are tiny and packed in millions, so small defects add up", GOLD),
        ("Gate", "No working SRAM at good yield means a node is not product-ready", VIOLET),
    ], 140, 14, 170, 46, 30)
    box(img, y + 6, "FOR VLSI ENGINEERS",
        "SRAM is often the first test vehicle for a new node. Its yield is an early health check.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def takeaway(idx):
    img, d, y = base(idx, 1707, "WATCH", "WHAT TO WATCH NEXT", "Signals to follow in 2027", CYAN)
    y = rows(img, y + 14, [
        ("Filing", "Does Rapidus confirm the two-phase schedule in an official update?", CYAN),
        ("Kits", "Do auto design kits reach customers in early 2027, as reported?", GOLD),
        ("SRAM", "Any public word on SRAM yield from the Chitose pilot line", VIOLET),
    ], 140, 14, 170, 46, 30)
    box(img, y + 6, "BOTTOM LINE",
        "A phased plan trades one big milestone for two smaller ones. Execution is what counts.", CYAN)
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



cover(); happened(2); timeline(3); why(4); context(5); sram(6); takeaway(7); cta(8)
print("ok")
