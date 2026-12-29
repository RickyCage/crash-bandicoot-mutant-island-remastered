from pathlib import Path
import subprocess,ctypes,time,re,statistics
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.28-XBRZ"
a=root/"native-port/cb/analysis"
exe=root/"TESTE-Crash-Mutant-Island-v0.28-XBRZ/bin/crash_mutant_island.exe"
u=ctypes.windll.user32
cfg=a/"qa-v028-live-toggle.ini"
cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=1\nshow_fps=1\ninterpolation=1\nfps=120\ngraphics_filter=3\n[audio]\nmute=1\nvolume=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
log=a/"qa-v028-live-toggle.log"
save=a/"qa-v028-live-toggle-save";save.mkdir(exist_ok=True)
p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--fullscreen","--no-focus-pause","--log",str(log)],cwd=exe.parent)
def key(hwnd,vk):
 u.PostMessageW(hwnd,0x100,vk,0);u.PostMessageW(hwnd,0x101,vk,0);time.sleep(.12)
try:
 hwnd=0
 for _ in range(100):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==p.pid:hwnd=h;break
  time.sleep(.04)
 assert hwnd
 time.sleep(3.5)
 key(hwnd,113) # F2 sections
 key(hwnd,40) # move to Display
 key(hwnd,13) # enter
 for _ in range(6):key(hwnd,40)
 key(hwnd,13) # filter 0->1
 time.sleep(2)
 key(hwnd,27) # sections
 key(hwnd,27) # closed
 time.sleep(3)
 key(hwnd,113)
 key(hwnd,40);key(hwnd,13)
 for _ in range(6):key(hwnd,40)
 key(hwnd,13) # filter 1->2
 key(hwnd,27);key(hwnd,27)
 time.sleep(3)
finally:
 if hwnd and p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=5)
 except subprocess.TimeoutExpired:p.kill();p.wait()
 rows=re.findall(r"QA_RENDER_FPS=([\d.]+),FILTER=(\d+),FPS_TARGET=(-?\d+),INTERPOLATION=(\d+)",log.read_text(errors="replace"))
 for filt in ('0','1','2'):
  vals=[float(f) for f,m,target,interp in rows if m==filt]
  print("FILTER",filt,"FPS_SAMPLES",vals,"MEDIAN",statistics.median(vals) if vals else None,flush=True)
 print("EXIT",p.returncode,"CONFIG",cfg.read_text()[:250],flush=True)

