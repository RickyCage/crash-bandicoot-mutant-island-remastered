from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
header=root/"native-port/cb/port/engine/crash_options_ui.h"
host=root/"kit/host/host_win32.cpp"
api=root/"kit/host/engine_api.h"
glue=root/"native-port/cb/port/engine/engine_glue.cpp"
def patch(file,old,new):
 s=file.read_text(encoding="utf-8")
 if new in s:print("ALREADY",file.name);return
 assert s.count(old)==1,(file.name,s.count(old),old)
 backup=file.with_suffix(file.suffix+".before-wood-v014")
 if not backup.exists():backup.write_text(s,encoding="utf-8")
 file.write_text(s.replace(old,new),encoding="utf-8")
 print("PATCHED",file.name)
patch(header,
"else{section=selection;page=selection;row=0;view=SettingPage;}",
"else{section=selection;const int pg[]={1,0,2,3,4};page=pg[selection];row=0;view=SettingPage;}")
patch(header,
'''            if(pg==0)return "Display";
            if(pg==1)return "Som";''',
'''            if(pg==0)return "Som";
            if(pg==1)return "Display";''')
patch(header,
'else title=name(page);',
'else title=page==1?"Som":page==0?"Display":name(page);')
patch(api,
'void shutdown();               // MIDlet.destroyApp: flush the save record',
'''void shutdown();               // MIDlet.destroyApp: flush the save record
void returnToMainMenu();        // execute the J2ME game's original main-menu transition''')
patch(glue,
'''void shutdown() {
    if (!g_started || g_quit || g_midlet == nullptr) return;''',
'''void returnToMainMenu() {
    if (g_started && v::g_i == 1) {
        v::aC(); // original Crash main-menu transition, not an injected screen
    }
}
void shutdown() {
    if (!g_started || g_quit || g_midlet == nullptr) return;''')
patch(host,
'''    loadXInput();
    timeBeginPeriod(1);''',
'''    loadXInput();
#if GAME_CRASH_INTEGRATED_OPTIONS
    g_crashMenu.loadOriginalArtwork(exeDir()); // original JAR-generated wood
#endif
    timeBeginPeriod(1);''')
patch(host,
'''        pollGamepad();
        if (g_pcOptions) pcShow();''',
'''        pollGamepad();
#if GAME_CRASH_INTEGRATED_OPTIONS
        if (g_crashMenu.consumeMainRequest()) {
            releaseAll();
            gameapi::returnToMainMenu();
        }
#endif
        if (g_pcOptions) pcShow();''')
print("v0.14 original wood menu and main-menu transition wired")
