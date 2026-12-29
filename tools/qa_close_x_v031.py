from pathlib import Path
import ctypes,subprocess,time
from ctypes.wintypes import RECT
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.31-MENU-INICIAL-OPCOES"
analysis=root/"native-port/cb/analysis"
u=ctypes.windll.user32
CB=ctypes.WINFUNCTYPE(ctypes.c_bool,ctypes.c_void_p,ctypes.c_void_p)
def window(pid):
 out=[]
 def cb(hwnd,arg):
  p=ctypes.c_ulong();u.GetWindowThreadProcessId(hwnd,ctypes.byref(p))
  if p.value==pid and u.IsWindowVisible(hwnd):out.append(hwnd)
  return True
 u.EnumWindows(CB(cb),0)
 return out[0] if out else 0
for name,args in [("1x",["--scale","1","--windowed"]),("2x",["--scale","1","--windowed","--maximized"]),("fullscreen",["--fullscreen"])]:
 cfg=analysis/("qa-v031-close-"+name+".ini");cfg.write_text("[display]\nwidth=auto\nfps=60\ninterpolation=1\nwindow_scale=1\nfullscreen=0\nshow_fps=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
 saves=analysis/("qa-v031-close-saves-"+name);saves.mkdir(exist_ok=True)
 proc=subprocess.Popen([str(pkg/"bin/crash_mutant_island.exe"),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(saves),*args],cwd=pkg/"bin")
 try:
  h=0
  for _ in range(100):
   h=window(proc.pid)
   if h:break
   time.sleep(.04)
  assert h,(name,"no window")
  time.sleep(3.0)
  assert proc.poll() is None,(name,"exited before X")
  before=time.monotonic()
  u.PostMessageW(h,0x0010,0,0)
  try:exitcode=proc.wait(timeout=3.5)
  except subprocess.TimeoutExpired:raise AssertionError((name,"X shutdown hung for >3.5s"))
  elapsed=time.monotonic()-before
  print(name,"WM_CLOSE","exit",exitcode,"elapsed",round(elapsed,3),"seconds",flush=True)
  assert exitcode==0,(name,"nonzero exit")
  assert elapsed<3.5
 finally:
  if proc.poll() is None:proc.kill();proc.wait()
print("PASS: WINDOW X CLOSES ALL THREE MODES WITHOUT HANG",flush=True)






