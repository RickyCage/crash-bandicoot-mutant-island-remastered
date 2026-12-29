from pathlib import Path
import subprocess
r=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port");a=r/"cb/analysis"
base=(a/"frames/movement.script").read_text().splitlines()
lines=[x for x in base if int(x.split()[0])<1060]+["1070 + -4","3400 - -4"]
s=a/"enemy-walk-noattack.script";s.write_text("\n".join(lines)+"\n")
exe=r/"cb/port/build/Release/crash_mutant_island_check.exe"
args=[str(exe),"--data",str(r/"cb/extracted"),"--save-in",str(a/"user-save-readonly-copy.rms"),"--width","740","--ticks","3500","--script",str(s),"--trace",str(a/"enemy-walk.trace"),"--trace-throws","100"]
for t in (1150,1250,1350,1450,1550,1650,1750,1900,2100,2300,2600,2900,3300):
 args+=["--shot",str(t),str(a/f"enemy-walk-{t}.ppm")]
p=subprocess.run(args,capture_output=True,text=True,timeout=35)
print("EXIT",p.returncode,"STDERR",p.stderr[-6500:],"STDOUT",p.stdout[-2000:],flush=True)
tr=a/"enemy-walk.trace"
if tr.exists():
 s=tr.read_text().splitlines()
 print("TICKS",len(s),"END",s[-2:],"STATES",[(i,x.split()[-1]) for i,x in enumerate(s) if i==0 or x.split()[-1]!=s[i-1].split()[-1]][:70],flush=True)
