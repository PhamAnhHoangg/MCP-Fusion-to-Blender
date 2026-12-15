---
name: fusion-curve-object
description: This skill should be used when making a Fusion part look finished or professional with curves, fillets, chamfers or rounded corners, or changing those curves later, e.g. "make it look more professional", "round the edges", "add fillets", "curve this bracket", "make the curve bigger", "press-pull the fillet".
---

# Curve object

Sharp boxes look like prototypes. Curves (fillets, rounded sketch corners, chamfers) make a part look designed, and they make printed parts stronger. This covers tips 2, 15 and 17 of Hai's 53-tips video.

## Order: shape first, curves last
Follow fusion-feature-order. Build the whole shape first (extrude, revolve, ...), then add curves as the last steps, each one its own named timeline feature, so:
- the timelapse (fusion-build-timelapse) shows the plain shape first and the curves arriving at the end;
- an undo of "the curves" takes back only the curve steps and keeps the shape.

## Which curve where
| Where | How | Typical size |
| --- | --- | --- |
| Outside corners of a plate or bracket (seen from above) | Round the sketch corners before extruding (`sketch.sketchCurves.sketchArcs.addFillet`), or fillet the vertical edges | half the plate width at the end, e.g. 10 mm on a 20 mm tab |
| Inside corner of an L or T (where two walls meet) | Fillet the inside edge (`features.filletFeatures`) | 1 to 2 x the wall thickness; it is the strongest single change |
| Outside edge along the top of a wall | Fillet the edge | about the wall thickness, e.g. 3 mm on a 3 mm wall |
| Edges that sit on the print bed | Chamfer, not fillet (`features.chamferFeatures`) | 0.5 to 1 mm; a fillet there makes an overhang |
| Holes | Small chamfer or countersink on the top edge only | 0.5 mm |

Rules: never fillet larger than the thinnest neighbouring wall (Fusion fails or the wall vanishes). Group edges of the same size in one fillet feature, and name it (`fillet.name = 'outer edges R3'`).

## Steps through the API
```python
edges = adsk.core.ObjectCollection.create()
for e in body.edges: ...            # pick by position / length / concave test
inp = comp.features.filletFeatures.createInput()
inp.edgeSetInputs.addConstantRadiusEdgeSet(edges, adsk.core.ValueInput.createByString('3 mm'), True)
f = comp.features.filletFeatures.add(inp)
f.name = 'outer edges R3'
```
Drive the radius with a user parameter (`r_outer = 3 mm`) when the user may want to change it.

## Changing a curve later (press-pull, tip 15)
When the user says "make that curve bigger", don't stack a new fillet on top. Edit the original fillet: change its parameter (`design.userParameters.itemByName('r_outer').expression = '5 mm'`) or the fillet's radius (`edgeSetInputs` on the existing feature via `timelineObject.rollTo` and edit). In the UI this is press-pull on the curved face, which also edits the original fillet. Each change is one step for the build log and the timelapse.

## Check
Take a screenshot (iso) and report the radii used. If a fillet fails, halve the radius once, then report which edge failed.
