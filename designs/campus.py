"""Ciudad Blanca: original campus skyline in the colours of the Universidad Nacional de Colombia."""
import math

from PIL import Image, ImageDraw

NAME = "Ciudad Blanca {}"
VERSION = "1.1.0"
DESCRIPTION = ("Unofficial {} theme in the colours of the Universidad Nacional de Colombia. "
               "Not affiliated with the university.")
PROMO_X = 740  # left edge of the part of the artwork shown on the promo tile

# Palette from the UNAL visual identity guide
GREEN = (148, 180, 59)       # Pantone 376 C, institutional
RED = (166, 28, 49)          # Pantone 187 C, alternate
DARK_GREEN = (70, 107, 63)   # Pantone 7743 C
DARK_RED = (118, 35, 47)     # Pantone 188 C
GREY = (86, 90, 92)          # Pantone 425 C
LIGHT_GREY = (177, 178, 176) # Pantone 421 C
BLACK = (29, 29, 27)
WHITE = (255, 255, 255)

MODES = {
    "light": {
        "panel": GREEN, "bg": DARK_GREEN,
        "scene": {"hill": DARK_GREEN, "far": (84, 124, 72), "near": (104, 143, 66), "wall": WHITE, "shade": (221, 226, 212),
                  "window": GREY, "lit": GREY, "tree": GREEN, "tree2": (58, 90, 52), "accent": RED},
        "colors": {
            "frame": GREEN,
            "frame_inactive": (190, 209, 137),
            "frame_incognito": GREY,
            "frame_incognito_inactive": (110, 114, 116),
            "background_tab": GREEN,
            "background_tab_inactive": (190, 209, 137),
            "background_tab_incognito": GREY,
            "background_tab_incognito_inactive": (110, 114, 116),
            "tab_background_text": BLACK,
            "tab_background_text_inactive": BLACK,
            "tab_background_text_incognito": WHITE,
            "tab_background_text_incognito_inactive": WHITE,
            "tab_text": BLACK,
            "toolbar": WHITE,
            "toolbar_text": BLACK,
            "toolbar_button_icon": DARK_GREEN,
            "bookmark_text": BLACK,
            "omnibox_background": (240, 243, 230),
            "omnibox_text": BLACK,
            "button_background": GREEN,
            "ntp_background": WHITE,
            "ntp_text": BLACK,
            "ntp_link": DARK_GREEN,
            "ntp_header": GREEN,
        },
    },
    "dark": {
        "panel": DARK_GREEN, "bg": BLACK,
        "scene": {"hill": GREEN, "far": (37, 46, 35), "near": (48, 68, 44), "wall": LIGHT_GREY, "shade": (134, 137, 134),
                  "window": (52, 55, 55), "lit": (205, 224, 140), "tree": DARK_GREEN, "tree2": (50, 78, 46),
                  "accent": RED},
        "colors": {
            "frame": BLACK,
            "frame_inactive": (44, 45, 44),
            "frame_incognito": BLACK,
            "frame_incognito_inactive": (44, 45, 44),
            "background_tab": BLACK,
            "background_tab_inactive": (44, 45, 44),
            "background_tab_incognito": BLACK,
            "background_tab_incognito_inactive": (44, 45, 44),
            "tab_background_text": (214, 215, 213),
            "tab_background_text_inactive": LIGHT_GREY,
            "tab_background_text_incognito": (214, 215, 213),
            "tab_background_text_incognito_inactive": LIGHT_GREY,
            "tab_text": WHITE,
            "toolbar": DARK_GREEN,
            "toolbar_text": WHITE,
            "toolbar_button_icon": WHITE,
            "bookmark_text": WHITE,
            "omnibox_background": BLACK,
            "omnibox_text": WHITE,
            "button_background": BLACK,  # also paints the window controls
            "ntp_background": BLACK,
            "ntp_text": WHITE,
            "ntp_link": WHITE,
            "ntp_header": DARK_GREEN,
        },
    },
}

SIZE = (1920, 380)
LETTER_STRENGTH = 0.05  # how far the U and N lean from the page colour towards white


