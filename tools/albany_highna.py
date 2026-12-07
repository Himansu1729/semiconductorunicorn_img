"""Albany high-NA EUV center carousel (7 Dec 2026). Sources: NY Governor release (30 Nov), Finger Lakes 1, ASML product and story pages, SemiEngineering (4 Dec)."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "HIGH-NA EUV  •  ALBANY"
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
    traces(img, 1801, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  LITHOGRAPHY"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 72, 256, "Albany opens a", 78, WHITE, "ExtraBold")
    label(d, 66, 350, "High-NA", 190, CYAN, "ExtraBold")
    label(d, 72, 580, "EUV lab", 120, WHITE, "ExtraBold")
    y = text_block(d, 72, 740, "The first publicly owned high-NA EUV center in North America has run its first wafers.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 880, y
    chip_graphic(img, 540, 1075, 240)
    d = ImageDraw.Draw(img)
    footer(d)
    finish(img, "slide_01.png")


def happened(idx):
    img, d, y = base(idx, 1802, "30 NOV", "WHAT HAPPENED", "NY Creates opens the center", CYAN)
    y = rows(img, y + 14, [
        ("Where", "Albany NanoTech Complex, New York, announced 30 Nov 2026", CYAN),
        ("Tool", "An ASML TWINSCAN EXE:5200B high-NA EUV scanner", GOLD),
        ("Status", "First light reached, first wafers run, qualification due within days", VIOLET),
    ], 140, 14, 170, 46, 30)
    box(img, y + 6, "WHY IT MATTERS",
        "Partners get access to next-generation lithography for R&D at a public site in the US.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def numbers(idx):
    img, d, y = base(idx, 1803, "$10B", "KEY NUMBERS", "Who is paying and who is in", GOLD)
    y = rows(img, y + 14, [
        ("$10B", "Total initiative, first announced by New York in December 2023", GOLD),
        ("$1B", "From New York State through Empire State Development", CYAN),
        ("$9B", "Private industry investment", VIOLET),
        ("5", "Named partners: ASML, Tokyo Electron, IBM, Applied Materials, Micron", CYAN),
    ], 100, 10, 150, 56, 28)
    box(img, y + 4, "NEXT MILESTONE",
        "The NanoFab Reflection cleanroom building is slated to finish construction in early 2027.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def specs(idx):
    img, d, y = base(idx, 1804, "0.55", "THE TECH", "What high-NA changes", VIOLET)
    y = rows(img, y + 14, [
        ("NA", "0.55 on high-NA, up from 0.33 on today's EUV scanners", CYAN),
        ("CD", "Resolution of 8 nm, versus 13 nm on current EUV (ASML figures)", GOLD),
        ("Optic", "Anamorphic: 4x shrink in one direction, 8x in the other", VIOLET),
        ("Field", "Half the exposure field, so large chips need stitching", CYAN),
    ], 100, 10, 150, 44, 28)
    box(img, y + 4, "TRADE-OFF",
        "Finer patterns in one shot, but smaller fields mean more exposures per wafer.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def vlsi(idx):
    img, d, y = base(idx, 1805, "NA", "VLSI TERM OF THE DAY", "Numerical aperture, simply", GOLD)
    y = rows(img, y + 14, [
        ("NA", "How wide a cone of light the lens collects. Wider means sharper detail", CYAN),
        ("Rule", "Smallest feature scales with wavelength divided by NA", GOLD),
        ("EUV", "The wavelength is fixed at 13.5 nm, so raising NA is the lever", VIOLET),
    ], 140, 14, 150, 46, 30)
    box(img, y + 6, "FOR VLSI ENGINEERS",
        "Denser layouts mean fewer multi-patterning steps. Layout rules for the node follow the scanner.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def context(idx):
    img, d, y = base(idx, 1806, "2026", "CONTEXT", "Not the only high-NA tool", CYAN)
    y = rows(img, y + 14, [
        ("Albany", "Publicly owned and open to partners for R&D once qualified", CYAN),
        ("ASML", "The EXE:5200B is its second 0.55 NA system line, after the EXE:5000", GOLD),
        ("Fabs", "Other sites also run high-NA, such as SK hynix in South Korea (reported)", VIOLET),
    ], 140, 14, 170, 46, 30)
    box(img, y + 6, "KEEP IN MIND",
        "A research center is not a production fab. Volume production is a separate step.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def takeaway(idx):
    img, d, y = base(idx, 1807, "WATCH", "WHAT TO WATCH NEXT", "Signals to follow in 2027", GOLD)
    y = rows(img, y + 14, [
        ("Qual", "Does the tool finish qualification and open to partners as planned?", CYAN),
        ("Data", "Do partners publish resist, mask or overlay results from Albany?", GOLD),
        ("Build", "Is NanoFab Reflection finished in early 2027?", VIOLET),
    ], 140, 14, 170, 46, 30)
    box(img, y + 6, "BOTTOM LINE",
        "Lithography is the pacing item for new nodes. Open access to high-NA widens who can learn on it.", GOLD)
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


cover(); happened(2); numbers(3); specs(4); vlsi(5); context(6); takeaway(7); cta(8)
print("ok")
