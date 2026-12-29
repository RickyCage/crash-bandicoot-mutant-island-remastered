from pathlib import Path
import subprocess,ctypes,time,re,statistics
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
exe=root/"native-port/cb/port/build/Release/crash_mutant_island.exe"
jar=root/"Crash Bandicoot - Mutant Island  352x416 - N80 .jar"
analysis=root/"native-port/cb/analysis"
u=ctypes.windll.user32
for fps in ("native","120","unlimited"):
    log=analysis/("fps_qa_"+fps+".log")
    cfg=analysis/("fps_qa_"+fps+".ini")
    cfg.write_text("[display]\ninterpolation=1\nshow_fps=1\nwindow_scale=1\n[game]\npause_on_focus_loss=0\n",encoding="utf-8")
    args=[str(exe),"--jar",str(jar),"--fps",fps,"--config",str(cfg),"--log",str(log),"--no-focus-pause","--scale","1"]
    p=subprocess.Popen(args,cwd=str(root/"native-port"))
    hwnd=0
    for _ in range(50):
        hwnd=u.FindWindowW(None,"Crash Bandicoot Mutant Island")
        if hwnd:break
        time.sleep(.1)
    time.sleep(6)
    if hwnd:u.PostMessageW(hwnd,0x10,0,0)
    try:p.wait(timeout=4)
    except subprocess.TimeoutExpired:p.kill();p.wait()
    txt=log.read_text(encoding="utf-8",errors="replace") if log.exists() else ""
    rows=[(float(a),int(b)) for a,b in re.findall(r"QA_RENDER_FPS=([\d.]+),TICKS=(\d+)",txt)]
    print(fps,"pid",p.pid,"exit",p.returncode,"sample_count",len(rows),"last",rows[-6:],"avg_last",round(statistics.mean(a for a,b in rows[-6:]),1) if rows else 0,flush=True)
