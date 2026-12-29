# Building the original FINAL + PS4 Windows port

This source branch is derived from the **owner's actual FINAL native-port source**, not the experimental menu reconstruction. Only the Win32 controller integration was changed for PS4; the game's original `crash_options_ui.h` is retained except for a guarded include to let a source-only checkout compile without the private font-metrics header.

## Requirements

Windows x64, Git, Python, JDK 17+, CMake/Ninja, Visual Studio C++ Build Tools. A legally obtained original *Crash Mutant Island* 1.0.1 Nokia N80 352×416 JAR is required. The original JAR used in validation has SHA-256:

`7a6363cbf04468fa294940e27ac643b6179cd9fa9e120a51437adc5a547e60d7`

Other variants have not been verified.

The CLDC 1.1, MIDP 2.0 and Nokia UI build-time stubs can be downloaded to a **private external tool cache** with the bundled helper. Never commit these JAR files:

```powershell
$env:J2PK_TOOLS = "D:\CrashJ2METools"
.\tools\fetch_midp_stubs.ps1 -ToolsCache $env:J2PK_TOOLS
python kit/j2pk.py bootstrap
```

Put your original game JAR in the local `roms` directory (ignored by Git) or follow the options of the translator. Generate source and compile:

```powershell
python kit/j2pk.py reference
python kit/j2pk.py patches --check
python kit/j2pk.py translate
.\cb\port\build.bat Release
```

The default Windows native build scripts live in `cb/port/`. Run the generated tests after building.

## Original menu preservation

The original FINAL release uses privately derived files stored next to its `bin/crash_mutant_island.exe`, including `crash_original_wood.bmp`, `crash_original_font.bmp`, two Wumpa icons and `crash_original_font_metrics.h` at build time.

**Those assets and the derived font header are not included in the public source.** When the private font header and artwork are present in the authorized local build, the original wooden UI is used; when missing, a desktop font fallback may appear. That visual fallback does **not** represent the owner-approved FINAL experience, and it must not be advertised as visually identical.

This branch deliberately does **not** contain the recent `menu_assets_generator.h` architecture or its experimental first-launch renderer. No original menu layout, labels, display settings or drawing methods have been changed.

## Recomp Launcher

The manifest passes `--jar {input:game}`, `--save-dir {data}/saves`, and `--config {data}/settings.ini`. The manifest was previously checked in local development, but **the final-based PS4 release candidate still needs end-to-end installation verification**.

Publishing the port source is not itself permission to distribute any game assets, proprietary derived code, or third-party components. Review `NOTICE.md`, `RELEASE_CHECKLIST.md` and third-party licenses.

## Why the original graphical launcher does not open inside RecompLauncher

The original standalone `CrashMutantIsland.exe` is the illustrated window with game-file picker, scale/full-screen and language controls. **Do not delete or replace it in the independent FINAL distribution.**

When playing from RecompLauncher, `recomplauncher.json` intentionally starts `bin/crash_mutant_island.exe` directly and passes the user's JAR as `--jar {input:game}` plus managed save/config locations. RecompLauncher itself handles selecting or remembering the original game file. Consequently the separate graphical launcher is **skipped by design**, not missing from the user's original FINAL build. The game's own Display settings remain available during play.

A **private-only** combined test ZIP named `Crash FINAL PS4 - RECOMP + LAUNCHER - PRIVADO.zip` contains the original standalone launcher **as an optional separate way to start**, while keeping the RecompLauncher entry point unchanged. This ZIP also has original-game-derived bitmaps and must not be publicly distributed. Never change the public manifest to point at the graphical launcher just to make it appear: that bypasses managed JAR arguments, saves and launch expectations.
