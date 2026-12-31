import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "TPU VS GPU 2027"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 71, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 740, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d = ImageDraw.Draw(img)
    d.text((100 * S, 164 * S), "DEC 31, 2026  \u2022  AI CHIPS", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Google TPUs vs", F("Inter-ExtraBold.otf", 100), WHITE, 940, 118)
    y = text_block(d, 72, y, "Nvidia in 2027", F("Inter-ExtraBold.otf", 100), CYAN, 940, 118)
    text_block(d, 72, y + 24, "Analyst forecasts say Google could nearly match Nvidia on AI chip volume. These are estimates, not company targets.",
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
content(2, 82, "THE NEWS", "ANALYST FORECASTS", "Google closing in on Nvidia",
        "Two separate forecasts say Google's TPU output could come close to Nvidia's AI chip volume in 2027. Neither company has confirmed such targets.",
        "WORTH KNOWING", "These are third-party estimates, so treat them as ranges.", CYAN)
content(3, 83, "THE NUMBERS", "DIGITIMES RESEARCH", "About 8M vs 9.1M chips",
        "Digitimes Research expects Google at about 8 million high-end AI chips in 2027 (up 134%) and Nvidia at about 9.1 million (up 18.2%).",
        "WHY IT MATTERS", "The gap could shrink to just over 1 million chips.", VIOLET,
        stat="+134%", stat_cap="Google growth forecast")
content(4, 84, "SECOND VIEW", "I/O FUND + UBS", "A similar picture",
        "Analyst Beth Kindig estimates 8.8 to 10 million Google TPUs in 2027. A UBS projection puts Nvidia Rubin at about 8.8 million.",
        "WORTH KNOWING", "Different methods, same direction: custom silicon is catching up.", GOLD)
content(5, 85, "VLSI TERM", "PLAIN LANGUAGE", "ASIC vs GPU",
        "A GPU is a flexible chip that runs many workloads. An ASIC is built for one job, like Google's TPU for AI math. Less flexibility can mean better efficiency for that job.",
        "WHY IT MATTERS", "Digitimes expects ASICs to reach nearly 59% of high-end cloud AI accelerators in 2027.", CYAN)
content(6, 86, "THE LIMIT", "MEMORY", "HBM is the shared bottleneck",
        "TPU 8i and Rubin each use 288 GB of HBM per chip. Kindig estimates the two could account for about 75% of global HBM demand in 2027.",
        "WORTH KNOWING", "Chip volume depends on memory and packaging supply, not just design.", VIOLET,
        stat="~75%", stat_cap="of HBM demand (estimate)")
content(7, 87, "WATCH NEXT", "2027", "Forecasts, not facts yet",
        "Watch TSMC packaging capacity, HBM supply and real shipment data through 2027 to see if custom chips really close the gap.",
        "TAKEAWAY", "The AI chip race is shifting from one vendor to many.", GOLD)
cta(8)
