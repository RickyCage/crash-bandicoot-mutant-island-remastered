import ctypes,subprocess,time
from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
r=root/"native-port"
analysis=r/"cb/analysis"
exe=r/"cb/port/build/Release/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
conf=analysis/"v010-qa-config.ini"
conf.write_text("[display]\nwidth=740\nfps=120\ninterpolation=1\nwindow_scale=1\n[audio]\nvolume=80\nmute=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
p=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(conf),"--save-dir",str(analysis/"v010-qa-saves"),"--no-focus-pause"],cwd=str(r))
u=ctypes.windll.user32
hwnd=0
for _ in range(45):
    hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
    if hwnd:break
    time.sleep(.1)
print("PID",p.pid,"HWND",hwnd,flush=True)
time.sleep(2.5)
if hwnd:u.PostMessageW(hwnd,0x10,0,0)
try:p.wait(timeout=3);print("EXIT",p.returncode,flush=True)
except subprocess.TimeoutExpired:p.kill();p.wait();print("KILLED",flush=True)
log=r/"cb/port/build/Release/Crash-Diagnostico-v0.10.txt"
print("LOG_FOUND",log.exists(),flush=True)
if log.exists():print("LOG_TAIL",log.read_text(encoding="utf-8",errors="replace")[-1250:],flush=True)
