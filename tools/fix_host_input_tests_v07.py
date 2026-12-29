from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\tests\host_input_test.cpp")
s=p.read_text(encoding="utf-8")
if "Crash v0.7 remapping assertions" in s:
    print("already patched");raise SystemExit()
backup=p.with_suffix(".cpp.before-controls-v07")
if not backup.exists():backup.write_text(s,encoding="utf-8")
s=s.replace("int inputContext() { return 1; }","extern int g_testInputContext;\nint inputContext() { return g_testInputContext; }")
# Keep g_testInputContext global (not namespace-scope anonymous) for gameapi to resolve it.
s=s.replace("namespace gameapi {\nvoid configure", "int g_testInputContext = 1;\nnamespace gameapi {\nvoid configure")
s=s.replace("    keyDown(VK_SPACE);\n    keyUp(VK_SPACE);","    keyDown('J');\n    keyUp('J');",1)
s=s.replace("    keyDown(VK_SPACE);\n    afterTick();\n    afterTick();\n    keyUp(VK_SPACE);","    keyDown('J');\n    afterTick();\n    afterTick();\n    keyUp('J');",1)
mark="    // touch controls, landscape 1920 x 1080"
assert s.count(mark)==1
tests='''    // Crash v0.7 remapping assertions: menu A=confirm, in level A=jump and X=attack.
    reset(); g_settings.tapHold = 0; g_testInputContext = 0;
    check(gameKeyFor(ActPause, 0) == gameapi::KeySoftLeft, "Start/Esc uses left softkey");
    check((g_settings.pad[ActConfirm] & PadA) != 0, "pad A bound to confirm/jump");
    check((g_settings.pad[ActFire] & PadX) != 0, "pad X bound to attack");
    check((g_settings.pad[ActAlt] & PadRB) != 0, "pad RB bound to phone zero");
    pad = PadState(); pad.buttons = PadA; padUpdate(pad);
    check(events() == "+" + k(gameapi::KeyFire), "A confirms in menu");
    pad.buttons = 0; padUpdate(pad);
    check(events() == "-" + k(gameapi::KeyFire), "A menu release");
    pad.buttons = PadX; padUpdate(pad);
    check(events().empty(), "X does not confirm menu");
    pad.buttons = 0; padUpdate(pad); events();
    reset(); g_settings.tapHold = 0; g_testInputContext = 1;
    pad = PadState(); pad.buttons = PadA; padUpdate(pad);
    check(events() == "+" + k(gameapi::KeyUp), "A jumps in gameplay");
    pad.buttons = 0; padUpdate(pad);
    check(events() == "-" + k(gameapi::KeyUp), "A jump release");
    pad.buttons = PadX; padUpdate(pad);
    check(events() == "+" + k(gameapi::KeyFire), "X attacks in gameplay");
    pad.buttons = 0; padUpdate(pad);
    check(events() == "-" + k(gameapi::KeyFire), "X attack release");
    pad.buttons = PadRB; padUpdate(pad);
    check(events() == "+" + k(gameapi::Key0), "RB sends phone 0");
    pad.buttons = 0; padUpdate(pad); events();
    pad.buttons = PadStart; padUpdate(pad);
    check(events() == "+" + k(gameapi::KeySoftLeft), "Start sends phone left softkey");
    padDisconnected(); events();
    keyDown(VK_ESCAPE);
    check(events() == "+" + k(gameapi::KeySoftLeft), "Esc sends phone left softkey");
    keyUp(VK_ESCAPE); events();

    g_testInputContext = 1;
'''
s=s.replace(mark,tests+mark)
p.write_text(s,encoding="utf-8")
print("Updated local test fixture for Crash's new context-specific controls")
