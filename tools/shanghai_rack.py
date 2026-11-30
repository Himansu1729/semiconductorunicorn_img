import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 9
LABEL = "EXPORT CONTROLS  •  AI RACKS"
BOX_H = 236


def footer(d):
    d.text((72 * S, (H - 96) * S), HANDLE, font=F("Inter-Bold.otf", 28), fill=WHITE)
    t = "SWIPE  →"; f = F("Inter-Bold.otf", 26)
    d.text((W * S - 72 * S - f.getlength(t), (H - 94) * S), t, font=f, fill=CYAN)


def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 1130, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  30 NOV 2026"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    fh = F("Inter-ExtraBold.otf", 96)
    y = 262
    for line, col in [("A restricted", WHITE), ("Nvidia AI rack,", WHITE), ("reported in", CYAN), ("Shanghai", CYAN)]:
        assert fh.getlength(line) / S <= 936, line
        d.text((72 * S, y * S), line, font=fh, fill=col)
        y += 108
    y = text_block(d, 72, y + 28, "A loan filing, a serial number, and what the server maker says happened.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 870, y
    chip_graphic(img, 540, 1055, 250)
    d = ImageDraw.Draw(img)
    footer(d)
    finish(img, "slide_01.png")


def base(idx, seed, head, tag, title, accent):
    img = gradient()
    glow(img, 950, 220, 320, accent, 50); traces(img, seed, 26)
    d = ImageDraw.Draw(img)
    chrome(img, d, idx, label=LABEL)
    fh = F("Inter-ExtraBold.otf", 104)
    assert fh.getlength(head) / S <= 936, head
    d.text((72 * S, 150 * S), head, font=fh, fill=accent)
    f_tag = F("Inter-Bold.otf", 28); tw = f_tag.getlength(tag) / S
    rrect(img, (72, 292, 72 + tw + 56, 346), 27, fill=accent, alpha=36, outline=accent + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 303 * S), tag, font=f_tag, fill=accent)
    y = text_block(d, 72, 392, title, F("Inter-ExtraBold.otf", 62), WHITE, 936, 76) + 14
    return img, d, y


def box(img, y, why_label, why, accent):
    top = max(y + 28, 920); bot = top + BOX_H
    assert bot < H - 120, (why_label, bot)
    rrect(img, (72, top, W - 72, bot), 28, fill=PANEL, alpha=235, outline=(48, 62, 118), width=2)
    rrect(img, (72, top, 84, bot), 6, fill=accent)
    d = ImageDraw.Draw(img)
    d.text((112 * S, (top + 28) * S), why_label, font=F("Inter-Bold.otf", 26), fill=accent)
    end = text_block(d, 112, top + 74, why, F("Inter-SemiBold.otf", 34), WHITE, 856, 49)
    assert end <= bot - 8, (why_label, end, bot)


def content(idx, seed, head, tag, title, body, why_label, why, accent=CYAN):
    img, d, y = base(idx, seed, head, tag, title, accent)
    y = text_block(d, 72, y + 4, body, F("Inter-Medium.otf", 38), MUTED, 936, 56)
    box(img, y, why_label, why, accent)
    finish(img, f"slide_{idx:02d}.png")


def rows(img, y, items, h, gap, bigw, bigsize, textsize=32):
    for big, small, col in items:
        rrect(img, (72, y, W - 72, y + h), 24, fill=PANEL, alpha=235, outline=(48, 62, 118), width=2)
        rrect(img, (72, y, 84, y + h), 6, fill=col)
        d = ImageDraw.Draw(img)
        fb = F("Inter-ExtraBold.otf", bigsize)
        assert fb.getlength(big) / S <= bigw, big
        d.text((112 * S, (y + h / 2) * S), big, font=fb, fill=col, anchor="lm")
        x = 112 + bigw + 28
        f = F("Inter-SemiBold.otf", textsize)
        lines = wrap(small, f, W - 100 - x)
        lh = textsize + 12
        assert len(lines) * lh <= h - 12, (small, lines)
        ty = y + h / 2 - (len(lines) - 1) * lh / 2
        for ln in lines:
            d.text((x * S, ty * S), ln, font=f, fill=WHITE, anchor="lm")
            ty += lh
        y += h + gap
    return y


