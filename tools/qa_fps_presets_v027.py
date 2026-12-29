from pathlib import Path
import subprocess,ctypes,time,re,statistics
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=r/"TESTE-Crash-Mutant-Island-v0.26-FILTROS-GRAFICOS"
a=r/"native-port/cb/analysis"
exe=r/"native-port/cb/port/dist/bin/crash_mutant_island.exe"
u=ctypes.windll.user32
for mode in (60,120,240):
 cfg=a/("qa-v027-crt-fps-"+str(mode)+".ini")
 cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=1\nshow_fps=1\ninterpolation=1\nfps="+str(mode)+"\ngraphics_filter=2\n[audio]\nmute=1\nvolume=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
 save=a/("qa-v027-crt-fps-save-"+str(mode));save.mkdir(exist_ok=True)
 log=a/("qa-v027-crt-fps-"+str(mode)+".log")
 p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--fullscreen","--no-focus-pause","--log",str(log)],cwd=exe.parent)
 hwnd=0
 for _ in range(100):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==p.pid:hwnd=h;break
  time.sleep(.04)
 assert hwnd
 time.sleep(8)
 u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=5)
 except subprocess.TimeoutExpired:p.kill();p.wait()
 text=log.read_text(errors="replace") if log.exists() else ""
 fps=[float(n) for n in re.findall(r"QA_RENDER_FPS=([0-9.]+)",text)]
 print("MODE",mode,"EXIT",p.returncode,"FPS",fps,"MED_LAST",statistics.median(fps[-8:]) if fps else None,flush=True)

