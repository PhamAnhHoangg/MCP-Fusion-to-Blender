---
name: fusion-loft
description: This skill should be used when lofting between profiles in Autodesk Fusion, e.g. "loft between these shapes", "round to square adapter", "make a nozzle / transition".
---

# Loft (priority 4)

For a shape that changes between two or more profiles. Use it only when extrude, revolve and sweep can't. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

1. Sketch each section on its own plane (offset construction planes), in order along the shape. A point can be the first or last section for a tip.
2. `inp = comp.features.loftFeatures.createInput(op)`; `inp.loftSections.add(profile)` for each section in order.
3. Control the shape with rails (`inp.centerLineOrRails.addRail(curve)`) or a centre line (`addCenterLine`), and `inp.isSolid = True` for a solid.
4. Twisted results come from mismatched start points: put matching points or vertices on each section.
5. Name the feature and check it with Section Analysis for thin spots before printing.
