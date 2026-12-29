"""Crash-port-only fix for mutually-dependent FPS cap and frame interpolation.
Works only on the local j2me-port-kit copy; source JAR remains unchanged.
"""
from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
core=root/"kit/host/host_core.cpp"
win=root/"kit/host/host_win32.cpp"
def patch(path,old,new):
    s=path.read_text(encoding="utf-8")
    if new in s:
        print("ALREADY",path.name,old[:55]); return
    n=s.count(old)
    if n!=1: raise RuntimeError(f"{path}: match count {n} for {old[:100]!r}")
    s=s.replace(old,new)
    path.write_text(s,encoding="utf-8")
    print("PATCH",path.name,old[:55])

patch(core,
'const int kFpsDesktop[] = {-1, kNativeFps, 30, 60, 120, 144, 240, 0};',
'const int kFpsDesktop[] = {-1, kNativeFps, 60, 120, 144, 240, 0};')
patch(core,
'''            else s.fps = stepChoice(kFpsDesktop, static_cast<int>(std::size(kFpsDesktop)), s.fps, direction);
            break;
        case ESmooth: s.interpolation = !s.interpolation; reconfigure(); break;''',
'''            else s.fps = stepChoice(kFpsDesktop, static_cast<int>(std::size(kFpsDesktop)), s.fps, direction);
            // A non-native display target requires frame recording and interpolation.
            if (s.fps != kNativeFps && !s.interpolation) {
                s.interpolation = true;
                reconfigure();
            }
            break;
        case ESmooth:
            s.interpolation = !s.interpolation;
            // Explicit original motion must not silently advertise a higher FPS.
            if (!s.interpolation) s.fps = kNativeFps;
            reconfigure();
            break;''')
patch(win,
'''            g_settings.fps = kFpsPresets[(i + 1) % std::size(kFpsPresets)];
            overlay("Frame rate: " + describeFps());''',
'''            g_settings.fps = kFpsPresets[(i + 1) % std::size(kFpsPresets)];
            if (g_settings.fps != kNativeFps && !g_settings.interpolation) {
                g_settings.interpolation = true;
                reconfigure();
            }
            overlay("Frame rate: " + describeFps() + (g_settings.interpolation ? " (smooth motion ON)" : ""));''')
patch(win,
'''            g_settings.interpolation = !g_settings.interpolation;
            reconfigure();
            overlay(g_settings.interpolation ? "Interpolation on" : "Interpolation off (original motion)");''',
'''            g_settings.interpolation = !g_settings.interpolation;
            if (!g_settings.interpolation) g_settings.fps = kNativeFps;
            reconfigure();
            overlay(g_settings.interpolation ? "Smooth motion ON" : "Original motion ON - frame rate set to native");''')
patch(win,
'''    if (noFocusPause) g_settings.pauseUnfocused = false;

    if (!locateData(dataArg, jarArg)) return 1;''',
'''    if (noFocusPause) g_settings.pauseUnfocused = false;
    // Migrate previous builds with 240 FPS selected but interpolation disabled.
    if (g_settings.fps != kNativeFps && !g_settings.interpolation)
        g_settings.interpolation = true;

    if (!locateData(dataArg, jarArg)) return 1;''')
print("FPS & smooth-motion settings now stay coherent")
