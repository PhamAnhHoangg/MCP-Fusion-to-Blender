---
name: fusion-revolve
description: This skill should be used when making a round part by revolving in Autodesk Fusion, e.g. "revolve this profile", "make a shaft / knob / ring / cup", "spin the sketch around an axis".
---

# Revolve (priority 2)

For shapes that are round around an axis. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

1. Sketch half the cross-section on a plane that contains the axis, closed, and touching but not crossing the axis. Draw the axis as a construction line or use an origin axis.
2. `inp = comp.features.revolveFeatures.createInput(profile, axis, op)`; `inp.setAngleExtent(False, adsk.core.ValueInput.createByString('360 deg'))` for a full turn, or a smaller angle for a segment.
3. A profile crossing the axis fails or self-intersects: check before running.
4. Name the feature and check the diameter with Measure.
