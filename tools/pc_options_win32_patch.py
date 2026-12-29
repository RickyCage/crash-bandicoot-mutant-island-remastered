"""Crash-specific Win32 PC OPTIONS overlay. Safe to rerun.
Uses the portkit's real hostSettingName/Value/Change and binding capture.
This belongs to the Crash kit copy only.
"""
from pathlib import Path
host=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\host\host_win32.cpp")
s=host.read_text(encoding="utf-8")
mark="// Crash port: native PC OPTIONS overlay (F2)"
if mark in s:
    print("Already patched",host)
    raise SystemExit(0)
backup=host.with_suffix(".cpp.before-pc-options")
if not backup.exists(): backup.write_text(s,encoding="utf-8")
def change(old,new):
    global s
    count=s.count(old)
    if count!=1: raise RuntimeError(f"expected 1 match, got {count}: {old[:130]!r}")
    s=s.replace(old,new)
change("bool g_mouseDown = false;", """bool g_mouseDown = false;
""" + mark + """
bool g_pcOptions = false;
int g_pcPage = 0;
int g_pcRow = 0;
unsigned g_pcPadPrev = 0;

void pcShow() {
    if (!g_pcOptions) return;
    const int count = j2me::hostSettingCount(g_pcPage);
    if (count <= 0) g_pcRow = 0;
    else g_pcRow = std::clamp(g_pcRow, 0, count-1);
    std::string text = "PC OPTIONS   " + j2mehost::pageName(g_pcPage)
         + "  (" + std::to_string(g_pcPage+1) + "/" + std::to_string(j2mehost::pageCount()) + ")\\\n"
         + "TAB: next page   PGUP: previous   F2/ESC: back\\\n"
         + "UP/DOWN: choose   LEFT/RIGHT: adjust   ENTER: change\\\n";
    int first=std::clamp(g_pcRow-4,0,std::max(0,count-8));
    for(int i=first;i<std::min(count,first+8);++i) {
        text += (i==g_pcRow ? "> " : "  ");
        text += j2me::hostSettingName(g_pcPage,i);
        std::string value=j2me::hostSettingValue(g_pcPage,i);
        if(!value.empty()) text += ": " + value;
        text += "\\\n";
    }
    if (j2mehost::capturing()) text += "PRESS KEY OR BUTTON TO REBIND (ESC cancels)\\\n";
    else text += "Settings are saved when this menu closes.\\\n";
    overlay(text, 3600.0);
}
void pcClose() {
    if(!g_pcOptions) return;
    g_pcOptions=false;
    j2me::hostSettingsClosed();
    j2mehost::releaseAll();
    overlay("PC OPTIONS saved. F2 to reopen.", 2.5);
}
void pcToggle() {
    if(g_pcOptions) { pcClose(); return; }
    g_pcOptions=true;
    g_pcPage=0; g_pcRow=0; g_pcPadPrev=0;
    j2mehost::releaseAll();
    pcShow();
}
void pcKey(int vk) {
    if (!g_pcOptions) return;
    if(j2mehost::capturing()) {
        j2mehost::keyDown(vk);
        pcShow();
        return;
    }
    int delta=0;
    switch(vk) {
    case VK_ESCAPE: case VK_F2: pcClose(); return;
    case VK_TAB: case VK_NEXT:
        g_pcPage=(g_pcPage+1)%j2mehost::pageCount();g_pcRow=0;break;
    case VK_PRIOR:
        g_pcPage=(g_pcPage+j2mehost::pageCount()-1)%j2mehost::pageCount();g_pcRow=0;break;
    case VK_UP: --g_pcRow;break;
    case VK_DOWN: ++g_pcRow;break;
    case VK_LEFT: delta=-1; break;
    case VK_RIGHT: delta=1;break;
    case VK_RETURN: case VK_SPACE: delta=2;break;
    default: return;
    }
    if(delta) j2me::hostSettingChange(g_pcPage,g_pcRow,delta==2?0:delta);
    pcShow();
}
void pcGamepad(const j2mehost::PadState& pad) {
    const unsigned b=pad.buttons;
    const unsigned fresh=b&~g_pcPadPrev;
    g_pcPadPrev=b;
    if(j2mehost::capturing()) {
        j2mehost::padUpdate(pad);
        pcShow();
        return;
    }
    if(fresh&j2mehost::PadStart) { pcClose(); return; }
    if(fresh&j2mehost::PadB) { pcClose(); return; }
    if(fresh&j2mehost::PadUp) --g_pcRow;
    if(fresh&j2mehost::PadDown) ++g_pcRow;
    if(fresh&j2mehost::PadLB) { g_pcPage=(g_pcPage+j2mehost::pageCount()-1)%j2mehost::pageCount();g_pcRow=0; }
    if(fresh&j2mehost::PadRB) { g_pcPage=(g_pcPage+1)%j2mehost::pageCount();g_pcRow=0; }
    if(fresh&j2mehost::PadLeft) j2me::hostSettingChange(g_pcPage,g_pcRow,-1);
    if(fresh&j2mehost::PadRight) j2me::hostSettingChange(g_pcPage,g_pcRow,1);
    if(fresh&j2mehost::PadA) j2me::hostSettingChange(g_pcPage,g_pcRow,0);
    if(fresh) pcShow();
}
""")
change("    padUpdate(pad);\n}", "    if (g_pcOptions) pcGamepad(pad);\n    else { g_pcPadPrev=pad.buttons; padUpdate(pad); }\n}")
change("PC settings menu is not available in this test build. Use the shortcuts below; F6 toggles music mute.",
       "PC OPTIONS: press F2 anytime to configure display, audio and controls.")
change("Shortcuts: F1 help  F8 width  F9 frame rate  F10 smooth motion  F11 fullscreen  F6 mute  F3 fps",
       "Shortcuts: F1 help  F2 PC OPTIONS  F5 save  F8 width  F9 fps  F10 smooth  F11 fullscreen  F6 mute")
change("        case VK_F1: helpOverlay(); break;", "        case VK_F1: helpOverlay(); break;\n        case VK_F2: pcToggle(); break;")
change("""        case WM_KEYDOWN:
            if (gameapi::textEntryActive()""", """        case WM_KEYDOWN:
            if (g_pcOptions) {
                if (!(lp & (1 << 30))) pcKey(static_cast<int>(wp));
                return 0;
            }
            if (gameapi::textEntryActive()""")
change("""        case WM_KEYUP:
            keyUp(static_cast<int>(wp));""", """        case WM_KEYUP:
            if (g_pcOptions) return 0;
            keyUp(static_cast<int>(wp));""")
change("if (g_active) accumulator += dt;", "if (g_active && !g_pcOptions) accumulator += dt;")
change("bool draw = freshTick;", "bool draw = freshTick || g_pcOptions;")
# GDI/D3D overlay is already used for F1 and displays g_pcOptions pages.
host.write_text(s,encoding="utf-8")
print("PC OPTIONS host overlay installed with backup:",backup)
