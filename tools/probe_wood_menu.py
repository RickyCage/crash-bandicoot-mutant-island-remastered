from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\host\engine_check.cpp")
s=p.read_text(encoding="utf-8")
if "--wood-menu-at" in s:raise SystemExit("already")
bk=p.with_suffix(".cpp.before-wood-qa")
if not bk.exists():bk.write_text(s,encoding="utf-8")
s=s.replace("int ticks = 100, dumpTick = -1, callsTick = -1, probeGrabAt = -1, width = gameapi::kBaseWidth;",
'''int ticks = 100, dumpTick = -1, callsTick = -1, probeGrabAt = -1, width = gameapi::kBaseWidth, woodAt=-1, woodIndex=0;''')
s=s.replace('else if (a == "--probe-grab-at") probeGrabAt = std::atoi(next().c_str());',
'''else if (a == "--probe-grab-at") probeGrabAt = std::atoi(next().c_str());
        else if (a == "--wood-menu-at") { woodAt=std::atoi(next().c_str()); woodIndex=std::atoi(next().c_str()); }''')
s=s.replace('''        gameapi::tick();
        // Regression: execute the exact s.a(ap,int)''',
'''        if(t==woodAt) {
            std::fprintf(stderr,"WOOD BEFORE state=%d ay=%d\\n",j2me::v::g_i,j2me::v::ay_i);
            j2me::v::g_i=6;
            j2me::v::m_t_v_I(woodIndex);
        }
        gameapi::tick();
        if(t==woodAt+10)std::fprintf(stderr,"WOOD AFTER state=%d ay=%d\\n",j2me::v::g_i,j2me::v::ay_i);
        // Regression: execute the exact s.a(ap,int)''')
p.write_text(s,encoding="utf-8")
print("Added original-game menu probe to checker, only QA flag")
