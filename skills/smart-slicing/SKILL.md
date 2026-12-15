---
name: smart-slicing
description: This skill should be used when slicing a part for 3D printing or exporting it from Fusion to a printer, e.g. "slice this", "make G-code", "auto slice", "save filament", "use 15% infill", "honeycomb infill", "make it thinner / more flexible", "add a brim".
---

# Smart slicing

Fusion has no automatic slicer for most home printers, and slicers default to settings that waste filament. This skill exports the part from Fusion and slices it with **PrusaSlicer** (free, open source) from the command line, with Hai's defaults. OrcaSlicer or Bambu Studio can load the same STL by hand if the user prefers them.

## Hai's defaults
| Setting | Default | PrusaSlicer option | Why |
| --- | --- | --- | --- |
| Infill | 15 % | `--fill-density 15%` | 100 % wastes filament; most parts only need 15 % |
| Infill pattern | gyroid | `--fill-pattern gyroid` | Strong in every direction and a little springy. `honeycomb` (beehive) when the user asks for it, `3dhoneycomb` for a stiffer beehive |
| Walls | 2 | `--perimeters 2` | Thinner walls keep parts flexible and light |
| Top / bottom layers | 4 / 3 | `--top-solid-layers 4 --bottom-solid-layers 3` | Enough to close the surface, no more |
| Brim | 5 mm around each object | `--brim-width 5 --skirts 0` | Holds the part down and makes it easier to remove. It costs a little filament; Hai accepts that |
| Layer height | 0.2 mm | `--layer-height 0.2` | Normal quality |

Tested on a 20 mm cube (PrusaSlicer 2.7): these defaults used 1261 mm of filament against 3325 mm at 100 % infill with 4 walls, about 62 % less.

If the user means "5 layers under the object" rather than around it, that is a raft: `--raft-layers 5` instead of the brim. Ask once if it is unclear, and remember the answer.

When to go above the defaults: load-bearing parts (brackets holding the robot camera, screw bosses) get 3 walls and 25-40 % infill; say why. "Flexible" with PLA only means thinner and springier; real rubbery flex needs TPU filament.

## Printer profile
The first time, ask which printer, nozzle and filament Hai uses, and save a profile file `fusion2blender/slicer/<printer>.ini` (export it from PrusaSlicer: File > Export > Export Config, or build it with `--save`). Pass it with `--load <printer>.ini` on every slice; options typed on the command line win over the file. Without a profile, warn that the bed size and temperatures are PrusaSlicer's generic defaults.

## Steps
1. **Check the part** with the fusion-3d-print-design rules (overhangs, wall thickness at least 2 x nozzle, clearances).
2. **Thin it in the design if it is too thick**: if any wall is over 4 mm and the part does not carry load, suggest a Shell (2-3 mm walls) or thinner extrudes. Change the design only when the user agrees.
3. **Orientation**: pick the face with the fewest overhangs for the bed (see fusion-blueprint-orientation). PrusaSlicer keeps the STL's orientation, so export it already lying the right way, or add `--rotate`/`--rotate-x`/`--rotate-y` (degrees).
4. **Export STL** from Fusion into `fusion2blender/<project>/print-ready/<design>.stl` (`exportManager.createSTLExportOptions(body_or_component, path)`, mesh refinement high). One STL per part; several parts on one plate are passed together with `--merge`, which arranges them on one plate.
5. **Slice**:
   ```powershell
   & "C:\Program Files\Prusa3D\PrusaSlicer\prusa-slicer-console.exe" --export-gcode `
     --load E:\fusion2blender\slicer\<printer>.ini `
     --fill-density 15% --fill-pattern gyroid --perimeters 2 `
     --top-solid-layers 4 --bottom-solid-layers 3 --brim-width 5 --skirts 0 `
     --output E:\fusion2blender\<project>\print-ready\<design>.gcode `
     E:\fusion2blender\<project>\print-ready\<design>.stl
   ```
   Use `prusa-slicer-console.exe` (prints progress and errors), not `prusa-slicer.exe`. If Claude has no shell on Hai's PC, give the command with real paths for Hai to paste into PowerShell.
6. **Report** from the G-code's comments (`; filament used [mm]`, `; filament used [g]`, `; estimated printing time (normal mode)`): time, grams, and the saving against 100 % infill if the user asks.
7. Save the G-code next to the STL in `print-ready`, same name.

## Install (once, free)
PrusaSlicer from help.prusa3d.com/article/installation-prusaslicer_1903 or `winget install --id Prusa3D.PrusaSlicer -e`. Install to the default folder or on E: if C: is full, and update the path in step 5.
