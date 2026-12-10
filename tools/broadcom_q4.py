import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 9
LABEL = "BROADCOM Q4 FY2026"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 29, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 524, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d.text((100 * S, 164 * S), "DEC 9, 2026 · EARNINGS", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Broadcom AI", F("Inter-ExtraBold.otf", 104), WHITE, 940, 116)
    y = text_block(d, 72, y, "chips: $22.3B", F("Inter-ExtraBold.otf", 104), CYAN, 940, 116)
    text_block(d, 72, y + 24, "AI semiconductor revenue jumped 245% in a year, and Broadcom guides $26B next quarter.",
               F("Inter-Medium.otf", 40), MUTED, 900, 56)
    chip_graphic(img, 540, 1095, 220)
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
content(2, 81, "Record", "WHAT HAPPENED", "Broadcom doubles its revenue",
        "On Dec 9, Broadcom reported its fiscal Q4 2026 (quarter ended Nov 1). Revenue reached $35.4B, up 97% from $18.0B a year earlier, and beat its own $34.8B guidance.",
        "WHO IS BROADCOM", "A fabless chip designer: it designs the chips and foundries like TSMC make them.", CYAN)
content(3, 82, "AI", "KEY NUMBERS", "AI chip sales up 245%",
        "Semiconductor solutions brought in $26.5B (+140%), and AI chips were most of it. Infrastructure software added $8.9B (+28%). Non-AI chips were about $4.3B.",
        "IN CONTEXT", "AI chips were about 63% of all Broadcom revenue this quarter.", GOLD, stat="$22.3B", stat_cap="AI semiconductor revenue in Q4")
content(4, 83, "XPU", "CUSTOM SILICON", "Custom accelerators lead",
        "Custom XPUs were about 75% of Q4 AI revenue and grew about 270% year on year. Three XPUs are in high-volume production for three customers. Broadcom targets four customers in FY2027.",
        "VLSI TERM", "An XPU is a custom AI accelerator (an ASIC) co-designed with one customer, e.g. Google's TPU.", CYAN)
content(5, 84, "Network", "AI NETWORKING", "Ethernet links the clusters",
        "The rest of AI revenue is mainly networking chips. Tomahawk 6, a 102.4 Tb/s Ethernet switch, is shipping in volume. Broadcom plans a 200 Tb/s Tomahawk 7 in 2027.",
        "VLSI TERM", "A switch ASIC routes data between thousands of accelerators so they train as one machine.", GOLD)
content(6, 85, "Next", "GUIDANCE", "Q1 FY2027: $38.7B revenue",
        "Broadcom expects about $38.7B revenue next quarter (about +100% year on year), including $26.0B of AI chips. Non-AI chips are seen flat at about $4.1B.",
        "FULL YEAR", "Fiscal 2026 revenue was $106.5B, up 67%.", CYAN)
content(7, 86, "Why", "WHY IT MATTERS", "Custom chips vs. GPUs",
        "Hyperscalers and AI labs want chips tuned to their own models, not only off-the-shelf GPUs. Broadcom's results show how fast custom ASIC demand is growing.",
        "FOR ENGINEERS", "Custom AI silicon means more jobs in RTL, verification, physical design and high-speed SerDes.", GOLD)
content(8, 87, "Watch", "WHAT TO WATCH", "Can supply keep up?",
        "Watch new XPU customers ramping in 2027, leading-edge foundry and HBM supply, and advanced packaging capacity. These are company figures and guidance, not investment advice.",
        "SOURCES", "Broadcom Q4 FY2026 press release and earnings call, Dec 9, 2026.", CYAN)
cta(9)
print("ok")
