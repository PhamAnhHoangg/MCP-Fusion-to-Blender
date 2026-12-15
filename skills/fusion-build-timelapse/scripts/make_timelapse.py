"""Turn the frames from capture_timeline.py into a captioned MP4 timelapse.

    python make_timelapse.py <frames_dir> [out.mp4] [--seconds 1.5]

Each step is shown for --seconds with a caption "Step 3/12: Extrude - base plate".
Needs free packages: pip install pillow imageio imageio-ffmpeg
"""

import argparse
import json
import os

import imageio.v2 as imageio
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS = 24


def _font(size):
    for name in ('arialbd.ttf', 'DejaVuSans-Bold.ttf', 'Arial Bold.ttf'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def _caption(img, text):
    img = img.convert('RGB')
    w, h = img.size
    bar = int(h * 0.09)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, h - bar, w, h], fill=(20, 24, 30))
    font = _font(int(bar * 0.5))
    draw.text((int(bar * 0.4), h - bar + int(bar * 0.22)), text, fill=(255, 255, 255), font=font)
    return img


def _label(step, n, total):
    if step['name'] == 'start':
        return 'Start'
    kind = step.get('kind', '').replace('Feature', '').replace('Sketch', 'Sketch')
    return 'Step %d/%d: %s - %s' % (n, total, kind or 'step', step['name'])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('frames_dir')
    ap.add_argument('out', nargs='?')
    ap.add_argument('--seconds', type=float, default=1.5)
    a = ap.parse_args()
    meta = json.load(open(os.path.join(a.frames_dir, 'steps.json'), encoding='utf-8'))
    steps = meta['steps']
    out = a.out or os.path.join(a.frames_dir, 'timelapse.mp4')
    hold = max(1, int(round(a.seconds * FPS)))
    total = len(steps) - 1
    size = None
    with imageio.get_writer(out, fps=FPS, codec='libx264', quality=8,
                            macro_block_size=8) as writer:
        for n, step in enumerate(steps):
            img = Image.open(os.path.join(a.frames_dir, step['frame']))
            if size is None:
                size = (img.size[0] // 8 * 8, img.size[1] // 8 * 8)
            img = _caption(img.resize(size), _label(step, n, total))
            frame = np.asarray(img)
            for _ in range(hold * (2 if n == len(steps) - 1 else 1)):
                writer.append_data(frame)
    print('Wrote %s (%d steps, %.0f s)' % (out, total, (total + 2) * a.seconds))


if __name__ == '__main__':
    main()
