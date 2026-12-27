"""Lane 4: freestyle swimmers and a lane rope. Lane 4 is where the fastest qualifier swims."""
import math

from PIL import Image, ImageDraw

NAME = "Lane 4 {}"
VERSION = "1.0.0"
DESCRIPTION = "A {} theme for swimmers: pool blues, freestyle swimmers and a lane rope along every new tab."
PROMO_X = 250  # left edge of the part of the artwork shown on the promo tile

AQUA = (112, 205, 221)
POOL = (0, 97, 150)
NAVY = (9, 24, 40)
DEEP = (14, 67, 104)
INK = (10, 32, 48)
WHITE = (255, 255, 255)
RED = (214, 48, 49)
YELLOW = (255, 200, 40)

MODES = {
    "light": {
        "panel": AQUA, "bg": POOL,
        "scene": {"waves": ((22, 122, 176), (58, 160, 200), AQUA, (160, 226, 236)), "body": WHITE,
                  "cap": RED, "goggles": INK, "rope": (RED, WHITE, YELLOW)},
        "colors": {
            "frame": AQUA,
            "frame_inactive": (178, 228, 237),
            "frame_incognito": DEEP,
            "frame_incognito_inactive": (40, 88, 122),
            "background_tab": AQUA,
            "background_tab_inactive": (178, 228, 237),
            "background_tab_incognito": DEEP,
            "background_tab_incognito_inactive": (40, 88, 122),
            "tab_background_text": INK,
            "tab_background_text_inactive": INK,
            "tab_background_text_incognito": WHITE,
            "tab_background_text_incognito_inactive": WHITE,
            "tab_text": INK,
            "toolbar": WHITE,
            "toolbar_text": INK,
            "toolbar_button_icon": POOL,
            "bookmark_text": INK,
            "omnibox_background": (230, 245, 249),
            "omnibox_text": INK,
            "button_background": AQUA,
            "ntp_header": AQUA,
        },
    },
    "dark": {
        "panel": DEEP, "bg": NAVY,
        "scene": {"waves": ((13, 42, 66), (14, 56, 87), DEEP, (24, 92, 136)), "body": (205, 220, 230),
                  "cap": YELLOW, "goggles": NAVY, "rope": (RED, (205, 220, 230), YELLOW)},
        "colors": {
            "frame": NAVY,
            "frame_inactive": (22, 38, 55),
            "frame_incognito": NAVY,
            "frame_incognito_inactive": (22, 38, 55),
            "background_tab": NAVY,
            "background_tab_inactive": (22, 38, 55),
            "background_tab_incognito": NAVY,
            "background_tab_incognito_inactive": (22, 38, 55),
            "tab_background_text": (205, 220, 230),
            "tab_background_text_inactive": (165, 182, 195),
            "tab_background_text_incognito": (205, 220, 230),
            "tab_background_text_incognito_inactive": (165, 182, 195),
            "tab_text": WHITE,
            "toolbar": DEEP,
            "toolbar_text": WHITE,
            "toolbar_button_icon": WHITE,
            "bookmark_text": WHITE,
            "omnibox_background": NAVY,
            "omnibox_text": WHITE,
            "button_background": NAVY,  # also paints the window controls
            "ntp_header": DEEP,
        },
    },
}

SIZE = (1920, 210)


def swimmer(d, x, y, k, c):
    """Freestyle swimmer moving right. (x, y) is the shoulder at the waterline, k the scale."""
    def p(dx, dy):
        return x + dx * k, y + dy * k

    def limb(points, width):
        d.line([p(*q) for q in points], fill=c["body"], width=round(width * k), joint="curve")
        r = width / 2
        for dx, dy in points:
            d.ellipse((*p(dx - r, dy - r), *p(dx + r, dy + r)), fill=c["body"])

    limb([(30, 5), (84, 9)], 9)                         # lead arm, stretched forward
    d.polygon([p(8, -13), p(-40, -7), p(-104, 3), p(-104, 12), p(10, 16)], fill=c["body"])  # flat body line
    limb([(0, -3), (18, -40), (52, -12)], 11)           # recovering arm, high elbow
    d.ellipse((*p(14, -15), *p(44, 15)), fill=c["body"])
    d.pieslice((*p(13, -16), *p(45, 16)), 165, 345, fill=c["cap"])
    d.ellipse((*p(35, -2), *p(44, 5)), fill=c["goggles"])


def wave(x, w, base, waves):
    return base + sum(a * math.sin(2 * math.pi * n * x / w + ph) for a, n, ph in waves)


def art(mode):
    """New-tab artwork. Tiles horizontally, so it fills any window width."""
    c, s = mode["scene"], 3
    w, h = SIZE
    img = Image.new("RGB", (w * s, h * s), mode["bg"])
    d = ImageDraw.Draw(img)

    # whole numbers of cycles keep the two edges identical
    layers = ((62, ((12, 3, 0.3), (6, 7, 1.1))), (92, ((8, 5, 2.0), (4, 11, 0.4))),
              (122, ((6, 8, 0.8), (3, 14, 2.2))), (172, ((4, 9, 1.5), (2, 16, 0.1))))

    def fill(i):
        base, waves = layers[i]
        pts = [(x * s, wave(x, w, base, waves) * s) for x in range(0, w + 1, 2)]
        d.polygon(pts + [(w * s, h * s), (0, h * s)], fill=c["waves"][i])

    fill(0)
    fill(1)
    for x in (470, 1110, 1750):
        swimmer(d, x * s, (wave(x, w, *layers[2]) - 4) * s, s, c)
    fill(2)
    # lane rope: floats in blocks of eight, resting on the front wave
    step = 12
    for i in range(w // step):
        x = i * step
        y = wave(x + step / 2, w, 170, layers[3][1])
        color = c["rope"][(0, 1, 2, 1)[i // 8 % 4]]
        d.rounded_rectangle(((x + 1) * s, (y - 8) * s, (x + step - 1) * s, (y + 8) * s), 3 * s, fill=color)
    fill(3)
    return img.resize(SIZE, Image.LANCZOS).convert("RGBA")


def icon(mode, size):
    """Swimmer over two waves."""
    c, k = mode["scene"], size * 4 / 96
    img = Image.new("RGBA", (size * 4, size * 4), mode["bg"] + (255,))
    d = ImageDraw.Draw(img)

    def fill(base, phase, color):
        pts = [(x * k, (base + 4 * math.sin(2 * math.pi * x / 48 + phase)) * k) for x in range(97)]
        d.polygon(pts + [(96 * k, 96 * k), (0, 96 * k)], fill=color)

    swimmer(d, 38 * k, 50 * k, 0.72 * k, c)
    fill(56, 0.6, c["waves"][2])
    fill(74, 2.6, c["waves"][3])
    return img.resize((size, size), Image.LANCZOS)
