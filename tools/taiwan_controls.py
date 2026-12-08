"""Taiwan weighs tighter chip export controls (8 Dec 2026). Sources: Taipei Times (7 Dec), Reuters via WSAU (6-7 Dec), SupplyChainBrain (7 Dec), Kirkland and Akin alerts on the BIS rule, Federal Register (3A090), GPUSmith (TPP formula)."""
import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "EXPORT CONTROLS  •  TAIWAN"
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
    traces(img, 1901, 40)
    d = ImageDraw.Draw(img)
    f = F("Inter-Bold.otf", 30); t = "CHIP NEWS  •  POLICY"
    rrect(img, (72, 150, 72 + f.getlength(t) / S + 56, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), t, font=f, fill=CYAN)
    label(d, 66, 270, "Taiwan", 190, CYAN, "ExtraBold")
    label(d, 72, 500, "weighs tighter", 96, WHITE, "ExtraBold")
    label(d, 72, 612, "chip controls", 96, WHITE, "ExtraBold")
    y = text_block(d, 72, 754, "Taipei is reviewing which advanced chips and tech goods should need an export license.",
                   F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 890, y
    chip_graphic(img, 540, 1075, 240)
    d = ImageDraw.Draw(img)
    footer(d)
    finish(img, "slide_01.png")


def happened(idx):
    img, d, y = base(idx, 1902, "6 DEC", "WHAT HAPPENED", "The economy ministry's signal", CYAN)
    y = rows(img, y + 14, [
        ("Plan", "Considering wider export controls on advanced chips and other high-tech goods", CYAN),
        ("Why", "To align with US measures and Taiwan's commitments under a trade agreement with the US", GOLD),
        ("Stage", "Consulting industry. No product list or start date published yet", VIOLET),
    ], 140, 14, 170, 46, 30)
    box(img, y + 6, "READ IT RIGHT",
        "This is a review, not a new rule. Taiwan has not announced any new restriction yet.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def why_now(idx):
    img, d, y = base(idx, 1903, "9", "WHY NOW", "Alleged AI server diversion", GOLD)
    y = rows(img, y + 14, [
        ("9", "People indicted in August over illegal AI server exports to China, incl. Nvidia and Super Micro staff", GOLD),
        ("More", "Several other cases are under judicial investigation, the ministry says", CYAN),
        ("US", "The ministry says it is cooperating with US authorities on transshipment", VIOLET),
        ("18", "Export-control briefings held for companies so far in 2026", CYAN),
    ], 100, 10, 150, 50, 28)
    box(img, y + 4, "KEEP IN MIND",
        "An indictment is an accusation, not a conviction. Court outcomes are still to come.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def us_rule(idx):
    img, d, y = base(idx, 1904, "19 NOV", "THE US BACKDROP", "A tighter US rule came first", VIOLET)
    y = rows(img, y + 14, [
        ("Rule", "A US Commerce (BIS) interim final rule took effect on 19 Nov 2026", CYAN),
        ("5", "New license destinations: Singapore, Malaysia, Thailand, Indonesia, Brazil", GOLD),
        ("Fabs", "Foundries and packagers face license needs for some advanced chips from unapproved designers", VIOLET),
    ], 140, 14, 170, 46, 30)
    box(img, y + 6, "ONE CARVE-OUT",
        "In those five countries, end users with a US headquarters or US parent do not need the new license.", VIOLET)
    finish(img, f"slide_{idx:02d}.png")


def impact(idx):
    img, d, y = base(idx, 1905, "20-25%", "INDUSTRY IMPACT", "Server makers react to US rule", CYAN)
    y = rows(img, y + 14, [
        ("Gigabyte", "Southeast Asia is about 20-25% of its server business. Some orders await licenses", GOLD),
        ("Quanta", "Says its operations are not affected. Wistron says the same", CYAN),
        ("Inventec", "Sees limited impact, as does Compal", VIOLET),
    ], 140, 14, 210, 40, 30)
    box(img, y + 6, "SOURCE NOTE",
        "Company views as reported by Taipei Times on 7 Dec. They concern the US rule, not a Taiwan one.", CYAN)
    finish(img, f"slide_{idx:02d}.png")


def vlsi(idx):
    img, d, y = base(idx, 1906, "TPP", "VLSI TERM OF THE DAY", "How US rules score an AI chip", GOLD)
    y = rows(img, y + 14, [
        ("TPP", "Total processing performance: 2 x MacTOPS x bit length of the operation", CYAN),
        ("PD", "Performance density: TPP divided by the die area in mm²", VIOLET),
        ("4800", "TPP at or above this is controlled under US class 3A090.a", GOLD),
        ("1600", "Also controlled from this TPP if PD is 5.92 or higher", GOLD),
    ], 100, 10, 150, 48, 28)
    box(img, y + 4, "FOR VLSI ENGINEERS",
        "MAC count, clock, precision and die area are design choices. They also help decide export class.", GOLD)
    finish(img, f"slide_{idx:02d}.png")


def watch(idx):
    img, d, y = base(idx, 1907, "WATCH", "WHAT TO WATCH NEXT", "Signals to follow", CYAN)
    y = rows(img, y + 14, [
        ("List", "Which chips and goods does Taiwan name, and from what date?", CYAN),
        ("Scope", "Do the rules reach complete AI servers and third-country routes?", GOLD),
        ("10 Dec", "Nvidia CEO Jensen Huang is due at a classified US House intelligence hearing", VIOLET),
    ], 140, 14, 170, 44, 30)
    box(img, y + 6, "BOTTOM LINE",
        "Export control is now part of the chip supply chain, from design house to server rack.", CYAN)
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


cover(); happened(2); why_now(3); us_rule(4); impact(5); vlsi(6); watch(7); cta(8)
print("ok")
