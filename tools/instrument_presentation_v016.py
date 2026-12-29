from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\host\host_win32.cpp")
s=p.read_text(encoding="utf-8")
needle="int g_fruitWav=0, g_fruitMidi=0;\n"
assert s.count(needle)==1
s=s.replace(needle,needle+'''struct FrameGapRecord {long long tick; double intervalMs, presentMs;};
std::vector<FrameGapRecord> g_frameGaps;
double g_previousPresentation=0;
long long g_presentFrames=0;
''')
needle='            HDC dc = GetDC(g_window);\n            present(dc);\n            ReleaseDC(g_window, dc);'
assert s.count(needle)==1
s=s.replace(needle,'''            const double beforePresent=now();
            HDC dc = GetDC(g_window);
            present(dc);
            ReleaseDC(g_window, dc);
            const double afterPresent=now();
            const double intervalMs=g_previousPresentation>0 ? (afterPresent-g_previousPresentation)*1000.0 : 0;
            const double presentMs=(afterPresent-beforePresent)*1000.0;
            ++g_presentFrames;
            if ((intervalMs>16.0 || presentMs>8.0 || (g_presentFrames%120)==0) && g_frameGaps.size()<18000)
                g_frameGaps.push_back({g_tickCount,intervalMs,presentMs});
            g_previousPresentation=afterPresent;''')
needle='    if(!g_fruitPerf.empty()) {\n'
assert s.count(needle)==1
s=s.replace(needle,'''    if(!g_frameGaps.empty()) {
        std::ofstream frameFile(narrow(exeDir()+L"\\\\frame-gaps-v016.csv"),std::ios::trunc);
        frameFile<<"tick,interval_ms,present_ms\\n";
        for(const auto& e:g_frameGaps)
            frameFile<<e.tick<<","<<e.intervalMs<<","<<e.presentMs<<"\\n";
    }
'''+needle)
p.write_text(s,encoding="utf-8")
print("Rendering interval probe added, writes CSV only at clean game exit.")
