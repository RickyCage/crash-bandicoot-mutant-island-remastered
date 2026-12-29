from pathlib import Path
import ctypes,subprocess,time
from ctypes.wintypes import RECT
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.31-MENU-INICIAL-OPCOES"
cfg=pkg/"launcher.cfg"
original=cfg.read_bytes()
u=ctypes.windll.user32
def window(pid,title=None):
 out=[]
 CB=ctypes.WINFUNCTYPE(ctypes.c_bool,ctypes.c_void_p,ctypes.c_void_p)
 def cb(hwnd,param):
  p=ctypes.c_ulong(0);u.GetWindowThreadProcessId(hwnd,ctypes.byref(p))
  if p.value==pid and u.IsWindowVisible(hwnd):
   buf=ctypes.create_unicode_buffer(256);u.GetWindowTextW(hwnd,buf,256)
   if title is None or title in buf.value:out.append(hwnd)
  return True
 u.EnumWindows(CB(cb),0)
 return out[0] if out else 0
try:
 for name,bid in [("1x",1010),("2x",1011),("fullscreen",1012)]:
  lp=subprocess.Popen([str(pkg/"CrashMutantIsland.exe")],cwd=pkg)
  game=None
  childpid=None
  try:
   hwnd=0
   for i in range(100):
    hwnd=window(lp.pid)
    if hwnd:break
    time.sleep(.05)
   assert hwnd,(name,"launcher not visible")
   u.PostMessageW(hwnd,0x111,bid,0)
   time.sleep(.3)
   state=cfg.read_text(encoding="utf-8")
   expect="fullscreen=1" if name=="fullscreen" else "scale="+str(1 if name=="1x" else 2)
   assert expect in state,(name,"wrong launcher state",state)
   u.PostMessageW(hwnd,0x111,1002,0)
   for i in range(120):
    found=subprocess.run(["powershell","-NoProfile","-Command",f"(Get-CimInstance Win32_Process -Filter 'ParentProcessId={lp.pid}').ProcessId"],capture_output=True,text=True).stdout.strip()
    if found:
     childpid=int(found.splitlines()[0]); game=window(childpid,"Crash Bandicoot Mutant Island")
     if game: break
    time.sleep(.05)
   assert game,(name,"game not opened by launcher")
   r=RECT();u.GetWindowRect(game,ctypes.byref(r))
   w,h=r.right-r.left,r.bottom-r.top
   style=u.GetWindowLongW(game,-16)
   caption=bool(style&0x00C00000);maxed=bool(u.IsZoomed(game))
   if name=="1x":assert caption and not maxed and w<1000
   elif name=="2x":assert caption and maxed and w>=1100
   else:assert not caption and w>=1100
   print("LAUNCHER PASS",name,w,h,"caption",caption,"maximized",maxed,flush=True)
  finally:
   if game:u.PostMessageW(game,0x10,0,0)
   if childpid:
    subprocess.run(["taskkill","/PID",str(childpid),"/F"],capture_output=True)
   for i in range(90):
    if lp.poll() is not None:break
    time.sleep(.06)
   if lp.poll() is None:
    lp.terminate()
   try:lp.wait(timeout=5)
   except subprocess.TimeoutExpired:lp.kill();lp.wait()
 print("LAUNCHER END-TO-END PASS",flush=True)
finally:
 cfg.write_bytes(original)






