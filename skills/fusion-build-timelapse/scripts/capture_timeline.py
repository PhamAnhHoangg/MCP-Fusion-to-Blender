"""Capture one viewport picture per timeline step of the active Fusion design.

Run through the Fusion MCP: set OUT_DIR, then call run(). For every step it
rolls the timeline marker forward with the camera fixed on the finished design, saves frame_###.png and
records the step's name, type and time in steps.json. The marker is put back
where it was afterwards, so the design is not changed.
Optional START_INDEX: only capture steps from that timeline index on (e.g. the
steps Claude made in this chat).
"""

import json
import os
import traceback

import adsk.core
import adsk.fusion

OUT_DIR = r'E:\fusion2blender\testing\timelapse'
START_INDEX = 0
WIDTH, HEIGHT = 1280, 720


def _design(app):
    design = adsk.fusion.Design.cast(app.activeProduct)
    if design is None:
        design = adsk.fusion.Design.cast(
            app.activeDocument.products.itemByProductType('DesignProductType'))
    return design


def _kind(entity):
    try:
        return entity.objectType.split('::')[-1]
    except Exception:
        return 'step'


def run(context=None):
    app = adsk.core.Application.get()
    try:
        design = _design(app)
        tl = design.timeline
        vp = app.activeViewport
        os.makedirs(OUT_DIR, exist_ok=True)
        old_marker = tl.markerPosition
        steps = []
        # fit once on the finished design so the camera stays still
        tl.markerPosition = tl.count
        vp.fit()
        cam = vp.camera
        # frame 0: the design before the captured steps
        tl.markerPosition = START_INDEX
        vp.camera = cam
        path = os.path.join(OUT_DIR, 'frame_000.png')
        vp.saveAsImageFile(path, WIDTH, HEIGHT)
        steps.append({'frame': 'frame_000.png', 'index': START_INDEX, 'name': 'start', 'kind': ''})
        for i in range(START_INDEX, tl.count):
            item = tl.item(i)
            tl.markerPosition = i + 1
            adsk.doEvents()
            vp.camera = cam
            name = 'frame_%03d.png' % (len(steps))
            vp.saveAsImageFile(os.path.join(OUT_DIR, name), WIDTH, HEIGHT)
            ent = item.entity
            steps.append({'frame': name, 'index': i + 1, 'name': item.name,
                          'kind': _kind(ent) if ent else 'group'})
        tl.markerPosition = old_marker
        with open(os.path.join(OUT_DIR, 'steps.json'), 'w', encoding='utf-8') as f:
            json.dump({'design': app.activeDocument.name, 'steps': steps}, f, indent=1)
        msg = 'Captured %d frames in %s' % (len(steps), OUT_DIR)
        print(msg)
        return msg
    except Exception:
        err = traceback.format_exc()
        print(err)
        return err
