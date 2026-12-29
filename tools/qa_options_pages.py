import ctypes,subprocess,time
from ctypes import wintypes
from pathlib import Path
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
jar=Path(r"D:\Projetos\Crash Bandicoot portkit\Crash Bandicoot - Mutant Island  352x416 - N80 .jar")
exe=root/"cb"/"port"/"build"/"Release"/"crash_mutant_island.exe"
p=subprocess.Popen([str(exe),"--jar",str(jar),"--pc-options","--log",str(root/"cb"/"analysis"/"qa-pages.log")],cwd=str(root))
u=ctypes.windll.user32
hwnd=0
for _ in range(50):
    hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
    if hwnd: break
    time.sleep(.1)
print("PID",p.pid,"HWND",hwnd,flush=True)
if hwnd:
    time.sleep(2)
    r=wintypes.RECT()
    u.GetWindowRect(hwnd,ctypes.byref(r))
    bbox=(r.left,r.top,r.right,r.bottom)
    ImageGrab.grab(bbox=bbox).save(str(root/"cb"/"analysis"/"qa-display.png"))
    val=ctypes.c_ulong()
    for n,vk in (("AUDIO",9),("KEYBOARD",9),("GAMEPAD",9),("CONTROLS",9)):
        rv=u.SendMessageTimeoutW(hwnd,0x100,vk,0,0x2,2000,ctypes.byref(val))
        print("SEND",n,rv,flush=True)
        time.sleep(.35)
        ImageGrab.grab(bbox=bbox).save(str(root/"cb"/"analysis"/("qa-"+n.lower()+".png")))
    u.PostMessageW(hwnd,0x10,0,0)
try: p.wait(timeout=3);print("EXIT",p.returncode)
except subprocess.TimeoutExpired: p.kill();p.wait();print("FORCE_END")
