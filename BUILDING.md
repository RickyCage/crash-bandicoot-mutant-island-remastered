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

The API stubs are available as MicroEmulator 2.0.4 artifacts on Maven Central. Download and verify all three into a **tool cache outside the repository** (this example stays on drive D:):

```powershell
$env:J2PK_TOOLS = "D:\\CrashJ2METools"
.\\tools\\fetch_midp_stubs.ps1 -ToolsCache $env:J2PK_TOOLS
```

The script checks the exact SHA-256 pins used by `kit/j2pk/javatools.py`. These LGPL-licensed dependency files must not be committed as part of the game or JAR.

After prerequisites are installed, from the repository root:

```powershell
python kit/j2pk.py bootstrap
python kit/j2pk.py reference --jar "D:\path\to\your\original-game.jar"
python kit/j2pk.py patches --check
python kit/j2pk.py translate
.\cb\port\build.bat Release
```

**Build verification status (29 Dec 2026):** A fresh isolated working copy of this public source was combined **only with the owner's legally held JAR** (kept private) and a separately verified MicroEmulator tool cache. The full pipeline succeeded: `j2pk reference` produced **49 Java files** with **0 javac errors**; `j2pk patches --check` matched **17/17 entries**; `j2pk translate` produced **51 C++/header output files** and its **49 generated `.cpp` files matched the original private generation byte-for-byte**. An MSVC Windows x64 Release build from these regenerated sources succeeded; after synchronizing the latest PS4 development sources, all **7/7 CTest tests passed**. The new checker was compared with the final released checker over **180 ticks with seed 12345** and **240 ticks with seed 87512** at width 740, with **identical state-hash traces on both runs**. This is a verified clean source regeneration and native build from a user-supplied JAR, not a byte-for-byte reproduction of the published v1.0.0 EXEs. The original game bitmap assets, font metrics and menu visuals are not committed and their private regeneration is not yet fully automated; the public source uses a legible fallback font when those metrics are absent. Do not claim that the clean build is visually identical to the validated private package. See [BUILD_VALIDATION.md](BUILD_VALIDATION.md).

## PlayStation 4 controller (experimental)

The native Win32 host now includes a DirectInput-compatible **WinMM joystick fallback** for recognized DualShock 4 devices. This adds button, D-pad and left analog support without requiring DS4Windows on compatible USB/Bluetooth drivers. **The first WinMM-only test failed on the owner's USB controller**, so the host now reads the Sony HID controller directly through Windows Raw Input (USB report 0x01 or Bluetooth extended report 0x11), with WinMM as a fallback. A local device probe confirmed the physical Sony 054C:09CC controller delivers USB input reports; **the owner then confirmed the DualShock 4 works in-game on the local test build 3, and confirmed the pause/options menu is restored**. Bluetooth specifically remains unverified. The seven automated tests, including synthetic Raw Input report decoding, passed in the isolated build. The host also keeps 3D resolution settings visible whenever D3D11 is available, rather than hiding them until 3D content has appeared. Vibration remains unimplemented. See [CONTROLS-PS4.md](CONTROLS-PS4.md).

## RecompLauncher

The tested local build uses:

```text
bin/crash_mutant_island.exe --jar {input:game} --save-dir {data}/saves --config {data}/settings.ini
```

That file belongs **inside the downloadable release ZIP**; including it in the source repository alone is not enough to activate it in an installed release.

### Reproducible packaging for RecompLauncher

After a successful Release build with your own JAR, make an **asset-free candidate** using the checked-in packer. The output path must be outside the Git repository:

```powershell
.\tools\package_recomplauncher.ps1 -BuildDir ".\cb\port\build\Release" -OutputZip "D:\Crash-Remastered-Recomp-RC.zip"
```

The packer validates the Format 1 launch contract, checks both native executables and produces forward-slash ZIP entries. It verifies **five files**: `recomplauncher.json`, `bin/crash_mutant_island.exe`, `bin/crash_mutant_island_check.exe`, FidelityFX license text and the test notice. **No original JAR, game bitmap/audio resources, saves or screenshot files are distributed.** On the player's first launch, the native checker uses the JAR they selected to render the original wooden menu, Wumpa selection icons and the exact 75-glyph sprite font; it saves these private bitmaps and font metrics under `{data}/menu-art` and reuses them on later launches. The cache is keyed to the original JAR SHA-256. This pipeline was tested with the private original JAR: **the 480×145 font atlas matched the owner's earlier original rendering pixel-for-pixel**, while the generated wood bitmap differed in roughly 1.94% of pixels from the earlier private capture. This is a faithful reconstruction, but complete visual identity still needs user approval in the RecompLauncher build. This packaging step does not constitute legal clearance or official RecompLauncher approval. Never upload a privately assembled package containing the user's original JAR or previously captured original game assets.

## Legal

The original game remains the property of its rightsholders. This source tree does not grant rights to the original game. Third-party sources keep their respective notices (including FidelityFX and xBRZ). Review those terms before redistribution.
