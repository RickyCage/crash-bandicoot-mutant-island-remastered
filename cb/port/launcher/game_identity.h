// What the launcher says and looks for: the one place that names the game.
#pragma once

#define GAME_GAME_TITLE L"Crash Bandicoot Mutant Island"
#define GAME_GAME_TITLE_A "Crash Bandicoot Mutant Island"
#define GAME_LAUNCHER_TITLE L"Crash Bandicoot Mutant Island Remastered"
#define GAME_LAUNCHER_TITLE_A "Crash Bandicoot Mutant Island Remastered"
// The supported build, as players know it (the picker and first-run hints).
#define GAME_BUILD_HINT L"Crash Mutant Island 1.0.1, 352x416 (Crash Bandicoot - Mutant Island  352x416 - N80 .jar)"
// Package layout (updater.cpp's check, the Play button).
#define GAME_LAUNCHER_EXE_LOWER "crashmutantisland.exe"
#define GAME_LAUNCHER_EXE_W L"CrashMutantIsland.exe"
#define GAME_GAME_EXE_LOWER "bin/crash_mutant_island.exe"
#define GAME_GAME_EXE_W L"crash_mutant_island.exe"
// The short name: the installed JAR (game/<short>.jar), the window class, the update user agent and
// the release asset name (<short>Remastered-vX.Y.Z-win64.zip). The launcher exe is <short>.exe.
#define GAME_GAME_SHORT_A "CrashMutantIsland"
#define GAME_GAME_SHORT_W L"CrashMutantIsland"
#define GAME_GAME_EXE_A "crash_mutant_island.exe"
// Window scales the launcher offers (whole multiples of 352x416 that fit a 1080p screen).
#define GAME_SCALE_CHOICES 1, 2
