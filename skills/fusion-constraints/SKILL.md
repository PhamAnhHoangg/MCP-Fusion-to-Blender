---
name: fusion-constraints
description: This skill should be used when sketching in Autodesk Fusion and the sizes must be easy to change later, e.g. "constrain the sketch", "fully constrain", "make it parametric", "change the width to 40", "which constraint should I use", "why does my sketch move".
---

# Constraints and changeable sizes

Tips 9 and 10 of Hai's 53-tips video. A fully constrained sketch, driven by named parameters, means a size change is one number instead of a rebuild. Claude constrains every sketch it makes.

## The constraints (Sketch > Constraints)
| Constraint | Use for | API (`sketch.geometricConstraints`) |
| --- | --- | --- |
| Coincident | a point on another point or curve | `addCoincident(pt, entity)` |
| Collinear | two lines on one infinite line | `addCollinear(l1, l2)` |
| Concentric | circles/arcs sharing a centre | `addConcentric(c1, c2)` |
| Midpoint | a point at the middle of a line (centre a part on the origin) | `addMidPoint(pt, line)` |
| Fix | lock something in place (use rarely) | `entity.isFixed = True` |
| Parallel | two lines parallel | `addParallel(l1, l2)` |
| Perpendicular | two lines at 90 degrees | `addPerpendicular(l1, l2)` |
| Horizontal / Vertical | a line along X / Y | `addHorizontal(l)`, `addVertical(l)` |
| Tangent | a line or arc meeting a curve smoothly (curves, fusion-curve-object) | `addTangent(c1, c2)` |
| Smooth | curvature-continuous spline joins | `addSmooth(c1, c2)` |
| Equal | same length or radius (all bolt holes equal) | `addEqual(c1, c2)` |
| Symmetry | mirror two items about a line | `addSymmetry(e1, e2, line)` |

Dimensions (`sketch.sketchDimensions`: `addDistanceDimension`, `addDiameterDimension`, `addAngularDimension`, `addRadialDimension`) fix the sizes.

## How Claude sketches
1. Create the user parameters first: `design.userParameters.add('width', ValueInput.createByString('40 mm'), 'mm', 'bracket width')`. Use expressions for linked sizes (`hole_d = bolt + 0.4 mm`, `length = width * 2`).
2. Draw the geometry, then add geometric constraints (horizontal, vertical, midpoint to origin, equal, tangent) before dimensions.
3. Add a dimension for every remaining degree of freedom and set its expression to the parameter: `dim.parameter.expression = 'width'`.
4. Check: `sketch.isFullyConstrained` must be True (Fusion shows a fully constrained sketch black, a free one blue). If not, find the free curves (they show blue in a screenshot of the sketch), add the missing constraints or dimensions, and check again. Don't use Fix to get there. Never leave a sketch blue.
5. Name the sketch after its piece (`sketch.name = 'base plate'`), so the timeline and the timelapse read well.

## Changing a size later ("back constraint")
To change a size, change the parameter, never redraw: `design.userParameters.itemByName('width').expression = '50 mm'`. Fusion recomputes every feature that uses it. Tell the user which parameter changed, old and new value, and take a screenshot. List the parameters in a short table when the user asks what can be changed.

## Holes
Holes are a sketched circle with a diameter dimension driven by a parameter, then an extrude cut (fusion-extrude). Do not use the Hole tool: the sketch keeps the position and size as readable, changeable data and shows as its own step in the timeline and timelapse.
