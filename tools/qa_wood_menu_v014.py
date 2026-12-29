from pathlib import Path
import subprocess,time,ctypes
from ctypes.wintypes import RECT
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
r=root/"native-port";a=r/"cb/analysis"
exe=r/"cb/port/build/Release/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
cfg=a/"v014-wood-qa.ini";saves=a/"v014-test-saves"
saves.mkdir(exist_ok=True)
cfg.write_text("[display]\nwidth=740\nfps=120\ninterpolation=1\nwindow_scale=1\nshow_fps=0\n[audio]\nvolume=80\nmute=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
log=exe.parent/"Crash-Diagnostico-v0.11.txt"
before=log.stat().st_size if log.exists() else 0
p=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--autoplay",str(a/"frames/movement.script"),"--no-focus-pause"],cwd=str(a))
u=ctypes.windll.user32
hwnd=0
for i in range(70):
 hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
 if hwnd:break
 time.sleep(.08)
print("HWND",hwnd,"PID",p.pid,flush=True)
def key(vk):
 u.PostMessageW(hwnd,0x100,vk,0)
 u.PostMessageW(hwnd,0x101,vk,0)
 time.sleep(.28)
def shot(name):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).save(str(a/("qa-v014-"+name+".png")))
ok=False
if hwnd:
 for i in range(55):
  if p.poll() is not None: break
  content=log.read_text(encoding="utf-8",errors="replace")[before:] if log.exists() else ""
  if "HEARTBEAT - game running" in content and "state=1" in content:
   ok=True;print("REACHED_STAGE",i,flush=True);break
  time.sleep(1)
 if ok:
  time.sleep(.7);key(27)
  shot("pause-original")
  key(40);key(13)
  shot("options-original")
  key(13);shot("audio-original")
  key(27);key(27)
  key(40);key(13)
  shot("main-confirm")
  key(38);key(13)
  time.sleep(1.5)
  shot("main-after-return")
 if p.poll() is None:u.PostMessageW(hwnd,0x10,0,0)
 try:p.wait(timeout=4)
 except subprocess.TimeoutExpired:p.kill();p.wait()
content=log.read_text(encoding="utf-8",errors="replace")[before:] if log.exists() else ""
print("STAGE_OK",ok,"EXIT",p.returncode,"LOG_TAIL",content[-700:],flush=True)
