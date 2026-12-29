import ctypes, subprocess, time
from ctypes import wintypes
from pathlib import Path
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
exe=root/"cb"/"port"/"build"/"Release"/"crash_mutant_island.exe"
jar=Path(r"D:\Projetos\Crash Bandicoot portkit\Crash Bandicoot - Mutant Island  352x416 - N80 .jar")
p=subprocess.Popen([str(exe),"--jar",str(jar),"--log",str(root/"cb"/"analysis"/"pc-key-qa.log")],cwd=str(root))
u=ctypes.windll.user32
hwnd=0
for _ in range(60):
    hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
    if hwnd: break
    time.sleep(.1)
print("PID",p.pid,"HWND",hwnd,flush=True)
if not hwnd:
    p.terminate();raise SystemExit(1)
time.sleep(6)
def key(vk):
    print("FOCUS",u.SetForegroundWindow(hwnd),flush=True)
    u.keybd_event(vk,0,0,0)
    time.sleep(0.08)
    u.keybd_event(vk,0,2,0)
    print("KEY SENT",hex(vk),flush=True)
key(0x71) # F2
time.sleep(1.0)
print("OPTIONS_TITLE_HANDLE",u.FindWindowW(None,"PC OPTIONS - Crash Bandicoot"),flush=True)
rect=wintypes.RECT()
u.GetWindowRect(hwnd,ctypes.byref(rect))
bounds=(rect.left,rect.top,rect.right,rect.bottom)
print("BOUNDS",bounds,flush=True)
try:
    img=ImageGrab.grab(bbox=bounds)
    img.save(str(root/"cb"/"analysis"/"pc-options-f2.png"))
    print("SHOT F2",img.size,flush=True)
except Exception as ex: print("SHOT ERROR",str(ex),flush=True)
key(0x09) # TAB page audio
time.sleep(.5)
try:
    ImageGrab.grab(bbox=bounds).save(str(root/"cb"/"analysis"/"pc-options-audio.png"))
    print("SHOT AUDIO",flush=True)
except Exception as ex: print("SHOT ERROR",str(ex),flush=True)
key(0x1b) # ESC
time.sleep(.2)
u.PostMessageW(hwnd,0x10,0,0)
try: p.wait(timeout=3);print("EXITED",p.returncode,flush=True)
except subprocess.TimeoutExpired: p.kill();p.wait();print("FORCED_TERMINATION",flush=True)
