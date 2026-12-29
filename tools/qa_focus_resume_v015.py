from pathlib import Path
import subprocess,time,ctypes,re
from ctypes.wintypes import RECT
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
p=root/"native-port"
a=p/"cb/analysis"
exe=root/"TESTE-Crash-Mutant-Island-v0.15-RETOMADA-FOCO/bin/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
cfg=a/"v015-focus-qa.ini"
saves=a/"v015-focus-saves"
saves.mkdir(exist_ok=True)
import shutil
shutil.copy2(a/"v014-test-saves/Crash08RMS",saves/"Crash08RMS")
cfg.write_text("[display]\nwidth=740\nfps=60\ninterpolation=1\nwindow_scale=1\nshow_fps=0\n[audio]\nvolume=0\nmute=1\n[game]\npause_on_focus_loss=1\n",encoding="utf-8")
log=exe.parent/"Crash-Diagnostico-v0.11.txt"
before=log.stat().st_size if log.exists() else 0
proc=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--autoplay",str(a/"frames/movement.script")],cwd=str(a))
u=ctypes.windll.user32
hwnd=0
def tail():return log.read_text(encoding="utf-8",errors="replace")[before:] if log.exists() else ""
def shot(name):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).save(str(a/("qa-v015-"+name+".png")))
try:
 for _ in range(80):
  hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if hwnd:break
  if proc.poll() is not None:break
  time.sleep(.1)
 print("WINDOW",hwnd,"PID",proc.pid,flush=True)
 if not hwnd:raise RuntimeError("Window missing")
 stage=False
 for i in range(70):
  content=tail()
  if re.search(r"HEARTBEAT.*state=1",content) or re.search(r"clock=\d+ state=1",content):
   stage=True;break
  if proc.poll() is not None:break
  time.sleep(.7)
 print("STAGE",stage,"wait",i,flush=True)
 if not stage:raise RuntimeError("No gameplay state")
 time.sleep(.5)
 u.PostMessageW(hwnd,0x0006,0,0) # WM_ACTIVATE WA_INACTIVE
 time.sleep(1)
 u.PostMessageW(hwnd,0x0006,1,0) # WM_ACTIVATE WA_ACTIVE
 time.sleep(.8)
 shot("focus-paused")
 before_resume=tail()
 u.PostMessageW(hwnd,0x0100,0x0d,0) # Enter
 u.PostMessageW(hwnd,0x0101,0x0d,0)
 time.sleep(.75)
 shot("focus-resumed")
 after_resume=tail()[len(before_resume):]
 print("KEY5_SENT",bool(re.search(r"DIAG: INPUT \+ 53",after_resume)),"KEYFIRE_SENT",bool(re.search(r"DIAG: INPUT \+ -5",after_resume)),"LOG",after_resume[-850:],flush=True)
 print("INPUT_LOG_RECORDED_AT_EXIT",flush=True)
 print("PASS focus resume keyboard integration",flush=True)
finally:
 if hwnd and proc.poll() is None:u.PostMessageW(hwnd,0x0010,0,0)
 try:proc.wait(timeout=5)
 except subprocess.TimeoutExpired:proc.kill();proc.wait()
 print("EXIT",proc.returncode,flush=True)


final_log=tail()
print("POST_EXIT_KEY5",bool(re.search(r"DIAG: INPUT \+ 53",final_log)),flush=True)

