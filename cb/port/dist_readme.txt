Crash Bandicoot Mutant Island - desktop port (unofficial)
================================================================

This package contains no game data. You need your own copy of the J2ME game
"Crash Bandicoot Mutant Island" (a .jar file).

Which JAR
---------
This port plays Crash Mutant Island 1.0.1, 352x416 (Crash Bandicoot - Mutant Island  352x416 - N80 .jar).
    SHA-256 7a6363cbf04468fa294940e27ac643b6179cd9fa9e120a51437adc5a547e60d7

Other builds with the same resource layout are offered with a warning and are
untested.

Starting
--------
1. Run CrashMutantIsland.exe (the launcher).
2. Choose your .jar when it asks -- or put the .jar next to CrashMutantIsland.exe before
   starting it. The launcher checks it and keeps a copy in game\, so the
   original can be moved or deleted.
3. Pick a window size or fullscreen, and press Play.

The launcher also updates this folder when a new release is published: an
Update button appears beside the version number. Your JAR (game\), the
launcher's choices (launcher.cfg), settings and saves are never touched.

bin\crash_mutant_island.exe is the game itself and can be started directly too (--jar FILE,
or a .jar next to it). Press F1 in the game for the controls.

Files
-----
Settings and saves live in %LOCALAPPDATA%\CrashMutantIsland. A settings.ini placed next to
bin\crash_mutant_island.exe takes precedence. Run the game with --help for command line options.

bin\crash_mutant_island_check.exe is the project's verification tool; it is not needed to
play.
