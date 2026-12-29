import subprocess,time,ctypes,re
from pathlib import Path
from ctypes.wintypes import RECT
from PIL import ImageGrab
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
a=r/"native-port/cb/analysis"
exe=r/"native-port/cb/port/build/Release/crash_mutant_island.exe"
jar=r/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
cfg=a/"v013-rebind-qa.ini"
cfg.write_text("""[display]
width=740
fps=120
interpolation=1
window_scale=1
[audio]
volume=80
mute=0
[game]
pause_on_focus_loss=0
""",encoding="utf-8")
p=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--pc-options","--no-focus-pause"],cwd=str(a))
u=ctypes.windll.user32
hwnd=0
for _ in range(65):
 hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
 if hwnd:break
 time.sleep(.09)
print("HWND",hwnd,"PID",p.pid,flush=True)
def key(vk):
 u.PostMessageW(hwnd,0x100,vk,0);u.PostMessageW(hwnd,0x101,vk,0);time.sleep(.2)
def shot(filename):
 rr=RECT();u.GetWindowRect(hwnd,ctypes.byref(rr))
 ImageGrab.grab(bbox=(rr.left,rr.top,rr.right,rr.bottom)).save(str(a/filename))
if hwnd:
 time.sleep(.6)
 key(40);key(40);key(13) # KEYBOARD page
 shot("qa-v013-keyboard-before.png")
 key(13) # capture UP key
 shot("qa-v013-keyboard-capture.png")
 key(84) # T
 shot("qa-v013-keyboard-after.png")
 key(27);key(27) # sections -> close and save
 time.sleep(.4)
 u.PostMessageW(hwnd,0x10,0,0)
try:p.wait(timeout=3)
except subprocess.TimeoutExpired:p.kill();p.wait()
text=cfg.read_text(encoding="utf-8",errors="replace")
m=re.search(r"(?m)^up=(.*)$",text)
print("UP_SETTING",m.group(1) if m else "MISSING","EXIT",p.returncode,flush=True)
print("SAVED",bool(m and m.group(1).strip()=="T"),flush=True)
