---
name: fusion-feature-order
description: This skill should be used when choosing which Fusion feature builds a shape, building a part from a picture, or undoing steps, e.g. "model this from the picture", "which tool should I use", "undo that", "go back a step", "remove the last thing".
---

# Feature order and undo

Fusion's five shape-making features, in the order to try them. Earlier ones are simpler, faster to rebuild and easier to edit, so a human or Claude should reach for them first:

| Priority | Feature | Use when | Skill |
| --- | --- | --- | --- |
| 1 | Extrude | The shape is a flat profile pushed straight (blocks, plates, holes, bosses) | fusion-extrude |
| 2 | Revolve | The shape is round around an axis (shafts, knobs, cups, lens rings) | fusion-revolve |
| 3 | Sweep | A profile follows a path (pipes, cable channels, handles, springs) | fusion-sweep |
| 4 | Loft | The shape changes between two or more profiles (adapters, nozzles, round-to-square) | fusion-loft |
| 5 | Patch | A surface fills a closed boundary (caps, covers, repairs) | fusion-patch |

Only move down the list when the one above can't make the shape. Say which feature you chose and why in one line.

## Building from a picture
When the user sends a picture of a part (or a sketch, or a product photo) and asks for it in Fusion:
1. Break the object into simple pieces and name each piece's feature from the table, e.g. "base plate: extrude; lens ring: revolve; cable guide: sweep".
2. Show that list to the user as the plan, then build one piece at a time, in priority order (all extrudes first, patches last), each as its own named timeline feature.
3. Get sizes from the user, a library part in the picture (photo-measure skill) or a calibrated Canvas; never guess sizes silently.
4. If the user only wants one of the five features done ("just revolve this"), do that one and nothing else.

Holes are never made with the Hole tool: sketch the circle, dimension it, extrude-cut it (fusion-constraints). Curves come last (fusion-curve-object).

## Many small steps
Every object is built as several named steps (sketch, then feature, then fillet...) rather than one big script, and the design is saved after each piece. Keep a numbered list of the steps you made in this chat, newest last.

- **Timeline follows the order**: the timeline reads in the same priority order as the plan (all extrudes, then revolves, sweeps, lofts, patches, then fillets and chamfers), each feature named after its piece.
- **Say each step as you make it**, one line: "3. Revolve: lens ring, 20 mm across".
- **Show it at the end**: make the build timelapse video (fusion-build-timelapse skill) so the user sees what was created and in which order.

## Where new objects start
A new object made for an existing one (an attachment, a bracket, an adapter) always starts next to that original object, never at the origin or far away: 30 mm to its left, bottoms level, unless the user says merge (fusion-attach-parts). If the new object is made of layers or many small pieces, lay them out around the original as fusion-attach-parts describes.

## Undo
When the user dislikes something and asks to undo:
1. Work through that list **in reverse**: the newest step first. Because pieces are built in priority order, the last-added details (patches, lofts) are undone before the base extrudes.
2. Undo one step at a time: delete the timeline feature (`timelineObject.entity.deleteMe()` or roll the marker back with `timeline.markerPosition`), say which step was removed, and ask "undo another?" before going further.
3. If the user names a step ("undo the loft"), remove that one and anything after it that depends on it; list the dependants first and ask.
4. Never undo steps the user made themselves, or steps from before this chat, without asking.
