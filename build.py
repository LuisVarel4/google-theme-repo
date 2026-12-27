"""Builds every Chrome theme in designs/, one light and one dark package each.

    pip install pillow
    python build.py

Output: themes/<design>-<mode>/ (load unpacked), dist/*.zip (upload), store/ (promo tiles).

A design is a module with NAME, VERSION, DESCRIPTION, PROMO_X, MODES, art(mode) and icon(mode, size).
"""
import importlib
import json
import shutil
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).parent
WHITE = (255, 255, 255)


def contrast(a, b):
    def lum(color):
        r, g, b = (v / 3294.6 if v <= 10 else ((v / 255 + 0.055) / 1.055) ** 2.4 for v in color)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def check_contrast(slug, mode):
    c = mode["colors"]
    # Chrome draws new-tab text in white whenever a theme has a background image
    # and ignores ntp_text, so the page itself must be dark enough.
    pairs = {"new tab page": (WHITE, mode["bg"])}
    for text, back in (("tab_text", "toolbar"), ("toolbar_text", "toolbar"), ("bookmark_text", "toolbar"),
                       ("toolbar_button_icon", "toolbar"), ("omnibox_text", "omnibox_background"),
                       ("tab_background_text", "background_tab"),
                       ("tab_background_text_inactive", "background_tab_inactive"),
                       ("tab_background_text_incognito", "background_tab_incognito"),
                       ("tab_background_text_incognito_inactive", "background_tab_incognito_inactive")):
        pairs[text] = (c[text], c[back])
    for name, (text, back) in pairs.items():
        ratio = contrast(text, back)
        assert ratio >= 4.5, f"{slug}: {name} contrast is only {ratio:.1f}:1"


def store_icon(design, mode):
    """128 px icon: 96 px artwork plus the 16 px margin the store asks for."""
    mask = Image.new("L", (384, 384))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 383, 383), 80, fill=255)
    img = Image.new("RGBA", (128, 128), mode["panel"] + (0,))
    art = design.icon(mode, 96)
    art.putalpha(mask.resize((96, 96), Image.LANCZOS))
    img.paste(art, (16, 16))
    return img


def promo(design, mode):
    img = Image.new("RGBA", (440, 280), mode["bg"] + (255,))
    art = design.art(mode)
    height = min(art.height, 280)
    img.alpha_composite(art.crop((design.PROMO_X, art.height - height, design.PROMO_X + 440, art.height)),
                        (0, 280 - height))
    return img.convert("RGB")


def build(design, name, mode_name, mode):
    slug = f"{name}-{mode_name}"
    check_contrast(slug, mode)
    out = ROOT / "themes" / slug
    (out / "images").mkdir(parents=True)
    store_icon(design, mode).save(out / "images/icon128.png")
    design.art(mode).convert("RGB").save(out / "images/ntp.png")
    manifest = {
        "manifest_version": 3,
        "name": design.NAME.format(mode_name.title()),
        "version": design.VERSION,
        "description": design.DESCRIPTION.format(mode_name),
        "icons": {"128": "images/icon128.png"},
        "theme": {
            "images": {"theme_ntp_background": "images/ntp.png"},
            "colors": {**mode["colors"], "ntp_background": mode["bg"], "ntp_text": WHITE, "ntp_link": WHITE},
            "properties": {
                "ntp_background_alignment": "bottom",
                "ntp_background_repeat": "repeat-x",
                "ntp_logo_alternate": 1,
            },
        },
    }
    assert len(manifest["description"]) <= 132, "store limit"
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    with zipfile.ZipFile(ROOT / "dist" / f"{slug}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out).as_posix())
    promo(design, mode).save(ROOT / "store" / f"{slug}-promo-440x280.png")
    print("built", slug)


def main():
    for folder in ("themes", "dist"):
        shutil.rmtree(ROOT / folder, ignore_errors=True)
        (ROOT / folder).mkdir()
    (ROOT / "store").mkdir(exist_ok=True)
    for file in sorted((ROOT / "designs").glob("*.py")):
        design = importlib.import_module(f"designs.{file.stem}")
        for mode_name, mode in design.MODES.items():
            build(design, file.stem.replace("_", "-"), mode_name, mode)


if __name__ == "__main__":
    main()
