from pathlib import Path
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
host=r/"kit/host/host_win32.cpp"
action=r/"native-port/cb/port/engine/game_input.h"
s=action.read_text(encoding="utf-8")
old='"KEY #", "CONFIRM",'
new='"KEY #", "JUMP / CONFIRM",'
assert s.count(old)==1
action.write_text(s.replace(old,new),encoding="utf-8")
s=host.read_text(encoding="utf-8")
old='''        int cap = g_settings.fps < 0 ? displayRefresh() : g_settings.fps == kNativeFps ? 0 : g_settings.fps;
        double frameTime = cap > 0 ? 1.0 / cap : 0.0;'''
new='''        int cap = g_settings.fps < 0 ? displayRefresh() : g_settings.fps == kNativeFps ? 0 : g_settings.fps;
#if GAME_CRASH_INTEGRATED_OPTIONS
        if (g_crashMenu.visible()) cap = 60; // menus redraw at monitor-friendly cadence, never 800 fps
#endif
        double frameTime = cap > 0 ? 1.0 / cap : 0.0;'''
assert s.count(old)==1
host.write_text(s.replace(old,new),encoding="utf-8")
print("Adjusted dual-function A button label and menu FPS cap")
