# Source code and Windows build notes

This is the **unofficial native J2ME-to-C++ Windows port**, not a distribution of the original game.

## What is here

- `cb/port/engine/`: port-specific native integration.
- `cb/port/launcher/`: launcher identities, UI resources and project assets.
- `kit/`: the J2ME-to-C++ translator, runtime, host, launcher, build system and their applicable third-party notices.
- `tools/`: code patches and build/QA scripts.
- `port.json`, `setup.ps1`: build configuration and entry point.
- `recomplauncher.json`: RecompLauncher Easy Setup manifest tested locally with the game's original JAR.

The original game JAR, extracted resources, recovered Java game code, and generated C++ game code are **not** included. They are created locally from the player's own copy where supported by the build scripts.

## Required game copy

Your own lawfully obtained J2ME **Crash Mutant Island 1.0.1, Nokia N80, 352×416** JAR, SHA-256:

`7a6363cbf04468fa294940e27ac643b6179cd9fa9e120a51437adc5a547e60d7`

Do not commit or redistribute that JAR or generated proprietary content.

## Build prerequisites

Windows x64, Git, Python 3.10+, a supported JDK (Java 17+), Visual Studio C++ build tools and CMake/Ninja. The J2ME port kit also requires MIDP/CLDC/Nokia API stub JARs in its tool cache. Those stubs are not redistributed here; see `kit/j2pk/javatools.py` for required filenames and SHA-256 hashes.

After prerequisites are installed, from the repository root:

```powershell
python kit/j2pk.py bootstrap
python kit/j2pk.py reference --jar "D:\path\to\your\original-game.jar"
python kit/j2pk.py patches --check
python kit/j2pk.py translate
python kit/j2pk.py build Release
```

**Build verification status:** these are the native-port kit commands and are not yet a successful end-to-end clean build of v1.0.0 from this public tree. The public snapshot still needs an automated way to recreate game-derived font/menu bitmaps and metrics from the player's JAR; no extracted bitmaps are included. Some original release packaging steps used private local QA artifacts. Until these are addressed and the output is compared with the published v1.0.0 release, do not claim byte-for-byte reproducibility.

## RecompLauncher

The tested local build uses:

```text
bin/crash_mutant_island.exe --jar {input:game} --save-dir {data}/saves --config {data}/settings.ini
```

That file belongs **inside the downloadable release ZIP**; including it in the source repository alone is not enough to activate it in an installed release.

## Legal

The original game remains the property of its rightsholders. This source tree does not grant rights to the original game. Third-party sources keep their respective notices (including FidelityFX and xBRZ). Review those terms before redistribution.
