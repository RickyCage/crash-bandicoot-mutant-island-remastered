from pathlib import Path
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
h=r/"kit/host/host_win32.cpp"
s=h.read_text(encoding="utf-8")
old='''extern CrashOptionsUi g_crashMenu;
void crashMenuPad'''
new='''extern CrashOptionsUi g_crashMenu;
extern unsigned g_crashPadBlock;
void crashMenuPad'''
assert s.count(old)==1
s=s.replace(old,new)
old='''    if (!g_pcOptions && gameapi::inGameplay() &&
        (pad.buttons & PadStart) && !(g_pcPadPrev & PadStart)) {'''
new='''    if (!g_pcOptions && gameapi::inGameplay() &&
        (pad.buttons & g_settings.pad[ActPause]) &&
        !(g_pcPadPrev & g_settings.pad[ActPause])) {'''
assert s.count(old)==1
s=s.replace(old,new)
old='''    if (g_pcOptions) pcGamepad(pad);
    else { g_pcPadPrev=pad.buttons; padUpdate(pad); }'''
new='''    if (g_pcOptions) pcGamepad(pad);
    else {
        g_pcPadPrev=pad.buttons;
#if GAME_CRASH_INTEGRATED_OPTIONS
        // An A/B/Start button still held from menu selection must NOT reach gameplay.
        g_crashPadBlock &= pad.buttons;
        PadState safe=pad;
        safe.buttons &= ~g_crashPadBlock;
        padUpdate(safe);
#else
        padUpdate(pad);
#endif
    }'''
assert s.count(old)==1
s=s.replace(old,new)
old='''CrashOptionsUi g_crashMenu;
#endif
int g_pcPage'''
new='''CrashOptionsUi g_crashMenu;
unsigned g_crashPadBlock=0;
#endif
int g_pcPage'''
assert s.count(old)==1
s=s.replace(old,new)
old='''    if(fresh&PadStart) { g_crashMenu.back(); if(!g_crashMenu.visible())releaseAll();return; }
    if(fresh&PadB) { g_crashMenu.back(); if(!g_crashMenu.visible())releaseAll();return; }'''
new='''    if(fresh&g_settings.pad[ActPause]) {
        g_crashMenu.back();
        if(!g_crashMenu.visible()) {g_crashPadBlock=b;releaseAll();}
        return;
    }
    if(fresh&PadB) {
        g_crashMenu.back();
        if(!g_crashMenu.visible()) {g_crashPadBlock=b;releaseAll();}
        return;
    }'''
assert s.count(old)==1
s=s.replace(old,new)
old='''    if(fresh&PadA)g_crashMenu.activate();
    if(!g_crashMenu.visible())releaseAll();'''
new='''    if(fresh&PadA)g_crashMenu.activate();
    if(!g_crashMenu.visible()) {g_crashPadBlock=b;releaseAll();}'''
assert s.count(old)==1
s=s.replace(old,new)
old='''            if(wp==VK_ESCAPE && gameapi::inGameplay() && !g_pcOptions) {
                releaseAll();g_crashMenu.openPause();return 0;
            }'''
new='''            const auto& pauseKeys=g_settings.keys[ActPause];
            if(gameapi::inGameplay() && !g_pcOptions &&
                std::find(pauseKeys.begin(),pauseKeys.end(),int(wp))!=pauseKeys.end()) {
                releaseAll();g_crashMenu.openPause();return 0;
            }'''
assert s.count(old)==1
s=s.replace(old,new)
h.write_text(s,encoding="utf-8")
print("Pause binding follows user remapping, and menu button press cannot leak into gameplay")
