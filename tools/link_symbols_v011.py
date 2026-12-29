from pathlib import Path
import subprocess
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
b=root/"cb/port/build-dist"
a=root/"cb/analysis"
vs=Path(r"C:\Program Files (x86)\Microsoft Visual Studio\18\BuildTools\VC\Auxiliary\Build\vcvars64.bat")
objs=[
r"CMakeFiles\j2me_game.dir\D_\Projetos\Crash_Bandicoot_portkit\native-port\kit\host\host_win32.cpp.obj",
r"CMakeFiles\j2me_game.dir\D_\Projetos\Crash_Bandicoot_portkit\native-port\kit\host\win32_d3d11.cpp.obj",
r"CMakeFiles\j2me_game.dir\D_\Projetos\Crash_Bandicoot_portkit\native-port\kit\host\host_core.cpp.obj",
r"CMakeFiles\j2me_game.dir\D_\Projetos\Crash_Bandicoot_portkit\native-port\kit\runtime\host_midi.cpp.obj"]
exe=a/"v011-relocated-symbols.exe"
mp=a/"v011-relocated-symbols.map"
args=["link.exe","/nologo","/machine:x64","/INCREMENTAL:NO","/subsystem:windows",f"/MAP:{mp}",f"/OUT:{exe}",*objs,"j2me_engine.lib","user32.lib","gdi32.lib","shell32.lib","winmm.lib","comdlg32.lib","ole32.lib","d3d11.lib","dxgi.lib","kernel32.lib","user32.lib","gdi32.lib","winspool.lib","shell32.lib","ole32.lib","oleaut32.lib","uuid.lib","comdlg32.lib","advapi32.lib"]
batch=a/"relink-v011-with-map.bat"
lines=["@echo off",f'call "{vs}" >nul',' '.join('"'+x+'"' if " " in x else x for x in args)]
batch.write_text("\r\n".join(lines)+"\r\n",encoding="utf-8")
p=subprocess.run(["cmd","/d","/c",str(batch)],cwd=str(b),capture_output=True,text=True,timeout=90)
print("EXIT",p.returncode,"STDOUT",p.stdout[-1800:],"STDERR",p.stderr[-2500:],flush=True)
print("MAP",mp.exists(),"EXE",exe.exists(),flush=True)
if mp.exists():
 for line in mp.read_text(errors="replace").splitlines():
  if "throwJava" in line or "throwClassCast" in line:
   print("SYM",line[:230])
