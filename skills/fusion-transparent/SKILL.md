---
name: fusion-transparent
description: This skill should be used when making an object see-through, hiding or showing it in Autodesk Fusion, especially to check how an attachment fits another part, e.g. "make it transparent", "see through the robot hand", "ghost this part", "hide the gripper", "show everything again", "does the wrist fit".
---

# Transparent and hidden objects

Built from tip 19 (V hides, Unhide All shows), with Hai's preference: rather than hiding a part, make it transparent. Its edges stay visible and its data stays there, so you can see through it and still check that the attached part lines up with it.

## Transparent (default)
Set the opacity of each body of the object, and turn on visible edges:
```python
for b in occ.component.bRepBodies:   # or a single body
    b.opacity = 0.25                 # 1.0 solid, 0.0 invisible
vp = app.activeViewport
vp.visualStyle = adsk.core.VisualStyles.ShadedWithVisibleEdgesOnlyVisualStyle
```
- Use body opacity. Occurrence opacity (`occ.opacity`) only shows when the user has turned on component opacity in Fusion's display settings, so it often looks like nothing happened.
- 0.25 is a good default; 0.1 for a big part in front of a small one; 0.5 when the user wants to see it but still read the shape.
- The bodies stay selectable and measurable, so fit checks (interference, distances, fusion-attach-parts) still work on them.
- Body opacity belongs to the component, so every copy of the same component turns see-through together. Say so if there are several.

## Hide
When the user really wants it gone from the view: `occ.isLightBulbOn = False` (component) or `body.isLightBulbOn = False`. Show again with `True`. "Unhide all" = set it on every occurrence and body in the design.

## Checking a fit
1. Make the target (e.g. the robot hand) transparent at 0.25, keep the attachment solid.
2. Take screenshots from the sides where they meet (fusion-six-views, or a single direction).
3. Run interference between the two (`design.createInterferenceInput`) and report any overlap in mm³.

## Undo it
Opacity and visibility are view settings, not timeline steps. Remember what was changed, and when the user is done set opacity back to 1.0, the light bulbs back on, and the visual style back to what it was (read `vp.visualStyle` before changing it). Tell the user what is still see-through or hidden if you leave it so.
