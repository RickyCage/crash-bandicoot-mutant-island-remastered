from pathlib import Path
import subprocess,ctypes,time
from ctypes.wintypes import RECT
from PIL import ImageGrab
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=r/"TESTE-Crash-Mutant-Island-v0.30-CINCO-FILTROS"
a=r/"native-port/cb/analysis";exe=pkg/"bin/crash_mutant_island.exe"
cfg=a/"qa-v031-rootflow.ini";save=a/"qa-v031-rootflow-save"
u=ctypes.windll.user32
p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--no-focus-pause"],cwd=pkg/"bin")
hwnd=0
def shot(name):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).save(a/("qa-v031-menu-"+name+".png"))
def key(vk):
 u.PostMessageW(hwnd,0x100,vk,0);time.sleep(.1);u.PostMessageW(hwnd,0x101,vk,0);time.sleep(.25)
try:
 for _ in range(120):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==p.pid:hwnd=h;break
  time.sleep(.05)
 assert hwnd
 time.sleep(13);shot("root")
 key(40);shot("options-selected")
 key(13);time.sleep(.9);shot("options-after-enter")
 key(13);time.sleep(.8);shot("options-after-enter-twice")
 print("MENU SHOTS READY",flush=True)
finally:
 if hwnd and p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=5)
 except subprocess.TimeoutExpired:p.kill();p.wait()
 print("EXIT",p.returncode,flush=True)
