"""AWS Trainium4 targets + Trainium3SR carousel (re:Invent, 1-2 Dec 2026). Sources: About Amazon (primary), Forbes, Data Center Knowledge, CASRAI, LavX."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 9
LABEL = "AWS re:INVENT 2026  •  AI SILICON"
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
    traces(img, 1401, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  AWS re:INVENT 2026"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 72, 256, "Amazon's next AI chip:", 76, WHITE, "ExtraBold")
    label(d, 66, 350, "10x", 230, CYAN, "ExtraBold", maxw=950)
    label(d, 72, 605, "the compute target", 76, WHITE, "ExtraBold")
    y = text_block(d, 72, 726, "Trainium4 gets bigger goals, and a new SRAM-based chip joins Trainium3.",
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



def happened(idx):
    img, d, y = base(idx, 1402, "NEWS", "WHAT HAPPENED", "Two AI chip updates from AWS", CYAN)
    y = text_block(d, 72, y, "Announced around the re:Invent cloud conference in Las Vegas, 1 Dec 2026.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    y = rows(img, y + 20, [
        ("Trn4", "Next-gen AI chip: higher targets, due in the second half of 2027", CYAN),
        ("Trn3SR", "New SRAM-based inference setup that works with Trainium3. Limited preview now", GOLD),
    ], 160, 18, 220, 52, 33)
    box(img, y + 10, "TERM: AI ACCELERATOR",
        "A chip built to run the heavy math of AI models much more efficiently than a general-purpose CPU.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def numbers(idx):
    img, d, y = base(idx, 1403, "Trn4", "KEY NUMBERS vs TRAINIUM3", "What Amazon is targeting", GOLD)
    y = rows(img, y + 14, [
        ("10x", "Compute (FP4, a 4-bit number format)", CYAN),
        ("5x", "Memory bandwidth", GOLD),
        ("2x", "Memory capacity", VIOLET),
        ("2x", "Power efficiency", CYAN),
    ], 104, 14, 150, 58, 33)
    box(img, y, "KEEP IN MIND",
        "These are company targets for a chip that has not launched. They are not independent benchmarks.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def raised(idx):
    img, d, y = base(idx, 1404, "UP", "THE BAR MOVED", "Higher than last year's goals", VIOLET)
    y = text_block(d, 72, y, "Multiple of Trainium3: Dec 2025 goal vs Dec 2026 target.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    for name, old, new, top in [("COMPUTE", 6, 10, y + 22), ("MEMORY BANDWIDTH", 4, 5, y + 222)]:
        d = ImageDraw.Draw(img)
        label(d, 72, top, name, 30, WHITE, "Bold")
        hbars(img, top + 40, [("2025 goal", old, ("at least 6x" if old == 6 else "4x"), (90, 106, 160)),
                              ("2026 target", new, f"{new}x", GOLD)], 10, 64, 230, 480)
    box(img, y + 430, "WHY BANDWIDTH MATTERS",
        "Large AI models are often limited by how fast data reaches the compute units, not by math alone.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def split(idx):
    img, d, y = base(idx, 1405, "2 CHIPS", "TRAINIUM3 + TRAINIUM3SR", "One answer, split in two jobs", CYAN)
    y = rows(img, y + 14, [
        ("Prefill", "Trainium3 reads and processes your prompt", CYAN),
        ("Decode", "The SRAM-based chip generates the reply, token by token", GOLD),
    ], 150, 18, 210, 48, 33)
    d = ImageDraw.Draw(img)
    y = text_block(d, 72, y + 12, "Trn3SR uses no HBM. One system has 512 GB of SRAM.",
                   F("Inter-SemiBold.otf", 36), WHITE, 936, 52)
    box(img, y + 6, "TERM: DISAGGREGATED INFERENCE",
        "Running the two phases of an AI reply on different hardware, each suited to its job.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def speed(idx):
    img, d, y = base(idx, 1406, "2,200", "SPEED CLAIM", "Up to 2,200 output tokens/sec", GOLD)
    y = text_block(d, 72, y, "Amazon's figures for its own Ergo reasoning model.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    vbars(img, y + 20, 820, [
        (400, "400+", "Trainium3", "alone", CYAN, False),
        (2200, "up to 2,200", "Trn3 + Trn3SR", "paired", GOLD, False),
    ], 2200, bw=250)
    box(img, 900 - 24, "TERM: TOKEN",
        "A small chunk of text, often part of a word. Tokens per second shows how fast a reply appears.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def term(idx):
    img, d, y = base(idx, 1407, "SRAM", "VLSI TERM OF THE DAY", "SRAM vs HBM, in plain words", VIOLET)
    y = rows(img, y + 14, [
        ("SRAM", "Memory on the logic die, typically 6 transistors per bit. Very fast, but takes lots of area", CYAN),
        ("HBM", "Stacked DRAM dies placed next to the processor. Much more capacity, but farther away", GOLD),
    ], 190, 18, 160, 48, 32)
    box(img, y + 20, "THE TRADE-OFF",
        "Decoding reads model weights again and again, so fast memory helps. The catch: fitting enough of it.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def why(idx):
    img, d, y = base(idx, 1408, "WHY?", "WHY IT MATTERS FOR ENGINEERS", "Memory is shaping chip design", CYAN)
    y = rows(img, y + 14, [
        ("Design", "Inference is getting its own silicon, tuned for a single phase", CYAN),
        ("Memory", "SRAM, HBM and bandwidth choices now define an AI chip", GOLD),
        ("In-house", "Cloud firms design their own chips, which needs VLSI talent", VIOLET),
    ], 130, 14, 220, 40, 30)
    box(img, y + 6, "SCALE CHECK",
        "Amazon says its custom chips (Trainium, Graviton, Nitro) passed a $25B annual revenue run rate in Q2 2026.", CYAN)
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
happened(2); numbers(3); raised(4); split(5); speed(6); term(7); why(8); cta(9)
print("ok")
