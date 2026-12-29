// Crash Bandicoot Mutant Island's identity for the kit's host, checker and launcher (kit/host/host_util.h includes this):
// the supported JAR, what the MIDlet and handset report, the original screen and the files the engine
// opens. Free of <windows.h> and of generated headers.
#pragma once
#include <string>
#include <vector>

// The PC input buffer (CONTROLS > INPUT BUFFER): 1 once tools/port_java/PortConfig.java has
// `static boolean inputBuffer` and `static void inputTick()` patched in where the game latches its
// keys (kit/docs/PLAYBOOK.md, controls). engine_glue.cpp then passes Options.inputBuffer on.
#define GAME_INPUT_BUFFER 0
// Touch: 1 for a game with pointerPressed/Dragged/Released (port.json oracle.pointer); the checker
// then plays the scripts' P/D/R events and the hosts deliver touches (engine_glue.cpp's pointer*).
#define GAME_POINTER 0
// A touch game that draws its own on-screen buttons: 1 once tools/port_patches.py wraps their drawing
// and hit tests in `if (PortNative.gameTouchControls())` (kit/docs/references/android.md, touch games).
// The host then offers GAME'S TOUCH CONTROLS (AUTO hides them while the kit's touch controls are shown).
#define GAME_OWN_TOUCH_CONTROLS 0
#define GAME_CRASH_INTEGRATED_OPTIONS 1

// Crash Canvas queues simultaneous key masks by itself. Host re-pressing a
// held direction after an action's keyUp creates an unwanted second keyDown.
#define GAME_REPRESS_HELD_DIRECTION_AFTER_ACTION 0

namespace gameapi {
// The original handset's screen; the port widens it.
constexpr int kBaseWidth = 352, kBaseHeight = 416;
} // namespace gameapi

namespace j2mehost {

// Crash Mutant Island 1.0.1, 352x416 (Crash Bandicoot - Mutant Island  352x416 - N80 .jar).
constexpr const char* kExpectedJarSha256 = "7a6363cbf04468fa294940e27ac643b6179cd9fa9e120a51437adc5a547e60d7";
constexpr const char* kExpectedJarName = "Crash Bandicoot Mutant Island (Crash Bandicoot - Mutant Island  352x416 - N80 .jar)";
constexpr const wchar_t* kTitle = L"Crash Bandicoot Mutant Island";
constexpr const wchar_t* kUserFolder = L"CrashMutantIsland";              // %LOCALAPPDATA%\<this>: save and settings
constexpr const wchar_t* kWindowClass = L"CrashMutantIslandWindow";
constexpr const wchar_t* kDevDataDir = L"cb\\extracted";        // tried upwards from the exe in a checkout
constexpr const char* kCheckDataDir = "cb/extracted";           // the checker's default --data
constexpr const char* kSaveRecord = "save";                       // TODO: the record store --save-in/--save-out use
// What the MIDlet and the handset report (manifest values; the platform the game expects).
constexpr const char* kMidletVersion = "1.0.1";
constexpr const char* kMidletName = "Crash Mutant Island";
constexpr const char* kPlatform = "NokiaN80";                  // TODO: microedition.platform, if the game reads it
// The JAR's manifest: what MIDlet.getAppProperty returns, null for other keys (tools/scenarios.py
// gives the oracle the same table).
inline const char* appProperty(const std::string& key) {
    static const char* const kManifest[][2] = {{"Manifest-Version", "1.0"}, {"Created-by", "06151706"}, {"MicroEdition-Configuration", "CLDC-1.0"}, {"MicroEdition-Profile", "MIDP-1.0"}, {"MIDlet-Name", "Crash Mutant Island"}, {"MIDlet-Version", "1.0.1"}, {"MIDlet-Vendor", "[ANDREW-LVIV] / Glu Mobile"}, {"MIDlet-1", "Crash Mutant Island,/i.png,Crashmi"}, {"MIDlet-Data-Size", "5000"}, {"MIDlet-Icon", "/i.png"}, {"Glu-Locale", "multi"}, {"Glu-Idle-Threshold", "0"}, {"ProvisionX-Highscore-gameCode", "crashmi"}, {"Glu-Game", "crashmi"}, {"Glu-Wap-Type", "2"}, {"Glu-Softkey-Reverse", "false"}, {"MIDlet-Info-URL", "http://andrew-lviv.net"}};
    for (const auto& kv : kManifest) if (key == kv[0]) return kv[1];
    return nullptr;
}

// Display. TODO: kNativeFps = 1000 / the game's frame time (its run() loop's sleep or yield target).
constexpr int kNativeFps = 30;
constexpr int kStartWidth = 740;                              // the first window's width (auto mode)
constexpr int kWidthChoices[] = {0, 352, 556, 666, 740, 972};
constexpr const char* kWidthHelp = "352 = original, 556 = 4:3, 666 = 16:10, 740 = 16:9, 972 = 21:9.";
constexpr const wchar_t* kWidthHelpW = L"352, 556, 666, 740, 972 or auto";

// Files the engine opens, used to validate a data directory. TODO: keep only what the engine needs
// (j2pk new listed the JAR's resources).
inline const std::vector<std::string>& requiredDataFiles() {
    static const std::vector<std::string> files{"0", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "104", "105", "106", "107", "108", "109", "11", "110", "111", "112", "114", "115", "116", "117", "118", "119", "12", "120", "121", "122", "13", "14", "15", "16", "17", "18", "19", "20", "21"};
    return files;
}

} // namespace j2mehost
