import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "ASML vs MATCH ACT"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 51, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 480, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 22, 2026", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "ASML warns", F("Inter-ExtraBold.otf", 118), WHITE, 940, 128)
    y = text_block(d, 72, y, "on the chip law", F("Inter-ExtraBold.otf", 118), CYAN, 940, 128)
    y = text_block(d, 72, y + 24, "The Dutch toolmaker says the US MATCH Act could disrupt global chip supply chains.",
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
content(2, 101, "ASML SPEAKS", "DEC 22 STATEMENT", "Dutch toolmaker reacts to Congress",
        "A day after Congress passed the MATCH Act, ASML said it is still reviewing the bill and is concerned it could disrupt global chip supply chains.",
        "READ IT RIGHT", "The vote changes nothing in ASML's operations today; the final impact depends on how the rules are carried out.", CYAN)
content(3, 102, "SERVICING", "THE BIG WORRY", "Machines already in China",
        "ASML says the law could weaken its ability to service tools already installed in China, which could put its know-how at risk and speed up rival alternatives.",
        "WHY IT MATTERS", "A fab tool needs ongoing service and upgrades, not just a one-time sale.", GOLD)
content(4, 103, "150 DAYS", "ALLIES' DEADLINE", "Match US rules or face US action",
        "Partners such as the Netherlands and Japan would get 150 days to align their export controls on chipmaking equipment with US limits on China.",
        "WHAT'S NEXT", "If they do not, the US could step in with its own measures.", CYAN)
content(5, 104, "+30%", "ASML STAYS ON PLAN", "Capacity growth still on", 
        "ASML says it will keep its plan to raise output of advanced chipmaking equipment by 30%, citing very strong global demand.",
        "SIGNAL", "Demand for AI-era chips is strong enough that ASML is not pausing.", GOLD)
content(6, 105, "PUSHBACK", "EUROPE REACTS", "Brussels and The Hague object",
        "The Dutch government called the law unnecessary, and the EU says it will press to be treated as a US ally. A Dutch tech trade group called the limits disproportionate.",
        "WATCH", "The White House has not said whether the president will sign it.", CYAN)
content(7, 106, "VLSI TERM", "DUV IMMERSION", "DUV immersion lithography",
        "Lithography that prints chip patterns with 193 nm deep-ultraviolet light, with water between lens and wafer to sharpen detail.",
        "WHY IT MATTERS", "It is the workhorse behind many mainstream chips, not just leading edge ones.", GOLD)
cta(8)
print("ok")
