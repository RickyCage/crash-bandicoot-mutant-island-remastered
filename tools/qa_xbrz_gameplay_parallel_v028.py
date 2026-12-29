from pathlib import Path
import ctypes,subprocess,time,re,statistics
from PIL import ImageGrab
from ctypes.wintypes import RECT
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=r/"TESTE-Crash-Mutant-Island-v0.28-XBRZ"
a=r/"native-port/cb/analysis"
script=a/"frames/movement.script"
cfg=a/"qa-v028-xbrz4-parallel.ini"
cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=1\nshow_fps=1\ninterpolation=1\nfps=240\ngraphics_filter=5\n[audio]\nmute=1\nvolume=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
log=a/"qa-v028-xbrz4-parallel.log"
save=a/"qa-v028-xbrz4-parallel-save";save.mkdir(exist_ok=True)
u=ctypes.windll.user32
exe=pkg/"bin/crash_mutant_island.exe"
p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--fullscreen","--no-focus-pause","--autoplay",str(script),"--log",str(log)],cwd=pkg/"bin")
hwnd=0
try:
 for _ in range(100):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==p.pid:hwnd=h;break
  time.sleep(.03)
 assert hwnd
 for sec in (10,20,30):
  time.sleep(10)
  assert p.poll() is None,("crash",sec)
  rec=RECT();u.GetWindowRect(hwnd,ctypes.byref(rec))
  ImageGrab.grab(bbox=(rec.left,rec.top,rec.right,rec.bottom)).save(a/("qa-v028-gameplay-"+str(sec)+".png"))
  print("CAPTURE_AT",sec,"seconds",flush=True)
finally:
 if hwnd and p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=5)
 except subprocess.TimeoutExpired:p.kill();p.wait()
v=[float(s) for s in re.findall(r"QA_RENDER_FPS=([0-9.]+)",log.read_text(errors="replace"))]
print("EXIT",p.returncode,"SAMPLES",len(v),"FINAL_15",v[-15:],"MEDIAN_LAST_15",statistics.median(v[-15:]) if v else None,flush=True)

