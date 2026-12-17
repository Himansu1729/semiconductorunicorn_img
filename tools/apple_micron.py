import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "APPLE + MICRON"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 61, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 500, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 16, 2026  •  NEWS", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Apple's $8.5B", F("Inter-ExtraBold.otf", 116), WHITE, 940, 134)
    y = text_block(d, 72, y, "memory deal", F("Inter-ExtraBold.otf", 116), CYAN, 940, 134)
    text_block(d, 72, y + 24, "Micron will make LPDDR5X in Virginia for Apple's own 5G modems. Here is what it changes, and what it doesn't.",
               F("Inter-Medium.otf", 40), MUTED, 910, 56)
    chip_graphic(img, 540, 1040, 290)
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
content(2, 62, "THE NEWS", "ANNOUNCED DEC 16", "Apple will buy US-made memory from Micron",
        "The chips will come from Micron's fab in Manassas, Virginia, and go into the 5G cellular modems that Apple designs itself.",
        "A FIRST", "Both companies call it the first US production of LPDDR5X memory.", CYAN,
        stat="$8.5B", stat_cap="approximate direct financial commitments")
content(3, 63, "THE NUMBERS", "WHAT IS BEING BUILT", "Micron is expanding the Virginia fab",
        "Total Virginia investment goes above $3.5B over several years. It supports 3,100+ direct and community jobs.",
        "TIMELINE", "Production is expected to start in 2028 and continue past 2030.", GOLD,
        stat="$1B+", stat_cap="new money to add capacity at Manassas")
content(4, 64, "VLSI TERM", "LPDDR5X", "Low-power DRAM",
        "DRAM is a device's fast working memory. The LP stands for low power: it is designed to move data quickly while using little battery, which is why phones rely on it.",
        "IN PLAIN WORDS", "The short-term memory of a battery device. It forgets everything when the power is off.", CYAN)
content(5, 65, "VLSI TERM", "1-ALPHA (1α)", "A mature DRAM node, not the newest",
        "Names like 1α label DRAM process generations. They are not a literal size. Micron's 1α arrived in 2021 and sits two generations behind its newest node, 1γ (1-gamma).",
        "TAKEAWAY", "Not every product needs the newest node. What is new here is where it is made.", GOLD)
content(6, 66, "WHY IT MATTERS", "SUPPLY CHAIN", "Memory is scarce, and Apple is locking it in",
        "Apple CEO John Ternus said memory for consumer products remains constrained. The deal adds a US source for one part of Apple's own chip platform.",
        "BIGGER PICTURE", "It is part of Apple's American Manufacturing Program and its $600B US commitment.", CYAN)
content(7, 67, "THE FINE PRINT", "DON'T OVERREAD IT", "This will not fix today's RAM shortage",
        "The announcement covers modem memory, not main RAM for iPhone or Mac. Nothing is due before 2028, and prices, volumes and the yearly split were not disclosed.",
        "OPEN QUESTION", "Neither company has said which future modem will use these chips.", GOLD)
cta(8)
print("ok")
