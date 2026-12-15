import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "AI CHIP DEALS"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 41, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 640, 214), 32, fill=GOLD, alpha=40, outline=GOLD + (255,), width=2)
    d.text((100 * S, 164 * S), "DEC 13, 2026  •  REPORTED", font=F("Inter-Bold.otf", 30), fill=GOLD)
    y = text_block(d, 72, 270, "Samsung eyes", F("Inter-ExtraBold.otf", 122), WHITE, 940, 134)
    y = text_block(d, 72, y, "an AI chip bet", F("Inter-ExtraBold.otf", 122), CYAN, 940, 134)
    text_block(d, 72, y + 24, "Korean press says Samsung is weighing about $226M for a stake in AI chip designer Rebellions. Not confirmed.",
               F("Inter-Medium.otf", 40), MUTED, 900, 56)
    chip_graphic(img, 540, 1060, 280)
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
content(2, 51, "THE DEAL", "SEOUL ECONOMIC DAILY", "Samsung weighs a stake in Rebellions",
        "Samsung Electronics is considering buying newly issued Rebellions shares through its Samsung Catalyst Fund, according to Korean media.",
        "KEY IDEA", "Reports say a third-party share allotment is the most likely structure.", CYAN,
        stat="₩300B", stat_cap="about $226M, still under consideration")
content(3, 52, "VALUE", "REPORTED TERMS", "A valuation of about 5 trillion won",
        "That would be roughly 47% above the 3.4 trillion won pre-IPO valuation from March. Samsung would get a stake of about 5-6%.",
        "DOING THE MATH", "5 divided by 3.4 is about 1.47, so the reported jump is consistent.", GOLD,
        stat="₩5T", stat_cap="reported post-money valuation")
content(4, 53, "STATUS", "NOT CONFIRMED", "Samsung won't confirm it yet",
        "Samsung declined to confirm the report and Rebellions did not comment. Korean outlets say the amount and structure are still being discussed. An IPO is planned for next year.",
        "TAKE IT AS", "A report based on anonymous sources, not an announced deal.", GOLD)
content(5, 54, "WHO", "REBELLIONS", "A Korean fabless AI chip designer",
        "Founded in 2020, it designs NPUs for AI data centers. Its ATOM chip was built on Samsung's 5nm process, and its next flagship REBEL100 is co-developed with Samsung.",
        "WHY IT MATTERS", "Samsung would back a customer that also uses its foundry.", CYAN)
content(6, 55, "ANGLE", "WHY WATCH", "Investor, supplier and foundry",
        "AI inference demand is pulling more startups to build custom chips. A stake would tie Rebellions closer to Samsung's foundry and chip ecosystem.",
        "OUR READ", "Analysis, not a reported fact: Samsung wants more AI chip customers.", GOLD)
content(7, 56, "VLSI TERM", "FABLESS", "What does fabless mean?",
        "A fabless company designs chips but owns no fab. It sends the finished design to a foundry such as Samsung Foundry or TSMC to be manufactured.",
        "IN PLAIN WORDS", "Think architect versus builder: Rebellions draws the chip, a foundry builds it.", CYAN)
cta(8)
print("ok")
