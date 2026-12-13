# The Watchmaker

Explore five luxury watches in an interactive 3D viewer with English and Traditional Chinese controls. Rotate a watch, inspect the dial under different lighting, or hide the interface and use it as a clock.

## Open the viewer

Download [index.html](index.html) and open it in a recent WebGL browser such as Chrome or Safari. The file includes all five watches and runs offline. GitHub's file preview displays source code.

Drag to rotate, scroll or pinch to zoom, and double-click to focus. Press **H** to hide the controls, **L** to switch lighting, or **1–5** to change watches.

| Key | Watch | Try |
| --- | --- | --- |
| 1 | Rolex Submariner | Turn the bezel and switch on Lume |
| 2 | Omega Speedmaster | Start, stop and reset the chronograph |
| 3 | Audemars Piguet Royal Oak | Sweep light across the bezel |
| 4 | Jaeger-LeCoultre Reverso | Flip the case to see a second time zone |
| 5 | A. Lange & Söhne Lange 1 | Inspect the movement through the back |

![Submariner in Blender Cycles and browser WebGL](docs/Comparison.png)

## Edit and rebuild

The [studio guide](studio/README.md) maps the numbered Blender scenes and GLBs to the collection. To repack the existing assets, run the following from the repository root with Python 3.

```sh
(cd studio && python3 build.py)
cp studio/Watchmaker.html index.html
```

These independent visual studies use illustrative movements and fixed date displays. The manufacturers have no affiliation with this project. The [Three.js license](studio/LICENSE) covers the bundled Three.js code.
