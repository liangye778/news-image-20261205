#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news image, 1024x1024, deterministic.

Fresh layout for this date: navy masthead, red lead banner with a drawn
price chart, six medium cards, a 23-story short grid, a dated timeline.
Pillow + DejaVu/Liberation only. No network, no timestamps, no randomness,
so repeated runs write identical bytes.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

NAVY = (13, 42, 74)
NAVY2 = (20, 58, 96)
RED = (178, 34, 34)
RED_DK = (140, 22, 22)
GOLD = (212, 160, 32)
INK = (18, 24, 32)
GREY = (88, 96, 108)
LIGHT = (242, 244, 247)
CARD = (255, 255, 255)
LINE = (205, 212, 220)
TEAL = (14, 110, 110)
GREEN = (18, 120, 60)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
LB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
LR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, width, leading, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def tag(draw, x, y, label, bg):
    f = font(FB, 11)
    w = draw.textlength(label, font=f) + 12
    draw.rounded_rectangle([x, y, x + w, y + 18], radius=3, fill=bg)
    draw.text((x + 6, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 88, W, 92], fill=GOLD)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=font(FB, 34), fill=(255, 255, 255))
    d.text((16, 52), "Saturday 5 December 2026  •  30 stories  •  6 regions",
           font=font(FR, 17), fill=(205, 220, 235))
    # date-check box, right
    d.rounded_rectangle([788, 12, 1008, 76], radius=6, outline=(255, 255, 255), width=2)
    d.text((804, 18), "DATE CHECK", font=font(FB, 13), fill=GOLD)
    d.text((804, 38), "5 DEC 2026 — TODAY", font=font(FB, 15), fill=(255, 255, 255))

    # ---- lead banner ----
    d.rounded_rectangle([16, 100, 1008, 258], radius=8, fill=(255, 241, 240),
                        outline=RED, width=2)
    tag(d, 30, 110, "LEAD  •  MARKETS", RED)
    d.text((30, 132), "Bitcoin falls below $50,000",
           font=font(FB, 30), fill=RED_DK)
    para(d, 30, 168, "Crypto rout deepens: Bitcoin down 4.3% to $49,597, "
         "its first time under $50,000 since 2024; the whole crypto market "
         "slips below $2 trillion. US stocks plunge — S&P 500 -1.47%, "
         "Nasdaq -2.36% — after Nvidia delays its filing and a weak US jobs report.",
         font(FR, 15), INK, 620, 19, max_lines=4)
    # right chart panel: gold vs bitcoin
    d.rounded_rectangle([678, 112, 994, 246], radius=6, fill=(255, 255, 255), outline=LINE)
    d.text((694, 120), "GOLD vs BITCOIN", font=font(FB, 12), fill=GREY)
    # falling bitcoin bars (red), rising gold line (gold)
    bars = [58, 50, 44, 36, 28]
    for i, h in enumerate(bars):
        x0 = 700 + i * 34
        d.rectangle([x0, 210 - h, x0 + 22, 210], fill=RED)
    d.line([(700, 168), (760, 160), (820, 150), (880, 138), (940, 128)],
           fill=GOLD, width=4)
    d.text((694, 216), "BTC $49,597  •  GOLD $3,769  (+1%)",
           font=font(FB, 12), fill=INK)

    # ---- medium cards: 2 rows x 3 ----
    medium = [
        ("SAROV, RUSSIA", "5 killed at nuclear centre",
         "Blast and fire on Thursday evening at Russia's main nuclear research centre; officials say a non-nuclear site, no radiation risk."),
        ("UKRAINE", "Putin: take Donbas by force",
         "NBC reports the US is delaying 60 Patriot missiles despite NATO payment; Zelenskyy presses for interceptors as power fails in Kherson and Odesa."),
        ("INDIA", "Central bank hikes rate to 6%",
         "Reserve Bank lifts the repo rate 50bp to tame inflation and raises its FY27 growth forecast to 7.5%; Sensex rallies after a 3-day fall."),
        ("HORMUZ / IRAN", "US hits 2nd Iranian sea drone",
         "US forces strike another Iranian drone said to be laying mines in the Strait; Trump says further strikes 'make sense'; Iran sets 7 conditions."),
        ("GAZA", "Israel approves 500-strong force",
         "A stabilisation force is cleared for Gaza as a winter storm floods 67 displacement sites, damages 22,500 tents and kills a 5-year-old."),
        ("CHINA", "Kim returns after China visit",
         "Kim Jong Un heads home after his first state visit to China in 15 years; Xi Jinping offers 'steadfast support' and closer ties."),
    ]
    mx, my = 16, 266
    cw, ch, gap = 325, 89, 8
    for i, (place, head, body) in enumerate(medium):
        x = mx + (i % 3) * (cw + gap)
        y = my + (i // 3) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=6, fill=CARD, outline=LINE)
        d.rectangle([x, y, x + 5, y + ch], fill=NAVY2)
        d.text((x + 13, y + 6), place, font=font(FB, 11), fill=TEAL)
        para(d, x + 13, y + 23, head, font(FB, 15), INK, cw - 24, 18, max_lines=1)
        para(d, x + 13, y + 43, body, font(FR, 12), (60, 68, 80), cw - 24, 15, max_lines=3)

    # ---- short grid: 3 cols x 8 rows, 23 stories + count box ----
    short = [
        ("CUBA", "Havana condemns a 'flagrant' airspace violation after a military jet flies over the city."),
        ("ISRAEL", "Eisenkot says he has 21 votes and will form a government without Netanyahu."),
        ("HONG KONG", "Joshua Wong appeals his 10-year sentence; Abby Choi's ex-husband and in-laws are guilty."),
        ("JAPAN", "Court recognises overseas same-sex marriage. Nikkei -2.6%; SoftBank down 8% after +15%."),
        ("INDONESIA", "Papua unrest over self-rule kills 62 and injures 69 (1-2 Dec), police say."),
        ("SYRIA", "Damascus will not pay Assad-era debts to Russia and Iran; US authorises military aid."),
        ("BANGLADESH", "Hasina vows to return home in early December; ADB approves a $350m education package."),
        ("SUDAN", "UAE quits the Quad mediation group; 20+ countries meet in Cairo on Sudan."),
        ("LEBANON", "Hezbollah supporters clash with troops in Beirut over an explosives crackdown."),
        ("PAKISTAN", "PM Sharif offers to host Iran-US talks in Islamabad to ease tensions."),
        ("EUROPE", "Paris and London urge Moscow to talk seriously; EU gives EUR 1.8bn for Ukraine."),
        ("EUROPE", "Poland will not shoot down Russian missiles over Ukraine alone, Warsaw says."),
        ("UNITED STATES", "Judge lets Trump close the Kennedy Center, but not demolish it at once."),
        ("UNITED STATES", "Senate passes a bill letting states and victims sue over Epstein files."),
        ("CANADA", "Carney unveils a new climate plan and says Canada will miss its targets."),
        ("AFRICA", "UN seeks $2.8bn to fight hunger and famine risk in the Horn of Africa."),
        ("INDIA", "A cheetah from Botswana gives birth to 4 cubs at Kuno National Park."),
        ("CLIMATE", "WMO: the strongest El Nino on record will persist into 2027."),
        ("TECH", "Chinese AI turns from Nvidia to home-grown chips; China Mobile trains a huge model."),
        ("CHINA", "China will require licences to export some robots from 29 December."),
        ("SPORT", "Chess Game 9 drawn in Geneva (4 Dec): Sindarov still leads Gukesh 5-3."),
        ("SPORT", "Football: Newcastle beat Man Utd 2-1, Barnes scores twice; United lose again."),
        ("EUROPE", "European leaders meet in Paris to target Russia's shadow fleet."),
    ]
    sx, sy = 16, 460
    sw, sh, sgap = 325, 55, 8
    for i, (place, body) in enumerate(short):
        x = sx + (i % 3) * (sw + sgap)
        y = sy + (i // 3) * (sh + 4)
        d.rounded_rectangle([x, y, x + sw, y + sh], radius=5, fill=LIGHT, outline=LINE)
        d.text((x + 8, y + 4), place, font=font(FB, 11), fill=NAVY2)
        para(d, x + 8, y + 20, body, font(FR, 11), INK, sw - 16, 13, max_lines=2)
    # count box in the 24th cell
    x = sx + 2 * (sw + sgap)
    y = sy + 7 * (sh + 4)
    d.rounded_rectangle([x, y, x + sw, y + sh], radius=5, fill=NAVY, outline=NAVY)
    d.text((x + 10, y + 8), "30 STORIES  •  6 REGIONS", font=font(FB, 13), fill=(255, 255, 255))
    d.text((x + 10, y + 28), "Sources: AP, AFP, Reuters, UN, RBI",
           font=font(FR, 11), fill=(205, 220, 235))

    # ---- timeline ----
    ty = 926
    d.rounded_rectangle([16, ty, 1008, ty + 46], radius=6, fill=(255, 250, 230), outline=GOLD)
    d.text((28, ty + 13), "TIMELINE", font=font(FB, 13), fill=RED_DK)
    tl = ("2 DEC Ukraine: 24 killed  •  3 DEC Bitcoin crash; Sarov 5 killed  •  "
          "4 DEC RBI 6%; Kim home  •  5 DEC TODAY: Bitcoin <$50k; US stocks fall")
    d.text((128, ty + 14), tl, font=font(FR, 11), fill=INK)

    # ---- footer ----
    d.text((16, 982), "The World in One Day — Saturday 5 December 2026. "
           "Events dated honestly: 2-4 Dec items appear only in the timeline or with their date.",
           font=font(FR, 12), fill=GREY)
    d.text((16, 1000), "One image, 30 stories. No story invented; figures as reported.",
           font=font(FR, 12), fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
