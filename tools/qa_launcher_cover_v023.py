from pathlib import Path
import ctypes,subprocess,time
from ctypes.wintypes import RECT,POINT,DWORD,HWND,LPARAM,BOOL
from PIL import Image,ImageGrab,ImageChops,ImageStat
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.23-CAPA-LAUNCHER"
analysis=root/"native-port/cb/analysis"
pr=subprocess.Popen([str(pkg/"CrashMutantIsland.exe")],cwd=str(pkg))
u=ctypes.windll.user32
hwnd=0
WINFUNCTYPE=ctypes.WINFUNCTYPE
callbackType=WINFUNCTYPE(BOOL,HWND,LPARAM)
try:
 for _ in range(100):
  handles=[]
  @callbackType
  def cb(h,l):
   pid=DWORD()
   u.GetWindowThreadProcessId(h,ctypes.byref(pid))
   if pid.value==pr.pid and u.IsWindowVisible(h):handles.append(h)
   return True
  u.EnumWindows(cb,0)
  if handles:
   hwnd=handles[0];break
  if pr.poll() is not None:break
  time.sleep(.05)
 assert hwnd!=0,("launcher window not found",pr.poll())
 u.ShowWindow(hwnd,9)
 u.SetForegroundWindow(hwnd)
 time.sleep(.6)
 def capture():
  r=RECT();pt=POINT()
  u.GetClientRect(hwnd,ctypes.byref(r))
  u.ClientToScreen(hwnd,ctypes.byref(pt))
  im=ImageGrab.grab(bbox=(pt.x,pt.y,pt.x+r.right,pt.y+r.bottom)).convert("RGB")
  return im
 shot=capture()
 shot.save(analysis/"qa-v023-launcher-cover.png")
 cover=Image.open(pkg/"Crash cover.jpg").convert("RGB")
 w,h=shot.size
 target=cover.resize((w,round(cover.height*w/cover.width)),Image.Resampling.BICUBIC)
 y=min(target.height,h)
 diff=ImageStat.Stat(ImageChops.difference(shot.crop((0,0,w,y)),target.crop((0,0,w,y)))).mean
 print("WINDOW",shot.size,"EXPECTED_BANNER_HEIGHT",y,"COVER_DIFF_AVG_RGB",round(sum(diff)/3,2),flush=True)
 assert sum(diff)/3<20,"new embedded cover does not match source JPG"
 assert h>y+120,("launcher controls panel missing",h,y)
 print("PASS cover displayed full width at source aspect ratio; control panel remains below image",flush=True)
finally:
 if hwnd and pr.poll() is None:
  u.PostMessageW(hwnd,0x0010,0,0)
 try:pr.wait(timeout=5)
 except subprocess.TimeoutExpired:pr.kill();pr.wait()
 print("LAUNCHER_EXIT",pr.returncode,flush=True)
