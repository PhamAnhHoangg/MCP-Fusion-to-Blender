---
name: fusion-blueprint-orientation
description: This skill should be used when a company blueprint or imported model in Autodesk Fusion sits in the wrong plane order or is lying on its side, e.g. "fix the orientation", "this blueprint is upside down", "put it in the right 3 planes", "make Z up", "statistic printing" / "static printing orientation".
---

# Put a blueprint into the correct 3-plane order

Company blueprints (STEP, IGES, STL from suppliers like ABB) are often drawn with a different "up" (Y-up instead of Z-up), or with front and side swapped. Fix it only when the user asks; never rotate a blueprint on your own.

Target layout, the same in every design in this plugin:
- **Top plane (XY)** is the ground: the part's base sits on it, **+Z is up**.
- **Front plane (XZ)**: the part's front faces **-Y** (what the Front view of the View Cube shows).
- **Right plane (YZ)**: the part's right side faces **+X**.
- The base is centred on the origin in X and Y, min Z = 0.

## Steps
1. **Work on a copy**: the blueprint in `imports` stays as it came. Make a new design in `parts` (or `assemblies` for several components) named like `<project>-<part>-oriented-v1`, insert the blueprint into it.
2. **Read the model's up axis**: check Fusion's preference (`app.preferences.generalPreferences.defaultModelingOrientation`) and the blueprint's bounding box. Say what you found, e.g. "it was modelled Y-up and lies on its back".
3. **Find the base**: the largest flat face whose normal points along a principal axis, and that the rest of the part sits on one side of. For a robot or a machine part it is the mounting base; for a bracket, its largest flat side. If two faces are close in area (within 10 %), show both and ask.
4. **Find the front**: the face the user calls the front; if they didn't say, the side with the most detail (holes, connectors, the tool flange on a robot) or the side the blueprint's own Front view shows. Ask when unsure.
5. **Rotate**: build one Matrix3D that turns the base normal to -Z and the front normal to -Y (a pure rotation: multiples of 90° for normal blueprints), then translate so the base is centred at the origin with min Z = 0. Apply it with a single Move feature on the bodies (`moveFeatures`, `defineAsFreeMove(matrix)`) or `occurrence.transform2` for components, then capture the position.
6. **Check**: read the bounding box again (min Z = 0, centred), and take a View Cube Front and Top screenshot (`viewport.goHome()` then Front, Top) so the user can see it.
7. Report the rotation in words ("turned 90° about X, then 180° about Z") and save.

## For printing
When the oriented part is going to the printer, also check the print orientation separately: the face that goes on the bed is the one with the fewest overhangs, which is not always the base. Suggest it, don't change the oriented design: the slicer can lay it down (smart-slicing skill).

## Don'ts
- Don't scale. If the bounding box looks 10x or 25.4x off (cm vs mm, inch vs mm), say so and ask before scaling.
- Don't rotate by a non-90° angle unless the user asks or the base face is clearly tilted.
