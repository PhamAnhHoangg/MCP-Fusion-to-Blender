---
name: fusion-extrude
description: This skill should be used when making or editing an extrude in Autodesk Fusion, e.g. "extrude this sketch", "make it 10 mm thick", "cut a hole through", "push pull this face".
---

# Extrude (priority 1)

The first choice for any shape that is a flat profile pushed straight. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

1. Sketch a fully constrained closed profile on the right plane or face (sketch direction rules in fusion-3d-print-design).
2. `ext = comp.features.extrudeFeatures`; quick form: `ext.addSimple(profile, adsk.core.ValueInput.createByString('10 mm'), op)`. For more control, `inp = ext.createInput(profile, op)`, then `inp.setDistanceExtent(False, ValueInput)` (one side), `setSymmetricExtent`, `setAllExtent` for through cuts, `setOneSideToExtent(face)` up to a face; optional taper angle.
3. Operation: `NewBodyFeatureOperation` for a new part, `JoinFeatureOperation` to add, `CutFeatureOperation` for holes and pockets (set `participantBodies`), `NewComponentFeatureOperation` for a separate part.
4. Drive the distance with a user parameter (`thickness`) so it can be changed later.
5. Name the feature (`feature.name = 'base plate'`) and check the bounding box after.
