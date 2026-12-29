from pathlib import Path
import subprocess,ctypes,time
from ctypes.wintypes import RECT
from PIL import ImageGrab
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
pkg=root/"TESTE-Crash-Mutant-Island-v0.32-LAUNCHER-BILINGUE"
log=root/"native-port/cb/analysis"
exe=pkg/"CrashMutantIsland.exe"
cfg=pkg/"launcher.cfg"
user32=ctypes.windll.user32
CB=ctypes.WINFUNCTYPE(ctypes.c_bool,ctypes.c_void_p,ctypes.c_void_p)
def windows(pid):
 out=[]
 def cb(h,x):
  pp=ctypes.c_ulong();user32.GetWindowThreadProcessId(h,ctypes.byref(pp))
  if pp.value==pid and user32.IsWindowVisible(h):out.append(h)
  return True
 user32.EnumWindows(CB(cb),0)
 return out
def button(h,id):
 result=[]
 def cb(ch,x):
  if user32.GetDlgCtrlID(ch)==id:result.append(ch)
  return True
 user32.EnumChildWindows(h,CB(cb),0)
 assert len(result)==1,(id,result)
 return result[0]
def title(ch):
 b=ctypes.create_unicode_buffer(200)
 user32.GetWindowTextW(ch,b,200)
 return b.value
def capture(h,name):
 r=RECT();user32.GetWindowRect(h,ctypes.byref(r))
 image=ImageGrab.grab(bbox=(r.left,r.top,r.right,r.bottom)).convert("RGB")
 image.save(log/("qa-v032-launcher-"+name+".png"))
 return image
def run_one(name,first=False):
 p=subprocess.Popen([str(exe)],cwd=pkg)
 h=0
 try:
  for _ in range(160):
   ws=windows(p.pid)
   if ws:h=ws[0];break
   time.sleep(.04)
  assert h
  time.sleep(.6)
  if first:
   assert title(button(h,1002))=="Jogar",("auto should pt-BR",title(button(h,1002)))
   capture(h,"auto-pt")
   print("AUTO PT-BR PASS",flush=True)
  for index,code,label in [(2,"en","Play"),(1,"pt","Jogar"),(0,"auto","Jogar")]:
   ch=button(h,1020+index)
   user32.SendMessageW(ch,0x00F5,0,0) # BM_CLICK
   time.sleep(.35)
   b=title(button(h,1002))
   data=cfg.read_text(encoding="utf-8")
   assert b==label,(code,b)
   assert "language="+code in data,(code,data)
   capture(h,code)
   print("SELECT",code,"PLAY",b,"CFG_SAVED",flush=True)
  # Choose manual English and verify it survives application restart.
  user32.SendMessageW(button(h,1022),0x00F5,0,0)
  assert "language=en" in cfg.read_text(encoding="utf-8")
 finally:
  if h and p.poll() is None:user32.PostMessageW(h,0x10,0,0)
  p.wait(timeout=8)
  assert p.returncode==0,p.returncode
  print("LAUNCHER EXIT",p.returncode,flush=True)
run_one("first",True)
p=subprocess.Popen([str(exe)],cwd=pkg)
h=0
try:
 for _ in range(150):
  ws=windows(p.pid)
  if ws:h=ws[0];break
  time.sleep(.04)
 assert h
 assert title(button(h,1002))=="Play",title(button(h,1002))
 capture(h,"manual-english-persistent")
 print("PERSISTED ENGLISH ON RESTART PASS",flush=True)
 user32.SendMessageW(button(h,1020),0x00F5,0,0)
 assert "language=auto" in cfg.read_text(encoding="utf-8")
 print("RESTORED AUTO DEFAULT",flush=True)
finally:
 if h and p.poll() is None:user32.PostMessageW(h,0x10,0,0)
 p.wait(timeout=8)
print("ALL LAUNCHER I18N UI TESTS PASSED",flush=True)
