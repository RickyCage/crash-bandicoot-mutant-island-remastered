from pathlib import Path
import subprocess,time,ctypes
from ctypes.wintypes import RECT
from PIL import ImageGrab
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
a=r/"native-port/cb/analysis"
exe=r/"native-port/cb/port/build/Release/crash_mutant_island.exe"
jar=r/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
cfg=a/"v013-test-only-settings.ini"
# v0.12 settings are left completely untouched during QA.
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
p=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--pc-options","--no-focus-pause"],cwd=str(a))
u=ctypes.windll.user32
hwnd=0
for i in range(65):
 hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
 if hwnd:break
 time.sleep(.09)
print("WINDOW",hwnd,"PID",p.pid,flush=True)
def key(vk):
 u.PostMessageW(hwnd,0x100,vk,0)
 u.PostMessageW(hwnd,0x101,vk,0)
 time.sleep(.18)
def shot(name):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).save(str(a/("qa-v013-"+name+".png")))
if hwnd:
 time.sleep(1)
 shot("sections")
 key(13)
 shot("display")
 key(27)
 key(40)
 key(13)
 shot("audio")
 key(27)
 key(40)
 key(40)
 key(13)
 shot("keyboard")
 key(27)
 key(40)
 key(40)
 key(40)
 key(13)
 shot("gamepad")
 key(27);key(27)
 u.PostMessageW(hwnd,0x10,0,0)
try:p.wait(timeout=4);print("EXIT",p.returncode,flush=True)
except subprocess.TimeoutExpired:p.kill();p.wait();print("KILLED",flush=True)
print("CFG_EXISTS",cfg.exists(),"INI_BYTES",cfg.stat().st_size,flush=True)
