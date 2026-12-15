---
name: photo-measure
description: This skill should be used when the user sends a photo and wants sizes from it, using a part Claude already knows from the Fusion library as the scale, e.g. "how long is this", "measure this from the picture", "what size is the space here", "get the state from this photo", "will my part fit here".
---

# Real sizes from a photo

A photo alone has no scale. Once a part is in the library (a saved Fusion design whose exact sizes Claude can read), any photo that shows that part can be measured: the known part is the ruler.

## The library
The library is every saved design in Hai's Fusion projects, plus `fusion2blender/library.md` on disk, a short table Claude keeps so it doesn't have to open each design again:

| Part | Design | Length x width x height (mm) | Features easy to see in photos |
| --- | --- | --- | --- |
| example: camera wrist | `abb-camera_wrist-irb_hand-v1` | 62 x 48 x 35 | 4 x M5 holes on 40 mm circle, 20 mm lens hole |

Add a row whenever a part is finished or the user says "add this to the library". Sizes come from the design's bounding box and Measure (`app.measureManager`), never from memory. Also list features that show clearly in a photo (hole spacing, an edge length, a logo width): they make better rulers than the outer box.

## Steps
1. **Find the known part in the photo.** Say which library part you see and which of its features you will use as the ruler. If none is visible, ask the user to retake the photo with a library part (or a ruler, coin, A4 sheet: 297 x 210 mm) in it. Don't guess sizes from nothing.
2. **Scale**: measure the ruler feature in pixels (along its longest straight edge or between hole centres), divide its real length by that: mm per pixel.
3. **Measure** what the user asked about (a gap, a mounting space, another object) in pixels and convert. Give every number with a range, e.g. "about 120 mm (110-130)".
4. **Accuracy rules**, stated with the answer:
   - Good (around ±5 %): the thing measured is in the same plane as the ruler and about the same distance from the camera, photo taken straight on.
   - Rough (±15 % or worse): it is nearer or farther than the ruler, or the photo is at an angle. Say so and ask for a straight-on photo with the ruler next to it.
   - Depth can't be measured from one photo; ask for a second photo from the side.
5. **The state**: besides sizes, say what the photo shows about the setup: what's mounted where, whether the library part is attached or loose, anything that looks blocked, tilted or missing compared with the Fusion design.
6. **Fit check** when the question is "will it fit": compare with the part's real size and the clearance rules in fusion-3d-print-design (0.2-0.4 mm for printed fits); with ±5 % photo error, say "too close to call from a photo" when the margin is smaller than the error.
7. Offer to sketch the measured space in Fusion (a sketch with the measured dimensions, on a Canvas of the photo calibrated to the ruler feature) so a new part can be designed to fit.

## Don'ts
- Never present a photo estimate as exact; Fusion's Measure on the real design is exact, the photo is not.
- Don't add a part to the library from a photo; only from its Fusion design.
