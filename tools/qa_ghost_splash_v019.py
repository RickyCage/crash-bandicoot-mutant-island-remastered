from pathlib import Path
from PIL import ImageGrab,Image,ImageChops,ImageStat
import ctypes,subprocess,time,shutil
from ctypes.wintypes import RECT
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
p=root/"native-port"
folder=root/"TESTE-Crash-Mutant-Island-v0.19-GHOST-ABERTURA"
exe=folder/"bin/crash_mutant_island.exe"
jar=folder/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
analysis=p/"cb/analysis"
cfg=analysis/"v019-ghost-qa.ini"
saves=analysis/"v019-ghost-qa-saves"
saves.mkdir(exist_ok=True)
cfg.write_text("[display]\nwidth=740\nfps=60\ninterpolation=1\nwindow_scale=1\nshow_fps=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
u=ctypes.windll.user32
pr=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--no-focus-pause"],cwd=str(folder/"bin"))
hwnd=0
try:
 for i in range(65):
  hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if hwnd or pr.poll() is not None:break
  time.sleep(.02)
 assert hwnd and pr.poll() is None,("window missing",pr.poll())
 time.sleep(.24)
 def snap(tag):
  rc=RECT()
  u.GetClientRect(hwnd,ctypes.byref(rc))
  pt=ctypes.wintypes.POINT()
  u.ClientToScreen(hwnd,ctypes.byref(pt))
  im=ImageGrab.grab(bbox=(pt.x,pt.y,pt.x+rc.right,pt.y+rc.bottom)).convert("RGB")
  im.save(analysis/("qa-v019-"+tag+".png"))
  return im
 first=snap("first")
 print("FIRST",first.size,"PIXELS",first.getpixel((first.width//2,first.height//2)),flush=True)
 src=Image.open(folder/"Ghost Frame.png").convert("RGB")
 ow,oh=first.size
 scale=min(ow/src.width,oh/src.height)
 target=src.resize((round(src.width*scale),round(src.height*scale)),Image.Resampling.BICUBIC)
 crop=first.crop(((ow-target.width)//2,(oh-target.height)//2,(ow+target.width)//2,(oh+target.height)//2))
 delta=ImageStat.Stat(ImageChops.difference(crop,target)).mean
 print("SOURCE_MATCH_MEAN_ABS_RGB",round(sum(delta)/3,2),flush=True)
 assert sum(delta)/3 < 25,("first frame differs from Ghost Frame",delta)
 time.sleep(3.0)
 after=snap("after")
 difference=sum(ImageStat.Stat(ImageChops.difference(after,first)).mean)/3
 print("AFTER_DIFF",round(difference,2),flush=True)
 assert difference>12,"first image did not transition"
 print("PASS startup image first, transitions to original game",flush=True)
finally:
 if hwnd and pr.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:pr.wait(timeout=7)
 except subprocess.TimeoutExpired:pr.kill();pr.wait()
 print("EXIT",pr.returncode,flush=True)
