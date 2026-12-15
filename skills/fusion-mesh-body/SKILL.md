---
name: fusion-mesh-body
description: This skill should be used when working with mesh bodies in Autodesk Fusion, e.g. "import this STL", "mesh version", "convert the mesh to a solid", "repair the mesh", "reduce triangles".
---

# Mesh bodies (gold triangles)

Triangles, like STL and OBJ files, scans and Blender exports. Build in small steps (one feature per step, named), so an undo can take back just the step the user dislikes. See the fusion-feature-order skill for the order and undo rule.

- Import: upload into the project's `imports` folder (fusion-3d-print-design) or, inside a design, `comp.meshBodies.add(path, adsk.fusion.MeshUnits.MillimeterMeshUnit, baseFeature)` in a base feature edit. Check the size: STL has no units, so a 10x or 25.4x error means the wrong unit.
- From a solid: tessellate (`body.meshManager.createMeshCalculator()`, then `meshBodies.addByTriangleMeshData`) or export STL.
- Repair and tidy in the Mesh tab: Repair, Reduce, Remesh, Plane Cut, Smooth.
- To solid: Mesh tab > Modify > Convert Mesh (faceted for small meshes, prismatic for machine parts); the API has `meshConvertFeatures`. Large meshes (over ~10,000 triangles) convert slowly: Reduce first.
- Meshes can't be edited with sketches and features; convert first when the user wants changes.
