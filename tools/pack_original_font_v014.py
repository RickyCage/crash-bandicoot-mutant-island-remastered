from pathlib import Path
from PIL import Image,ImageChops
r=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
a=r/"cb/analysis"
src=Image.open(a/"original-font-atlas.ppm").convert("RGB")
assert src.size==(480,145)
alpha=Image.new("RGB",src.size,(255,0,255))
font=r/"cb/port/engine/crash_original_font.bmp"
src.save(font)
alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 /:.-+()#%*?_"
assert len(alphabet)==75
items=[]
for index,char in enumerate(alphabet):
 x=(index%16)*30;y=(index//16)*29
 tile=src.crop((x,y,x+30,y+29))
 diff=ImageChops.difference(tile,Image.new("RGB",(30,29),(255,0,255))).convert("L")
 bound=diff.getbbox()
 if not bound:
  items.append((x,y,0,0,0,5))
 else:
  xx,yy,rx,ry=bound
  wid=rx-xx;ht=ry-yy
  items.append((x+xx,y+yy,wid,ht,yy-8,wid+2))
with (r/"cb/port/engine/crash_original_font_metrics.h").open("w",encoding="utf8") as f:
 f.write("// Auto-generated from the Crash J2ME renderer. Natural sprite widths.\n#pragma once\n")
 f.write("struct CrashGlyphMetric {int x,y,w,h,dy,advance;};\n")
 f.write('static const std::string kCrashOriginalAlphabet = R"xyz('+alphabet+')xyz";\n')
 f.write("static constexpr CrashGlyphMetric kCrashOriginalGlyphs[] = {\n")
 for i,item in enumerate(items):
  f.write("    {"+",".join(map(str,item))+"}, // "+repr(alphabet[i])+"\n")
 f.write("};\n")
print("SPRITE FONT",font,"75 glyphs, metrics",items[:8])
