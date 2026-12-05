"""TSMC Arizona fab 5 groundbreaking carousel (5 Dec 2026). Sources: TSMC press release 3358, tsmc.com Arizona page, Focus Taiwan, Reuters via Yahoo Finance, TechCrunch."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "TSMC ARIZONA  •  4 DEC 2026"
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
    traces(img, 1601, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  FOUNDRY"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 72, 256, "TSMC breaks ground on", 72, WHITE, "ExtraBold")
    label(d, 66, 350, "Fab 5", 220, CYAN, "ExtraBold")
    label(d, 72, 600, "in Arizona", 86, WHITE, "ExtraBold")
    y = text_block(d, 72, 726, "Plus a confusing headline number: is the investment $265B or $365B?",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 860, y
    chip_graphic(img, 540, 1065, 250)
    d = ImageDraw.Draw(img)
    footer(d)
    finish(img, "slide_01.png")


def happened(idx):
    img, d, y = base(idx, 1602, "NEWS", "WHAT HAPPENED", "A ceremony in Phoenix, 4 Dec", CYAN)
    y = rows(img, y + 14, [
        ("Fab 5", "Construction started on TSMC's fifth advanced fab in Arizona", CYAN),
        ("South", "Expanded South Campus dedicated; 2,000 acres across both campuses", GOLD),
        ("A14", "Arizona plans cover 4nm, 3nm, 2nm and A14, plus advanced packaging", VIOLET),
    ], 130, 16, 180, 50, 31)
    box(img, y + 10, "WHO WAS THERE",
        "President Trump, TSMC chief C.C. Wei and the leaders of AMD, Apple, Broadcom and Qualcomm.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def money(idx):
    img, d, y = base(idx, 1603, "$265B", "KEY NUMBERS", "How the Arizona pledge grew", GOLD)
    y = text_block(d, 72, y, "Cumulative announced investment, US dollars. Pledged, not yet all spent.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    vbars(img, y + 24, 836, [
        (12, "$12B", "2020", "first fab", CYAN, False),
        (65, "$65B", "Apr 2024", "third fab", CYAN, False),
        (165, "$165B", "Mar 2025", "+$100B", CYAN, False),
        (265, "$265B", "Jul 2026", "+$100B", GOLD, False),
    ], 265, bw=140)
    box(img, 920, "WHY IT MATTERS",
        "TSMC's official figure is 22 times the $12B it started with in 2020.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def confusion(idx):
    img, d, y = base(idx, 1604, "$365B?", "CLEARING IT UP", "TSMC: it is not a new $100B", VIOLET)
    y = rows(img, y + 14, [
        ("Stage", "C.C. Wei spoke of another $100B investment at the ceremony", CYAN),
        ("$365B", "The total President Trump cited. A White House official repeated it to Reuters", GOLD),
        ("$265B", "TSMC: still the official figure. The $100B dates from July", VIOLET),
    ], 140, 16, 190, 48, 31)
    box(img, y + 6, "READER TIP",
        "On big fab headlines, check if the money is new or a repeat of an earlier pledge.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def roadmap(idx):
    img, d, y = base(idx, 1605, "ROADMAP", "FAB BY FAB", "Where each Arizona fab stands", CYAN)
    y = rows(img, y + 6, [
        ("Fab 1", "N4: high-volume production since Q4 2024", CYAN),
        ("Fab 2", "N3: volume production targeted for 2H 2027", CYAN),
        ("Fab 3", "N2 and A16: targeted by the end of the decade", GOLD),
        ("Fab 4", "Initial construction began in early 2026", GOLD),
        ("Fab 5", "Ground broken. 1.4nm, per Trump", VIOLET),
    ], 88, 10, 150, 42, 30)
    box(img, y, "KEEP IN MIND",
        "A groundbreaking is the start of construction. Chips from a new fab come years later.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def scale(idx):
    img, d, y = base(idx, 1606, "12 plants", "THE BIG PICTURE", "The planned Arizona cluster", GOLD)
    y = text_block(d, 72, y, "10 wafer fabs + 2 packaging plants, and an R&D center.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    y = rows(img, y + 16, [
        ("40,000+", "construction jobs over the multi-year buildout", CYAN),
        ("18,000+", "on-site employees", GOLD),
        ("20,000+", "indirect jobs", VIOLET),
    ], 112, 14, 270, 56, 34)
    box(img, y + 10, "WHY IT MATTERS",
        "More leading-edge capacity outside Taiwan, and more demand for fab, process and packaging engineers.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def term(idx):
    img, d, y = base(idx, 1607, "A14", "VLSI TERM OF THE DAY", "What is a process node?", VIOLET)
    y = rows(img, y + 14, [
        ("Node", "A generation of chip manufacturing technology, with its own design rules", CYAN),
        ("A14", "TSMC's name for its 1.4nm-class generation (A = angstrom)", GOLD),
        ("Name", "Today the number is a label, not the measured size of any one transistor part", VIOLET),
    ], 140, 16, 180, 50, 31)
    box(img, y + 6, "FOR VLSI ENGINEERS",
        "Compare nodes by density, speed, power and cost, not by the name alone.", VIOLET)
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


cover(); happened(2); money(3); confusion(4); roadmap(5); scale(6); term(7); cta(8)
print("ok")
