from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
def patch(rel,old,new):
 p=root/rel
 s=p.read_text(encoding="utf-8")
 assert s.count(old)==1,(rel,"expected one",s.count(old))
 bak=p.with_name(p.name+".before-focus-v015")
 if not bak.exists(): bak.write_bytes(p.read_bytes())
 p.write_text(s.replace(old,new),encoding="utf-8")
patch("kit/host/engine_api.h",
 "bool inGameplay();\n",
 "bool inGameplay();\n// The Nokia-specific focus-loss prompt, distinct from the port's pause menu.\nbool originalFocusPaused();\n")
patch("cb/port/engine/engine_glue.cpp",
 "bool inGameplay() { return g_started && v::g_i == 1; } // 1 is active play; 7 is menu\n",
 "bool inGameplay() { return g_started && v::g_i == 1; } // 1 is active play; 7 is menu\nbool originalFocusPaused() { return g_started && (v::ag_i & 3) == 3; }\n")
patch("kit/host/host_win32.cpp",
 "    if (g_crashMenu.visible()) { crashMenuPad(pad); return; }\n",
 """    if (g_crashMenu.visible()) { crashMenuPad(pad); return; }
    // Original Nokia focus-loss screen accepts keypad 5, not FIRE (-5).
    // Deliver a one-shot keypad 5 for the user's remappable CONFIRM button,
    // and consume all other pad input until the prompt is dismissed.
    if (gameapi::originalFocusPaused()) {
        const unsigned buttons=pad.buttons;
        const unsigned fresh=buttons&~g_pcPadPrev;
        g_pcPadPrev=buttons;
        if (g_active && (fresh&g_settings.pad[ActConfirm])) {
            releaseAll();
            gameapi::keyPressed(gameapi::Key5);
            gameapi::keyReleased(gameapi::Key5);
            g_crashPadBlock=buttons; // No accidental jump on the held A button.
        }
        return;
    }
    if (!g_active && g_settings.pauseUnfocused) {
        g_pcPadPrev=pad.buttons;
        releaseAll();
        return;
    }
""")
patch("kit/host/host_win32.cpp",
 "        case WM_KEYDOWN: {\n#if GAME_CRASH_INTEGRATED_OPTIONS\n",
 """        case WM_KEYDOWN: {
#if GAME_CRASH_INTEGRATED_OPTIONS
            if (gameapi::originalFocusPaused() && !g_crashMenu.visible()) {
                if (g_active && !(lp & (1 << 30))) {
                    const auto& confirmKeys=g_settings.keys[ActConfirm];
                    const bool confirm=std::find(confirmKeys.begin(),confirmKeys.end(),int(wp))!=confirmKeys.end();
                    if (confirm && wp!='5' && wp!=VK_NUMPAD5) {
                        releaseAll();
                        gameapi::keyPressed(gameapi::Key5);
                        gameapi::keyReleased(gameapi::Key5);
                        return 0; // Never jump as a side effect of resuming.
                    }
                    // Original physical 5 continues to work.
                    if (wp=='5' || wp==VK_NUMPAD5) {
                        releaseAll();
                        gameapi::keyPressed(gameapi::Key5);
                        gameapi::keyReleased(gameapi::Key5);
                    }
                }
                return 0;
            }
""")
print("Focus resume v0.15 source patch applied; source backups retained.")
