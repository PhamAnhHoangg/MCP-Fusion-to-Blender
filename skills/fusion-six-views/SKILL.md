---
name: fusion-six-views
description: This skill should be used when the user wants pictures of a Fusion object from every side, e.g. "show me all six views", "front back left right top bottom", "picture of every side", "standard views", "View Cube views of the part".
---

# Six-view pictures

The View Cube's six faces (tip 3 of Hai's 53-tips video) as pictures: front, back, left, right, top, bottom, plus an iso view, on one labelled sheet. Use it when the user asks for pictures of the object, to check a build from every side, or before an undo decision.

## Steps
1. Run `scripts/six_views.py` through the Fusion MCP script tool. Set `OUT_DIR` at the top (e.g. `<fusion2blender>/<project>/testing/views-<design>`), or leave it empty for `%TEMP%\f2b_views\<design name>`. It fits the whole model in each view, saves `front.png` ... `bottom.png` and `iso.png`, and puts the camera back. The design is not changed.
2. On the user's PC: `python scripts/make_sheet.py <OUT_DIR> --iso` (needs Pillow). It writes `six_views.png`: front, right, back on the first row; left, top, bottom on the second; iso on the third.
3. Send the sheet (SendUserFile, or say where it is). Send single views too if the user asked for one side.

## Notes
- To show only one object of an assembly, hide the others first (fusion-transparent skill, hide mode) and show them again afterwards.
- Front/back etc. follow the design's own axes. If a blueprint is lying on its side, the views will look wrong: fix it with fusion-blueprint-orientation first.
- `saveAsImageFile` needs Fusion's window visible; if it fails, ask the user to bring Fusion to the front. Never click for them.
- For a single quick look, the Fusion MCP screenshot query with `direction` (front, top, ...) is enough; this skill is for the full set.
