# Clean source build validation — Windows x64 (29 December 2026)

This file records an **actual local clean build from the checked-in project sources plus the owner's own legally obtained game JAR**. It is not evidence of redistribution rights for any original game code or artwork.

## Inputs and isolation

- Fresh working directory: `D:\CrashRecompCleanBuildTest` (outside Git).
- Original J2ME game JAR was supplied **only to the local test directory**. Its expected SHA-256 is listed in `BUILDING.md`; the JAR is not committed or uploaded.
- Three MIDP/CLDC/Nokia API stubs from MicroEmulator 2.0.4 were downloaded to an independent cache on `D:`, verified byte-for-byte against `kit/j2pk/javatools.py` pins; `j2pk bootstrap` succeeded.
- Python 3.14, a Java 17+ runtime, MSVC 19.50, CMake/Ninja on Windows x64.
- Generated sources were **absent** from the clean working directory at the start.

## Rebuild evidence

| Step | Observed outcome |
| --- | --- |
| `python kit/j2pk.py reference` | 49 renamed Java source files and 49 decompiled files; Java compile check **0 errors** |
| `python kit/j2pk.py patches --check` | **17/17** entries match; fixes **0/0** |
| `python kit/j2pk.py translate` | **51** generated files under `cb/port/gen`, including **49 .cpp** files |
| Compare fresh C++ with earlier private generation | **49/49 .cpp identical SHA-256** |
| `cb/port/build.bat Release` | Windows game, launcher and engine checker compiled successfully |
| Sync current development host/UI sources and rebuild | **7/7 CTest cases passed**; DS4 mapping and raw HID parsing tested synthetically |

## Native engine equivalence

The freshly generated checker was run with the locally extracted game data and compared to the previously published v1.0.0 checker. Both used the same seed, screen width and tick count.

| Seed | Width | Ticks | State trace comparison |
| --- | ---: | ---: | --- |
| 12345 | 740 | 180 | **Identical across all 180 ticks** |
| 87512 | 740 | 240 | **Identical across all 240 ticks** |

These traces validate deterministic headless state behavior for two short runs. They do **not** prove that all stages, audio, UI, performance or visual effects match.

## Controller and UI observations

- Owner confirmed physical **DualShock 4 works in gameplay** in local `Crash PS4 - TESTE 3 - MENU CORRIGIDO`.
- Owner confirmed the pause/options menu is restored in that same local test.
- That validated private test package was copied to `Crash PS4 - VALIDADO 29-12-2026` on the owner's D: drive, preserving its private original JAR. **Never publish that directory.**
- Native PS4 vibration, touchpad features and Bluetooth behavior remain unverified or unimplemented.

## Limits and publication requirements

1. Compiled EXE hashes differ from the original v1.0.0 Release. A successful source reconstruction is not necessarily a bit-for-bit binary reproduction.
2. The original graphical menu artwork, font metrics, and captured bitmaps were **not** committed. The public build compiles and uses fallback text if private metrics are missing; private builds can supply original JAR-derived metrics locally. Generating the exact private menu artwork from the user's JAR is not fully automated yet.
3. A local copy with the original JAR and derivative assets is not suitable for upload. Review the source-port authorship, game rights and notices for incorporated third-party components before distributing a new release or merging the pull request.
4. The existing v1.0.0 Release and `main` branch should remain unmodified until the updated package and licenses are cleared.

The above evidence supports **successful clean JAR-to-native source generation and compilation**, with limited engine-state equivalence and a physically validated PS4 test. It does not by itself confer permission to distribute copyrighted content.

## First-launch menu reconstruction from the player's JAR

A Windows-native helper built from the same translated J2ME engine now accepts `--jar <user-file> --generate-menu-assets <private-directory>`. On first launch, the host creates its private menu directory, runs the helper in a hidden child process, and reloads the resulting BMPs and glyph metadata. A marker stores the JAR SHA-256; matching JARs reuse the cache, a changed JAR regenerates it. No Python, emulator, installer, embedded artwork or internet access is needed at player runtime.

**Test evidence:** the owner-supplied original JAR was passed into the rebuilt helper and to the game's actual Win32 startup path. The startup path generated six private menu files successfully. Pixel comparisons against the owner's previously validated private artwork showed an **identical 480×145 original J2ME font atlas (0 pixels different)**, a wooden menu background **98.06% of pixels identical**, and both Wumpa apple crops **97.32% of pixels identical**. The remaining wood differences arise from slightly different menu highlight/capture frames. Only the owner can confirm whether the on-screen look is satisfactory.

A new RC4 candidate was assembled with the Windows engine, native asset helper, Format 1 manifest, README and FidelityFX license, **five entries and zero JAR/bitmap/game-derived asset files**. The local ZIP integrity check passed. It is a candidate only, not a publicly published Release or an officially approved RecompLauncher package. See `RELEASE_CHECKLIST.md`.
