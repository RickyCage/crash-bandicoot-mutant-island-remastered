from pathlib import Path
import subprocess, time
r=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
a=r/"cb/analysis"
base=(a/"frames/movement.script").read_text()
lines=[x for x in base.splitlines() if int(x.split()[0])<1060]
lines += ["1100 + -4"]
for t in range(1140,3000,55):
    lines.extend([f"{t} + 50",f"{t+3} - 50"])
for t in range(1180,3000,85):
    lines.extend([f"{t} + -5",f"{t+4} - -5"])
lines+=["3100 - -4"]
script=a/"enemy-probe-run-right.script"
script.write_text("\n".join(lines)+"\n")
exe=r/"cb/port/build/Release/crash_mutant_island_check.exe"
args=[str(exe),"--data",str(r/"cb/extracted"),"--save-in",str(a/"user-save-readonly-copy.rms"),"--width","740","--ticks","3200","--script",str(script),"--trace",str(a/"enemy-right.trace"),"--trace-throws","40"]
for t in (1100,1400,1650,1900,2150,2400,2650,2900,3150):
    args += ["--shot",str(t),str(a/f"enemy-right-{t}.ppm")]
p=subprocess.run(args,capture_output=True,text=True,timeout=35)
print("EXIT",p.returncode,flush=True)
print("STDOUT",p.stdout[-3600:],flush=True)
print("STDERR",p.stderr[-5500:],flush=True)
trace=(a/"enemy-right.trace")
if trace.exists():
    s=trace.read_text().splitlines()
    print("TICKS",len(s),"LAST",s[-3:],"STATE_CHANGES",[(i,x.split()[-1]) for i,x in enumerate(s) if i==0 or x.split()[-1]!=s[i-1].split()[-1]][:55],flush=True)
