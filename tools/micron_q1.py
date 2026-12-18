import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "MICRON EARNINGS"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 71, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 560, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 17, 2026  \u2022  EARNINGS", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Micron's", F("Inter-ExtraBold.otf", 116), WHITE, 940, 134)
    y = text_block(d, 72, y, "$63.6B quarter", F("Inter-ExtraBold.otf", 116), CYAN, 940, 134)
    text_block(d, 72, y + 24, "Revenue is up about 4.7x in a year on AI memory demand. The numbers, and the chip terms behind them.",
               F("Inter-Medium.otf", 40), MUTED, 910, 56)
    chip_graphic(img, 540, 1040, 290)
    d = ImageDraw.Draw(img)
    d.text((72 * S, (H - 96) * S), HANDLE, font=F("Inter-Bold.otf", 28), fill=WHITE)
    t2 = "SWIPE  \u2192"; f2 = F("Inter-Bold.otf", 26)
    d.text((W * S - 72 * S - f2.getlength(t2), (H - 94) * S), t2, font=f2, fill=CYAN)
    finish(img, "slide_01.png")

def content(idx, seed, head, tag, title, body, why_label, why, accent=CYAN, stat=None, stat_cap=None):
    img = gradient()
    glow(img, 950, 220, 320, accent, 50); traces(img, seed, 26)
    d = ImageDraw.Draw(img)
    chrome(img, d, idx, label=LABEL)
    f_head = F("Inter-ExtraBold.otf", 104 if len(head) < 14 else 88)
    assert f_head.getlength(head) <= 936 * S, head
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
content(2, 72, "THE RESULT", "QUARTER ENDED DEC 3", "Record revenue for the memory maker",
        "Micron reported fiscal Q1 2027 revenue of $63.61B, versus $54.23B in the prior quarter and $13.64B a year earlier.",
        "BOTTOM LINE", "GAAP net income was $47.21B, or $41.19 per diluted share.", CYAN,
        stat="$63.6B", stat_cap="revenue, about 4.7x last year")
content(3, 73, "MARGINS", "PROFITABILITY", "Almost 87 cents of each dollar is gross profit",
        "GAAP gross margin was 86.7% and GAAP operating margin 82.9%. Operating cash flow came in at $48.25B.",
        "WHY SO HIGH", "Memory is tight, so chipmakers can charge far more per bit.", GOLD,
        stat="86.7%", stat_cap="GAAP gross margin")
content(4, 74, "BY BUSINESS", "FOUR UNITS, ALL UP", "Data center demand leads the way",
        "Cloud Memory $20.91B, Core Data Center $20.89B, Mobile and Client $13.49B, Automotive and Embedded $8.32B. All four grew sharply from a year ago.",
        "TAKEAWAY", "Cars and edge devices now add up to over $8B in a single quarter.", CYAN)
content(5, 75, "VLSI TERM", "HBM", "High-bandwidth memory",
        "HBM stacks several DRAM dies on top of each other and connects them with thousands of tiny vertical wires, so an AI accelerator can read data very fast.",
        "IN PLAIN WORDS", "A skyscraper of memory sitting right next to the GPU instead of far away on the board.", GOLD)
content(6, 76, "THE OUTLOOK", "NEXT QUARTER GUIDANCE", "Micron expects another record",
        "For fiscal Q2 it guides revenue of $68.0B, plus or minus $1.5B, with gross margin around 87% and non-GAAP EPS of $43.50, plus or minus $1.00.",
        "CEO VIEW", "Sanjay Mehrotra expects another record quarter.", CYAN,
        stat="$68B", stat_cap="FQ2 revenue guidance")
content(7, 77, "BUILDING MORE", "US EXPANSION", "Fabs and packaging in three states",
        "Micron is expanding US manufacturing in Idaho, Virginia and New York, including a new advanced packaging facility in Marcy, New York. Capex this quarter was $11.73B net.",
        "WHY PACKAGING", "Stacking and bonding memory is now as strategic as the wafer itself.", GOLD)
cta(8)
print("ok")
