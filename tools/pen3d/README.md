# 3D pen

`pen.py` is the model (mm, from the manufacturer drawing and the photos of the real pen), `textures.py` draws the dose
scale, `shots.py` renders, `export.py` writes the site and brand files.

1. `pip install bpy pillow numpy`
2. Put into one folder `T`: `label.png` (`brand/pen-label-en.svg` at 40 px/mm), `uk/label.png` and `uk/scale.png` for the
   Ukrainian label, and for the studio shot `front.png`, `side.png`, `top.png` (carton panels cut from
   `brand/carton-dieline-en.svg` at 20 px/mm, 0.4 mm inside the creases). `textures.py T <font.ttf>` writes `scale.png`.
   For `side.png` set `SAMPLE_LABEL` in `carton.py` (as `mkbrand.py` does for the codes panel): pictures show the pack with its label on.
3. `python shots.py T OUT <shot>`: `top-en`, `top-uk`, `capped`, `uncapped`, `dial`, `studio 40`, `anim 1 1 14 0` (61 frames, ~11 min)
4. `python export.py OUT top capped dial studio anim`, then rebuild the carton with `tools/print/mkbrand.py` and `mkprint.py`,
   because the carton front shows the pen.

`week`, `scan`, `box-life-en`, `dialing` and `consult` in `assets/img/` are photos in which the pen was replaced
using these renders as the reference; their blue was matched to the photos of the real pen.
