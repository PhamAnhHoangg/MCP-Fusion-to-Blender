---
name: fusion-solid-body
description: This skill should be used when working with solid or sheet-metal bodies in Autodesk Fusion, e.g. "make it solid", "combine these bodies", "is this a solid", "sheet metal version".
---

# Solid bodies (blue)

The final version of every printable part is a solid. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

- Check: `body.isSolid`. A body that should be solid but isn't is an open surface: find the gap and patch and stitch it (fusion-surface-body).
- Make: extrude, revolve, sweep, loft (in that order, fusion-feature-order), or Stitch / Thicken from surfaces, or Convert from a mesh (fusion-mesh-body).
- Edit: Combine (`combineFeatures`: join, cut, intersect), Shell, Fillet/Chamfer, Split Body, Press Pull, Move.
- Sheet metal: a separate toolkit for bent sheet parts (brackets from plate); set the sheet metal rule (thickness, bend radius) first, make flanges, then a flat pattern. Only when the user asks for sheet metal.
- Physical material on every solid (`body.material`) so mass and the Blender export are right.
