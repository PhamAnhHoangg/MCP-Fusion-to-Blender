---
name: fusion-attach-parts
description: This skill should be used when attaching one part to another in Autodesk Fusion, in merge or non-merge mode, e.g. "merge the camera wrist onto the ABB robot hand", "put the attachment next to the robot, don't merge", "lay out the small parts beside the blueprint", "non-merge".
---

# Merge or non-merge an attachment

Hai often adds an attachment (for example a camera wrist) to a bigger model (for example an ABB robot hand) that came as a company blueprint. This skill does the placing automatically in one of two modes. The user says which; if they don't, ask once: "Merge (snap it onto the hand) or non-merge (put it beside it)?"

Words used below:
- **Target**: the model the attachment goes on (the robot hand, the blueprint).
- **Attachment**: the part being added. It may be one body or many smaller pieces.
- Directions are in the design's own axes after the blueprint is upright (see the fusion-blueprint-orientation skill if it is not): **left = -X, right = +X, front = -Y, back = +Y, up = +Z**.

New attachments always start next to the original object (the target), never at the origin: non-merge placement below is the starting position until the user says merge.

## Before either mode
1. Put both into one assembly design in the project's `assemblies` folder (fusion-3d-print-design skill, Project folders). Insert each as its own component (`rootComponent.occurrences.addExistingComponent` or insert the saved design), never as loose bodies, so the original files stay unchanged.
2. Ground the target (`occurrence.isGrounded = True`).
3. Read both bounding boxes (`occurrence.boundingBox`) and tell the user the sizes in mm.

## Merge mode
Snap the attachment's mounting face onto the target's mounting face.

1. **Find the mounting faces.** On the target, the mounting face is the flat face the attachment bolts to (on an ABB robot it is the tool flange at the end of the wrist, a round flat face with a bolt circle). On the attachment, it is the flat face with the matching hole pattern. If more than one face could fit, list the candidates (area, centre, hole count) and ask.
2. **Check the bolt pattern** before joining: count the holes on each face, measure the bolt circle diameter and hole diameter. If they don't match, stop and say what differs (e.g. "flange 4 x M6 on 50 mm, wrist 4 x M5 on 40 mm"); offer an adapter plate.
3. **Join**: create a rigid joint between the two faces (`joints.createInput(JointGeometry.createByPlanarFace(...))` on each face, centred on the bolt circle, faces touching, normals opposite). Rotate around the axis until the holes line up (angle = angle between a target hole and the nearest attachment hole). If Fusion keeps the parts in place already, use an as-built joint instead.
4. **Check**: run interference between the two components (`design.createInterferenceInput`); anything above 0.01 mm³ is reported, not hidden.
5. **One body?** Leave them as two components with a rigid joint by default: that keeps the attachment printable on its own and exports cleanly to Blender. Only if the user says "one body" / "combine" do a Combine Join (`combineFeatures`) into a copy, saved as a new design, never the blueprint itself.

## Non-merge mode
Place the attachment beside the target, not touching, ready to compare or print.

1. Same orientation as merge mode would give (mounting face pointing the same way), but moved **left** by default: attachment's max X = target's min X - gap.
2. Gap: the distance the user gave; if none, **30 mm** ("a few centimetres"). Line up the bottoms (same min Z) and centres in Y.
3. Move with `occurrence.transform2 = matrix` (Matrix3D translation in cm, Fusion's internal unit), then `design.snapshots.add()` if the design is parametric so the position sticks.
4. No joint. Tell the user the exact gap.
5. If the user names another side ("put it on the right / front / back"), use that side with the same gap rule.

## Attachments made of many small pieces
When the attachment is several bodies or components (bolts, spacers, clips, plates), lay the small pieces out around the blueprint instead of piling them up.

1. **Sides**: right (+X), front (-Y) and back (+Y) of the target's bounding box. Left stays free for the main attachment in non-merge mode.
2. **Default split**: sort pieces largest first by bounding-box volume and deal them in turn to right, front, back, so each side gets a similar share.
3. **Grouping on request**: when the user says some pieces go together ("all screws on the front", "spacers and clips on the same side"), put those on that side first, then deal the rest as above. Identical pieces (same name stem or same size within 0.1 mm) always stay together.
4. **Too many pieces for one per side**: several pieces share a side, but never touch each other or the target. Keep at least 10 mm between any two bounding boxes, then check: no two bounding boxes may overlap or meet, and an interference check on the side's pieces must come back empty. If anything touches, move it outwards and check again.
5. **On each side**: a row starting at the target's corner, 10 mm between pieces, 30 mm from the target, all resting on the ground plane (min Z = target's min Z). If a row gets longer than the target's side, start a second row 10 mm further out.
6. Keep each piece's orientation unless the user asks to lay them flat for printing.
7. Group them in a browser folder per side (`attachment-right`, `attachment-front`, `attachment-back`) and list who went where in the reply.

## After placing
- Save the assembly (`doc.save('merge: <attachment> on <target>')` or `'non-merge ...'`) and name it in the house style, e.g. `abb-camera_wrist-irb_hand-v1`.
- Report: mode used, which faces were joined or the gap, any interference, and where each small piece went.
- Changing mode later: delete the joint (merge -> non-merge) or the move (non-merge -> merge) from the timeline instead of stacking a second move on top.
