# Fusion to Blender

A Claude plugin for designing parts in Autodesk Fusion and turning them into smooth presentation videos in Blender (turntables, exploded views, camera fly-throughs). Fusion's presentation mode lags; Blender renders clean MP4s.

Everything here is free.

## What's inside

| Part | What it does |
| --- | --- |
| `skills/fusion-3d-print-design` | Design rules for Fusion: parameters, constraints, components vs bodies, joints, and 3D-printing rules (overhangs, clearances, threads) |
| `skills/blender-showcase` | Studio lighting, materials, turntable / exploded-view / camera recipes, and MP4 render settings for Blender |
| `skills/fusion-attach-parts` | Merge an attachment onto a part (rigid joint on matching faces) or non-merge it beside the part; lays out multi-piece attachments right / front / back |
| `skills/fusion-blueprint-orientation` | Turns a company blueprint into the correct 3-plane order (Z up, front facing -Y), on request |
| `skills/smart-slicing` | STL export and PrusaSlicer command-line slicing with 15 % gyroid or honeycomb infill, thin walls and a 5 mm brim |
| `skills/photo-measure` | Real sizes from a photo, using a known library part as the ruler |
| `skills/fusion-spin-view` | Spins the Fusion view left to right until you click; ships the small `F2BSpinView` add-in |
| `skills/fusion-body-types` | Copies a design into one version per body type (solid, surface, form, mesh), side by side |
| `skills/fusion-curve-object` | Fillets, rounded corners and chamfers that make a part look finished, added last; edit them instead of stacking new ones |
| `skills/fusion-six-views` | Pictures of the object from front, back, left, right, top, bottom (+ iso) on one labelled sheet |
| `skills/fusion-constraints` | All sketch constraints, fully constrained sketches driven by parameters, sizes changed by one number, no Hole tool |
| `skills/fusion-move-rotate` | Move or rotate a body, component or face as one named timeline step |
| `skills/fusion-transparent` | Make a part see-through with edges kept (to check a fit), or hide and show it |
| `skills/fusion-feature-order` | Which feature to use first (extrude, revolve, sweep, loft, patch), building from a picture, and undo newest-first |
| `skills/fusion-extrude`, `-revolve`, `-sweep`, `-loft`, `-patch` | One skill per shape feature |
| `skills/fusion-solid-body`, `-surface-body`, `-form-body`, `-mesh-body` | One skill per body type |
| `skills/fusion-build-timelapse` | After a build, a captioned MP4 that plays the timeline step by step |
| `skills/fusion-to-blender` | The pipeline: export from Fusion (FBX / OBJ), import and fix scale in Blender, animate, render |
| `.mcp.json` | Connects Claude to Blender through [MCP for Blender](https://github.com/ahujasid/blender-mcp) (MIT), telemetry off |

Fusion is reached through Autodesk's own Fusion MCP server, which is built into Fusion (see setup step 2).

## Setup on Windows

1. **uv** (runs the Blender MCP server): `winget install --id=astral-sh.uv -e`, then open a new terminal. C: is tight on this PC, so keep its cache on E:: `setx UV_CACHE_DIR E:\uv-cache`.
2. **Fusion MCP** (built in): in Fusion, profile icon > Preferences > General > API > tick **Fusion MCP Server** > Apply. Then add the "Autodesk Fusion" connector in Claude.
3. **Blender add-on**: run `uvx mcp-for-blender install-addon`, then in Blender: Edit > Preferences > Add-ons > enable "MCP for Blender". In the 3D viewport press N, open the MCP for Blender tab, click **Start MCP Server**.
4. **Slicer (optional)**: `winget install --id Prusa3D.PrusaSlicer -e` for the smart-slicing skill.
5. **Spin View add-in (optional)**: copy `skills/fusion-spin-view/addin/F2BSpinView` to `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\`, then in Fusion press Shift+S > Add-Ins > F2BSpinView > tick Run on Startup > Run.
6. **Install this plugin**: build the zip (below) and add `dist\fusion-to-blender.plugin` to Claude.

## Build the plugin zip

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build-plugin.ps1
```

(or `scripts/build-plugin.sh` on macOS/Linux). After changing anything, bump `version` in `.claude-plugin/plugin.json`, add an entry to [CHANGELOG.md](CHANGELOG.md) and a row to the Changelog table below, rebuild, and re-add the plugin.

## Changelog

Latest first. Full details in [CHANGELOG.md](CHANGELOG.md).

| Version | Type | What changed |
| --- | --- | --- |
| 0.6.2 | Changed | Body-types split makes a rough T-spline form version instead of an empty slot |
| 0.6.1 | Changed | Body-types split colour-codes and labels each version so solid and surface no longer look the same |
| 0.6.0 | Added | Skills from tips 1-19: curve object, six-view pictures, constraints, move/rotate, transparent; no Hole tool |
| 0.5.0 | Added | Build timelapse video, builds follow the feature order, new objects start next to the original, pieces sharing a side never touch |
| 0.4.1 | Fixed | The body-types split found no design when run through the Fusion MCP: it now reads the active document's design |
| 0.4.0 | Added | A skill for each body type and each shape feature, the feature priority order, and step-by-step undo newest-first |
| 0.3.1 | Added | Split a design into solid, surface, form and mesh versions side by side |
| 0.3.0 | Added | Five new skills: merge / non-merge attachments, blueprint 3-plane orientation, smart slicing (15 % infill, thin walls, brim), sizes from a photo, and spin-until-click with a Fusion add-in |
| 0.2.10 | Added | All 53 video tips mapped in `references/53-tips.md`; rules added for the ones that were missing |
| 0.2.9 | Added | Files on disk go in `fusion2blender/<project>/` with the same five folders and names as in Fusion |
| 0.2.8 | Added | Find designs by name in every project and folder; rename on request with a clash check; names follow `<project>-<component>-<large piece>-<version or date>` |
| 0.2.7 | Added | Designs are sorted into project folders: imports, parts, assemblies, print-ready, testing |
| 0.2.6 | Added | Claude lists every design it creates in order, keeps test designs in a `testing` folder, and asks before closing unsaved tabs |
| 0.2.5 | Fixed | Parts sketched on the XZ plane came out upside down and through-holes failed to cut: sketch direction is checked first and cuts go both ways |
| 0.2.4 | Docs | README now lists the changelog |
| 0.2.3 | Fixed | Opening a local file left a `*` (unsaved) tab: it is now uploaded into the project and opened as a saved design |
| 0.2.2 | Fixed | Opening a file that was already open imported a duplicate ("name (1)"): Claude now switches to the open design |
| 0.2.1 | Fixed | Opened files stayed "Untitled": the design is now named after the file. Hubs with no project no longer crash on `activeProject` |
| 0.2.0 | Improved | New projects and designs are saved under the requested name right away, no more "Untitled" |
| 0.1.0 | Added | First release: three skills, Blender MCP config, build scripts |

## Safety

Both MCP servers run code inside Fusion and Blender on this computer, on localhost only. Save your work before asking Claude for big changes.

## Roadmap

- Our own Fusion MCP server (Python add-in + MCP server) with tools tuned for 3D printing, plus an evaluation against Autodesk's server.
- More Blender recipes (gear trains from Fusion motion links, assembly sequences).
