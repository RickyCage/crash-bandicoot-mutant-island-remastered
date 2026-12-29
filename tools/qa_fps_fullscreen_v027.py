from pathlib import Path
import subprocess,ctypes,time,csv,statistics,shutil
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.26-FILTROS-GRAFICOS"
a=root/"native-port/cb/analysis"
u=ctypes.windll.user32
for filt in range(3):
 cfg=a/("qa-v027-fullscreen-"+str(filt)+".ini")
 cfg.write_text("[display]\nwidth=auto\nwindow_scale=1\nfullscreen=1\nshow_fps=1\ninterpolation=1\nfps=120\ngraphics_filter="+str(filt)+"\n[audio]\nmute=1\nvolume=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
 save=a/("qa-v027-save-"+str(filt));save.mkdir(exist_ok=True)
 report=pkg/"bin/frame-gaps-v016.csv"
 if report.exists():report.unlink()
 p=subprocess.Popen([str(pkg/"bin/crash_mutant_island.exe"),"--jar",str(pkg/"game/CrashMutantIsland.jar"),"--config",str(cfg),"--save-dir",str(save),"--no-focus-pause","--fullscreen"],cwd=pkg/"bin")
 hwnd=0
 for _ in range(100):
  h=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if h:
   pid=ctypes.c_ulong();u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==p.pid:hwnd=h;break
  time.sleep(.04)
 assert hwnd
 time.sleep(6)
 u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=5)
 except subprocess.TimeoutExpired:p.kill();p.wait()
 rows=list(csv.DictReader(report.open())) if report.exists() else []
 iv=[float(r["interval_ms"]) for r in rows if float(r["interval_ms"])>0]
 pv=[float(r["present_ms"]) for r in rows]
 print("FILTER",filt,"EXIT",p.returncode,"ROWS",len(rows),"INTERVAL_MIN_MED_MAX",(min(iv),statistics.median(iv),max(iv)) if iv else None,"PRESENT_MED",statistics.median(pv) if pv else None,flush=True)

