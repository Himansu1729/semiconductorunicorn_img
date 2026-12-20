import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "TEXAS 2NM"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 71, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 560, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 16-17, 2026  \u2022  FABS", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Texas goes", F("Inter-ExtraBold.otf", 116), WHITE, 940, 134)
    y = text_block(d, 72, y, "all-in on 2nm", F("Inter-ExtraBold.otf", 116), CYAN, 940, 134)
    text_block(d, 72, y + 24, "TSMC adds a $22.6B fab and Samsung lifts its Texas plan to up to $133B. The numbers, and the chip terms behind them.",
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
content(2, 72, "TSMC", "NEW TEXAS SITE", "TSMC's new 2nm Texas fab",
        "Announced Dec 17 for Brazos County, with 2,000+ high-tech jobs. Land buying and equipment orders have begun.",
        "BOTTOM LINE", "It would be TSMC's third US site, after Camas, Washington and Phoenix, Arizona.", CYAN,
        stat="$22.6B", stat_cap="estimated capex, 2nm")
content(3, 73, "TIMELINE", "TSMC STATE FILING", "Operations by 2031",
        "A state filing reported by media shows construction from 2027, with 2030 the peak spend at over $9B.",
        "WHY IT MATTERS", "Fabs take years: chips from this site are a 2030s story.", GOLD,
        stat="2031", stat_cap="projected start of operations")
content(4, 74, "SAMSUNG", "TEXAS EXPANSION", "Samsung's bigger Texas plan",
        "Three more Taylor fabs for 2nm and beyond, about $75B of it. Earlier commitments were above $37B.",
        "TAKEAWAY", "Start dates for the three new fabs are not set yet.", CYAN,
        stat="$133B", stat_cap="up to, Texas total")
content(5, 75, "TAYLOR NOW", "WHERE SAMSUNG STANDS", "Fab 1 is running, Fab 2 is coming",
        "Reports say the first Taylor fab is operating and targeting mass production in 2027. The second is under construction, with production targeted for 2030.",
        "CUSTOMER", "Tesla is the only publicly named customer so far.", GOLD)
content(6, 76, "VLSI TERM", "2NM NODE", "What does 2nm actually mean?",
        "It is a marketing name for a process generation, not a literal 2 nm feature. 2nm-class chips use gate-all-around transistors, where the gate wraps the channel on all sides.",
        "IN PLAIN WORDS", "Better gate control means less leakage, so more speed or less power per transistor.", CYAN)
content(7, 77, "BIG PICTURE", "TWO RIVALS, ONE STATE", "Texas becomes a leading-edge hub",
        "TSMC and Samsung both compete at 2nm, and now both are building in Texas. TSMC also has a roughly $265B Arizona commitment.",
        "WHY IT MATTERS", "More US leading-edge capacity means shorter supply chains for AI chips.", GOLD)
cta(8)
print("ok")
