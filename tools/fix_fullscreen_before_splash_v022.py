from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\host\host_win32.cpp")
s=p.read_text(encoding="utf-8")
bak=p.with_name(p.name+".before-fullscreen-splash-v022")
if not bak.exists():bak.write_bytes(p.read_bytes())
old="""    if(g_ghostSplashImage)g_ghostSplash=true;
    ShowWindow(g_window, show);
    if(g_ghostSplash) {"""
new="""    if(g_ghostSplashImage)g_ghostSplash=true;
    // Apply the launcher-selected display mode before the window becomes visible.
    // Otherwise Ghost Frame appears in windowed mode for 2.5 seconds and jumps
    // to fullscreen only after the splash, which is distracting.
    if (g_settings.fullscreen) {
        setFullscreen(true);
        // The placement captured while the window was hidden is used on F11
        // to restore windowed mode. It must be visibly restored, not SW_HIDE.
        g_placement.showCmd=SW_SHOWNORMAL;
    }
    ShowWindow(g_window, show);
    if(g_ghostSplash) {"""
assert s.count(old)==1,("anchor1",s.count(old))
s=s.replace(old,new)
old2="""    if (g_settings.fullscreen) setFullscreen(true);
    loadXInput();"""
new2="""    loadXInput();"""
assert s.count(old2)==1,("anchor2",s.count(old2))
s=s.replace(old2,new2)
p.write_text(s,encoding="utf-8")
print("v0.22 fullscreen happens before Ghost Frame visibility; F11 restore preserved")
