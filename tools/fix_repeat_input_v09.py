"""Crash native v0.9: remove host-synthesized directional presses on action release,
and split the face button jump from analog/D-pad UP while retaining J2ME semantics.
"""
from pathlib import Path
base=Path(r"D:\Projetos\Crash Bandicoot portkit")
src=base/"kit/host/host_core.cpp"
game=base/"native-port/cb/port/engine/game_input.h"
identity=base/"native-port/cb/port/engine/game_host.h"
test=base/"kit/tests/host_input_test.cpp"
def patch(p,old,new):
    s=p.read_text(encoding="utf-8")
    if new in s: print("ALREADY",p.name);return
    n=s.count(old)
    if n!=1:raise RuntimeError(f"{p}: found {n}: {old[:120]!r}")
    backup=p.with_suffix(p.suffix+".before-repeat-v09")
    if not backup.exists():backup.write_text(s,encoding="utf-8")
    p.write_text(s.replace(old,new),encoding="utf-8")
    print("PATCHED",p.name)
patch(identity,
'#define GAME_OWN_TOUCH_CONTROLS 0',
'''#define GAME_OWN_TOUCH_CONTROLS 0

// Crash Canvas queues simultaneous key masks by itself. Host re-pressing a
// held direction after an action's keyUp creates an unwanted second keyDown.
#define GAME_REPRESS_HELD_DIRECTION_AFTER_ACTION 0''')
patch(src,
'''    if (!g_pressOrder.empty()) gameapi::keyPressed(g_pressOrder.back());
}''',
'''#if !defined(GAME_REPRESS_HELD_DIRECTION_AFTER_ACTION) || GAME_REPRESS_HELD_DIRECTION_AFTER_ACTION
    if (!g_pressOrder.empty()) gameapi::keyPressed(g_pressOrder.back());
#endif
}''')
patch(game,
'case ActConfirm: return ctx == 1 ? gameapi::KeyUp : gameapi::KeyFire;',
'''case ActConfirm: return ctx == 1 ? gameapi::Key2 : gameapi::KeyFire;
        // In gameplay, keypad 2 has the same game action mask as UP (-1),
        // but is a distinct held host key. A works even if the analog is tilted UP.''')
patch(test,
'check(events() == "+" + k(gameapi::KeyUp), "A jumps in gameplay");',
'check(events() == "+" + k(gameapi::Key2), "A jumps in gameplay as distinct keypad 2");')
patch(test,
'check(events() == "-" + k(gameapi::KeyUp), "A jump release");',
'check(events() == "-" + k(gameapi::Key2), "A jump release");')
patch(test,
'''    g_testInputContext = 1;
    // touch controls, landscape 1920 x 1080''',
'''    // Crash v0.9: held directions must not get fake presses when A/X is released.
    // A physically stays independent of analog-UP, even at diagonal stick angles.
    reset(); g_settings.tapHold = 0; g_testInputContext = 1;
    PadState held; held.buttons = PadRight; padUpdate(held);
    check(events() == "+" + R, "right held starts direction");
    held.buttons = PadRight | PadA; padUpdate(held);
    check(events() == "+" + k(gameapi::Key2), "A creates a distinct jump");
    held.buttons = PadRight; padUpdate(held);
    check(events() == "-" + k(gameapi::Key2), "A releases without fake direction press");
    held.buttons = PadRight | PadA; padUpdate(held);
    check(events() == "+" + k(gameapi::Key2), "A can repeat while right held");
    held.buttons = PadRight; padUpdate(held);
    check(events() == "-" + k(gameapi::Key2), "second jump release without fake direction");
    held.buttons = PadRight | PadX; padUpdate(held);
    check(events() == "+" + F, "X attacks while right held");
    held.buttons = PadRight; padUpdate(held);
    check(events() == "-" + F, "X releases without fake direction");
    held.buttons = PadRight | PadX; padUpdate(held);
    check(events() == "+" + F, "X repeats while right held");
    held.buttons = PadRight; padUpdate(held);
    check(events() == "-" + F, "second attack release");
    held.buttons = PadRight | PadA; held.lx = 0.8f; held.ly = 0.8f;
    padUpdate(held);
    const auto diagonal = events();
    check(diagonal.find("+" + k(gameapi::Key2)) != std::string::npos,
          "A jump still presses with analog tilted upward");
    held.buttons = 0; held.lx = held.ly = 0; padUpdate(held); events();
    padDisconnected(); events();
    g_testInputContext = 1;
    // touch controls, landscape 1920 x 1080''')
print("Crash repeat-input regression tests installed")
