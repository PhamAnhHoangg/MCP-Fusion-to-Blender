---
name: fusion-spin-view
description: This skill should be used when the user wants the model in Autodesk Fusion to spin or rotate on screen, e.g. "spin the object", "rotate it left to right", "turntable in Fusion", "keep rotating until I click", "show it from all sides".
---

# Spin the model until the user clicks

This turns the Fusion view like a turntable, left to right, and stops the moment the user clicks in the view (or presses Esc, or clicks Stop). It only moves the camera; the design itself is never changed or rotated.

A script sent through the Fusion MCP can't wait for a click, so the spinning lives in a small add-in, `F2BSpinView`, in this skill's `addin/` folder. It is installed once.

## Is the add-in installed?
Check before starting: `app.userInterface.commandDefinitions.itemById('F2BSpinView')`. If that is `None`, give Hai the install steps below and wait. Never click through Fusion for them (no screen control on Hai's PC).

### Install steps for Hai (once)
1. Copy the folder `F2BSpinView` (from this plugin's `skills/fusion-spin-view/addin/`, or from the GitHub repo) to `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\` so it ends up as `...\AddIns\F2BSpinView\F2BSpinView.py`. If Claude has a shell or folder access on Hai's PC, Claude may copy it there after asking.
2. In Fusion press **Shift+S** (Scripts and Add-Ins), open the **Add-Ins** tab. If F2BSpinView is not listed, click the **+** and pick the `F2BSpinView` folder.
3. Select **F2BSpinView**, tick **Run on Startup**, click **Run**.
4. A **Spin View** button now sits under **Utilities > Add-ins**.

## Start spinning
Run through the Fusion MCP:
```python
app = adsk.core.Application.get()
app.userInterface.commandDefinitions.itemById('F2BSpinView').execute()
```
Tell the user: "It's spinning. Click anywhere in the view (or press Esc) to stop."

A small panel shows while it spins: **Degrees per second** (default 40, one turn in 9 seconds) and **Direction** (Left to right, or Right to left). The user can change them while it spins.

Good to do first: `viewport.fit()` so the whole model is in view, and hide helper bodies, sketches and construction planes so only the model turns.

## How it decides "up"
It turns around the world up axis: Z for Z-up designs (the default in this plugin), Y for Y-up designs, read from Fusion's modelling orientation preference. If a blueprint is lying on its side, fix it first with the fusion-blueprint-orientation skill, otherwise it tumbles instead of turning.

## Without the add-in
If Hai doesn't want to install it, the fallback is a fixed spin from the MCP: rotate the camera in small steps in a loop with `adsk.doEvents()` between steps for one or two full turns, then stop. It can't stop on a click. For a smooth video of the model turning, use Blender (blender-showcase skill, turntable recipe) instead.
