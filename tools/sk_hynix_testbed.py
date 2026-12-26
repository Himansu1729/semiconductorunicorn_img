import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "SK HYNIX AI TESTBED"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 71, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 560, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 22, 2026  \u2022  REPORTED", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "SK hynix's", F("Inter-ExtraBold.otf", 116), WHITE, 940, 134)
    y = text_block(d, 72, y, "AI testbed", F("Inter-ExtraBold.otf", 116), CYAN, 940, 134)
    text_block(d, 72, y + 24, "Reportedly a Silicon Valley lab to test memory next to Nvidia and AMD AI chips. The facts, and the terms behind them.",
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
content(2, 82, "THE NEWS", "REPORTED DEC 22", "A testbed in San Jose",
        "Industry reports say SK hynix is fitting out part of a building in southern San Jose to test its memory with customers' AI chips. SK hynix bought it in April.",
        "NOT CONFIRMED", "Based on industry reports and job postings, not a company announcement.", CYAN,
        stat="$49.5M", stat_cap="paid for the building")
content(3, 83, "SCALE", "BUILT IN PHASES", "Sized like a small data center",
        "The building is about 10,000 m\u00b2 (roughly 3,100 pyeong). The lab is tentatively called the SK AI Testbed and will be equipped in stages.",
        "WHY IT MATTERS", "A real data-center setting shows how memory behaves under AI load.", VIOLET,
        stat="1-5 MW", stat_cap="AI data-center setups")
content(4, 84, "THE TESTS", "LLM SERVING", "What engineers would check",
        "Reports say the main workload is serving large language models. Teams would mix GPU, CPU and memory setups to find bottlenecks, measure power and heat, and see how memory size changes response time and throughput.",
        "WHY IT MATTERS", "Chip specs on paper rarely match how a full AI server behaves.", GOLD)
content(5, 85, "VLSI TERM", "PLAIN LANGUAGE", "Latency vs throughput",
        "Latency is how long one request waits for an answer. Throughput is how many requests the system finishes per second. Memory speed and capacity push on both, and designers often trade one for the other.",
        "WHY IT MATTERS", "System-level tests show which one a memory change really moves.", CYAN)
content(6, 86, "THE MARKET", "3Q26, TRENDFORCE", "Where SK hynix stands in DRAM",
        "In 3Q26 SK hynix's DRAM revenue share rose from 24.9% to 28.7%, second place. Samsung led with 37.8% and Micron was third at 20.6%.",
        "WHY IT MATTERS", "Being close to Nvidia and AMD teams helps a supplier stay designed in.", VIOLET,
        stat="28.7%", stat_cap="SK hynix DRAM share")
content(7, 87, "WATCH NEXT", "WHAT'S MISSING", "No date, no official word",
        "The reports give no completion date. Watch for an SK hynix statement, how many of the 1-5 MW come online first, and which customers join the tests.",
        "TAKEAWAY", "Memory makers are moving closer to AI-chip teams, in the US.", GOLD)
cta(8)
