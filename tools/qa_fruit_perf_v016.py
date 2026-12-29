from pathlib import Path
import subprocess,time,ctypes,shutil
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
p=root/"native-port"
a=p/"cb/analysis"
exe=root/"TESTE-Crash-Mutant-Island-v0.16-DIAGNOSTICO-FRUTAS/bin/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
cfg=a/"v016-fruit-qa.ini"
saves=a/"v016-fruit-qa-saves"
saves.mkdir(exist_ok=True)
shutil.copy2(a/"v014-test-saves/Crash08RMS",saves/"Crash08RMS")
cfg.write_text("[display]\nwidth=740\nfps=120\ninterpolation=1\nwindow_scale=1\nshow_fps=0\n[audio]\nvolume=80\nmute=0\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
perf=exe.parent/"fruit-perf-v016.csv"
if perf.exists():perf.unlink()
script=a/"enemy-walk-noattack.script"
proc=subprocess.Popen([str(exe),"--jar",str(jar),"--config",str(cfg),"--save-dir",str(saves),"--autoplay",str(script),"--no-focus-pause"],cwd=str(a))
u=ctypes.windll.user32
print("STARTED",proc.pid,flush=True)
try:
 for i in range(48):
  if proc.poll() is not None:break
  if i%10==0: print("SAMPLE",i,"alive",flush=True)
  time.sleep(1)
finally:
 if proc.poll() is None:
  hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
  if hwnd:u.PostMessageW(hwnd,0x0010,0,0)
 try:proc.wait(timeout=7)
 except subprocess.TimeoutExpired:proc.kill();proc.wait()
print("EXIT",proc.returncode,"PERF",perf.exists(),flush=True)
if perf.exists():
 import csv,statistics
 rows=list(csv.DictReader(perf.open()))
 nums=[(int(r["tick"]),float(r["tick_ms"]),float(r["audio_ms"]),int(r["wav_count"]),int(r["midi_count"])) for r in rows]
 print("ROWS",len(nums),"WAV_EVENTS",sum(x[3] for x in nums),"MIDI_EVENTS",sum(x[4] for x in nums),flush=True)
 print("TOP_TICK_MS",sorted(nums,key=lambda x:x[1],reverse=True)[:16],flush=True)
 print("TOP_AUDIO_MS",sorted(nums,key=lambda x:x[2],reverse=True)[:16],flush=True)

frame=exe.parent/"frame-gaps-v016.csv"
if frame.exists():
 import csv
 frames=list(csv.DictReader(frame.open()))
 gaps=[(int(x["tick"]),float(x["interval_ms"]),float(x["present_ms"])) for x in frames]
 print("GAPS",len(gaps),"MAX",sorted(gaps,key=lambda x:x[1],reverse=True)[:15],flush=True)