def trace_slide(idx):
    img, d, y = base(idx, 1302, "TRACED", "HOW IT SURFACED", "Paperwork, then a lookup", GOLD)
    y = rows(img, y + 10, [
        ("1. Filing", "Chinese regulatory filings list the rack and its serial number", CYAN),
        ("2. Lookup", "The serial is checked in a public warranty database", VIOLET),
        ("3. Match", "It points to a Gigabyte GB300 NVL72 system", GOLD),
    ], 140, 16, 230, 46, 31)
    box(img, y - 12, "LIMITS OF THE EVIDENCE",
        "This is a paper trail, not a site inspection. Bloomberg reported it is unclear how the rack got there.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def hardware_slide(idx):
    img, d, y = base(idx, 1303, "72 + 36", "THE HARDWARE", "One rack, many processors", CYAN)
    y = rows(img, y + 10, [
        ("72", "Blackwell Ultra GPUs for AI training and inference", CYAN),
        ("36", "Grace CPUs, Nvidia's Arm-based server processors", VIOLET),
        ("~1.5 t", "Weight of the liquid-cooled rack, about 2 m tall", GOLD),
    ], 130, 16, 220, 58, 32)
    box(img, y - 8, "TERM: RACK-SCALE SYSTEM",
        "High-speed NVLink connections let the GPUs in the rack work together like one very large accelerator.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def gigabyte_slide(idx):
    img, d, y = base(idx, 1304, "29–30 NOV", "GIGABYTE'S ACCOUNT", "What the server maker says", GOLD)
    y = rows(img, y + 6, [
        ("Match", "Serial belongs to a sample unit sent to a Malaysian customer, late 2025", CYAN),
        ("Licence", "An export licence was obtained before that shipment", VIOLET),
        ("Route?", "The unit should not be in China, and it does not know how it could have got there", GOLD),
        ("Next", "It would halt shipments if a breach is found", CYAN),
    ], 100, 12, 200, 42, 29)
    box(img, y - 8, "STILL OPEN",
        "These are company statements, not independently verified. Gigabyte has not said that a breach occurred.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def efuse_slide(idx):
    img, d, y = base(idx, 1306, "eFUSE", "VLSI TERM", "How a chip can carry an ID", CYAN)
    y = text_block(d, 72, y, "A tiny on-chip link that can be blown once. Intact or blown stores a permanent bit.",
                   F("Inter-Medium.otf", 36), MUTED, 936, 50)
    top = y + 24
    bw, gap = 108, 30
    x = (W - (6 * bw + 5 * gap)) / 2
    for i, blown in enumerate([0, 1, 0, 0, 1, 1]):
        col = GOLD if blown else CYAN
        rrect(img, (x, top, x + bw, top + 150), 18, fill=PANEL, alpha=235, outline=col + (255,), width=2)
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        cx = x + bw / 2
        for a, b in [(14, 40), (110, 136)]:
            ld.rounded_rectangle([(cx - 30) * S, (top + a) * S, (cx + 30) * S, (top + b) * S], radius=6 * S, fill=col + (230,))
        if blown:
            ld.line([(cx * S, (top + 40) * S), (cx * S, (top + 62) * S)], fill=col + (255,), width=10 * S)
            ld.line([(cx * S, (top + 90) * S), (cx * S, (top + 110) * S)], fill=col + (255,), width=10 * S)
        else:
            ld.line([(cx * S, (top + 40) * S), (cx * S, (top + 110) * S)], fill=col + (255,), width=10 * S)
        img.paste(layer, (0, 0), layer)
        d = ImageDraw.Draw(img)
        d.text((cx * S, (top + 180) * S), "blown" if blown else "intact", font=F("Inter-Bold.otf", 26), fill=col, anchor="mm")
        x += bw + gap
    y = top + 218
    y = text_block(d, 72, y, "Common uses: chip ID, analog trimming, memory repair, security settings.",
                   F("Inter-SemiBold.otf", 32), WHITE, 936, 46)
    box(img, y - 6, "DON'T MIX THEM UP",
        "The reported Shanghai trace used the server's serial number from paperwork, not an on-chip ID.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def next_slide(idx):
    img, d, y = base(idx, 1307, "1–3 DEC", "WHAT'S NEXT", "Nvidia goes to Congress", GOLD)
    y = rows(img, y + 10, [
        ("1 Dec", "CEO Jensen Huang: closed-door interview with three House committees", CYAN),
        ("2 Dec", "Nvidia's general counsel due to face questions", VIOLET),
        ("3 Dec", "Public Senate Banking Committee hearing on export controls", GOLD),
    ], 140, 16, 190, 50, 31)
    box(img, y - 12, "KEEP IN MIND",
        "The House dates were set before this report. Bloomberg's account does not establish who moved the rack.", GOLD)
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
content(2, 1301, "27 NOV", "WHAT HAPPENED", "A filing points to a rack",
        "Bloomberg reported that a Shanghai company pledged an Nvidia GB300 NVL72 rack as collateral for a loan of 96 million yuan (about $14 million). US export rules restrict these Blackwell-class systems from going to China.",
        "NVIDIA", "Nvidia had not responded to questions from Bloomberg or Engadget when their reports ran.", CYAN)
trace_slide(3)
hardware_slide(4)
gigabyte_slide(5)
content(6, 1305, "WHY?", "WHY IT MATTERS", "Chips can move after delivery",
        "Export licences are checked before shipment, but hardware can change hands later. On 16 November, the US announced new licence rules for advanced AI chips going to several countries, including Malaysia. Gigabyte's shipment came earlier.",
        "WASHINGTON REACTS", "On 29 November, White House economic adviser Kevin Hassett said controls would need tightening if the reports are true.", GOLD)
efuse_slide(7)
next_slide(8)
cta(9)
print("ok")
