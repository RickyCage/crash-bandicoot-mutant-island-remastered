from pathlib import Path
import ctypes,subprocess,time
from ctypes.wintypes import RECT,POINT
from PIL import Image,ImageGrab,ImageStat,ImageChops
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
analysis=root/"native-port/cb/analysis"
pkg=root/"TESTE-Crash-Mutant-Island-v0.22-FULLSCREEN-ABERTURA"
exe=pkg/"bin/crash_mutant_island.exe"
jar=pkg/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
cfg=analysis/"v022-fullscreen-qa.ini"
saves=analysis/"v022-fullscreen-qa-saves";saves.mkdir(exist_ok=True)
cfg.write_text("[display]\nwidth=auto\nfps=60\ninterpolation=1\nwindow_scale=1\nfullscreen=0\nshow_fps=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
u=ctypes.windll.user32
pr=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--fullscreen","--no-focus-pause"],cwd=str(pkg/"bin"))
hwnd=0
def rect(h):
 r=RECT();u.GetWindowRect(h,ctypes.byref(r))
 return r.right-r.left,r.bottom-r.top
def capture(name):
 r=RECT();p=POINT()
 u.GetClientRect(hwnd,ctypes.byref(r));u.ClientToScreen(hwnd,ctypes.byref(p))
 im=ImageGrab.grab(bbox=(p.x,p.y,p.x+r.right,p.y+r.bottom)).convert("RGB")
 im.save(analysis/f"qa-v022-{name}.png")
 return im
try:
 for i in range(100):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong(0);u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==pr.pid and u.IsWindowVisible(h):
    hwnd=h;break
  time.sleep(.02)
 assert hwnd and pr.poll() is None,"game window not visible"
 size=rect(hwnd)
 style=u.GetWindowLongW(hwnd,-16)
 print("FIRST_WINDOW",size,"STYLE",hex(style),flush=True)
 assert (style & 0x00C00000)==0,("caption still visible before logo",hex(style))
 assert size[0]>=1200 and size[1]>=650,("not fullscreen immediately",size)
 time.sleep(.26)
 first=capture("first-fullscreen")
 ghost=Image.open(pkg/"bin/Ghost Frame.png").convert("RGB")
 w,h=first.size; scale=min(w/ghost.width,h/ghost.height)
 iw,ih=round(ghost.width*scale),round(ghost.height*scale)
 target=Image.new("RGB",(w,h))
 target.paste(ghost.resize((iw,ih),Image.Resampling.BICUBIC),((w-iw)//2,(h-ih)//2))
 delta=sum(ImageStat.Stat(ImageChops.difference(first,target)).mean)/3
 print("FIRST_IMAGE_GHOST_DIFF",round(delta,2),flush=True)
 assert delta<20,"fullscreen first image is not Ghost Frame"
 time.sleep(2.9)
 after=capture("after-fullscreen")
 later=sum(ImageStat.Stat(ImageChops.difference(after,target)).mean)/3
 assert later>30,"logo did not transition"
 print("TRANSITION_DIFF",round(later,2),flush=True)
 # Alt+Enter should restore the saved window placement.
 u.PostMessageW(hwnd,0x0104,0x0D,1<<29)
 time.sleep(.35)
 restored=rect(hwnd);restyle=u.GetWindowLongW(hwnd,-16)
 print("AFTER_ALT_ENTER",restored,"STYLE",hex(restyle),flush=True)
 assert (restyle & 0x00C00000)!=0 and restored[0]<size[0],"did not restore to windowed"
 print("PASS fullscreen before Ghost, original startup, toggle to windowed",flush=True)
finally:
 if hwnd and pr.poll() is None:u.PostMessageW(hwnd,0x0010,0,0)
 try:pr.wait(timeout=8)
 except subprocess.TimeoutExpired:pr.kill();pr.wait()
 print("GAME_EXIT",pr.returncode,flush=True)
