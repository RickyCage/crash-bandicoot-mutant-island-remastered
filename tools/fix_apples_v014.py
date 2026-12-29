from pathlib import Path
from PIL import Image
r=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
img=Image.open(r/"cb/analysis/native-wood-12.ppm").convert("RGB")
for name,x in (("left",28),("right",683)):
    # Original Wumpa apple, selection background and highlight from wooden menu.
    img.crop((x,164,x+29,191)).save(r/f"cb/port/engine/crash_apple_{name}.bmp")
print("Original apple sprites copied from exact native selection line")
p=r/"cb/port/engine/crash_options_ui.h"
s=p.read_text(encoding="utf-8")
s=s.replace('sprite(appleLeft,29,y);','sprite(appleLeft,28,y-8);')
s=s.replace('sprite(appleRight,684,y);','sprite(appleRight,683,y-8);')
p.write_text(s,encoding="utf-8")
print("Aligned selection icons on the dark plank")
