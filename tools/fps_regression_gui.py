import ctypes,subprocess,time
from ctypes import wintypes
from pathlib import Path
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
analysis=root/"native-port/cb/analysis"
conf=analysis/"fps-persisted-regression.ini"
conf.write_text("[display]\nfps=240\ninterpolation=0\nwindow_scale=1\nshow_fps=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
exe=root/"native-port/cb/port/build/Release/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
p=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(conf),"--pc-options","--no-focus-pause"],cwd=str(root/"native-port"))
u=ctypes.windll.user32
hwnd=0
for _ in range(80):
    hwnd=u.FindWindowW(None,"PC OPTIONS - Crash Bandicoot")
    if hwnd:break
    time.sleep(.1)
print("OPTIONS_HWND",hwnd,flush=True)
if hwnd:
    time.sleep(1)
    rect=wintypes.RECT()
    u.GetWindowRect(hwnd,ctypes.byref(rect))
    bbox=(rect.left,rect.top,rect.right,rect.bottom)
    ImageGrab.grab(bbox=bbox).save(str(analysis/"fps-regression-on.png"))
    u.PostMessageW(hwnd,0x10,0,0)
try: p.wait(timeout=4);print("EXIT",p.returncode,flush=True)
except subprocess.TimeoutExpired: p.kill();p.wait();print("KILLED",flush=True)
