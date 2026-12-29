from pathlib import Path
from ctypes import windll,byref,c_ulong
from ctypes.wintypes import RECT
from PIL import ImageGrab
import subprocess,time
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
work=root/"native-port/cb/analysis"
cfg=work/"qa-v07-old-controls.ini"
cfg.write_text("""[display]
fps=120
interpolation=1
window_scale=1
[audio]
volume=80
[game]
pause_on_focus_loss=0
[gamepad]
fire=A,RT
alt=X
star=Y
pound=B
confirm=
pause=START
back=BACK
[keyboard]
fire=SPACE,J,CTRL
alt=K
confirm=ENTER
pause=ESC
""",encoding="utf-8")
exe=root/"native-port/cb/port/build/Release/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
p=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--pc-options","--no-focus-pause"],cwd=str(root/"native-port"))
u=windll.user32
hwnd=0
for _ in range(100):
    hwnd=u.FindWindowW(None,"PC OPTIONS - Crash Bandicoot")
    if hwnd:break
    time.sleep(.07)
print("HWND",hwnd,"PID",p.pid,flush=True)
def sendkey(vk):
    done=c_ulong()
    return u.SendMessageTimeoutW(hwnd,0x100,vk,0,0x2,2000,byref(done))
if hwnd:
    time.sleep(.7)
    for n in range(3):
        print("TAB",n,sendkey(9),flush=True)
        time.sleep(.25)
    rect=RECT()
    u.GetWindowRect(hwnd,byref(rect))
    bbox=(rect.left,rect.top,rect.right,rect.bottom)
    ImageGrab.grab(bbox=bbox).save(str(work/"qa-v07-gamepad.png"))
    for n in range(7):
        sendkey(40)
        time.sleep(.05)
    ImageGrab.grab(bbox=bbox).save(str(work/"qa-v07-gamepad-bottom.png"))
    sendkey(27)
    time.sleep(.25)
    u.PostMessageW(hwnd,0x10,0,0)
try: p.wait(timeout=4);print("EXIT",p.returncode,flush=True)
except subprocess.TimeoutExpired: p.kill();p.wait();print("FORCED_EXIT",flush=True)
print("CONFIG_RESULT:\n"+cfg.read_text(encoding="utf-8")[:900],flush=True)
