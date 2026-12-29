from pathlib import Path
import subprocess,ctypes,time
from ctypes import wintypes
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
base=root/"native-port/cb/analysis"
exe=root/"native-port/cb/port/build/Release/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
u=ctypes.windll.user32
for width in (352,740):
  cfg=base/("v08-gui-%d.ini"%width)
  cfg.write_text("[display]\nwidth=%d\nfps=120\ninterpolation=1\nwindow_scale=1\nfullscreen=0\n[game]\npause_on_focus_loss=0\n"%width,encoding="utf-8")
  p=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--no-focus-pause"],cwd=str(root/"native-port"))
  hwnd=0
  for _ in range(100):
    hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
    if hwnd: break
    time.sleep(.08)
  if hwnd:
    time.sleep(2)
    r=wintypes.RECT();u.GetClientRect(hwnd,ctypes.byref(r))
    print("GUI_WIDTH",width,"CLIENT",r.right-r.left,r.bottom-r.top,"PID",p.pid,flush=True)
    wr=wintypes.RECT();u.GetWindowRect(hwnd,ctypes.byref(wr))
    ImageGrab.grab(bbox=(wr.left,wr.top,wr.right,wr.bottom)).save(str(base/("v08-gui-%d.png"%width)))
    u.PostMessageW(hwnd,0x10,0,0)
  try:p.wait(timeout=3);print("EXIT",p.returncode,flush=True)
  except subprocess.TimeoutExpired:p.kill();p.wait();print("FORCED_EXIT",flush=True)
