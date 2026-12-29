from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
host=root/"cb/port/engine/game_host.h"
glue=root/"cb/port/engine/engine_glue.cpp"
def patch(p,old,new):
    s=p.read_text(encoding="utf-8")
    if new in s: print("ALREADY",p);return
    assert s.count(old)==1,(str(p),s.count(old))
    backup=p.with_suffix(p.suffix+".before-mods-v08")
    if not backup.exists():backup.write_text(s,encoding="utf-8")
    p.write_text(s.replace(old,new),encoding="utf-8")
    print("PATCHED",p)
patch(host,'constexpr int kStartWidth = 352;', 'constexpr int kStartWidth = 740;')
patch(glue,
'int hostCanvasWidth() { return gameapi::kBaseWidth; }',
'int hostCanvasWidth() { return g_options.screenWidth > 0 ? g_options.screenWidth : gameapi::kBaseWidth; } // expose native 16:9 canvas to Java')
patch(glue,
'    // TODO (widescreen): pass options.screenWidth to the port patches (tools/port_java/PortConfig).',
'    // Widescreen: the native Canvas.getWidth() reads g_options.screenWidth via hostCanvasWidth().')
