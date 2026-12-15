---
name: fusion-form-body
description: This skill should be used when working with Form (T-spline) bodies in Autodesk Fusion, e.g. "make it organic", "sculpt this", "use Form", "T-spline version", "Create Form".
---

# Form bodies (purple, T-spline)

Organic, smooth sculpted shapes. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

- Fusion's API can create T-spline primitives inside a form feature (`comp.features.formFeatures.add()`, `startEdit()`, `tSplineBodies.createBoxInput` / cylinder / sphere / torus / quadball / plane + `addByShapeInput`, or a TSM text with `addByTSMDescription`, then `finishEdit()`), but it can't pull faces, edges or points afterwards. So Claude can lay down rough form blocks (as fusion-body-types does); the sculpting itself is done by hand. Give the user numbered steps and never click for them.
- Start: Solid tab > Create > Create Form. Pick a primitive (box, sphere, cylinder, plane), then Modify > Edit Form to pull faces, edges and points; Insert Edge and Subdivide add detail; Symmetry keeps both sides alike.
- From a solid: Modify > Convert > BRep Face to T-Spline (simple faces). From a mesh: a quad mesh converts with Convert > Quad Mesh to T-Spline.
- Finish Form turns it into a solid (or surface if it isn't closed). Check with `body.isSolid` before printing.
- Keep the T-spline as low-poly as possible: fewer faces bend more smoothly and print cleaner.
