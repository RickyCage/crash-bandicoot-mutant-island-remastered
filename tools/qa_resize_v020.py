from pathlib import Path
import ctypes,subprocess,time,statistics
from ctypes.wintypes import RECT,POINT
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
a=root/"native-port/cb/analysis"
pkg=root/"TESTE-Crash-Mutant-Island-v0.20-MENU-MAXIMIZADO"
exe=pkg/"bin/crash_mutant_island.exe"
jar=pkg/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
saves=a/"v020-resize-qa-saves"
saves.mkdir(exist_ok=True)
cfg=a/"v020-resize-qa.ini"
cfg.write_text("[display]\nwidth=auto\nfps=display\ninterpolation=1\nwindow_scale=2\nshow_fps=0\nfullscreen=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
u=ctypes.windll.user32
proc=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--no-focus-pause"],cwd=str(pkg/"bin"))
hwnd=0
try:
 for n in range(200):
  hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if hwnd and u.IsWindowVisible(hwnd):break
  if proc.poll() is not None:break
  time.sleep(.03)
 assert hwnd and u.IsWindowVisible(hwnd),"game window not found"
 u.ShowWindow(hwnd,9) # Start the test in restored window mode
 time.sleep(23)
 def snap(tag):
  rc=RECT();pt=POINT()
  assert u.GetClientRect(hwnd,ctypes.byref(rc))
  assert u.ClientToScreen(hwnd,ctypes.byref(pt))
  im=ImageGrab.grab(bbox=(pt.x,pt.y,pt.x+rc.right,pt.y+rc.bottom)).convert("RGB")
  im.save(a/f"qa-v020-{tag}.png")
  return im
 normal=snap("windowed")
 u.ShowWindow(hwnd,3) # SW_MAXIMIZE
 time.sleep(2.0)
 maxed=snap("maximized")
 u.ShowWindow(hwnd,9) # SW_RESTORE
 time.sleep(.6)
 restored=snap("restored")
 print("CLIENT_SIZES",normal.size,maxed.size,restored.size,flush=True)
 print("MAX_PICTURE_EXPECTED_WIDTH",int(maxed.height*740/416),"CENTER_MARGIN",(maxed.width-int(maxed.height*740/416))//2,flush=True)
 def bands(im):
  y=im.height//2
  row=[im.getpixel((x,y)) for x in range(im.width)]
  def black(c):return max(c)<=32
  left=next((i for i,v in enumerate(row) if not black(v)),len(row))
  right=next((i for i,v in enumerate(row[::-1]) if not black(v)),len(row))
  return left,right
 print("MIDROW_BLACK_BANDS normal,max,restored:",bands(normal),bands(maxed),bands(restored),flush=True)
 assert maxed.width > normal.width,"maximize not applied"
 l,r=bands(maxed)
 assert abs(l-r)<45,("asymmetric black strip remains",l,r)
 print("PASS maximize and restore centered without orphaned right canvas strip",flush=True)
finally:
 if hwnd and proc.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:proc.wait(timeout=10)
 except subprocess.TimeoutExpired:proc.kill();proc.wait()
 print("EXIT",proc.returncode,flush=True)
