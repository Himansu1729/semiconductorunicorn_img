import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "MATCH ACT  •  ASML"
BOX_H = 236


def footer(d):
    d.text((72 * S, (H - 96) * S), HANDLE, font=F("Inter-Bold.otf", 28), fill=WHITE)
    t = "SWIPE  →"; f = F("Inter-Bold.otf", 26)
    d.text((W * S - 72 * S - f.getlength(t), (H - 94) * S), t, font=f, fill=CYAN)


def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 129, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP POLICY  •  NOV 2026"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    fh = F("Inter-ExtraBold.otf", 98)
    y = 262
    for line, col in [("The Dutch say", WHITE), ("no to a US", WHITE), ("chip-tool bill", CYAN)]:
        assert fh.getlength(line) / S <= 936, line
        d.text((72 * S, y * S), line, font=fh, fill=col)
        y += 112
    y = text_block(d, 72, y + 30, "The MATCH Act would tighten limits on what ASML can sell to China, and service there.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 830, y
    chip_graphic(img, 540, 1030, 270)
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


def bill_slide(idx):
    img, d, y = base(idx, 1292, "THE BILL", "WHAT IT WOULD DO", "Three key measures", GOLD)
    y = rows(img, y + 10, [
        ("Exports", "Country-wide curbs on DUV immersion lithography tools going to China", CYAN),
        ("Service", "Licences needed to service tools inside targeted Chinese fabs", VIOLET),
        ("150 days", "For allies to match after enactment, or US rules could reach their exports", GOLD),
    ], 140, 16, 230, 48, 30)
    box(img, y - 12, "WHO IS TARGETED",
        "Reports name fabs of SMIC, Huawei, Hua Hong, CXMT and YMTC. The final text may differ from earlier drafts.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def status_slide(idx):
    img, d, y = base(idx, 1293, "NOT LAW", "WHERE IT STANDS", "Still moving through Congress", CYAN)
    y = rows(img, y + 8, [
        ("April", "Introduced in the House and the Senate", CYAN),
        ("22 Apr", "House Foreign Affairs Committee advances it", VIOLET),
        ("Mid-Dec", "Possible vote tied to the annual defence bill (NDAA)", GOLD),
        ("14–15 Dec", "G20 summit in Miami, where the Dutch PM plans to raise it", CYAN),
    ], 100, 12, 240, 46, 30)
    box(img, y - 8, "KEEP IN MIND",
        "The bill can still change or be dropped. Reports differ on whether it is already attached to the NDAA.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def numbers_slide(idx):
    img, d, y = base(idx, 1294, "~20%", "KEY NUMBERS", "Why ASML has a lot at stake", GOLD)
    y = text_block(d, 72, y, "China's expected share of ASML's 2026 revenue: about a fifth.",
                   F("Inter-Medium.otf", 36), MUTED, 936, 50) + 18
    d.text((72 * S, y * S), "China's share of ASML net system sales", font=F("Inter-Bold.otf", 28), fill=WHITE)
    y += 56
    for q, v, col in [("Q2 2026", 14, CYAN), ("Q3 2026", 23, GOLD)]:
        d = ImageDraw.Draw(img)
        d.text((72 * S, (y + 36) * S), q, font=F("Inter-SemiBold.otf", 32), fill=MUTED, anchor="lm")
        w = 600 * v / 23
        rrect(img, (250, y, 250 + w, y + 72), 14, fill=col, alpha=235)
        d = ImageDraw.Draw(img)
        d.text(((250 + w + 22) * S, (y + 36) * S), f"{v}%", font=F("Inter-ExtraBold.otf", 46), fill=col, anchor="lm")
        assert 250 + w + 22 + F("Inter-ExtraBold.otf", 46).getlength(f"{v}%") / S <= W - 72
        y += 96
    box(img, y, "EUV VS DUV",
        "ASML has never been allowed to ship its EUV tools to China. This fight is about older DUV immersion machines.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def term_slide(idx):
    img, d, y = base(idx, 1295, "DUVi", "VLSI TERM", "Immersion lithography", CYAN)
    y = text_block(d, 72, y, "Scanners print patterns with 193 nm light. Water between lens and wafer lets them resolve finer lines.",
                   F("Inter-Medium.otf", 34), MUTED, 936, 48)
    top = y + 22
    cx = 330
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    def poly(pts, fill): ld.polygon([(a * S, b * S) for a, b in pts], fill=fill)
    poly([(cx - 150, top), (cx + 150, top), (cx + 70, top + 110), (cx - 70, top + 110)], VIOLET + (150,))
    poly([(cx - 70, top + 114), (cx + 70, top + 114), (cx + 24, top + 164), (cx - 24, top + 164)], CYAN + (120,))
    for dx in (-40, 0, 40):
        ld.line([((cx + dx) * S, (top + 8) * S), (cx * S, (top + 186) * S)], fill=GOLD + (255,), width=3 * S)
    ld.rounded_rectangle([(cx - 100) * S, (top + 164) * S, (cx + 100) * S, (top + 188) * S], radius=10 * S, fill=CYAN + (110,))
    ld.rounded_rectangle([(cx - 250) * S, (top + 190) * S, (cx + 250) * S, (top + 218) * S], radius=8 * S, fill=(150, 165, 200, 255))
    img.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30)
    for label, ly, col in [("Lens", top + 50, VIOLET), ("Water", top + 142, CYAN), ("Wafer", top + 204, WHITE)]:
        d.line([((cx + (160 if label == "Lens" else 120 if label == "Water" else 262)) * S, ly * S), (640 * S, ly * S)], fill=(80, 96, 150), width=2 * S)
        d.text((660 * S, ly * S), label, font=f, fill=col, anchor="lm")
    y = top + 244
    d.text((72 * S, y * S), "38 nm resolution: ASML's NXT:1980Fi spec", font=F("Inter-Bold.otf", 32), fill=GOLD)
    y += 50
    box(img, y, "MULTI-PATTERNING",
        "Splitting one layer into several exposures prints finer features, enough for 7 nm-class chips, reports say.", CYAN)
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
content(2, 1291, "NO.", "WHAT HAPPENED", "The Hague draws a line",
        "On 26 November, Dutch Trade Minister Sjoerd Sjoerdsma told parliament the government opposes the MATCH Act and its reach beyond US borders. If it passes, he said, the Netherlands will do all it can to stop it being implemented.",
        "NEXT STEP", "On 27 November, Prime Minister Rob Jetten said he will raise the bill with President Trump at the G20 summit.", CYAN)
bill_slide(3)
status_slide(4)
numbers_slide(5)
term_slide(6)
content(7, 1296, "WHY?", "WHY IT MATTERS", "More than new tool sales",
        "Lithography scanners need calibration, repairs and software updates. The bill's definition of servicing covers all of these, so limits could affect machines already installed, not only future orders.",
        "TWO VIEWS", "Backers say it closes export-control gaps on China. Dutch PM Rob Jetten calls it disproportionate and unacceptable.", GOLD)
cta(8)
print("ok")
