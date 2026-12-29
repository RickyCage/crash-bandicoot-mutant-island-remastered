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

**Build verification status (29 Dec 2026):** The Windows launcher, native engine and checker **successfully compiled in an isolated short-path workspace** after privately supplying 51 previously generated C++ sources from the owner's original JAR; all **5/5 CTest tests passed**. This verifies the checked-in host/kit integration against that private generation, **not** a clean public-source build from a new JAR. The MIDP/CLDC/Nokia stubs have now been fetched from official Maven Central artifacts and their exact SHA-256 pins verified; `j2pk bootstrap` succeeded using a tool cache on drive D:. The subsequent clean JAR-to-source regeneration still needs a successful end-to-end check. The optional original-menu font metadata has a public-source fallback when no metrics header is present; that fallback compiles and passes the same 5 tests, but does not reproduce the original artwork. All three newly compiled EXE hashes differ from the published v1.0.0 binaries. No byte-for-byte or feature-perfect reproducibility is claimed.

## PlayStation 4 controller (experimental)

The native Win32 host now includes a DirectInput-compatible **WinMM joystick fallback** for recognized DualShock 4 devices. This adds button, D-pad and left analog support without requiring DS4Windows on compatible USB/Bluetooth drivers. **The first WinMM-only test failed on the owner's USB controller**, so the host now reads the Sony HID controller directly through Windows Raw Input (USB report 0x01 or Bluetooth extended report 0x11), with WinMM as a fallback. A local device probe confirmed the physical Sony 054C:09CC controller delivers USB input reports; **gameplay and Bluetooth remain unverified**. The seven automated tests, including synthetic Raw Input report decoding, passed in the isolated build. The host also keeps 3D resolution settings visible whenever D3D11 is available, rather than hiding them until 3D content has appeared. Vibration remains unimplemented. See [CONTROLS-PS4.md](CONTROLS-PS4.md).

## RecompLauncher

The tested local build uses:

```text
bin/crash_mutant_island.exe --jar {input:game} --save-dir {data}/saves --config {data}/settings.ini
```

That file belongs **inside the downloadable release ZIP**; including it in the source repository alone is not enough to activate it in an installed release.

## Legal

The original game remains the property of its rightsholders. This source tree does not grant rights to the original game. Third-party sources keep their respective notices (including FidelityFX and xBRZ). Review those terms before redistribution.
