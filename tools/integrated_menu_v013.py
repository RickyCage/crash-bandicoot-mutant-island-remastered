from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
host=root/"kit/host/host_win32.cpp"
game=root/"native-port/cb/port/engine/game_host.h"
def patch(p,old,new):
 s=p.read_text(encoding="utf-8")
 if new in s: print("ALREADY",p);return
 n=s.count(old)
 if n!=1:raise RuntimeError(f"Patch {p.name}: found {n} copies: {old[:90]!r}")
 bak=p.with_suffix(p.suffix+".before-menu-v013")
 if not bak.exists():bak.write_text(s,encoding="utf-8")
 p.write_text(s.replace(old,new),encoding="utf-8")
 print("PATCHED",p.name)
patch(game,"#define GAME_OWN_TOUCH_CONTROLS 0",
"#define GAME_OWN_TOUCH_CONTROLS 0\n#define GAME_CRASH_INTEGRATED_OPTIONS 1")
patch(host,'#include <vector>\n',
'''#include <vector>
#if GAME_CRASH_INTEGRATED_OPTIONS
#include "crash_options_ui.h"
#endif
''')
patch(host,
'''extern bool g_pcOptions;
extern unsigned g_pcPadPrev;
void pcGamepad(const j2mehost::PadState& pad);''',
'''extern bool g_pcOptions;
extern unsigned g_pcPadPrev;
#if GAME_CRASH_INTEGRATED_OPTIONS
extern CrashOptionsUi g_crashMenu;
void crashMenuPad(const j2mehost::PadState& pad);
void crashMenuKey(int vk);
#endif
void pcGamepad(const j2mehost::PadState& pad);''')
patch(host,
'''    if (g_pcOptions) pcGamepad(pad);
    else { g_pcPadPrev=pad.buttons; padUpdate(pad); }''',
'''#if GAME_CRASH_INTEGRATED_OPTIONS
    if (g_crashMenu.visible()) { crashMenuPad(pad); return; }
    if (!g_pcOptions && gameapi::inGameplay() &&
        (pad.buttons & PadStart) && !(g_pcPadPrev & PadStart)) {
        g_pcPadPrev=pad.buttons;
        releaseAll();
        g_crashMenu.openPause();
        return;
    }
#endif
    if (g_pcOptions) pcGamepad(pad);
    else { g_pcPadPrev=pad.buttons; padUpdate(pad); }''')
patch(host,
'''bool g_pcOptions = false;
int g_pcPage = 0;''',
'''bool g_pcOptions = false;
#if GAME_CRASH_INTEGRATED_OPTIONS
CrashOptionsUi g_crashMenu;
#endif
int g_pcPage = 0;''')
menu_functions=r'''#if GAME_CRASH_INTEGRATED_OPTIONS
void crashMenuKey(int vk) {
    if(!g_crashMenu.visible())return;
    if(j2mehost::capturing()) {
        j2mehost::keyDown(vk);
        g_crashMenu.captureWaitRelease=false;
        return;
    }
    switch(vk) {
        case VK_ESCAPE: case VK_BACK: g_crashMenu.back();break;
        case VK_F2: g_crashMenu.back();break;
        case VK_UP: case 'W': g_crashMenu.move(-1);break;
        case VK_DOWN: case 'S': g_crashMenu.move(1);break;
        case VK_LEFT: case 'A': g_crashMenu.change(-1);break;
        case VK_RIGHT: case 'D': g_crashMenu.change(1);break;
        case VK_RETURN: case VK_SPACE: g_crashMenu.activate();break;
        case VK_TAB:
            if(g_crashMenu.view==CrashOptionsUi::SettingPage) {
                g_crashMenu.view=CrashOptionsUi::Sections;
                g_crashMenu.selection=(g_crashMenu.section+1)%j2mehost::pageCount();
                g_crashMenu.activate();
            }
            break;
        default:break;
    }
    if(!g_crashMenu.visible()) releaseAll();
}
void crashMenuPad(const j2mehost::PadState& pad) {
    const unsigned b=pad.buttons;
    const bool up=(b&PadUp)||pad.ly>0.65f;
    const bool down=(b&PadDown)||pad.ly<-0.65f;
    const bool left=(b&PadLeft)||pad.lx<-0.65f;
    const bool right=(b&PadRight)||pad.lx>0.65f;
    const bool newUp=up&&!g_crashMenu.lastPadUp, newDown=down&&!g_crashMenu.lastPadDown;
    const bool newLeft=left&&!g_crashMenu.lastPadLeft,newRight=right&&!g_crashMenu.lastPadRight;
    g_crashMenu.lastPadUp=up;g_crashMenu.lastPadDown=down;
    g_crashMenu.lastPadLeft=left;g_crashMenu.lastPadRight=right;
    const unsigned fresh=b&~g_pcPadPrev;
    g_pcPadPrev=b;
    if(j2mehost::capturing()) {
        const unsigned faceMask=PadA|PadB|PadX|PadY|PadLB|PadRB|PadStart|PadBack|PadLS|PadRS|PadLT|PadRT;
        if(g_crashMenu.captureWaitRelease) {
            if(!(b&faceMask))g_crashMenu.captureWaitRelease=false;
            return;
        }
        padUpdate(pad);
        return;
    }
    if(fresh&PadStart) { g_crashMenu.back(); if(!g_crashMenu.visible())releaseAll();return; }
    if(fresh&PadB) { g_crashMenu.back(); if(!g_crashMenu.visible())releaseAll();return; }
    if(newUp)g_crashMenu.move(-1);
    if(newDown)g_crashMenu.move(1);
    if(g_crashMenu.view==CrashOptionsUi::SettingPage) {
        if(newLeft)g_crashMenu.change(-1);
        if(newRight)g_crashMenu.change(1);
        if(fresh&PadLB)g_crashMenu.back();
    } else if(g_crashMenu.view==CrashOptionsUi::Sections) {
        if(fresh&PadRB)g_crashMenu.move(1);
        if(fresh&PadLB)g_crashMenu.move(-1);
    }
    if(fresh&PadA)g_crashMenu.activate();
    if(!g_crashMenu.visible())releaseAll();
}
#endif

'''
patch(host,'int displayRefresh() {\n    DEVMODEW',menu_functions+'int displayRefresh() {\n    DEVMODEW')
patch(host,
'''    gameapi::Frame f = gameapi::frame();
    if (f.pixels && f.width > 0) {''',
'''    gameapi::Frame f = gameapi::frame();
#if GAME_CRASH_INTEGRATED_OPTIONS
    if (g_crashMenu.visible()) g_crashMenu.render(f);
#endif
    if (f.pixels && f.width > 0) {''')
