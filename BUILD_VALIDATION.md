# Validation — original FINAL source with only PS4 input

Date: 29 December 2026. This record supersedes the earlier experimental menu-build validation **for this new branch**.

## Source-of-truth comparison

- The owner-approved source snapshot is maintained privately in `D:\CrashFinalPS4Source`, copied from the original native-port project.
- The **only existing original source files changed** were `kit/host/host_win32.cpp` (controller input) and `kit/cmake/j2me_port.cmake` (new controller test registration). Four new DS4 decoding/test source files were added.
- The **original** `cb/port/engine/crash_options_ui.h`, all visual logic, game code and setting routines stayed untouched in the private build.
- Of the 16 files in the original FINAL distribution, **15 remained byte-for-byte identical** in the owner-approved PS4 copy. Only `bin/crash_mutant_island.exe` was rebuilt/replaced.
- Source-only checkout includes a guarded header fallback for unpublished original font metrics, without changing the original menu implementation.

## Build and user acceptance

- MSVC Windows x64 Release build from private original FINAL source succeeded.
- All **7/7 CTest tests passed**, including the physical-controller decoding tests using synthetic DS4 reports.
- Fresh program launch with the owner's original JAR succeeded.
- The owner **personally tested the FINAL + PS4 test distribution and confirmed DualShock 4 works perfectly**.
- This is an acceptance of the controller integration, not an exhaustive verification of every level, Bluetooth mode or native rumble.

## Earlier build-pipeline evidence

In the earlier isolated setup, `reference` generated 49 Java source files, `patches --check` passed 17/17, `translate` generated 49 C++ sources, and an MSVC Release build succeeded; two short engine-check traces matched the prior FINAL. Those checks establish feasibility of local JAR-to-source generation, but should **not** be mistaken for fresh end-to-end installation validation of this new final-based branch.

All original JAR, decompiled source, generated game source and private graphics remain outside the public Git repository.

## Source-branch build check

The sanitized Git checkout was copied to a separate short-path QA directory on drive D:, and only there were 49 private generated C++ sources, two generated headers and the user's local derived font-metrics header supplied. The public checkout itself received **none** of those private files. The Windows compiler rebuilt the original FINAL host with the PS4 patch, the native checker and launcher, and all **7/7 CTest tests passed**.

The QA caught one missing public build prerequisite: `kit/build/build.bat` and its companion build scripts had been excluded by the old directory-wide ignore rule. Six original, generic build-script files were restored for the public source branch and must be explicitly tracked. The privately generated files are still ignored.

This is source/build verification, **not** confirmation that a no-assets ZIP reproduces the owner-approved wooden menu. No new public Release has been published.

## Recomp Launcher private local-build smoke test

A separate **PRIVATE, not-for-upload** Recomp Launcher folder and ZIP were assembled from the user-approved FINAL + PS4 game executable, its existing wooden menu art and font bitmap, the native engine checker, and the Format 1 manifest. The original game JAR was **not** placed in the folder or ZIP (10 archive entries, zero JARs). The game executable SHA-256 was identical to the previously accepted FINAL + PS4 distribution.

The assembled game was started from this independent folder using the user's original JAR as a CLI argument and isolated settings/save paths. It remained running and generated its settings file. This smoke test does **not** establish that the Recomp Launcher GUI itself has completed installation or that the game files can legally be distributed.

## Public-source integrity check

Run `python tools/verify_public_source.py`. The test verifies tracked source paths (no original game JAR, decompiled Java, generated game C++, private font BMPs or binaries), the approved FINAL wooden-menu source fingerprint (allowing only the build-time missing-private-header guard), the included build scripts and the Recomp Launcher launch/save contract. GitHub Actions also runs this check on source changes.

The existing three launcher artwork files in the public repository are **not cleared by this check**; their ownership and license must still be reviewed before a release.
