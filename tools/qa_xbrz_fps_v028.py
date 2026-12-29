from pathlib import Path
import ctypes,subprocess,time,re,statistics
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=r/"TESTE-Crash-Mutant-Island-v0.28-XBRZ"
a=r/"native-port/cb/analysis"
u=ctypes.windll.user32
for factor,fps in [(3,120),(4,120),(5,120),(3,240),(4,240),(5,240)]:
 cfg=a/("qa-v028-fps-"+str(factor)+"-"+str(fps)+".ini")
 cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=1\nshow_fps=1\ninterpolation=1\nfps="+str(fps)+"\ngraphics_filter="+str(factor)+"\n[audio]\nmute=1\nvolume=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
 log=a/("qa-v028-fps-"+str(factor)+"-"+str(fps)+".log")
 saves=a/("qa-v028-fps-save-"+str(factor));saves.mkdir(exist_ok=True)
 exe=pkg/"bin/crash_mutant_island.exe"
 p=subprocess.Popen([str(exe),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(saves),"--fullscreen","--no-focus-pause","--log",str(log)],cwd=pkg/"bin")
 try:
  hwnd=0
  for _ in range(130):
   h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
   if h:
    pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
    if pid.value==p.pid:hwnd=h;break
   time.sleep(.03)
  assert hwnd,(factor,"window not found")
  time.sleep(6.8)
 finally:
  if hwnd and p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
  try:p.wait(timeout=5)
  except subprocess.TimeoutExpired:p.kill();p.wait()
 values=[float(x) for x in re.findall(r"QA_RENDER_FPS=([0-9.]+)",log.read_text(errors="replace"))]
 med=statistics.median(values[-7:]) if values else 0
 print("xBRZ",factor-1,"X","target",fps,"measured",round(med,1),"samples",len(values),"exit",p.returncode,flush=True)
 assert p.returncode == 0 and med > fps*.75,("low FPS",factor,fps,med)
print("PASS XBRZ FPS ALL 6 CONFIGURATIONS",flush=True)
