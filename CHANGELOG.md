# Changelog

Each change bumps the plugin version in `.claude-plugin/plugin.json`. Add a row to the README's Changelog table and rebuild the zip after every bump.

## 0.6.2 (2026-12-15)

### Changed
- `split_body_types.py` fills `3-form` instead of leaving it empty: one T-spline box per body, sized to its bounding box, in a form feature named `form: sculpt blocks` (purple, labelled FORM (rough)). Tested on gripper_with_zed_wrist_parts-body_types (39 form bodies).

## 0.6.1 (2026-12-15)

### Changed
- `split_body_types.py` colour-codes the versions (solid blue, surface orange, form purple, mesh gold) and labels each one on the ground, because Fusion draws surfaces exactly like solids and the versions looked the same. Applied and checked on gripper_with_zed_wrist_parts-body_types.

## 0.6.0 (2026-12-15)

### Added
- `fusion-curve-object` (tips 2, 15, 17): which curve goes where, curves as the last named steps, editing a curve instead of stacking a new one.
- `fusion-six-views` (tip 3) with `six_views.py` (Fusion: front, back, left, right, top, bottom and iso pictures) and `make_sheet.py` (one labelled sheet). Tested on gripper_with_zed_wrist_parts-body_types.
- `fusion-constraints` (tips 9, 10): every constraint with its API call, parameter-driven fully constrained sketches, changing a size by one parameter.
- `fusion-move-rotate` (tip 11): move or rotate a body, component or face as one named Move step.
- `fusion-transparent` (tip 19, Hai's version): body opacity with visible edges to check a fit, plus hide and show. Tested: body opacity shows, occurrence opacity does not by default.

### Changed
- Holes: never the Hole tool, always sketch + extrude cut (tip 4), in fusion-3d-print-design, fusion-feature-order and fusion-constraints.
- `fusion-build-timelapse`: step lines can carry the keyboard shortcut (tips 5-8) when the user wants to learn the manual way.
- 53-tips map updated for tips 1-19.

## 0.5.0 (2026-12-15)

### Added
- `fusion-build-timelapse` skill: `capture_timeline.py` saves one picture per timeline step (camera fixed, design unchanged) and `make_timelapse.py` turns them into a captioned MP4 ("Step 3/12: Revolve - lens ring") with free Python packages.
- Builds follow the feature order in the timeline, each step is announced as it is made, and a timelapse is shown at the end.
- New objects made for an existing one start next to it (30 mm left), never at the origin.
- Multi-piece attachments: when pieces share a side they keep at least 10 mm apart, checked with bounding boxes and an interference check.

## 0.4.1 (2026-12-15)

### Fixed
- `split_body_types.py` found no design when run through the Fusion MCP, because `activeProduct` came back empty: it now falls back to the active document's design. Tested on gripper_with_zed_wrist_parts (39 bodies).

## 0.4.0 (2026-12-15)

### Added
- One skill per body type: `fusion-solid-body`, `fusion-surface-body`, `fusion-form-body`, `fusion-mesh-body`.
- One skill per shape feature: `fusion-extrude`, `fusion-revolve`, `fusion-sweep`, `fusion-loft`, `fusion-patch`.
- `fusion-feature-order` skill: the feature priority (extrude, revolve, sweep, loft, patch), building a part from a picture piece by piece in that order, many small named steps, and undo newest-first, one step at a time.

## 0.3.1 (2026-12-15)

### Added
- `fusion-body-types` skill and `split_body_types.py`: copies a design into four components side by side, one per Fusion body type (solid, surface, form, mesh). Form is left for a hand conversion with written steps, because the API cannot make T-splines from a solid.

## 0.3.0 (2026-12-15)

### Added
- `fusion-attach-parts` skill: **merge** snaps an attachment (e.g. a camera wrist) onto a mounting face (e.g. the ABB robot hand) with a rigid joint after checking the bolt pattern; **non-merge** places it 30 mm to the left (or a side and gap the user names). Attachments made of many small pieces are laid out on the right, front and back of the blueprint, with pieces grouped on the same side on request.
- `fusion-blueprint-orientation` skill: on request, turns a company blueprint into the correct 3-plane order (base on XY, +Z up, front facing -Y), on a copy, and reports the rotation.
- `smart-slicing` skill: exports STL and slices with PrusaSlicer's command line (free) using 15 % gyroid infill (honeycomb on request), 2 walls, 4/3 top/bottom layers and a 5 mm brim. About 62 % less filament than 100 % infill on a test cube.
- `photo-measure` skill: uses a part from the Fusion library as the ruler in a photo to estimate lengths and describe the setup, with an accuracy range; keeps `fusion2blender/library.md`.
- `fusion-spin-view` skill and the `F2BSpinView` Fusion add-in: spins the view left to right like a turntable until the user clicks in the view or presses Esc.

## 0.2.10 (2026-11-27)

### Added
- `references/53-tips.md`: all 53 tips from the reference video, each marked as a skill rule or a manual keyboard trick.
- Rules for the tips that were missing: the full constraint list, construction planes on edges, Move/Press Pull fixes, Canvas reference images, spur and advanced gears, material and colour, grouping and hiding, finding inside a design, Look At screenshots.
- Claude can teach the keyboard shortcuts (S, T, L, C, R, E, Tab, View Cube, grid snapping) when asked.

## 0.2.9 (2026-11-27)

### Added
- Files saved to disk go under one `fusion2blender` folder, then a folder per project, then the same five folders as in Fusion (imports, parts, assemblies, print-ready, testing), with the same names.

## 0.2.8 (2026-11-26)

### Added
- Find designs by part of their name across every project and folder, reported as `project/folder/name`.
- Rename saved designs and open tabs on request, with a clash check and a naming style: `<project>-<component>-<large piece>-<version or date>`, with `_` joining words inside a field, e.g. `ip12-upper_ring_a-zed_wrist-v1`, so each part shows which final model it merges into.

## 0.2.7 (2026-11-26)

### Added
- Project folders: every design is saved into `imports`, `parts`, `assemblies`, `print-ready` or `testing` inside its project, created on first use. Opened files are uploaded into `imports`; keepers move out of `testing` into the folder that fits.

## 0.2.6 (2026-11-26)

### Added
- Claude names every new tab and keeps a numbered list of the designs it made, in order, so it knows what to close or delete.
- Test designs go into a `testing` folder in the project and are moved out when they become keepers; Claude offers to clear the folder after a round of tests.
- Closing a tab with unsaved changes asks first.

## 0.2.5 (2026-11-26)

### Fixed
- Parts sketched on the XZ plane no longer come out upside down: the skill checks which way the sketch faces before drawing and checks the bounding box after the first extrude.
- Through-hole cuts are symmetric and target the body, so they no longer fail with "No target body found".
- After a script fails halfway, Claude cleans up the half-made timeline features before retrying.

## 0.2.4 (2026-11-26)

### Docs
- README has a Changelog table listing every version and the issue it fixed.

## 0.2.3 (2026-11-26)

### Fixed
- Opening a local file no longer leaves a `*` (unsaved changes) on the tab: Claude uploads the file into the project and opens the saved design, or opens the copy already in the project, instead of importing it as a new unsaved design.

## 0.2.2 (2026-11-26)

### Fixed
- Opening a file that is already open no longer imports a duplicate (shown by Fusion as "name (1)"): Claude switches to the open design instead.

## 0.2.1 (2026-11-26)

### Fixed
- Opening a local file (STEP, STL and similar) no longer leaves an "Untitled" design: Claude names the new design after the file, then saves it.
- When the Fusion hub has no projects, Claude says the design is not saved yet and offers to create a project, instead of failing on `activeProject`.
- Project creation example now uses `app.data.activeHub.dataProjects.add(name)`.

## 0.2.0 (2026-11-26)

### Improved
- Fusion design skill: right after creating a new project or design, Claude saves it under the requested name (no more "Untitled" designs). It uses `doc.saveAs` into the chosen project (through the Fusion MCP's script tool when there is no named-save tool), checks that the name stuck, and saves again after each major modelling step.

## 0.1.0 (2026-11-26)

### Added
- Three skills: Fusion design rules for 3D printing, Blender showcase (lighting, turntable, exploded view, MP4 render), and the Fusion to Blender pipeline.
- Blender MCP config (MCP for Blender, telemetry off).
- Build scripts for the `.plugin` zip.
