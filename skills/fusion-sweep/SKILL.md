---
name: fusion-sweep
description: This skill should be used when sweeping a profile along a path in Autodesk Fusion, e.g. "sweep this along the curve", "make a pipe / cable channel / handle", "profile following a path".
---

# Sweep (priority 3)

For a constant profile that follows a path. Use it only when extrude and revolve can't make the shape. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

1. Sketch the path (lines, arcs, splines, or 3D sketch) and, on a plane perpendicular to the path's start, the closed profile.
2. `path = comp.features.createPath(path_curve)`; `inp = comp.features.sweepFeatures.createInput(profile, path, op)`.
3. Twisting along a 3D path: add a guide rail (`inp.guideRail = comp.features.createPath(rail)`) or set `inp.orientation` (perpendicular vs parallel). Optional `twistAngle` and `taperAngle`.
4. Tight bends fail: keep the path's bend radius larger than half the profile's width.
5. Name the feature and check it is one solid body.
