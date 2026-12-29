from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\host\host_win32.cpp")
s=p.read_text(encoding="utf-8")
bak=p.with_name(p.name+".before-fruit-diagnostic-v016")
if not bak.exists():bak.write_bytes(p.read_bytes())
needle="void hostAudioStart(const std::vector<std::uint8_t>& data, int kind, int loops, int, int channel) { g_music.start(data, kind, loops, channel); }"
assert s.count(needle)==1
s=s.replace(needle,r'''struct FruitPerfRecord {
    long long tick=0;
    double tickMs=0, audioMs=0;
    int wav=0, midi=0;
};
std::vector<FruitPerfRecord> g_fruitPerf;
long long g_fruitPerfCurrentTick=-1;
double g_fruitAudioMs=0;
int g_fruitWav=0, g_fruitMidi=0;
void hostAudioStart(const std::vector<std::uint8_t>& data, int kind, int loops, int, int channel) {
    const double begin=now();
    g_music.start(data,kind,loops,channel);
    const double duration=(now()-begin)*1000.0;
    g_fruitAudioMs+=duration;
    const bool wav=data.size()>=12 && std::memcmp(data.data(),"RIFF",4)==0;
    if(wav) ++g_fruitWav; else ++g_fruitMidi;
}''')
needle="            gameapi::tick();\n            g_diagGameState = gameapi::gameState();"
assert s.count(needle)==1
s=s.replace(needle,r'''            const double tickStart=now();
            gameapi::tick();
            const double tickMs=(now()-tickStart)*1000.0;
            if(g_fruitWav||g_fruitMidi||tickMs>15.0) {
                if(g_fruitPerf.size()<18000) g_fruitPerf.push_back({g_tickCount,tickMs,g_fruitAudioMs,g_fruitWav,g_fruitMidi});
            }
            g_fruitAudioMs=0;g_fruitWav=0;g_fruitMidi=0;
            g_diagGameState = gameapi::gameState();''')
needle='    diagRaw(g_quit ? L"GAME EXIT - window/host quit" : L"GAME EXIT - engine finished");'
assert s.count(needle)==1
s=s.replace(needle,r'''    if(!g_fruitPerf.empty()) {
        std::ofstream perfFile(narrow(exeDir()+L"\\fruit-perf-v016.csv"),std::ios::trunc);
        perfFile<<"tick,tick_ms,audio_ms,wav_count,midi_count\n";
        for(const auto& e:g_fruitPerf) perfFile<<e.tick<<","<<e.tickMs<<","<<e.audioMs<<","<<e.wav<<","<<e.midi<<"\n";
    }
'''+needle)
p.write_text(s,encoding="utf-8")
print("Temporary fruit-frame/audio timing probe installed (no active background service).")
