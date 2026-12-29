from pathlib import Path
import subprocess,ctypes,time,re,statistics
from ctypes.wintypes import RECT
from PIL import ImageGrab,ImageChops,ImageStat
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.29-FSR-CAS"
a=root/"native-port/cb/analysis"
exe=pkg/"bin/crash_mutant_island.exe"
u=ctypes.windll.user32
def win(pid):
 h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
 if h:
  p=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(p))
  if p.value==pid:return h
 return 0
for mode in range(6):
 cfg=a/("qa-v029-"+str(mode)+".ini")
 cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=0\nshow_fps=1\ninterpolation=1\nfps=120\ngraphics_filter="+str(mode)+"\n[audio]\nmute=1\nvolume=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
 log=a/("qa-v029-"+str(mode)+".log")
 save=a/("qa-v029-save-"+str(mode));save.mkdir(exist_ok=True)
 p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--no-focus-pause","--log",str(log)],cwd=pkg/"bin")
 hwnd=0
 try:
  for _ in range(100):
   hwnd=win(p.pid)
   if hwnd:break
   time.sleep(.04)
  assert hwnd and p.poll() is None,("no window",mode)
  time.sleep(4.2)
  assert p.poll() is None
  r=RECT();u.GetWindowRect(hwnd,ctypes.byref(r))
  image=ImageGrab.grab(bbox=(r.left,r.top,r.right,r.bottom)).convert("RGB")
  image.save(a/("qa-v029-screen-"+str(mode)+".png"))
  txt=log.read_text(errors="replace") if log.exists() else ""
  fps=[float(n) for n in re.findall(r"QA_RENDER_FPS=([\d.]+)",txt)]
  print("FILTER",mode,"SIZE",image.size,"FPS",fps,"RECENT_MED",round(statistics.median(fps[-5:]),1) if fps else None,flush=True)
 finally:
  if hwnd and p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
  try:p.wait(timeout=5)
  except subprocess.TimeoutExpired:p.kill();p.wait()
  print("EXIT",mode,p.returncode,flush=True)
print("SIX MODES COMPLETE",flush=True)

