---
name: fusion-body-types
description: This skill should be used when the user wants a design shown or made as Fusion's different body types (solid, surface, form/T-spline, mesh), e.g. "split this into solid surface form mesh", "make a version in each body type", "show the toolkit hierarchy for this part".
---

# One version per body type

Fusion has four kinds of body, each with its own toolkit:

| Type | Browser colour | Toolkit | Good for |
| --- | --- | --- | --- |
| Solid (and sheet metal) | blue | Solid / Sheet Metal tabs | Exact, printable parts; the final version |
| Surface | orange | Surface tab | Thin skins, patching, complex curved faces |
| Form (T-spline) | purple | Form workspace (Create Form) | Organic, sculpted shapes |
| Mesh | gold triangles | Mesh tab | STL/OBJ scans and exports; what the printer and Blender get |

Hai designs a part in each before finalising it as a solid. When asked, make one copy per type side by side so they can be compared.

## Steps
1. Open the design (e.g. the camera wrist) and save it first. Work in a copy in the `testing` folder if the user wants the original left alone; the script never changes the original bodies either way.
2. Run `scripts/split_body_types.py` through the Fusion MCP (paste its code and call `run()`), or have the user run it from Shift+S > Scripts. It makes four components along +X, 30 mm apart: `1-solid`, `2-surface` (Unstitch), `3-form` (a rough T-spline version: one smooth form block per body, sized to its bounding box), `4-mesh` (high-quality tessellation).
   Fusion draws a surface exactly like a solid, so without help the first versions look identical. The script therefore paints each version in its type's colour (solid blue, surface orange, form purple, mesh gold, as plain glossy plastics kept in the design) and writes ORIGINAL / SOLID / SURFACE / FORM (rough) / MESH on the ground in front of each (sketch `body type labels`). Set `COLOR` or `LABELS` to False at the top to skip either. The mesh keeps Fusion's random face-group colours while face groups are shown; that patchwork is itself how a mesh looks.
3. **Form**: the API can make T-spline primitives (box, cylinder, sphere) but cannot convert a solid exactly, so `3-form` is a rough sculpt of smooth blocks. It shows what a Form body looks like and is a starting point to pull into shape by hand (fusion-form-body). For an exact form version, give the user these steps instead:
   1. Right-click `3-form` in the browser > Activate.
   2. Solid tab > Create > Create Form (opens the Form workspace).
   3. Either Modify > Convert > **BRep Face to T-Spline** and select the faces of the `1-solid` copy (works for simple faces), or for the whole part: use the `4-mesh` copy, Mesh tab > Modify > Remesh, choosing a quad result if the dialog offers one (a triangle mesh will not convert), then Form > Modify > Convert > **Quad Mesh to T-Spline**.
   4. Finish Form.
4. Report the body count in each component and take a screenshot from the front so the four sit in a row.
5. Leave the solid as the master: changes go into the solid, then re-run the split.

Each body type has its own skill for working in it: fusion-solid-body, fusion-surface-body, fusion-form-body, fusion-mesh-body.
