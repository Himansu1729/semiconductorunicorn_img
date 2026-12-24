import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "MEMORY LONG-TERM DEALS"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 61, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 480, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 24, 2026", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Memory deals", F("Inter-ExtraBold.otf", 118), WHITE, 940, 128)
    y = text_block(d, 72, y, "stretch to 7 years", F("Inter-ExtraBold.otf", 118), CYAN, 940, 128)
    y = text_block(d, 72, y + 24, "Samsung and SK hynix reportedly stretch AI-era supply contracts from 5 to 7 years.",
               F("Inter-Medium.otf", 40), MUTED, 900, 56)
    assert y < 840, y
    chip_graphic(img, 540, 1040, 300)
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
    f_head = F("Inter-ExtraBold.otf", 104)
    assert f_head.getlength(head) <= 936 * S, (idx, head)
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
    top = max(y + 36, 880); bot = top + 270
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
content(2, 201, "5 \u2192 7 YRS", "KOREAN MEDIA REPORT", "Longer contracts for big buyers",
        "Seoul Economic Daily reports Samsung and SK hynix raised the maximum term of long-term memory supply deals with Big Tech customers from five years to seven. Some renew yearly. The companies have not confirmed it.",
        "READ IT RIGHT", "This rests on industry sources, not company statements. Treat the details as reported, not official.", CYAN)
content(3, 202, "10 + 14", "CUSTOMERS SIGNED", "Who has locked in supply",
        "Reportedly, Samsung has long-term deals with 10 large customers and is negotiating with 10 more. SK hynix has signed 14 customers.",
        "WHY IT MATTERS", "AI data-center builders want memory guaranteed years ahead, not bought month to month.", GOLD)
content(4, 203, "70%", "SAMSUNG CAPACITY", "Volume already spoken for",
        "Reports say volumes secured through 2030 could reach up to 70% of Samsung's production capacity. SK hynix deals reportedly cover over 50% of its 2027-2028 capacity.",
        "SIGNAL", "Less memory is left for the open market, which is where smaller buyers shop.", CYAN)
content(5, 204, "$172B", "MICRON BACKLOG", "Micron's contracted backlog",
        "Micron's remaining performance obligations, the revenue it has contracted but not yet recognized, reached about $172 billion at the end of its fiscal Q1 2027, per its December report coverage.",
        "WHAT IT MEANS", "Memory makers now hold multi-year order books, a new feel for a famously cyclical industry.", GOLD)
content(6, 205, "CAUTION", "NOT A CYCLE-KILLER", "Contracts soften, not end, cycles",
        "Analysts quoted in Korean press note long-term deals can cushion downturns but not remove them. TrendForce still projects mild DRAM oversupply next year.",
        "WATCH", "How the contracts hold up in the next downturn is the real test.", CYAN)
content(7, 206, "VLSI TERM", "LTA", "Long-term agreement (LTA)",
        "A supply contract that fixes volumes for years, often with pricing formulas, floors or prepayments, so both chipmaker and buyer share the risk.",
        "WHY IT MATTERS", "It lets fabs justify building costly new capacity with demand already guaranteed.", GOLD)
cta(8)
print("ok")
