import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "NVIDIA IN CHINA"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 41, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 620, 214), 32, fill=GOLD, alpha=40, outline=GOLD + (255,), width=2)
    d.text((100 * S, 164 * S), "DEC 15, 2026  •  REPORTED", font=F("Inter-Bold.otf", 30), fill=GOLD)
    y = text_block(d, 72, 270, "Nvidia pauses", F("Inter-ExtraBold.otf", 112), WHITE, 940, 134)
    y = text_block(d, 72, y, "China shipments", F("Inter-ExtraBold.otf", 112), CYAN, 940, 134)
    text_block(d, 72, y + 24, "Reuters reports Nvidia has halted several AI chips that US export rules still allow it to sell there.",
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
content(2, 51, "THE NEWS", "REUTERS, TWO SOURCES", "Four China-bound products paused",
        "Named in reports: the L20, RTX Pro 5000 and RTX Pro 6000D. How long the pause lasts is unclear, and Nvidia has given no public explanation.",
        "THE TWIST", "These parts comply with current US export controls. This is not a new ban.", CYAN,
        stat="4", stat_cap="products halted, three of them named")
content(3, 52, "NEXT CHIP", "RTX PRO 5500", "December shipments canceled",
        "Small first shipments were planned for December, with commercial deliveries expected in Q1 2027. A rack system linking the cards was also dropped.",
        "REPORTED REASON", "One source said the rack's combined computing power would have exceeded US export limits.", GOLD,
        stat="256", stat_cap="RTX Pro 5500 cards in the canceled rack system")
content(4, 53, "AT STAKE", "REPORTED ORDERS", "Big Chinese buyers were lined up",
        "Reuters reported in October that ByteDance, Alibaba and Tencent had ordered more than 3 million RTX Pro 5500 cards.",
        "READ CAREFULLY", "This is reported list-price value of orders, not revenue Nvidia has booked.", GOLD,
        stat="$35B+", stat_cap="combined list price")
content(5, 54, "THE FILING", "NVIDIA 10-Q", "China-headquartered customers",
        "Revenue for the quarter ended Oct 25, 2026, up from $2.97B a year earlier. That is about 9.5% of Nvidia's $115.8B total.",
        "NOTE", "It covers all products, grouped by customer headquarters, China and Hong Kong.", CYAN,
        stat="$11.05B", stat_cap="in one quarter")
content(6, 55, "CONTEXT", "WHY IT MATTERS", "No China compute in the forecast",
        "Nvidia's latest outlook assumed no Data Center compute revenue from China. In November it said it would no longer ship H200 chips there.",
        "ALSO HAPPENING", "Washington is scrutinizing Nvidia in China. No link to the pause is established.", GOLD)
content(7, 56, "VLSI TERM", "TPP", "Total Processing Performance",
        "A score US export rules use for chips: roughly peak math operations per second times the bit width used. A related test, performance density, divides it by die area.",
        "IN PLAIN WORDS", "How much math a chip can do, and how tightly that power is packed into silicon.", CYAN)
cta(8)
print("ok")
