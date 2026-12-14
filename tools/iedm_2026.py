import sys; sys.path.insert(0, ".")
import design_helpers as dh
from design_helpers import *
dh.TOTAL = 8
LABEL = "IEDM 2026"

def cover():
    img = gradient()
    glow(img, 900, 160, 380, VIOLET, 80); glow(img, 120, 1200, 420, CYAN, 55)
    traces(img, 17, 40)
    d = ImageDraw.Draw(img)
    rrect(img, (72, 150, 450, 214), 32, fill=CYAN, alpha=40, outline=CYAN + (255,), width=2)
    d.text((100 * S, 164 * S), "DEC 12 – 16, 2026", font=F("Inter-Bold.otf", 30), fill=CYAN)
    y = text_block(d, 72, 270, "Inside the", F("Inter-ExtraBold.otf", 122), WHITE, 940, 134)
    y = text_block(d, 72, y, "next chips", F("Inter-ExtraBold.otf", 122), CYAN, 940, 134)
    text_block(d, 72, y + 24, "IEDM 2026 is on in San Francisco: TSMC's A14 node, smaller SRAM, new memory and light-based links.",
               F("Inter-Medium.otf", 40), MUTED, 900, 56)
    chip_graphic(img, 540, 1040, 300)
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
content(2, 31, "IEDM", "THE EVENT", "Where new transistors debut",
        "IEEE's International Electron Devices Meeting is in its 72nd year. It runs Dec 12-16 at the Hilton San Francisco Union Square.",
        "WHY IT MATTERS", "Devices shown as research here can shape the chips you design in the years ahead.", CYAN)
content(3, 32, "A14", "TSMC  •  PAPER 3-2", "TSMC details its 1.4nm-class node",
        "Or, at the same power, 10-15% more speed than N2. Chip density is about 20% higher, and volume production is planned for 2028.",
        "ON STAGE TODAY", "The talk is set for Dec 14 at 2:15 PM San Francisco time (23:15 in Paris).", GOLD,
        stat="25-30%", stat_cap="less power than N2 at the same speed")
content(4, 33, "SRAM", "ON-CHIP MEMORY", "A smaller SRAM cell at last",
        "TSMC's paper cites a cell under 0.017 µm². N5 and N2 both used 0.021 µm², so that is at least 19% smaller.",
        "WHY IT MATTERS", "Cache takes a big share of die area. Smaller cells leave room for more cache or logic.", CYAN,
        stat="<0.017", stat_cap="µm² per high-density SRAM bitcell")
content(5, 34, "MEMORY", "SK HYNIX  •  U. TOKYO", "Faster, leaner data storage",
        "SK hynix: a 176-layer ferroelectric NAND chip cuts read pass voltage from 6V to 3V, with about 32% lower read energy per bit (projected). University of Tokyo: a 48-die memory-on-GPU stacking design with 84GB and 3.1 TB/s.",
        "WHY IT MATTERS", "AI chips are hungry for data. Moving and reading bits costs a lot of energy.", GOLD)
content(6, 35, "BEYOND", "IMEC  •  SAMSUNG", "Finer wires, and links made of light",
        "imec: High-NA EUV single patterning of ruthenium lines at 18nm pitch, defect-free over 1.2mm. Samsung: an optical engine with 8 wavelengths at 32 Gb/s each.",
        "IN PLAIN WORDS", "Co-packaged optics swaps some copper links near the chip for light.", CYAN)
content(7, 36, "VLSI TERM", "SRAM BITCELL", "What is a 6T cell?",
        "An SRAM bitcell stores one bit, usually with six transistors: two cross-coupled inverters hold the value and two access transistors read or write it.",
        "IN PLAIN WORDS", "It is fast and needs no refresh while powered, so CPUs and AI chips use it for cache.", GOLD)
cta(8)
print("ok")
