import os
import pathlib
import sys

ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from farm import *
from timing import EXPOSURES_PER_SECOND, LENGTHS, RESOLUTION

fps=int(os.getenv("RATE",str(EXPOSURES_PER_SECOND)))
res=int(os.getenv("RES",str(RESOLUTION)))
preview=os.getenv("PREVIEW")
shots=[int(i) for i in sys.argv[sys.argv.index("--")+1:]] if "--" in sys.argv else []
shots=shots or list(range(1,len(LENGTHS)+1))
if any(not 1<=n<=len(LENGTHS) for n in shots):
    raise ValueError("Shot numbers must be between 1 and 13")
sets=(hero,diagram,seed,plant,tend,ripen,harvest)
if max(shots)>7:
    from kitchen import *
    sets+=dry,mill,deliver,cook,lunch,lambda fps: hero(fps,True)
previews=(1.75,2.05,3.58,4.01,3.7,3.75,4.39,2.50,4.66,2.74,4.79,2.40,3.10)
for n in shots:
    setup(fps,res,os.getenv("ENGINE","BLENDER_EEVEE"))
    rng.seed(534)
    sets[n-1](fps)
    scene.frame_start=1
    scene.frame_end=1 if n==13 else LENGTHS[n-1]*fps
    path=ROOT/os.getenv("FRAME_DIR","preview" if preview else "frames")
    path.mkdir(exist_ok=True)
    scene.render.filepath=str(path/f"{n:02d}-")
    if preview:
        t=float(preview) if preview!="1" else previews[n-1]
        scene.frame_set(1+round(fps*t))
        scene.render.filepath=str(path/f"{n:02d}.png")
        bpy.ops.render.render(write_still=True)
    else:
        if os.getenv("FIRST_FRAME"):
            scene.frame_start=int(os.environ["FIRST_FRAME"])
        if os.getenv("LAST_FRAME"):
            scene.frame_end=min(scene.frame_end,int(os.environ["LAST_FRAME"]))
        bpy.ops.render.render(animation=True)
