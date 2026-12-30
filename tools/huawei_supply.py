import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "HUAWEI SUPPLY WARNING"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 71, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 740, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 30, 2026  \u2022  INDUSTRY", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Huawei: 1T yuan,", F("Inter-ExtraBold.otf", 100), WHITE, 940, 118)
    y = text_block(d, 72, y, "but chips stay tight", F("Inter-ExtraBold.otf", 100), CYAN, 940, 118)
    text_block(d, 72, y + 24, "Record revenue forecast, plus a warning that advanced chip supply stays scarce in 2027.",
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
content(2, 82, "THE NEWS", "NEW YEAR ADDRESS", "Huawei flags a long supply squeeze",
        "In his 2027 New Year address, rotating chairman Eric Xu said geopolitics and fierce competition for AI resources will keep supply tight for a long time.",
        "WORTH KNOWING", "Huawei lists three scarce inputs: processes, tools and materials.", CYAN)
content(3, 83, "THE NUMBERS", "REVENUE", "A record year expected",
        "Huawei expects 2026 revenue to finish above 1 trillion yuan, which it calls a historic high. It did not give an exact final figure.",
        "WHY IT MATTERS", "Demand is strong even while chip supply is the bottleneck.", VIOLET,
        stat="1T+", stat_cap="yuan expected for 2026")
content(4, 84, "THE WARNING", "THREE BOTTLENECKS", "Process, equipment, materials",
        "Advanced manufacturing processes, the tools that run them, and the materials they consume are all expected to stay scarce. Huawei says it will deepen ties with suppliers.",
        "WHY IT MATTERS", "A chip needs all three. A gap in any one slows output.", GOLD)
content(5, 85, "VLSI TERM", "PLAIN LANGUAGE", "Advanced process",
        "A fab process is the full recipe for making chips at a given feature size. More advanced processes pack more transistors per area but need more complex tools, such as EUV or multi-patterning DUV.",
        "WHY IT MATTERS", "Newer process means harder tools and fewer places that can make it.", CYAN)
content(6, 86, "BEYOND CHIPS", "HUAWEI SCALE", "Networks and software too",
        "Huawei helped carriers deploy 600,000 5G-Advanced sites serving 180 million users. HarmonyOS now runs on over 100 million phones, tablets and PCs.",
        "WORTH KNOWING", "Its AI chips (Ascend 950) now serve large-model training and inference.", VIOLET,
        stat="100M+", stat_cap="HarmonyOS devices")
content(7, 87, "WATCH NEXT", "2027", "A pivotal year, per Huawei",
        "The message calls 2027 critical but sets no numeric targets. Watch how tool access, materials and new US export rules shape what Chinese chipmakers can build.",
        "TAKEAWAY", "In 2027, supply may decide who wins, not just demand.", GOLD)
cta(8)
