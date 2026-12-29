from pathlib import Path
import subprocess,ctypes,time
from ctypes.wintypes import RECT
from PIL import ImageGrab, ImageChops, ImageStat
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=r/"TESTE-Crash-Mutant-Island-v0.31-MENU-INICIAL-OPCOES"
analysis=r/"native-port/cb/analysis"
exe=pkg/"bin/crash_mutant_island.exe"
cfg=analysis/"qa-v031-main-options.ini"
cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=0\nfps=60\ninterpolation=1\nshow_fps=0\nsmooth=0\ngraphics_filter=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
save=analysis/"qa-v031-main-options-saves";save.mkdir(exist_ok=True)
u=ctypes.windll.user32
p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--no-focus-pause"],cwd=pkg/"bin")
hwnd=0
def shot(name):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 img=ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).convert("RGB")
 img.save(analysis/("qa-v031-options-"+name+".png"))
 return img
def key(vk):
 u.PostMessageW(hwnd,0x100,vk,0);time.sleep(.12);u.PostMessageW(hwnd,0x101,vk,0);time.sleep(.26)
try:
 for _ in range(130):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==p.pid:hwnd=h;break
  time.sleep(.05)
 assert hwnd,"window not found"
 time.sleep(13)
 # Fresh launch: choose Portuguese in the original 6-language menu,
 # confirm Sound=SIM, then reach the 3-item original main menu.
 for _ in range(5):key(40)
 key(13);time.sleep(2)
 key(13);time.sleep(.6)
 root=shot("original-root")
 print("ORIGINAL_ROOT_SCREEN",root.size,flush=True)
 # Choose the original menu's second item: OPÇÕES (not F2).
 key(40);key(13);time.sleep(.6)
 sections=shot("from-main-sections")
 diff=sum(ImageStat.Stat(ImageChops.difference(root,sections)).mean)/3
 print("OPEN_MAIN_OPTIONS",round(diff,3),flush=True)
 assert diff>4,"Main Options did not show a distinct section menu"
 # Select Display, check all modern settings including graphics filter.
 key(40);key(13);time.sleep(.4)
 display=shot("from-main-display")
 diff2=sum(ImageStat.Stat(ImageChops.difference(sections,display)).mean)/3
 print("DISPLAY_FROM_MAIN",round(diff2,3),flush=True)
 assert diff2>2
 for _ in range(6):key(40)
 key(13)
 key(27) # SettingPage -> Sections
 key(27) # Sections -> Original main menu; saves values
 time.sleep(.6)
 restored=shot("restored-root")
 saved=cfg.read_text(encoding="utf-8")
 print("SAVED_GRAPHICS_FILTER_1",("graphics_filter=1" in saved),flush=True)
 assert "graphics_filter=1" in saved,"Did not persist filter from original main menu"
 print("RETURN_TO_ORIGINAL_ROOT_DIFF",round(sum(ImageStat.Stat(ImageChops.difference(root,restored)).mean)/3,3),flush=True)
 # Root option should still be selectable with keyboard after closing.
 assert p.poll() is None
 print("PASS ORIGINAL MENU -> NATIVE OPTIONS -> DISPLAY -> SAVE -> MAIN",flush=True)
finally:
 if hwnd and p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=6)
 except subprocess.TimeoutExpired:p.kill();p.wait()
 print("EXIT",p.returncode,flush=True)
