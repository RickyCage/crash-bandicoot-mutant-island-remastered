from pathlib import Path
from PIL import Image,ImageDraw
r=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
a=r/"cb/analysis"
base=Image.open(a/"native-wood-12.ppm").convert("RGB")
w,h=base.size
assert (w,h)==(740,416),(w,h)
out=Image.new("RGB",(w,h),(38,86,166))
# Bands are taken from the game's original untouched, EMPTY wood planks.
# No recreated pattern, stretching or internet textures.
src_starts=[86,112,139,311,338,364]
for i,y in enumerate(range(5,416,26)):
    sy=src_starts[i%len(src_starts)]
    band=base.crop((0,sy,w,min(sy+26,h)))
    if band.height!=26:band=band.resize((w,26),Image.Resampling.NEAREST)
    out.paste(band,(0,y))
# Bottom band: preserve original blue margin and the corner check/back icons,
# without the original menu title or selected menu item.
out.paste(base.crop((0,392,w,416)),(0,392))
bg=r/"cb/port/engine/crash_original_wood.bmp"
out.save(bg)
# Frame of the original wood, for visual verification.
out.save(a/"wood-asset-v014.png")
# Original selected left/right Wumpa apples from screenshot (native game sprite).
# Source region is native selected row where apples are visible.
for side,x in (("left",27),("right",686)):
    icon=base.crop((x,199,x+27,221))
    icon.save(r/f"cb/port/engine/crash_apple_{side}.bmp")
print("Saved native wooden background",bg,"and original Wumpa apples")
