import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 9
LABEL = "FOUNDRY RANKING Q3 2026"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 27, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 470, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d.text((100 * S, 164 * S), "TRENDFORCE  •  Q3", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Foundries hit", F("Inter-ExtraBold.otf", 118), WHITE, 940, 130)
    y = text_block(d, 72, y, "$60.94B", F("Inter-ExtraBold.otf", 160), CYAN, 940, 180)
    text_block(d, 72, y + 24, "A record quarter for the top 10 chip foundries. One company took most of the growth.",
               F("Inter-Medium.otf", 40), MUTED, 900, 56)
    chip_graphic(img, 540, 1040, 300)
    d = ImageDraw.Draw(img)
    d.text((72 * S, (H - 96) * S), HANDLE, font=F("Inter-Bold.otf", 28), fill=WHITE)
    t2 = "SWIPE  →"; f2 = F("Inter-Bold.otf", 26)
    d.text((W * S - 72 * S - f2.getlength(t2), (H - 94) * S), t2, font=f2, fill=CYAN)
    finish(img, "slide_01.png")

def table(idx):
    img = gradient()
    glow(img, 950, 220, 320, CYAN, 45); traces(img, 74, 22)
    d = ImageDraw.Draw(img)
    chrome(img, d, idx, label=LABEL)
    d.text((72 * S, 142 * S), "The top 10", font=F("Inter-ExtraBold.otf", 80), fill=WHITE)
    d.text((72 * S, 250 * S), "Q3 2026 revenue (US$) and change vs. Q2", font=F("Inter-Medium.otf", 32), fill=MUTED)
    rows = [("TSMC", "$46.70B", "+16.2%"), ("Samsung Foundry", "$3.43B", "+5.2%"), ("SMIC", "$3.19B", "+6.1%"),
            ("UMC", "$2.32B", "+6.7%"), ("GlobalFoundries", "$1.90B", "+6.3%"), ("HuaHong Group", "$1.42B", "+11.3%"),
            ("Tower", "$526M", "+14.4%"), ("Nexchip", "$498M", "+11.2%"), ("VIS", "$491M", "+8.9%"), ("PSMC", "$467M", "+8.0%")]
    y = 308
    for i, (n, rev, q) in enumerate(rows):
        col = GOLD if i == 0 else WHITE
        rrect(img, (72, y, W - 72, y + 78), 18, fill=PANEL, alpha=235, outline=(48, 62, 118), width=2)
        d = ImageDraw.Draw(img)
        f = F("Inter-Bold.otf", 34)
        d.text((100 * S, (y + 18) * S), f"{i + 1}", font=f, fill=CYAN)
        d.text((176 * S, (y + 18) * S), n, font=f, fill=col)
        d.text((800 * S - f.getlength(rev), (y + 18) * S), rev, font=f, fill=col)
        d.text((980 * S - f.getlength(q), (y + 18) * S), q, font=f, fill=CYAN)
        y += 88
    d.text((72 * S, 1198 * S), "Source: TrendForce, Dec 10, 2026", font=F("Inter-Medium.otf", 26), fill=MUTED)
    finish(img, f"slide_{idx:02d}.png")

def content(idx, seed, head, tag, title, body, why_label, why, accent=CYAN, stat=None, stat_cap=None):
    img = gradient()
    glow(img, 950, 220, 320, accent, 50); traces(img, seed, 26)
    d = ImageDraw.Draw(img)
    chrome(img, d, idx, label=LABEL)
    f_head = F("Inter-ExtraBold.otf", 104)
    d.text((72 * S, 150 * S), head, font=f_head, fill=accent)
    f_tag = F("Inter-Bold.otf", 28); tw = f_tag.getlength(tag) / S
    rrect(img, (72, 292, 72 + tw + 56, 346), 27, fill=accent, alpha=36, outline=accent + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 303 * S), tag, font=f_tag, fill=accent)
    y = text_block(d, 72, 392, title, F("Inter-ExtraBold.otf", 66), WHITE, 936, 78) + 14
    if stat:
        fs = F("Inter-ExtraBold.otf", 150)
        d.text((72 * S, (y + 4) * S), stat, font=fs, fill=GOLD)
        sw = fs.getlength(stat) / S
        text_block(d, 72 + sw + 28, y + 40, stat_cap, F("Inter-SemiBold.otf", 34), WHITE, 936 - sw - 28, 46)
        y += 190
    y = text_block(d, 72, y + 4, body, F("Inter-Medium.otf", 38), MUTED, 936, 56)
    top = max(y + 36, 880); bot = top + 236
    assert bot < H - 120, (idx, bot)
    rrect(img, (72, top, W - 72, bot), 28, fill=PANEL, alpha=235, outline=(48, 62, 118), width=2)
    rrect(img, (72, top, 84, bot), 6, fill=accent)
    d = ImageDraw.Draw(img)
    d.text((112 * S, (top + 30) * S), why_label, font=F("Inter-Bold.otf", 26), fill=accent)
    text_block(d, 112, top + 76, why, F("Inter-SemiBold.otf", 36), WHITE, 850, 52)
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
content(2, 61, "$60.94B", "JULY - SEPTEMBER 2026", "A new record for foundries",
        "TrendForce says the top 10 foundries earned a combined US$60.94 billion in Q3 2026, up 13.9% from about US$53.49 billion in Q2.",
        "WHY IT HAPPENED", "More advanced-node shipments and price increases on mature nodes.", CYAN)
content(3, 62, "74%", "TSMC'S MARKET SHARE", "TSMC pulls further ahead",
        "TSMC earned over US$46.7 billion, up 16.2% in one quarter. Its share of the foundry market rose from 72.5% to 74%. New iPhones and new AI chips drove it.",
        "QUICK MATH", "TSMC added about $6.5B of the top 10's $7.5B increase. That is roughly 87% of the growth.", GOLD)
table(4)
content(5, 63, "5.4% vs 5.1%", "THE RACE FOR #2", "Samsung stays just ahead of SMIC",
        "Samsung Foundry: US$3.43B, helped by 4nm base dies for its own HBM4 memory. SMIC: US$3.19B, helped by AI-related chips and price increases.",
        "READ IT RIGHT", "Both grew revenue, yet both lost share, because TSMC grew much faster.", CYAN)
content(6, 64, "+14.4%", "BEYOND THE GIANTS", "Smaller foundries grew too",
        "Tower grew 14.4% on silicon photonics and SiGe demand. HuaHong rose 11.3% and Nexchip 11.2%. Nexchip moved up to 8th, passing VIS.",
        "WHY IT MATTERS", "AI also needs power, optical and controller chips, not only leading-edge processors.", GOLD)
content(7, 65, "NEXT: Q4", "TRENDFORCE OUTLOOK", "What TrendForce expects",
        "5/4nm and newer lines at TSMC and Samsung should stay fully used. Mature lines should stay busy, though consumer orders may be trimmed at times. 8-inch wafer capacity remains short.",
        "FORECAST", "Wafer price increases should lift top-10 revenue again. This is an outlook, not a result.", CYAN)
content(8, 66, "VLSI TERM", "FOUNDRY", "Foundry vs. fabless",
        "A fabless company designs chips but owns no factory. A foundry manufactures those designs on silicon wafers for its customers.",
        "IN PLAIN WORDS", "The designer draws the blueprint. The foundry builds it.", GOLD)
cta(9)
print("ok")
