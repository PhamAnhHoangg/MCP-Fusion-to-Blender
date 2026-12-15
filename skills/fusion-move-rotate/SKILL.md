---
name: fusion-move-rotate
description: This skill should be used when moving, rotating or tilting a body, component or face in Autodesk Fusion, e.g. "rotate this 90 degrees", "tilt the face", "turn the part around Z", "move it 20 mm left", "flip it over", "rotate the plane".
---

# Move and rotate

Tip 11 of Hai's 53-tips video (right-click a face > Move/Copy). Claude does the same through the API, as a named Move step in the timeline, so it shows in the timelapse and can be undone on its own.

## What to move
- **A whole part that is its own component**: move the occurrence (`occ.transform2 = matrix`), then `design.snapshots.add()` in parametric designs so the position sticks. Use this for placing parts (fusion-attach-parts).
- **A body inside a component**: Move feature on the body.
- **One face (tilt or shift it, the tip's case)**: first try editing the sketch or the original feature (fusion-feature-order, edit the step); only if that can't do it, Move feature on the face.

## Move feature through the API
```python
ents = adsk.core.ObjectCollection.create()
ents.add(body)                               # or a BRepFace
inp = comp.features.moveFeatures.createInput2(ents)
axis = comp.zConstructionAxis                # or an edge / construction axis
inp.defineAsRotate(axis, adsk.core.ValueInput.createByString('90 deg'))
mv = comp.features.moveFeatures.add(inp)
mv.name = 'rotate base 90 Z'
```
Translate instead with `inp.defineAsTranslateXYZ(vx, vy, vz, True)` (each a `ValueInput.createByString('20 mm')`). In a parametric design the collection holds bodies or faces, not both.

## Rules
1. Say the axis and the angle in the user's words ("around the vertical axis, 90 degrees to the left") and in Fusion's (Z, +90 deg) before moving.
2. Pick the axis through the part's own centre or mounting edge, not the world origin, unless the user says otherwise, so the part turns in place.
3. One move per step, named after what it does. If the user changes the angle, edit that move's angle rather than adding a second move.
4. Rotating the whole blueprint so it stands upright is fusion-blueprint-orientation, not this.
5. Check with a screenshot (fusion-six-views or a single direction) and report the new bounding box.
