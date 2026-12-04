#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news summary image (1024x1024 PNG).

A newspaper front page for Friday 4 December 2026: masthead, date line,
and six stories from that day, each with a colour-coded region chip.
Fully deterministic - the same bytes on every run. Run with:
    python3 draw.py            # writes entry.png beside this file
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SIZE = 1024
EDGE = 40
INNER = SIZE - 2 * EDGE

CREAM = (250, 246, 238)
NAVY = (27, 42, 74)
CRIMSON = (185, 28, 28)
MUTED = (96, 94, 90)
FAINT = (203, 195, 181)
BODY_INK = (58, 58, 56)
WHITE = (255, 255, 255)

CHIP = {
    "USA": (27, 42, 74),
    "ASIA": (13, 116, 110),
    "MIDDLE EAST": (180, 120, 10),
    "ECONOMY": (109, 40, 217),
    "AMERICAS": (34, 139, 60),
}

DEJAVU = "/usr/share/fonts/truetype/dejavu/"
TITLE_FONT = ImageFont.truetype(DEJAVU + "DejaVuSans-Bold.ttf", 56)
DATE_FONT = ImageFont.truetype(DEJAVU + "DejaVuSans-Bold.ttf", 36)
KICKER_FONT = ImageFont.truetype(DEJAVU + "DejaVuSans.ttf", 23)
HEAD_FONT = ImageFont.truetype(DEJAVU + "DejaVuSans-Bold.ttf", 28)
SUMMARY_FONT = ImageFont.truetype(DEJAVU + "DejaVuSans.ttf", 22)
CHIP_FONT = ImageFont.truetype(DEJAVU + "DejaVuSans-Bold.ttf", 17)
CREDIT_FONT = ImageFont.truetype(DEJAVU + "DejaVuSans.ttf", 18)

# (region chip, headline, one-line summary) - all 4 December 2026.
STORIES = [
    ("USA",
     "Trump breaks ground at TSMC Arizona chip plant",
     "Fifth phase of TSMC's Phoenix expansion, part of a $265 billion "
     "US chipmaking push."),
    ("ASIA",
     "Kim returns home after first state visit to China",
     "Kim crosses back into North Korea at dawn, saying the trip lifted "
     "ties to a new stage."),
    ("ASIA",
     "Duterte takes the stand at her impeachment trial",
     "Philippine vice president to testify in a trial that could end her "
     "2028 hopes."),
    ("MIDDLE EAST",
     "Pakistan PM Sharif visits Iran for ECO summit",
     "Sharif to hold talks with President Pezeshkian as the US-Israeli "
     "war with Iran widens."),
    ("ECONOMY",
     "US jobs report due as Fed rate decision nears",
     "November payrolls land Friday; strong data would firm bets on a "
     "December Fed rise."),
    ("AMERICAS",
     "Mercosur leaders meet in Montevideo amid trade rift",
     "Lula and Milei face off over solo trade deals in the bloc's worst "
     "crisis in 35 years."),
]


def wrap_text(canvas, text, font, width):
    """Split text into lines that each fit inside width pixels."""
    lines = []
    current = ""
    for word in text.split(" "):
        candidate = word if not current else current + " " + word
        if canvas.textlength(candidate, font=font) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centred(canvas, y, text, font, colour):
    """Draw text centred horizontally at height y."""
    x = (SIZE - canvas.textlength(text, font=font)) / 2
    canvas.text((x, y), text, font=font, fill=colour)


def draw_chip(canvas, x, y, label):
    """A small rounded region chip with white bold text."""
    width = canvas.textlength(label, font=CHIP_FONT) + 22
    canvas.rounded_rectangle([x, y, x + width, y + 28], radius=6,
                             fill=CHIP[label])
    canvas.text((x + 11, y + 5), label, font=CHIP_FONT, fill=WHITE)
    return width


def render():
    page = Image.new("RGB", (SIZE, SIZE), CREAM)
    canvas = ImageDraw.Draw(page)

    # --- Masthead -------------------------------------------------------
    centred(canvas, 30, "THE WORLD IN ONE DAY", TITLE_FONT, NAVY)
    centred(canvas, 102, "FRIDAY, 4 DECEMBER 2026", DATE_FONT, CRIMSON)
    canvas.line([(EDGE, 162), (SIZE - EDGE, 162)], fill=NAVY, width=3)
    canvas.line([(EDGE, 168), (SIZE - EDGE, 168)], fill=NAVY, width=1)
    centred(canvas, 182, "Six stories that defined the day \u2014 from Phoenix to Pyongyang,",
            KICKER_FONT, MUTED)
    centred(canvas, 210, "Manila to Montevideo", KICKER_FONT, MUTED)

    # --- Stories --------------------------------------------------------
    top = 252
    step = 118
    for index, (region, headline, summary) in enumerate(STORIES):
        y = top + index * step
        draw_chip(canvas, EDGE, y, region)
        canvas.text((EDGE, y + 34), headline, font=HEAD_FONT, fill=NAVY)
        wrapped = wrap_text(canvas, summary, SUMMARY_FONT, INNER)
        line_y = y + 68
        for line in wrapped[:2]:
            canvas.text((EDGE, line_y), line, font=SUMMARY_FONT, fill=BODY_INK)
            line_y += 27
        if index < len(STORIES) - 1:
            canvas.line([(EDGE, y + step - 14), (SIZE - EDGE, y + step - 14)],
                        fill=FAINT, width=1)

    # --- Footer ---------------------------------------------------------
    canvas.line([(EDGE, 966), (SIZE - EDGE, 966)], fill=NAVY, width=1)
    centred(canvas, 976,
            "Sources: Associated Press \u00b7 Agence France-Presse \u00b7 Reuters",
            CREDIT_FONT, MUTED)

    page.save(os.path.join(HERE, "entry.png"), format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    render()
