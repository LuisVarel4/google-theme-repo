# Google Chrome themes

Original light and dark themes for Google Chrome. Chrome themes cannot follow the system's
light/dark setting, so each mode is a separate package.

## Lane 4

Pool blues, freestyle swimmers and a lane rope.

| Light | Dark |
| --- | --- |
| ![Lane 4 Light](store/swimming-light-screenshot-1280x800.png) | ![Lane 4 Dark](store/swimming-dark-screenshot-1280x800.png) |

## Ciudad Blanca

A campus skyline in the colours of the Universidad Nacional de Colombia. Unofficial, with original
artwork; not affiliated with or endorsed by the university.

| Light | Dark |
| --- | --- |
| ![Ciudad Blanca Light](store/campus-light-screenshot-1280x800.png) | ![Ciudad Blanca Dark](store/campus-dark-screenshot-1280x800.png) |

### Ciudad Blanca Wine

The same campus in the university's wine red.

| Light | Dark |
| --- | --- |
| ![Ciudad Blanca Wine Light](store/campus-wine-light-screenshot-1280x800.png) | ![Ciudad Blanca Wine Dark](store/campus-wine-dark-screenshot-1280x800.png) |

## Layout

- `designs/`: one Python file per theme, with its name, version, colours and artwork
- `themes/`: unpacked themes (generated)
- `dist/`: zips for the Chrome Web Store (generated)
- `store/`: listing images. Promo tiles are generated, screenshots are captured by hand

## Build

    pip install pillow
    python build.py

The build fails if any text would be hard to read (contrast below 4.5:1). To add a theme, copy a file in
`designs/` and change it. Raise its `VERSION` before uploading an update.

## Try one locally

Open `chrome://extensions`, turn on **Developer mode**, click **Load unpacked** and pick a folder in `themes/`.
To undo it: `chrome://settings/appearance` > **Reset to default**.
