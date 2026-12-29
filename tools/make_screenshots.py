#!/usr/bin/env python3
"""Draw the three storefront screenshots for Button & Brush with PIL.

The scenes mirror game/index.html: same 1024x640 canvas, horizontal sheet,
house on the right, red/yellow stones, brush trail, and End/Hammer/Score HUD.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
SHEET = (48, 74, 976, 566)
HOUSE = (820, 320)
HOUSE_R = 112
HACK = (112, 320)
STONE_R = 16
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "screenshots")

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def font(size):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def base_scene(end, hammer, red_score, yellow_score, power, curl_label,
               stones_left, caption):
    img = Image.new("RGB", (W, H), (16, 49, 79))
    d = ImageDraw.Draw(img, "RGBA")

    # Ice sheet with a soft vertical gradient.
    for y in range(SHEET[1], SHEET[3]):
        t = (y - SHEET[1]) / (SHEET[3] - SHEET[1])
        colour = (int(234 - 28 * t), int(245 - 21 * t), int(251 - 18 * t))
        d.line([(SHEET[0] + 14, y), (SHEET[2] - 14, y)], fill=colour)
    d.rounded_rectangle(SHEET, radius=14, outline=(127, 178, 212), width=3)

    # Pebble speckle.
    rng = random.Random(20261229)
    for _ in range(520):
        x = rng.uniform(SHEET[0] + 8, SHEET[2] - 8)
        y = rng.uniform(SHEET[1] + 8, SHEET[3] - 8)
        d.rectangle([x, y, x + 2, y + 2], fill=(255, 255, 255, 130))

    # Centre and tee lines, hog and back lines.
    d.line([(SHEET[0] + 8, HOUSE[1]), (SHEET[2] - 8, HOUSE[1])],
           fill=(70, 130, 180, 150), width=2)
    d.line([(HOUSE[0], SHEET[1] + 8), (HOUSE[0], SHEET[3] - 8)],
           fill=(70, 130, 180, 150), width=2)
    for x in (330, 948):
        d.line([(x, SHEET[1] + 6), (x, SHEET[3] - 6)],
               fill=(214, 58, 47, 200), width=4)

    # House rings.
    for radius, colour in ((HOUSE_R, (47, 111, 179)),
                           (HOUSE_R * 0.67, (255, 255, 255)),
                           (HOUSE_R * 0.36, (214, 58, 47)),
                           (HOUSE_R * 0.13, (255, 255, 255))):
        d.ellipse([HOUSE[0] - radius, HOUSE[1] - radius,
                   HOUSE[0] + radius, HOUSE[1] + radius],
                  fill=colour, outline=(40, 80, 120, 130), width=2)

    # Hack.
    d.rounded_rectangle([HACK[0] - 26, HACK[1] - 14, HACK[0] - 12, HACK[1] + 14],
                        radius=4, fill=(90, 107, 120))

    # HUD text: End / Hammer / Score.
    hud = font(21)
    d.text((52, 24), f"End {end} / 4", font=hud, fill=(238, 246, 252))
    hammer_text = f"Hammer: {hammer}"
    tw = d.textlength(hammer_text, font=hud)
    d.text(((W - tw) / 2, 24), hammer_text, font=hud, fill=(238, 246, 252))
    score_text = f"Score  You {red_score} — {yellow_score} AI"
    tw = d.textlength(score_text, font=hud)
    d.text((W - 52 - tw, 24), score_text, font=hud, fill=(238, 246, 252))

    # Power meter and stones-left, bottom of frame.
    small = font(15)
    d.text((52, H - 70), f"Power {power}   Curl {curl_label}",
           font=small, fill=(207, 230, 245))
    d.rounded_rectangle([52, H - 44, 372, H - 30], radius=7,
                        fill=(255, 255, 255, 46))
    meter_end = 52 + int(320 * power / 100)
    d.rounded_rectangle([52, H - 44, meter_end, H - 30], radius=7,
                        fill=(255, 215, 94))
    left_text = f"Stones left  You {stones_left[0]} · AI {stones_left[1]}"
    tw = d.textlength(left_text, font=small)
    d.text((W - 52 - tw, H - 48), left_text, font=small, fill=(207, 230, 245))

    # Caption pill, bottom centre.
    cap_font = font(17)
    tw = d.textlength(caption, font=cap_font)
    d.rounded_rectangle([(W - tw) / 2 - 16, H - 52, (W + tw) / 2 + 16, H - 16],
                        radius=18, fill=(10, 26, 44, 190))
    d.text(((W - tw) / 2, H - 44), caption, font=cap_font, fill=(255, 215, 94))
    return img, d


def stone(d, x, y, team):
    d.ellipse([x - STONE_R + 3, y - STONE_R * 0.82 + 5,
               x + STONE_R + 3, y + STONE_R * 0.82 + 5],
              fill=(30, 60, 90, 70))
    d.ellipse([x - STONE_R, y - STONE_R, x + STONE_R, y + STONE_R],
              fill=(195, 206, 214), outline=(110, 125, 137), width=2)
    inner = STONE_R * 0.58
    colour = (214, 58, 47) if team == "red" else (242, 196, 24)
    d.ellipse([x - inner, y - inner, x + inner, y + inner], fill=colour)
    handle = (143, 31, 22) if team == "red" else (154, 122, 8)
    d.rounded_rectangle([x - 9, y - 3.5, x + 9, y + 3.5], radius=3, fill=handle)


def brush_trail(d, points):
    for i, (x, y) in enumerate(points):
        alpha = int(60 + 150 * (i + 1) / len(points))
        d.ellipse([x - 20, y - 9, x + 20, y + 9], fill=(255, 255, 255, alpha))


def broom(d, x, y):
    d.line([(x + 6, y - 36), (x, y)], fill=(122, 74, 33), width=5)
    d.rounded_rectangle([x - 18, y - 5, x + 18, y + 6], radius=5,
                        fill=(255, 215, 94))
    for offset in range(-14, 15, 7):
        d.line([(x + offset, y + 6), (x + offset + 3, y + 15)],
               fill=(122, 74, 33), width=2)


def scene_aiming():
    img, d = base_scene(1, "AI", 0, 0, 62, "clockwise",
                        (4, 4), "Aim, set power and curl — then throw")
    # Dashed aim line with a curl bend toward the house.
    for i in range(34):
        t0, t1 = i / 34, (i + 0.55) / 34
        def point(t):
            x = HACK[0] + 30 + t * 620
            y = HACK[1] - 46 * t + 74 * t * t
            return x, y
        d.line([point(t0), point(t1)], fill=(214, 58, 47, 225), width=3)
    stone(d, HACK[0], HACK[1], "red")
    stone(d, HOUSE[0] - 34, HOUSE[1] - 58, "yellow")  # AI guard already placed
    return img


def scene_sweeping():
    img, d = base_scene(2, "You", 1, 0, 68, "counter-clockwise",
                        (2, 2), "Hold Space to sweep — less friction, straighter line")
    # Curved brush trail behind the sliding red stone.
    trail = []
    for i in range(26):
        t = i / 25
        trail.append((330 + t * 300, 392 - 66 * t + 18 * math.sin(t * 5)))
    brush_trail(d, trail)
    stone(d, 648, 330, "red")
    broom(d, 684, 330)
    stone(d, HOUSE[0] - 12, HOUSE[1] + 40, "yellow")
    stone(d, HOUSE[0] + 52, HOUSE[1] - 66, "yellow")
    stone(d, HOUSE[0] - 96, HOUSE[1] - 24, "red")
    stone(d, 452, 452, "yellow")
    return img


def scene_scoring():
    img, d = base_scene(4, "AI", 3, 2, 58, "clockwise",
                        (0, 0), "End 4 scored: red closest to the button takes 2")
    # Counting stones ringed in gold; opponent best marked with a cross ring.
    positions = [
        (HOUSE[0] - 16, HOUSE[1] + 10, "red", True),
        (HOUSE[0] + 34, HOUSE[1] - 30, "red", True),
        (HOUSE[0] - 58, HOUSE[1] - 52, "yellow", False),
        (HOUSE[0] + 78, HOUSE[1] + 44, "yellow", False),
        (HOUSE[0] - 128, HOUSE[1] + 66, "red", False),
        (HOUSE[0] + 20, HOUSE[1] + 96, "yellow", False),
        (560, 250, "red", False),
        (470, 410, "yellow", False),
    ]
    for x, y, team, counting in positions:
        stone(d, x, y, team)
        if counting:
            d.ellipse([x - 24, y - 24, x + 24, y + 24],
                      outline=(255, 190, 30), width=4)
    # Distance callout to the button.
    d.line([(HOUSE[0] - 16, HOUSE[1] + 10), HOUSE],
           fill=(255, 190, 30), width=3)
    label = "closest stone scores"
    label_font = font(16)
    tw = d.textlength(label, font=label_font)
    d.rounded_rectangle([HOUSE[0] - 190, 150, HOUSE[0] - 190 + tw + 24, 182],
                        radius=8, fill=(10, 26, 44, 200))
    d.text((HOUSE[0] - 178, 157), label, font=label_font, fill=(255, 215, 94))
    return img


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    scenes = [
        ("1-aiming.png", scene_aiming()),
        ("2-sweeping.png", scene_sweeping()),
        ("3-scoring.png", scene_scoring()),
    ]
    for name, img in scenes:
        if img.size != (W, H):
            raise SystemExit(f"{name}: expected {(W, H)}, got {img.size}")
        path = os.path.normpath(os.path.join(OUT_DIR, name))
        img.save(path, "PNG")
        print(f"wrote {path} {img.size[0]}x{img.size[1]} "
              f"{os.path.getsize(path)} bytes")


if __name__ == "__main__":
    main()
