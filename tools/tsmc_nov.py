import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 9
LABEL = "TSMC NOV 2026 SALES"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 17, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 400, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d.text((100 * S, 164 * S), "DEC 10, 2026", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "TSMC's Nov", F("Inter-ExtraBold.otf", 128), WHITE, 940, 136)
    y = text_block(d, 72, y, "sales +63.5%", F("Inter-ExtraBold.otf", 118), CYAN, 940, 128)
    text_block(d, 72, y + 24, "November revenue reached NT$561.91B. Year-to-date sales passed NT$5 trillion for the first time.",
               F("Inter-Medium.otf", 40), MUTED, 900, 56)
    chip_graphic(img, 540, 1040, 300)
    d = ImageDraw.Draw(img)
    d.text((72 * S, (H - 96) * S), HANDLE, font=F("Inter-Bold.otf", 28), fill=WHITE)
    t2 = "SWIPE  →"; f2 = F("Inter-Bold.otf", 26)
    d.text((W * S - 72 * S - f2.getlength(t2), (H - 94) * S), t2, font=f2, fill=CYAN)
    finish(img, "slide_01.png")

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
content(2, 61, "NT$561.91B", "NOVEMBER 2026", "TSMC's sales in one month",
        "TSMC reported consolidated revenue of about NT$561.91 billion for November, published on Dec 10, 2026. That is roughly NT$18.7B of sales per day.",
        "READ IT RIGHT", "Monthly sales are an early read on demand, before the quarterly earnings call.", CYAN)
content(3, 62, "+63.5%", "YEAR OVER YEAR", "Up almost two-thirds on last year",
        "November 2025 revenue was about NT$343.61B, so the same month a year later is up 63.5%. October's gain was 59.7%.",
        "WHY IT MATTERS", "AI accelerators keep pulling more wafers through TSMC's most advanced nodes.", GOLD)
content(4, 63, "-4.3%", "MONTH OVER MONTH", "A small dip from October",
        "November came in 4.3% below October's NT$586.89B. Together the two months total about NT$1,148.8B.",
        "READ IT RIGHT", "Monthly numbers swing with shipment timing, so one soft month is not a trend.", CYAN)
content(5, 64, "NT$5,047.52B", "JANUARY - NOVEMBER", "Eleven months in: up 45.3%",
        "Cumulative 2026 revenue through November was about NT$5,047.52 billion, 45.3% above the NT$3,474.05B of the same period in 2025.",
        "MILESTONE", "It is the first time TSMC's year-to-date sales have passed NT$5 trillion.", GOLD)
content(6, 65, "+32.5%", "VS. ALL OF 2025", "Already past last year's total",
        "TSMC's full-year 2025 revenue was NT$3,809.05B. With a month still to go, 2026 sales are already about 32.5% higher.",
        "QUICK MATH", "NT$5,047.52B / NT$3,809.05B = 1.325, so 2026 is about 32.5% ahead before December.", CYAN)
content(7, 66, "VLSI TERM", "PROCESS NODE", "What is a node like '3nm'?",
        "A node is a generation of a fab's manufacturing process. Each new node packs more transistors into the same area and uses less power.",
        "IN PLAIN WORDS", "'3nm' is a product name, not a measured size. No feature on the chip is exactly 3 nm.", GOLD)
content(8, 67, "WATCH", "WHAT'S NEXT", "Three things to watch",
        "1) December sales, due in early January. 2) Q4 results in January vs. guidance of US$52.3-54.3B. 3) TSMC's 2027 capex plan.",
        "NOT ADVICE", "This is a summary of company-reported figures, not investment advice.", CYAN)
cta(9)
print("ok")
