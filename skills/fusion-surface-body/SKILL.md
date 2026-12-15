---
name: fusion-surface-body
description: This skill should be used when working with surface bodies in Autodesk Fusion, e.g. "make a surface", "stitch these surfaces", "thicken this surface", "unstitch", "surface version".
---

# Surface bodies (orange)

Zero-thickness skins. Useful for complex curved faces and repairs, never printable on their own. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

- Make: Patch (fusion-patch), surface Extrude/Revolve/Sweep/Loft (sketch an open curve, or set `isSolid = False`), Offset surface, or Unstitch a solid (`unstitchFeatures.add(bodies_or_faces, False)`).
- Edit: Trim and Extend, Untrim, Replace Face, Reverse Normal.
- Back to solid: Stitch closed surfaces (`stitchFeatures.createInput(surfaces, tolerance, NewBodyFeatureOperation)`) or Thicken an open one (`thickenFeatures`, wall 2 x nozzle or more).
- Always say when a result is a surface, because STL export of a surface gives an unprintable shell.
