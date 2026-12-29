from pathlib import Path
import subprocess,time,ctypes
from ctypes.wintypes import RECT
from PIL import ImageGrab
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
a=r/"native-port/cb/analysis"
exe=r/"native-port/cb/port/build/Release/crash_mutant_island.exe"
jar=r/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
cfg=a/"v013-pause-qa.ini"
cfg.write_text("""[display]
width=740
fps=120
interpolation=1
window_scale=1
show_fps=0
[audio]
volume=80
mute=0
[game]
pause_on_focus_loss=0
""",encoding="utf-8")
log=exe.parent/"Crash-Diagnostico-v0.11.txt"
before=log.stat().st_size if log.exists() else 0
cmd=[str(exe),"--jar",str(jar),"--config",str(cfg),"--autoplay",
     str(a/"frames/movement.script"),"--no-focus-pause"]
p=subprocess.Popen(cmd,cwd=str(a))
u=ctypes.windll.user32
hwnd=0
for i in range(50):
 hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
 if hwnd:break
 time.sleep(.1)
print("WINDOW",hwnd,"PID",p.pid,flush=True)
def send(vk):
 u.PostMessageW(hwnd,0x100,vk,0)
 u.PostMessageW(hwnd,0x101,vk,0)
 time.sleep(.35)
def shot(name):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).save(str(a/("qa-v013-"+name+".png")))
inlevel=False
if hwnd:
 for i in range(94):
  if p.poll() is not None:break
  try: txt=log.read_text(encoding="utf-8",errors="replace")[before:]
  except: txt=""
  if "HEARTBEAT - game running" in txt and "state=1" in txt:
   inlevel=True
   print("IN_LEVEL",i,"SECONDS",flush=True)
   break
  time.sleep(1)
 if inlevel:
  time.sleep(.7)
  shot("gameplay")
  send(27)
  shot("pause")
  send(40);send(13)
  shot("options-from-pause")
  send(13)
  shot("display-from-pause")
  send(27);send(27);send(27)
  shot("resume-after-options")
  time.sleep(.6)
  shot("resume-playing")
 if p.poll() is None:
  u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=4)
 except subprocess.TimeoutExpired:
  p.kill();p.wait()
print("IN_LEVEL_RESULT",inlevel,"EXIT",p.returncode,"LOG_TAIL",(log.read_text(encoding="utf-8",errors="replace")[-550:] if log.exists() else "NONE"),flush=True)
