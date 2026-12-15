---
name: fusion-patch
description: This skill should be used when filling a boundary with a surface in Autodesk Fusion, e.g. "patch this hole", "cap this opening", "fill this surface gap".
---

# Patch (priority 5)

Makes a surface (orange) that fills a closed boundary. The last choice for making shape; mostly for caps and repairs. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

1. Boundary: a closed sketch or a closed loop of edges (`ObjectCollection` of edges, or a sketch profile).
2. `inp = comp.features.patchFeatures.createInput(boundary, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)`; optional continuity (`connected`, `tangent`, `curvature`) to the neighbouring faces.
3. A patch is a surface, not a solid. To print it, close the shell and Stitch (`stitchFeatures`) into a solid, or Thicken it (`thickenFeatures`). See fusion-surface-body.
4. Name the feature and check that the result is solid before exporting to STL.
