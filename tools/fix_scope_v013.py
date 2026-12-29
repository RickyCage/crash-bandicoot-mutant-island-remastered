from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\host\host_win32.cpp")
s=p.read_text(encoding="utf-8")
a="        case WM_KEYDOWN:\n#if GAME_CRASH_INTEGRATED_OPTIONS"
b='''            return 0;
        case WM_KEYUP:
#if GAME_CRASH_INTEGRATED_OPTIONS'''
assert s.count(a)==1
assert s.count(b)==1
s=s.replace(a,"        case WM_KEYDOWN: {\n#if GAME_CRASH_INTEGRATED_OPTIONS")
s=s.replace(b,'''            return 0;
        }
        case WM_KEYUP:
#if GAME_CRASH_INTEGRATED_OPTIONS''')
p.write_text(s,encoding="utf-8")
print("Scoped pauseKeys inside WM_KEYDOWN")
