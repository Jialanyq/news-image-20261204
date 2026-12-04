#!/usr/bin/env python3
"""Draw entry.png: a 1024x1024 newspaper front page summing up the world news
of Friday 4 December 2026. Deterministic: fixed layout, fixed strings, no
network, no clock, no randomness."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

PAPER = (251, 248, 241)
INK = (17, 17, 17)
MUTED = (85, 85, 85)
RED = (158, 27, 27)
RULE = (17, 17, 17)
LIGHT_RULE = (180, 175, 165)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, fill, lh):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


HEADLINES = [
    {
        "kicker": "TOP STORY  ·  UKRAINE",
        "title": "Russian missile hits Kyiv shopping centre as attacks enter third day",
        "summary": (
            "At least four people were killed when a missile struck a shopping "
            "centre in northern Kyiv. The capital declared Friday a day of "
            "mourning after 13 people were killed in two days of strikes on "
            "homes and energy sites."
        ),
    },
    {
        "kicker": "UNITED STATES",
        "title": "Nvidia chief grilled in Senate over smuggled chips",
        "summary": (
            "Jensen Huang admitted Nvidia chips reached China through a "
            "smuggling network, as senators warned AI could define the "
            "2028 election."
        ),
    },
    {
        "kicker": "EAST ASIA",
        "title": "Kim ends first state visit to China in 44 years",
        "summary": (
            "Kim Jong Un returned home by train after talks with Xi Jinping, "
            "hailing ties raised to a \u201cnew higher stage\u201d."
        ),
    },
    {
        "kicker": "MIDDLE EAST",
        "title": "500 Gaza troops could deploy in 60 days",
        "summary": (
            "A US general said the stabilisation force would start in Rafah, "
            "as a winter storm flooded 20,000 tents and the UN urged Israel "
            "to open aid access."
        ),
    },
]

# 8 regions x 4 briefs = 32 briefs. Each brief must wrap to at most 2 lines
# in its column (checked by the script).
BRIEFS = [
    ("NORTH AMERICA", [
        "Senate nears a deal to avert a partial shutdown due on 11 December.",
        "Trump signs a sweeping energy permitting bill into law.",
        "Senate rejects a bid to block fixed-stay rules for foreign students.",
        "Bitcoin tumbles over 10% to about $53,000 after a US encryption warning.",
    ]),
    ("EUROPE", [
        "Germany summons Russia\u2019s envoy after its Kyiv embassy is damaged.",
        "Nobel Peace Prize committee chief denied a second term.",
        "Oxford names \u2018Slopaganda\u2019 its Word of the Year for 2026.",
        "EU summer weather losses hit \u20ac112bn, double the 2025 total.",
    ]),
    ("EAST ASIA", [
        "Kim\u2019s deputy flew to Russia as Kim met Xi in Beijing.",
        "Hong Kong Mark Six draw pays out over HK$37m on 160,000 winning bets.",
        "Trump due to speak at a TSMC groundbreaking in Arizona.",
        "First state visit to China by a North Korean leader in 44 years.",
    ]),
    ("SOUTH ASIA", [
        "India passes women\u2019s reservation bills, 177 votes to 65.",
        "Ladakh to hold its first elections to eight Hill Councils.",
        "Four tigers found dead in a Maharashtra wildlife sanctuary.",
        "Walmart names Rohit Bhagat as Flipkart\u2019s new chief executive.",
    ]),
    ("SOUTHEAST ASIA", [
        "Duterte VP witness flip-flops in impeachment trial testimony.",
        "IMF cuts the Philippines\u2019 2026 growth forecast to 2.7%.",
        "Papua violence kills 38 amid independence anniversary protests.",
        "Duterte trial defence questions Ressa\u2019s drug-war claims.",
    ]),
    ("MIDDLE EAST", [
        "Houthi missile debris hits a Riyadh office tower, wounding four.",
        "UAE withdraws from the Quad group mediating Sudan\u2019s war.",
        "Syrian navy chief killed in a Houthi strike during a Saudi exercise.",
        "Trump clears the way for Syria to receive US military aid.",
    ]),
    ("AFRICA", [
        "UN seeks $2.8bn to fight hunger in the Horn of Africa.",
        "More than 20 nations meet in Cairo over Sudan\u2019s war.",
        "DRC-Uganda rift threatens joint operations in eastern Congo.",
        "South Africa tops the World Test Championship standings.",
    ]),
    ("LATIN AMERICA", [
        "Mercosur summit opens in Montevideo as Lula presses unity.",
        "Amazon crime footprint now spans 423 municipalities.",
        "Venezuela to rejoin IMF Article IV checks by mid-2027.",
        "El Ni\u00f1o floods kill 34 in Ecuador; ports shut in Peru.",
    ]),
]

FOOTER = (
    "Compiled from reports published on 4 December 2026  ·  Sources include "
    "Reuters, AP, Al Jazeera, The Standard, The Manila Times and "
    "The Economic Times"
)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_mast = font(SERIF_B, 60)
    f_date = font(SANS_B, 14)
    f_kicker = font(SANS_B, 13)
    f_kicker_small = font(SANS_B, 12)
    f_h1_title = font(SERIF_B, 29)
    f_h1_sum = font(SANS, 15)
    f_h_title = font(SERIF_B, 19)
    f_h_sum = font(SANS, 13)
    f_region = font(SANS_B, 14)
    f_brief = font(SANS, 12)
    f_footer = font(SANS, 11)

    y = 30

    # ---- Masthead -------------------------------------------------------
    title = "THE WORLD TODAY"
    tw = f_mast.getlength(title)
    d.text(((W - tw) / 2, y), title, font=f_mast, fill=INK)
    y += 74

    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=3)
    y += 5
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 8

    left = "FRIDAY 4 DECEMBER 2026"
    right = "ONE DAY  ·  ONE PAGE  ·  THE WHOLE WORLD"
    d.text((MARGIN, y), left, font=f_date, fill=RED)
    rw = f_date.getlength(right)
    d.text((W - MARGIN - rw, y), right, font=f_date, fill=INK)
    y += 24
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 14

    # ---- Headline 1 (full width) ----------------------------------------
    h1 = HEADLINES[0]
    d.text((MARGIN, y), h1["kicker"], font=f_kicker, fill=RED)
    y += 20
    lines = wrap(h1["title"], f_h1_title, CW)
    assert len(lines) <= 2, f"H1 title too long: {lines}"
    y = draw_lines(d, MARGIN, y, lines, f_h1_title, INK, 34)
    y += 3
    lines = wrap(h1["summary"], f_h1_sum, CW)
    assert len(lines) <= 2, f"H1 summary too long: {lines}"
    y = draw_lines(d, MARGIN, y, lines, f_h1_sum, MUTED, 19)
    y += 10
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=LIGHT_RULE, width=1)
    y += 12

    # ---- Headlines 2-4 (three columns) ----------------------------------
    col_w = (CW - 2 * 24) // 3  # 301
    col_x = [MARGIN, MARGIN + col_w + 24, MARGIN + 2 * (col_w + 24)]
    top = y
    max_bottom = top
    for i, h in enumerate(HEADLINES[1:]):
        x = col_x[i]
        cy = top
        d.text((x, cy), h["kicker"], font=f_kicker_small, fill=RED)
        cy += 19
        lines = wrap(h["title"], f_h_title, col_w)
        assert len(lines) <= 3, f"H title too long: {lines}"
        cy = draw_lines(d, x, cy, lines, f_h_title, INK, 24)
        cy += 3
        lines = wrap(h["summary"], f_h_sum, col_w)
        assert len(lines) <= 4, f"H summary too long: {lines}"
        cy = draw_lines(d, x, cy, lines, f_h_sum, MUTED, 17)
        max_bottom = max(max_bottom, cy)
    y = max_bottom + 10
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 10

    # ---- Section header ---------------------------------------------------
    d.text((MARGIN, y), "AROUND THE WORLD", font=f_region, fill=INK)
    note = "32 BRIEFS  ·  8 REGIONS"
    nw = f_kicker_small.getlength(note)
    d.text((W - MARGIN - nw, y), note, font=f_kicker_small, fill=MUTED)
    y += 22
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=LIGHT_RULE, width=1)
    y += 10
    briefs_top = y

    # ---- Briefs: 3 columns, regions stacked ------------------------------
    col_w = (CW - 2 * 20) // 3  # 304
    col_x = [MARGIN, MARGIN + col_w + 20, MARGIN + 2 * (col_w + 20)]
    # Column assignment: regions 0,1,2 -> col 0; 3,4,5 -> col 1; 6,7 -> col 2
    columns = [[0, 1, 2], [3, 4, 5], [6, 7]]
    bottom = briefs_top
    for ci, region_idx in enumerate(columns):
        x = col_x[ci]
        cy = briefs_top
        for ri in region_idx:
            name, items = BRIEFS[ri]
            d.text((x, cy), name, font=f_region, fill=RED)
            cy += 18
            d.line([(x, cy), (x + col_w, cy)], fill=RED, width=1)
            cy += 5
            for item in items:
                lines = wrap("\u2022  " + item, f_brief, col_w)
                assert len(lines) <= 2, f"Brief too long ({name}): {item} -> {lines}"
                cy = draw_lines(d, x, cy, lines, f_brief, INK, 14)
                cy += 3
            cy += 6
        bottom = max(bottom, cy)
    y = bottom

    # ---- Footer ------------------------------------------------------------
    assert y <= 985, f"Briefs overflow: bottom={y}"
    fy = 988
    d.line([(MARGIN, fy - 10), (W - MARGIN, fy - 10)], fill=RULE, width=1)
    flines = wrap(FOOTER, f_footer, CW)
    assert len(flines) <= 2, f"Footer too long: {flines}"
    draw_lines(d, MARGIN, fy, flines, f_footer, MUTED, 15)

    img.save("entry.png", format="PNG")
    print(f"saved entry.png {img.size}")


if __name__ == "__main__":
    main()
