"""Save pictures of the active Fusion design from all six standard views.

Front, back, left, right, top and bottom (the View Cube faces), plus one iso
view, each fitted to the whole model, as PNGs in OUT_DIR. The camera goes back
to where it was at the end; the design is not changed. make_sheet.py puts the
pictures on one labelled sheet.

Run through the Fusion MCP script tool, or in Fusion with Shift+S > Scripts.
"""

import os
import re

import adsk.core

OUT_DIR = ''          # empty: %TEMP%\f2b_views\<design name>
WIDTH, HEIGHT = 1200, 900
V = adsk.core.ViewOrientations
VIEWS = [
    ('front', V.FrontViewOrientation),
    ('back', V.BackViewOrientation),
    ('left', V.LeftViewOrientation),
    ('right', V.RightViewOrientation),
    ('top', V.TopViewOrientation),
    ('bottom', V.BottomViewOrientation),
    ('iso', V.IsoTopRightViewOrientation),
]


def run(_context=None):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    vp = app.activeViewport
    safe = re.sub(r'[^\w.-]+', '_', doc.name)
    out = OUT_DIR or os.path.join(os.environ.get('TEMP', '.'), 'f2b_views', safe)
    os.makedirs(out, exist_ok=True)

    old = vp.camera
    saved = []
    try:
        for name, orient in VIEWS:
            cam = vp.camera
            cam.viewOrientation = orient
            cam.isFitView = True
            vp.camera = cam
            adsk.doEvents()
            vp.refresh()
            path = os.path.join(out, '%s.png' % name)
            if not vp.saveAsImageFile(path, WIDTH, HEIGHT):
                raise RuntimeError('Could not save the %s view (is Fusion visible?)' % name)
            saved.append(path)
    finally:
        vp.camera = old
    msg = '%d views in %s' % (len(saved), out)
    print(msg)
    return msg


def stop(_context):
    pass
