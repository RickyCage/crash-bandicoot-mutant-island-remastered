from pathlib import Path
import ctypes,subprocess,time,statistics
from ctypes.wintypes import RECT,POINT
from PIL import Image,ImageGrab,ImageChops,ImageStat
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
a=root/"native-port/cb/analysis"
pkg=root/"TESTE-Crash-Mutant-Island-v0.21-GHOST-MAXIMIZADO"
exe=pkg/"bin/crash_mutant_island.exe"
jar=pkg/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
saves=a/"v021-ghost-qa-saves";saves.mkdir(exist_ok=True)
cfg=a/"v021-ghost-qa.ini"
cfg.write_text("[display]\nwidth=auto\nfps=60\ninterpolation=1\nwindow_scale=1\nshow_fps=0\nfullscreen=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
u=ctypes.windll.user32
src=Image.open(pkg/"bin/Ghost Frame.png").convert("RGB")
def window():
 for _ in range(60):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong(0)
   u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==proc.pid:return h
  time.sleep(.025)
 return 0
def snap(hwnd,name):
 rc=RECT();pt=POINT()
 u.GetClientRect(hwnd,ctypes.byref(rc))
 u.ClientToScreen(hwnd,ctypes.byref(pt))
 im=ImageGrab.grab(bbox=(pt.x,pt.y,pt.x+rc.right,pt.y+rc.bottom)).convert("RGB")
 im.save(a/f"qa-v021-{name}.png")
 return im
def image_difference(im):
 w,h=im.size
 ratio=min(w/src.width,h/src.height)
 sw,sh=round(src.width*ratio),round(src.height*ratio)
 expected=Image.new("RGB",(w,h),(0,0,0))
 expected.paste(src.resize((sw,sh),Image.Resampling.BICUBIC),((w-sw)//2,(h-sh)//2))
 d=ImageStat.Stat(ImageChops.difference(im,expected)).mean
 return sum(d)/3
proc=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--no-focus-pause"],cwd=str(pkg/"bin"))
hwnd=0
try:
 hwnd=window()
 assert hwnd and proc.poll() is None,"game window missing"
 u.ShowWindow(hwnd,9)
 u.SetWindowPos(hwnd,0,160,90,740+16,417+39,0x0004)
 time.sleep(.40)
 n=snap(hwnd,"windowed")
 u.ShowWindow(hwnd,3)  # maximize WITHIN splash
 time.sleep(.35)
 m=snap(hwnd,"maximized")
 u.ShowWindow(hwnd,9)  # restore while splash visible
 time.sleep(.30)
 r=snap(hwnd,"restored")
 u.ShowWindow(hwnd,3)
 time.sleep(.18)
 m2=snap(hwnd,"maximized-again")
 scores=[round(image_difference(im),2) for im in (n,m,r,m2)]
 print("CLIENT_SIZES",[x.size for x in (n,m,r,m2)],flush=True)
 print("GHOST_DIFFERENCE_AVG_RGB",scores,flush=True)
 assert max(scores)<28,("splash duplicated or wrong scale",scores)
 time.sleep(2.35)
 after=snap(hwnd,"after-splash")
 print("AFTER_SPLASH_DIFFERENCE",round(image_difference(after),2),flush=True)
 assert image_difference(after)>35,"did not transition to game"
 print("PASS Ghost Frame screenshot preserved while maximize / restore / maximize",flush=True)
finally:
 if hwnd and proc.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:proc.wait(timeout=8)
 except subprocess.TimeoutExpired:proc.kill();proc.wait()
 print("GAME_EXIT",proc.returncode,flush=True)
