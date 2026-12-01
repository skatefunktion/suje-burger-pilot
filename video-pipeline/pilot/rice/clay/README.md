# 밥 한 공기 — Clay episode

This standalone pilot renders the [approved Korean storyboard](https://github.com/skatefunktion/suje-burger-pilot/pull/16): 13 scenes from sowing to lunch, followed by the food-value lesson. It does not change the burger pilot or register a new weekly render job.

The export is 1080×1080, 24 fps, and 72 seconds. The clay moves at six authored exposures per second, using frame holds rather than optical flow or warping. Seasonal changes swap intact models. The final second fades to paper color.

The revised sets use the [burger clay episode](https://github.com/skatefunktion/suje-burger-pilot/pull/15) as a visual reference: fields, streets, and indoor sets extend past the frame, while the machinery and actors remain large enough to read. The rice scenes use original geometry and repeat landscape features across the growing season.

## Reproduce the export

Use Blender 3.x with EEVEE (tested on 3.0.1), FFmpeg/FFprobe with H.264 and AAC, and Python 3.10+ with NumPy, SciPy and Pillow.

```sh
python3 -m pip install numpy scipy Pillow
blender -b --factory-startup --python-exit-code 1 --python render.py
python3 score.py
python3 assemble.py
python3 verify.py
```

Render one or more shots with `-- 1 6 13` appended to the Blender command. Set `PREVIEW=1 RES=640` for quick stills, then `python3 assemble.py --preview` for a captioned contact sheet of the available stills. Preview resolution settings do not generate production exposures. The encoder stops if any required exposure is missing.

The resulting MP4, contact sheet, and 13 PNGs extracted from the MP4 (ZIP) are under `out/`. Use `python3 verify.py --storyboard /path/to/storyboard-rice.md` to check the caption and timestamp transcription against the approved Markdown.

## Credits

The melody and scene Foley are original to this episode. The piano is played using [VS Upright No. 1](https://github.com/sgossner/VSCO-2-CE/blob/6dd651d55dde97fd4028699be9d4481f26917891/VSUpright1.sfz), from [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE/blob/6dd651d55dde97fd4028699be9d4481f26917891/LICENSE) (CC0 1.0). The score fetches only the required notes from that pinned revision on its first run. Set `PIANO_SAMPLE_DIR` to reuse the same samples offline.

Gowun Dodum Regular is distributed under the [SIL Open Font License](GowunDodum-OFL.txt).
