from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\host\engine_check.cpp")
s=p.read_text(encoding="utf-8")
if "--probe-grab-at" in s:print("already");raise SystemExit()
bk=p.with_suffix(".cpp.before-grab-probe-v012")
if not bk.exists(): bk.write_text(s,encoding="utf-8")
old="int ticks = 100, dumpTick = -1, callsTick = -1, width = gameapi::kBaseWidth;"
assert s.count(old)==1
s=s.replace(old,"int ticks = 100, dumpTick = -1, callsTick = -1, probeGrabAt = -1, width = gameapi::kBaseWidth;")
old='else if (a == "--probe-interface-i") probeInterfaceI = true;'
assert s.count(old)==1
s=s.replace(old,old+'\n        else if (a == "--probe-grab-at") probeGrabAt = std::atoi(next().c_str());')
old='''        gameapi::tick();
        if (t == callsTick && j2me::g_callTrace)'''
new='''        gameapi::tick();
        // Regression: execute the exact s.a(ap,int) call that threw when
        // ap was missing its interface i in the C++ model.
        if (t == probeGrabAt) {
            try {
                j2me::Ref<j2me::s> player = j2me::v::m_a_Ls_V();
                if (!player) {
                    std::fprintf(stderr, "FAIL: no Crash player available at probe tick\\n"); return 11;
                }
                j2me::Ref<j2me::ap> actor = j2me::ap::new_0();
                player->m_a_apI(actor, 0);
                std::printf("PASS: grabber ap invokes exact s.a(ap,int) without ClassCastException in stage %d\\n",gameapi::gameState());
                return 0;
            } catch (j2me::JavaThrow& e) {
                std::fprintf(stderr, "FAIL: grab threw Java exception: %s\\n",
                             j2me::jutf8(e.ex->toString()).c_str());
                return 12;
            }
        }
        if (t == callsTick && j2me::g_callTrace)'''
assert s.count(old)==1
s=s.replace(old,new)
p.write_text(s,encoding="utf-8")
print("probe exact s.a(ap,int) call installed")
