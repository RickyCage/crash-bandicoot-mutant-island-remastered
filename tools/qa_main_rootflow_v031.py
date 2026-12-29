from pathlib import Path
import ctypes,subprocess,time
from ctypes.wintypes import RECT
from PIL import ImageGrab
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=r/"TESTE-Crash-Mutant-Island-v0.30-CINCO-FILTROS"
analysis=r/"native-port/cb/analysis"
exe=pkg/"bin/crash_mutant_island.exe"
cfg=analysis/"qa-v031-rootflow.ini";cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=0\nfps=60\ninterpolation=1\nshow_fps=0\nsmooth=0\ngraphics_filter=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
save=analysis/"qa-v031-rootflow-save";save.mkdir(exist_ok=True)
u=ctypes.windll.user32
p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--no-focus-pause"],cwd=pkg/"bin")
hwnd=0
def shot(name):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).save(analysis/("qa-v031-flow-"+name+".png"))
def key(vk):
 u.PostMessageW(hwnd,0x100,vk,0);time.sleep(.10);u.PostMessageW(hwnd,0x101,vk,0);time.sleep(.25)
try:
 for _ in range(120):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==p.pid:hwnd=h;break
  time.sleep(.05)
 assert hwnd
 time.sleep(13)
 for _ in range(5):key(40)
 key(13);time.sleep(5);shot("after-language")
 for i in range(5):
  key(40);shot("root-down-"+str(i+1))
 key(13);time.sleep(1);shot("root-confirm")
 key(40);shot("root-option-selected")
 key(13);time.sleep(.8);shot("root-option-entered")
 print("FLOW SHOTS READY",flush=True)
finally:
 if hwnd and p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=5)
 except subprocess.TimeoutExpired:p.kill();p.wait()
 print("EXIT",p.returncode,flush=True)
