import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "SK HYNIX HBM4E"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 71, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 740, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 27, 2026  \u2022  COMPANY ANNOUNCED", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "SK hynix starts", F("Inter-ExtraBold.otf", 116), WHITE, 940, 134)
    y = text_block(d, 72, y, "HBM4E output", F("Inter-ExtraBold.otf", 116), CYAN, 940, 134)
    text_block(d, 72, y + 24, "Early mass production of 8-layer, 32GB AI memory. The numbers, and the VLSI terms behind them.",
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
content(2, 82, "THE NEWS", "ANNOUNCED DEC 27", "HBM4E enters mass production",
        "SK hynix began early mass production of 8-layer, 32GB HBM4E, months ahead of plan. Units go to multiple unnamed customers for qualification.",
        "WORTH KNOWING", "Speed and efficiency figures are SK hynix's own claims.", CYAN,
        stat="32GB", stat_cap="per 8-layer stack")
content(3, 83, "THE SPEED", "PER-PIN DATA RATE", "At least 16 Gbps per pin",
        "SK hynix says each pin runs at 16 Gbps or more. With HBM's 2,048-bit interface, that works out to roughly 4 TB/s per stack (our math).",
        "WHY IT MATTERS", "AI accelerators stall when memory cannot feed the compute.", VIOLET,
        stat="16Gbps", stat_cap="per pin, at least")
content(4, 84, "EFFICIENCY", "VS HBM4", "20%+ better power efficiency",
        "SK hynix claims over 20% better power efficiency than HBM4. Reports cite a 12nm base die and 6th-gen 10nm-class (1c) DRAM.",
        "WHY IT MATTERS", "AI data centers are limited by power and heat.", GOLD,
        stat="20%+", stat_cap="vs HBM4, company claim")
content(5, 85, "VLSI TERM", "PLAIN LANGUAGE", "HBM: stacked DRAM dies",
        "HBM stacks DRAM dies vertically on a base die, linked by thousands of tiny vertical wires (TSVs). The stack sits beside the processor, so data travels a very short path.",
        "WHY IT MATTERS", "Short, wide connections move more data per watt.", CYAN)
content(6, 86, "THE RACE", "SAMSUNG REPLY", "Samsung is close behind",
        "Samsung sent 12-layer HBM4E samples to customers in May. It plans mass production in the first half of 2027, with a bigger ramp in the second half.",
        "VLSI TERM", "Qualification: a customer tests a part before approving it for a product.", VIOLET,
        stat="H1 2027", stat_cap="Samsung HBM4E target")
content(7, 87, "WATCH NEXT", "WHAT'S MISSING", "Claims, not benchmarks",
        "No customer names, pricing or output volumes were disclosed. SK hynix sampled a 12-layer, 48GB HBM4E in June; watch for its volume timing.",
        "TAKEAWAY", "Real value shows up when accelerators using HBM4E ship.", GOLD)
cta(8)
