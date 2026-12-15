"""Put the six views from six_views.py on one labelled sheet.

    python make_sheet.py <views folder> [--out views.png] [--iso]

Layout: front, right, back on the top row; left, top, bottom below (with
--iso, a third row holds the iso view). Needs Pillow (pip install pillow).
"""

import argparse
import os

from PIL import Image, ImageDraw, ImageFont

ORDER = ['front', 'right', 'back', 'left', 'top', 'bottom']
BG = (47, 52, 60)


def _font(size):
    for name in ('arialbd.ttf', 'DejaVuSans-Bold.ttf'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def _tile(path, label, w, h):
    img = Image.open(path).convert('RGBA')
    tile = Image.new('RGB', img.size, BG)
    tile.paste(img, mask=img.split()[3])
    tile = tile.resize((w, h))
    d = ImageDraw.Draw(tile)
    d.rectangle([0, 0, w, 44], fill=(25, 28, 33))
    d.text((14, 8), label.upper(), fill=(255, 255, 255), font=_font(26))
    return tile


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('views')
    ap.add_argument('--out')
    ap.add_argument('--iso', action='store_true', help='add the iso view as a third row')
    a = ap.parse_args()

    w, h = 600, 450
    names = ORDER + (['iso'] if a.iso else [])
    rows = (len(names) + 2) // 3
    sheet = Image.new('RGB', (3 * w + 4 * 8, rows * h + (rows + 1) * 8), (20, 22, 26))
    for i, name in enumerate(names):
        path = os.path.join(a.views, name + '.png')
        if not os.path.exists(path):
            raise SystemExit('Missing ' + path)
        r, c = divmod(i, 3)
        sheet.paste(_tile(path, name, w, h), (8 + c * (w + 8), 8 + r * (h + 8)))
    out = a.out or os.path.join(a.views, 'six_views.png')
    sheet.save(out)
    print(out)


if __name__ == '__main__':
    main()
