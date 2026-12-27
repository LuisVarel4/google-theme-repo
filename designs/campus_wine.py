"""Ciudad Blanca Wine: the campus skyline in the university's wine red instead of green."""
from designs.campus import BLACK, DARK_RED, GREY, LIGHT_GREY, PROMO_X, RED, WHITE, art, icon

__all__ = ["NAME", "VERSION", "DESCRIPTION", "PROMO_X", "MODES", "art", "icon"]

NAME = "Ciudad Blanca Wine {}"
VERSION = "1.1.0"
DESCRIPTION = ("Unofficial {} theme in the wine red of the Universidad Nacional de Colombia. "
               "Not affiliated with the university.")

WINE = DARK_RED  # Pantone 188 C
# Chrome draws the new tab button with toolbar_button_icon when the window is not focused,
# so that bar has to be pale enough for wine icons.
PALE_WINE = (232, 200, 204)

MODES = {
    "light": {
        "panel": WINE, "bg": WINE,
        "scene": {"hill": (160, 74, 82), "far": (136, 50, 61), "near": (158, 72, 80), "wall": WHITE,
                  "shade": (232, 218, 219), "window": GREY, "lit": GREY, "tree": (205, 112, 116),
                  "tree2": (86, 22, 33), "accent": RED},
        "colors": {
            "frame": WINE,
            "frame_inactive": PALE_WINE,
            "frame_incognito": GREY,
            "frame_incognito_inactive": (110, 114, 116),
            "background_tab": WINE,
            "background_tab_inactive": PALE_WINE,
            "background_tab_incognito": GREY,
            "background_tab_incognito_inactive": (110, 114, 116),
            "tab_background_text": WHITE,
            "tab_background_text_inactive": BLACK,
            "tab_background_text_incognito": WHITE,
            "tab_background_text_incognito_inactive": WHITE,
            "tab_text": BLACK,
            "toolbar": WHITE,
            "toolbar_text": BLACK,
            "toolbar_button_icon": WINE,
            "bookmark_text": BLACK,
            "omnibox_background": (247, 237, 238),
            "omnibox_text": BLACK,
            "button_background": WINE,
            "ntp_header": WINE,
        },
    },
    "dark": {
        "panel": WINE, "bg": BLACK,
        "scene": {"hill": (160, 74, 82), "far": (50, 32, 35), "near": (76, 37, 43), "wall": LIGHT_GREY,
                  "shade": (134, 137, 134), "window": (52, 55, 55), "lit": (255, 214, 145), "tree": WINE,
                  "tree2": (84, 28, 37), "accent": RED},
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
            "toolbar": WINE,
            "toolbar_text": WHITE,
            "toolbar_button_icon": WHITE,
            "bookmark_text": WHITE,
            "omnibox_background": BLACK,
            "omnibox_text": WHITE,
            "button_background": BLACK,  # also paints the window controls
            "ntp_header": WINE,
        },
    },
}
