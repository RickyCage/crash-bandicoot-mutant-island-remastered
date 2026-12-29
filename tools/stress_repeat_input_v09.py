from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\tests\host_input_test.cpp")
s=p.read_text(encoding="utf-8")
if "Crash v0.9 real tapHold stress" in s: print("already done");raise SystemExit()
mark="    g_testInputContext = 1;\n    // touch controls, landscape 1920 x 1080"
assert s.count(mark)==1
tests='''    // Crash v0.9 real tapHold stress: user setting tap_hold=1 and alternating
    // A/X taps without releasing the left direction. A short tap must still
    // produce one pair and never generate a fake left press.
    reset(); g_settings.tapHold = 1; g_testInputContext = 1;
    PadState stress; stress.buttons = PadLeft; padUpdate(stress);
    check(events() == "+" + L, "stress left held");
    for (int i=0;i<12;++i) {
        const bool jump=(i%2==0);
        const unsigned face=jump?PadA:PadX;
        const std::string code=jump?k(gameapi::Key2):F;
        stress.buttons=PadLeft|face; padUpdate(stress);
        check(events() == "+"+code, "stress new A/X press with held left");
        stress.buttons=PadLeft; padUpdate(stress);
        check(events().empty(), "stress tapHold holds short press until tick");
        afterTick();
        check(events() == "-"+code, "stress action released after 1 tick, no fake left");
    }
    stress.buttons=0;padUpdate(stress);
    check(events() == "-"+L, "stress left releases once at end");
    // Same-button rapid retaps within one tick are also distinct presses.
    reset();g_settings.tapHold=1; g_testInputContext=1;
    stress=PadState();stress.buttons=PadRight;padUpdate(stress);events();
    stress.buttons=PadRight|PadA;padUpdate(stress);
    check(events()=="+"+k(gameapi::Key2),"rapid A first press");
    stress.buttons=PadRight;padUpdate(stress);
    check(events().empty(),"rapid first tap delayed");
    stress.buttons=PadRight|PadA;padUpdate(stress);
    check(events()=="-"+k(gameapi::Key2)+" +"+k(gameapi::Key2),"rapid A makes release and new press");
    stress.buttons=PadRight;padUpdate(stress);afterTick();
    check(events()=="-"+k(gameapi::Key2),"rapid second A release");
    stress.buttons=0;padUpdate(stress);events();
'''
p.write_text(s.replace(mark,tests+mark),encoding="utf-8")
print("Added stress tests: 12 alternate taps on held LEFT, rapid double A on held RIGHT")
