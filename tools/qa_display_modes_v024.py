from pathlib import Path
import ctypes, subprocess, time
from ctypes.wintypes import RECT
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.24-MODOS-EXIBICAO"
analysis=root/"native-port/cb/analysis"
exe=pkg/"bin/crash_mutant_island.exe"
jar=pkg/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
u=ctypes.windll.user32
for name,extra in [("1x",["--scale","1","--windowed"]),("2x",["--scale","1","--windowed","--maximized"]),("fullscreen",["--scale","1","--fullscreen"])]:
 cfg=analysis/("qa-v024-"+name+".ini")
 cfg.write_text("[display]\nwidth=auto\nfps=60\ninterpolation=1\nwindow_scale=1\nfullscreen=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
 saves=analysis/("qa-v024-saves-"+name);saves.mkdir(exist_ok=True)
 proc=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--no-focus-pause",*extra],cwd=str(pkg/"bin"))
 hwnd=0
 try:
  for _ in range(120):
   h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
   if h:
    pid=ctypes.c_ulong(0);u.GetWindowThreadProcessId(h,ctypes.byref(pid))
    if pid.value==proc.pid and u.IsWindowVisible(h):hwnd=h;break
   time.sleep(.035)
  assert hwnd and proc.poll() is None,(name,"window not visible")
  r=RECT();u.GetWindowRect(hwnd,ctypes.byref(r))
  width,height=r.right-r.left,r.bottom-r.top
  style=u.GetWindowLongW(hwnd,-16)
  maxed=bool(u.IsZoomed(hwnd))
  caption=bool(style&0x00C00000)
  print(name,"size",width,height,"caption",caption,"maximized",maxed,"style",hex(style),flush=True)
  if name=="1x":assert caption and not maxed and width<1000
  if name=="2x":assert caption and maxed and width>=1100
  if name=="fullscreen":assert not caption and not maxed and width>=1100
  time.sleep(.25)
  assert proc.poll() is None,(name,"premature game exit")
  print("PASS",name,flush=True)
 finally:
  if hwnd and proc.poll() is None:u.PostMessageW(hwnd,0x0010,0,0)
  try:proc.wait(timeout=8)
  except subprocess.TimeoutExpired:proc.kill();proc.wait()
print("PASS ALL THREE DISPLAY MODES",flush=True)
