# The Watchmaker  ·  01
Private inspection study by Jolly Chubby Studio. No online services, analytics or purchases. Open Watchmaker.html in a recent WebGL browser. Models and dials are independent interpretations. No manufacturer sponsorship or endorsement.

## Final design
Five pieces share the computer's local clock. Explore in any order with no tasks, scores, or locked items. The main view gives immediate access to the first watch. Collection opens the five-piece tray. Select EN or 繁 for interface text. Brand and model names stay in their original forms.

| File index | Study | Interaction |
|---|---|---|
|0|Submariner 124060|Click bezel or Turn bezel, try Lume|
|1|Speedmaster 310.30.42.50.01.002|Start, stop, reset and observe the counters|
|2|Royal Oak 16202ST.OO.1240ST.02|Sweep the light along the case facets|
|3|Reverso Q3988481|Flip from blue to silver with a six-hour offset|
|4|Lange 1 191.032|Inspect the caseback|

Drag to rotate, scroll or pinch to zoom, Shift-drag or right-drag to pan, double-click to focus. The house resets the viewpoint. Use the opposing arrows for the back. To keep the movement visible the far bracelet sections disappear when viewed from behind. The crown or Set time opens an offset slider shared across watches. Local restores the real clock. Sound is opt-in. Keys 1–5 select, L cycles lights, F switches full screen, Space rotates, H hides controls, Esc restores the view. The help panel includes the offline reference.

## Production notes
Blender 4.3.2, packed JPEG faces. The five .blend files have editable objects and use Z facing the viewer. The GLBs retain those axes for this specific viewer. The case and dial details are modeled or printed on procedural textures. The internal wheel arrangements are decorative studies. Dates and reserve indicators are fixed. The viewer drives the hands and flip animation in JavaScript. The GLBs alone are static.

Open an indexed .blend in Blender to edit. Use material preview and Frame All. To regenerate from scratch on Linux with DejaVu fonts, Pillow and numpy, run python faces.py and then bash run 0 through bash run 4 in the source directory. This overwrites the corresponding models. Render with blender -b 0.blend -P render.py. Run python build.py to pack models, thumbnails, reference, viewer and Three.js r128 into Watchmaker.html. Scripts expect the source directory as the working directory. See LICENSE for Three.js.
