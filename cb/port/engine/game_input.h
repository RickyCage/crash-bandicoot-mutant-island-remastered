// Crash Bandicoot Mutant Island's controls for the kit's hosts (kit/host/host_core.h includes this inside namespace
// j2mehost, after host_keys.h's VK_* keys and Pad* buttons): the actions (the four directions first,
// and ActPause, the one action Esc may be rebound to), their settings names and menu labels, default
// bindings, the phone key each sends, and the F1 help text. Windows and Android share all of it.
//
// TODO: name the actions after what the game does with each key (see kit/docs/PLAYBOOK.md, controls).
//
// Touch (Android): without GAME_TOUCH_BUTTONS the host shows a d-pad, up to four buttons for the
// bindable actions that send different keys in play, both softkeys, a phone keypad and a pause
// button (ActPause). To choose the buttons, their labels and places (x, y: landscape screen 0..1;
// px, py: the portrait area below the picture; size: 1 = the default button):
//   #define GAME_TOUCH_BUTTONS
//   constexpr TouchButtonDef kTouchButtons[] = {{ActFire, "FIRE", 0.90f, 0.78f, 0.84f, 0.60f, 1.3f}, ...};
//   #define GAME_TOUCH_SOFT_LEFT "MENU"   // the softkeys' labels
//   #define GAME_TOUCH_SOFT_RIGHT "PAUSE"
#pragma once

enum Action { ActUp, ActDown, ActLeft, ActRight, ActFire, ActAlt, ActStar, ActPound, ActConfirm, ActPause, ActBack, ActSoftLeft, ActCount };
constexpr int kFirstButtonAction = ActFire; // gamepad-bindable actions start here (the d-pad and stick always steer)
const char* const kActionNames[ActCount] = {"up", "down", "left", "right", "fire", "alt", "star", "pound", "confirm", "pause", "back", "left_softkey"};
const char* const kActionLabels[ActCount] = {"UP", "DOWN", "LEFT", "RIGHT", "ATTACK", "KEY 0", "KEY *", "KEY #", "JUMP / CONFIRM",
                                             "PAUSE", "BACK", "LEFT SOFTKEY"};

inline void gameDefaultBindings(std::vector<int> (&keys)[ActCount], unsigned (&pad)[ActCount]) {
    keys[ActUp] = {VK_UP, 'W'};
    keys[ActDown] = {VK_DOWN, 'S'};
    keys[ActLeft] = {VK_LEFT, 'A'};
    keys[ActRight] = {VK_RIGHT, 'D'};
    keys[ActFire] = {'J', VK_CONTROL}; // attack in gameplay
    keys[ActAlt] = {'K'};
    keys[ActStar] = {'Q'};
    keys[ActPound] = {'E'};
    keys[ActConfirm] = {VK_RETURN, VK_SPACE}; // Enter menu confirm, Space gameplay jump
    keys[ActPause] = {VK_ESCAPE};
    keys[ActBack] = {VK_BACK};
    keys[ActSoftLeft] = {VK_TAB};
    pad[ActFire] = PadX | PadRT; // X = punch; keep existing RT as secondary attack
    pad[ActAlt] = PadRB;         // legacy phone key 0 moved from X to RB
    pad[ActStar] = PadY;
    pad[ActPound] = PadB;
    pad[ActConfirm] = PadA;     // A = select in menu, jump during gameplay
    pad[ActPause] = PadStart;
    pad[ActBack] = PadBack;
}

// Desktop action -> phone key, depending on what the game is showing (ctx = gameapi::inputContext():
// 0 menus, 1 gameplay; engine_glue.cpp decides).
inline int gameKeyFor(Action a, int ctx) {
    // ctx=0: game menu/dialogues; ctx=1: Crash is being controlled in a level.
    // The original J2ME game uses UP (key 2) to jump, FIRE (key 5) to attack.
    switch (a) {
        case ActUp: return gameapi::KeyUp;
        case ActDown: return gameapi::KeyDown;
        case ActLeft: return gameapi::KeyLeft;
        case ActRight: return gameapi::KeyRight;
        case ActFire: return ctx == 1 ? gameapi::KeyFire : 0; // X attacks only during a level
        case ActAlt: return gameapi::Key0;
        case ActStar: return gameapi::KeyStar;
        case ActPound: return gameapi::KeyPound;
        case ActConfirm: return ctx == 1 ? gameapi::Key2 : gameapi::KeyFire;
        // In gameplay, keypad 2 has the same game action mask as UP (-1),
        // but is a distinct held host key. A works even if the analog is tilted UP.
        case ActPause: return gameapi::KeySoftLeft; // Pause is J2ME left softkey (-6)
        case ActBack: return gameapi::KeySoftRight;
        case ActSoftLeft: return gameapi::KeySoftLeft;
        default: return 0;
    }
}

constexpr const char* kControlsHelp =
    "Move: arrows / WASD   Jump: Space / Up   Attack: J / Ctrl   0: K   *: Q   #: E\n"
    "Menu select: Enter / Space   Pause (left softkey): Esc   Back: Backspace   Phone keypad: 0-9\n"
    "Gamepad: A confirm/jump, X/RT attack, RB 0, Y *, B #, Start pause\n";
