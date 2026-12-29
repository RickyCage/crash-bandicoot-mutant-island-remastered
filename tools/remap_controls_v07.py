from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
inp=root/"native-port/cb/port/engine/game_input.h"
glue=root/"native-port/cb/port/engine/engine_glue.cpp"
host=root/"kit/host/host_win32.cpp"
def patch(path,old,new):
    s=path.read_text(encoding="utf-8")
    if new in s: print("ALREADY",str(path));return
    n=s.count(old)
    if n!=1: raise RuntimeError(f"{path.name} expected once, got {n}: {old!r}")
    bak=path.with_suffix(path.suffix+".before-controls-v07")
    if not bak.exists():bak.write_text(s,encoding="utf-8")
    path.write_text(s.replace(old,new),encoding="utf-8")
    print("PATCHED",str(path))
patch(inp,
'''    keys[ActFire] = {VK_SPACE, 'J', VK_CONTROL};
    keys[ActAlt] = {'K'};''',
'''    keys[ActFire] = {'J', VK_CONTROL}; // attack in gameplay
    keys[ActAlt] = {'K'};''')
patch(inp,
'''    keys[ActConfirm] = {VK_RETURN};''',
'''    keys[ActConfirm] = {VK_RETURN, VK_SPACE}; // Enter menu confirm, Space gameplay jump''')
patch(inp,
'''    pad[ActFire] = PadA | PadRT;
    pad[ActAlt] = PadX;
    pad[ActStar] = PadY;
    pad[ActPound] = PadB;
    pad[ActPause] = PadStart;''',
'''    pad[ActFire] = PadX | PadRT; // X = punch; keep existing RT as secondary attack
    pad[ActAlt] = PadRB;         // legacy phone key 0 moved from X to RB
    pad[ActStar] = PadY;
    pad[ActPound] = PadB;
    pad[ActConfirm] = PadA;     // A = select in menu, jump during gameplay
    pad[ActPause] = PadStart;''')
patch(inp,
'''    (void)ctx; // TODO: keys that mean something else in gameplay (ctx == 1) than in menus''',
'''    // ctx=0: game menu/dialogues; ctx=1: Crash is being controlled in a level.
    // The original J2ME game uses UP (key 2) to jump, FIRE (key 5) to attack.''')
patch(inp,
'''        case ActFire: return gameapi::KeyFire;''',
'''        case ActFire: return ctx == 1 ? gameapi::KeyFire : 0; // X attacks only during a level''')
patch(inp,
'''        case ActConfirm: return gameapi::KeyFire;
        case ActPause: return gameapi::KeySoftRight; // TODO: the game's pause softkey''',
'''        case ActConfirm: return ctx == 1 ? gameapi::KeyUp : gameapi::KeyFire;
        case ActPause: return gameapi::KeySoftLeft; // Pause is J2ME left softkey (-6)''')
patch(inp,
'Gamepad: A / RT fire, X 0, Y *, B #, Start pause, Back back',
'Gamepad: A confirm/jump, X/RT attack, RB 0, Y *, B #, Start pause')
patch(glue,
'''int gameState() { return g_started ? portState() : -1; } // port.json oracle.state (gen/game_port.h)
int levelIndex() { return -1; }
bool inGameplay() { return false; }
int inputContext() { return inGameplay() ? 1 : 0; }''',
'''int gameState() { return g_started ? v::g_i : -1; } // Crash's actual main state, from v.java
int levelIndex() { return -1; }
bool inGameplay() { return g_started && v::g_i == 1; } // 1 is active play; 7 is menu
int inputContext() { return inGameplay() ? 1 : 0; }''')
# Existing Windows user settings still contain old binding and override code defaults.
# Migrate only a known legacy mapping rather than reset unrelated user customizations.
patch(host,
'''    if (noFocusPause) g_settings.pauseUnfocused = false;
    // Migrate previous builds with 240 FPS selected but interpolation disabled.''',
'''    if (noFocusPause) g_settings.pauseUnfocused = false;
    // Crash v0.7 controller migration: legacy profiles bind A to FIRE and X to 0.
    // Keep all other customized display/audio/control settings untouched.
    if ((g_settings.pad[ActFire] & PadA) && (g_settings.pad[ActAlt] & PadX)
        && g_settings.pad[ActConfirm] == 0) {
        g_settings.pad[ActFire] = (g_settings.pad[ActFire] & ~PadA) | PadX;
        g_settings.pad[ActAlt] = PadRB;
        g_settings.pad[ActConfirm] = PadA;
    }
    // Previous pause mapping uses J2ME right softkey. The action now sends left.
    // Migrate keyboard Space from FIRE to CONFIRM/JUMP only for known old defaults.
    if (std::find(g_settings.keys[ActFire].begin(), g_settings.keys[ActFire].end(), VK_SPACE)
        != g_settings.keys[ActFire].end()) {
        auto& attackKeys = g_settings.keys[ActFire];
        attackKeys.erase(std::remove(attackKeys.begin(), attackKeys.end(), VK_SPACE), attackKeys.end());
        auto& jumpKeys = g_settings.keys[ActConfirm];
        if (std::find(jumpKeys.begin(), jumpKeys.end(), VK_SPACE) == jumpKeys.end())
            jumpKeys.push_back(VK_SPACE);
    }
    // Migrate previous builds with 240 FPS selected but interpolation disabled.''')
print("Crash remapping patch complete")