def art(mode):
    """Original campus skyline. Tiles horizontally, so it fills any window width."""
    c, s = mode["scene"], 3
    w, h = SIZE
    img = Image.new("RGB", (w * s, h * s), mode["bg"])
    d = ImageDraw.Draw(img)

    def rect(x, y, rw, rh, color):
        d.rectangle((x * s, y * s, (x + rw) * s - 1, (y + rh) * s - 1), fill=color)

    def hills(base, waves, color):
        # whole numbers of cycles keep the two edges identical
        pts = [(x * s, (h - base - sum(a * math.sin(2 * math.pi * n * x / w + p) for a, n, p in waves)) * s)
               for x in range(0, w + 1, 2)]
        d.polygon(pts + [(w * s, h * s), (0, h * s)], fill=color)

    def tree(x, size, color):
        rect(x - 2, h - 12 - size, 4, size + 6, c["tree2"])
        top = h - 14 - size * 1.7
        d.ellipse(((x - size / 2) * s, top * s, (x + size / 2) * s, (top + size * 1.25) * s), fill=color)

    def building(x, bw, bh, floors, bays, roof=False):
        top = h - 10 - bh
        rect(x, top, bw, bh, c["wall"])
        rect(x + bw - 12, top, 12, bh, c["shade"])
        if roof:
            rect(x - 6, top - 5, bw + 12, 5, c["accent"])
        gap = (bh - 18) / floors
        bay = (bw - 28) / bays
        for f in range(floors):
            for b in range(bays):
                color = c["lit"] if (f * 5 + b * 3 + x) % 4 == 0 else c["window"]
                rect(round(x + 9 + b * bay), round(top + 9 + f * gap), round(bay - 4), round(gap - 7), color)

    def letters(bottom, height, width, stem):
        """Faint U and N rising behind the hills, one on each side of the shortcuts."""
        tone = tuple(round(v + (255 - v) * LETTER_STRENGTH) for v in mode["bg"])
        top = bottom - height
        x = 560 - width // 2
        d.rounded_rectangle((x * s, (top - width) * s, (x + width) * s, bottom * s), width / 2 * s, fill=tone)
        d.rounded_rectangle(((x + stem) * s, (top - width) * s, (x + width - stem) * s, (bottom - stem) * s),
                            (width / 2 - stem) * s, fill=mode["bg"])
        rect(x, top - width, width + 1, width, mode["bg"])
        x = 1360 - width // 2
        rect(x, top, stem, height, tone)
        rect(x + width - stem, top, stem, height, tone)
        d.polygon([(px * s, py * s) for px, py in (
            (x, top), (x + stem, top), (x + width, bottom), (x + width - stem, bottom))], fill=tone)

    letters(h - 60, 250, 190, 50)
    hills(112, ((34, 2, 0.4), (16, 5, 1.7), (7, 9, 0.2)), c["far"])
    hills(58, ((16, 3, 2.1), (8, 7, 0.9)), c["near"])
    for x, bw, bh, floors, bays, roof in (
            (90, 190, 56, 2, 7, False), (330, 84, 112, 5, 3, False), (440, 230, 46, 2, 8, True),
            (760, 130, 84, 4, 4, False), (930, 210, 60, 2, 8, False), (1210, 90, 126, 6, 3, True),
            (1325, 180, 52, 2, 6, False), (1590, 220, 72, 3, 8, False)):
        building(x, bw, bh, floors, bays, roof)
    for i, x in enumerate((40, 66, 300, 424, 690, 722, 744, 908, 1160, 1186, 1312, 1530, 1556, 1836, 1870)):
        tree(x, (34, 26, 40)[i % 3], c["tree"] if i % 2 else c["tree2"])
    rect(0, h - 10, w, 10, c["tree2"])
    return img.resize(SIZE, Image.LANCZOS).convert("RGBA")


def icon(mode, size):
    """Original mark: a white campus building in front of a hill."""
    c, k = mode["scene"], size * 4 / 96
    img = Image.new("RGBA", (size * 4, size * 4), mode["panel"] + (255,))
    d = ImageDraw.Draw(img)

    def box(x, y, w, h):
        return (round(x * k), round(y * k), round((x + w) * k) - 1, round((y + h) * k) - 1)

    d.ellipse(box(-22, 42, 140, 120), fill=c["hill"])
    d.rectangle(box(22, 30, 40, 48), fill=WHITE)
    d.rectangle(box(18, 25, 48, 5), fill=c["accent"])
    for y in (37, 50, 63):
        for x in (28, 39, 50):
            d.rectangle(box(x, y, 7, 8), fill=GREY)
    d.rectangle(box(72, 58, 3, 20), fill=WHITE)
    d.ellipse(box(64, 40, 19, 25), fill=mode["panel"])
    d.rectangle(box(0, 78, 96, 18), fill=c["tree2"])
    return img.resize((size, size), Image.LANCZOS)
