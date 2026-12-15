---
name: fusion-build-timelapse
description: This skill should be used after Claude builds or changes an object in Autodesk Fusion, or when the user asks to see how it was made, e.g. "show me what you made", "make a timelapse", "video of the build steps", "what did you create and when".
---

# Build timelapse

After building an object, show the user what was created and in what order: a short MP4 that plays the timeline one step at a time, with a caption per step ("Step 3/12: Revolve - lens ring"). Everything used is free.

## While building
Follow fusion-feature-order: pieces in priority order (extrude, revolve, sweep, loft, patch), one named timeline feature per step. Name every feature (`feature.name = 'lens ring'`), because the names become the captions. Tell the user each step in one line as you make it ("3. Revolve: lens ring, 20 mm across"), and keep that numbered list. When the user wants to learn to do it by hand, add the keyboard shortcut for the step to the line (tips 5-8: S shortcut menu, T sketch, L line, C circle, R rectangle, E extrude, F fillet), so the video doubles as a lesson.

## After building
1. Note the timeline index where this chat's work started (the timeline count before the first step), so the video shows only the new steps.
2. Run `scripts/capture_timeline.py` through the Fusion MCP with `OUT_DIR` set to `<fusion2blender>/<project>/testing/timelapse-<design>` and `START_INDEX` set to that index. It rolls the timeline forward step by step with the camera fixed on the finished object, saves one picture per step and a `steps.json`, then puts the timeline marker back. The design is not changed.
3. Make the video on the user's PC:
   ```powershell
   E:\conda-envs\rag\python.exe -m pip install pillow imageio imageio-ffmpeg
   E:\conda-envs\rag\python.exe make_timelapse.py "<OUT_DIR>" --seconds 1.5
   ```
   (Any Python 3 works; Hai's machine uses the E: env.) It writes `timelapse.mp4` in the same folder: 1.5 s per step, the last step held twice as long.
4. Tell the user where the video is and list the steps in the same order as in the video.
5. For a polished version (studio lights, smooth camera), hand the finished model to Blender instead (fusion-to-blender and blender-showcase skills).

## If capturing fails
`viewport.saveAsImageFile` needs Fusion's window to be visible; if it returns false, ask the user to bring Fusion to the front, then try again. Never click for them.