patch(host,
'''        case VK_F2: pcToggle(); break;''',
'''        case VK_F2:
#if GAME_CRASH_INTEGRATED_OPTIONS
            if(g_crashMenu.visible())g_crashMenu.back();
            else {g_crashMenu.openOptions(gameapi::inGameplay());releaseAll();}
#else
            pcToggle();
#endif
            break;''')
patch(host,
'''        case WM_KEYDOWN:
            if (g_pcOptions) {''',
'''        case WM_KEYDOWN:
#if GAME_CRASH_INTEGRATED_OPTIONS
            if (g_crashMenu.visible()) {
                if(!(lp & (1 << 30))) crashMenuKey(static_cast<int>(wp));
                return 0;
            }
            if(wp==VK_ESCAPE && gameapi::inGameplay() && !g_pcOptions) {
                releaseAll();g_crashMenu.openPause();return 0;
            }
#endif
            if (g_pcOptions) {''')
patch(host,
'''        case WM_KEYUP:
            if (g_pcOptions) return 0;''',
'''        case WM_KEYUP:
#if GAME_CRASH_INTEGRATED_OPTIONS
            if (g_crashMenu.visible()) return 0;
#endif
            if (g_pcOptions) return 0;''')
patch(host,
'''    if (openPcOptions) pcToggle();''',
'''    if (openPcOptions) {
#if GAME_CRASH_INTEGRATED_OPTIONS
        g_crashMenu.openOptions(gameapi::inGameplay());
        releaseAll();
#else
        pcToggle();
#endif
    }''')
patch(host,
'''        if (g_active && !g_pcOptions) accumulator += dt;''',
'''#if GAME_CRASH_INTEGRATED_OPTIONS
        if (g_active && !g_pcOptions && !g_crashMenu.visible()) accumulator += dt;
#else
        if (g_active && !g_pcOptions) accumulator += dt;
#endif''')
patch(host,
'''        bool draw = freshTick || g_pcOptions;
        if (interpolate && !g_pcOptions) draw = gameapi::renderInterpolated(std::clamp(accumulator / kTick, 0.0, 1.0)) || freshTick;''',
'''        bool draw = freshTick || g_pcOptions;
#if GAME_CRASH_INTEGRATED_OPTIONS
        draw = draw || g_crashMenu.visible();
        if (interpolate && !g_pcOptions && !g_crashMenu.visible())
#else
        if (interpolate && !g_pcOptions)
#endif
            draw = gameapi::renderInterpolated(std::clamp(accumulator / kTick, 0.0, 1.0)) || freshTick;''')
print("Crash integrated game options installed; old v0.12 retained in separate dist.")
