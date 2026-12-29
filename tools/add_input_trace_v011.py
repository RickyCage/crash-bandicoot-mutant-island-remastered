from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\cb\port\engine\engine_glue.cpp")
s=p.read_text(encoding="utf-8")
if "DIAG: INPUT" in s: print("ALREADY INSTRUMENTED");raise SystemExit()
bk=p.with_suffix(".cpp.before-input-trace-v011")
if not bk.exists(): bk.write_text(s,encoding="utf-8")
old='''void keyPressed(int key) {
    if (g_started && sched::screenKey(key, true)) return;'''
new='''// Input trace includes J2ME keys and the current scheduler clock.
void keyPressed(int key) {
    hostLog("DIAG: INPUT + " + std::to_string(key) + " clock=" + std::to_string(sched::clock()) + " state=" + std::to_string(gameState()));
    if (g_started && sched::screenKey(key, true)) return;'''
assert s.count(old)==1
s=s.replace(old,new)
old='''void keyReleased(int key) {
    if (g_started && sched::screenKey(key, false)) return;'''
new='''void keyReleased(int key) {
    hostLog("DIAG: INPUT - " + std::to_string(key) + " clock=" + std::to_string(sched::clock()) + " state=" + std::to_string(gameState()));
    if (g_started && sched::screenKey(key, false)) return;'''
assert s.count(old)==1
s=s.replace(old,new)
p.write_text(s,encoding="utf-8")
print("Input trace installed for post-failure replay (no input behavior changes)")
