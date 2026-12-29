from pathlib import Path
import ctypes,subprocess,time
from ctypes.wintypes import RECT
from PIL import ImageGrab,ImageChops,ImageStat
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.31-MENU-INICIAL-OPCOES"
analysis=root/"native-port/cb/analysis"
u=ctypes.windll.user32
images=[]
def hwnd_for(pid):
 out=[]
 CB=ctypes.WINFUNCTYPE(ctypes.c_bool,ctypes.c_void_p,ctypes.c_void_p)
 def cb(hwnd,arg):
  p=ctypes.c_ulong();u.GetWindowThreadProcessId(hwnd,ctypes.byref(p))
  if p.value==pid and u.IsWindowVisible(hwnd):out.append(hwnd)
  return True
 u.EnumWindows(CB(cb),0)
 return out[0] if out else 0
def key(h,k):
 u.PostMessageW(h,0x100,k,0)
 u.PostMessageW(h,0x101,k,0)
 time.sleep(.11)
for mode in [0,1,2,4,5]:
 cfg=analysis/("qa-v031-menu-filter-"+str(mode)+".ini")
 cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=0\nfps=60\ninterpolation=1\nshow_fps=0\nsmooth=0\ngraphics_filter="+str(mode)+"\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
 saves=analysis/("qa-v031-menu-saves-"+str(mode));saves.mkdir(exist_ok=True)
 p=subprocess.Popen([str(pkg/"bin/crash_mutant_island.exe"),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(saves),"--no-focus-pause"],cwd=pkg/"bin")
 try:
  h=0
  for _ in range(110):
   h=hwnd_for(p.pid)
   if h:break
   time.sleep(.03)
  assert h and p.poll() is None,("not running",mode)
  time.sleep(3.0)
  key(h,113) # F2 opens original wooden options
  key(h,40) # display is second category
  key(h,13)
  time.sleep(.25)
  r=RECT();u.GetWindowRect(h,ctypes.byref(r))
  im=ImageGrab.grab(bbox=(r.left,r.top,r.right,r.bottom)).convert("RGB")
  im.save(analysis/("qa-v031-menu-display-"+str(mode)+".png"))
  images.append(im)
  print("FILTER",mode,"WINDOW",im.size,"PRESENT",p.poll() is None,flush=True)
  assert p.poll() is None
  # navigate to new filter, then cycle via existing game options
  for _ in range(6):key(h,40)
  key(h,13)
  key(h,27) # back to sections
  key(h,27) # close + save
  time.sleep(.25)
  state=cfg.read_text(encoding="utf-8")
  expected="graphics_filter="+str({0:1,1:2,2:4,4:5,5:0}[mode])
  assert expected in state,("filter not saved",mode,expected,state)
  print("FILTER_MENU_CYCLE_AND_PERSIST",mode,"TO",{0:1,1:2,2:4,4:5,5:0}[mode],"PASS",flush=True)
 finally:
  if h and p.poll() is None:u.PostMessageW(h,0x10,0,0)
  try:p.wait(timeout=4)
  except subprocess.TimeoutExpired:p.kill();p.wait()
  print("EXIT",p.returncode,flush=True)
assert all(img.size==images[0].size for img in images)
for i,j in [(0,1),(1,2),(0,2)]:
 diff=ImageStat.Stat(ImageChops.difference(images[i],images[j])).mean
 print("IMAGE_DIFF",i,j,round(sum(diff)/3,3),flush=True)
 assert sum(diff)/3 > .25,("images unexpectedly identical",i,j)
print("PASS ALL FILTERS MENU AND PRESENTATION",flush=True)





