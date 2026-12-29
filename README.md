<p align="center"><img src="assets/banner.png" alt="Crash Bandicoot: Mutant Island Remastered" width="100%"></p>

<h1 align="center">Crash Bandicoot: Mutant Island Remastered</h1>
<p align="center">An unofficial native Windows port by <strong>Ghost Frame</strong></p>
<p align="center">
<a href="https://github.com/RickyCage/crash-bandicoot-mutant-island-remastered/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/RickyCage/crash-bandicoot-mutant-island-remastered"></a>
<img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20x64-blue">
<img alt="Runtime" src="https://img.shields.io/badge/runtime-Native%20C%2B%2B-orange">
<a href="https://github.com/RickyCage/crash-bandicoot-mutant-island-remastered/releases"><img alt="Downloads" src="https://img.shields.io/github/downloads/RickyCage/crash-bandicoot-mutant-island-remastered/total?label=Downloads&amp;color=007ec6"></a>
</p>
<p align="center"><a href="https://github.com/RickyCage/crash-bandicoot-mutant-island-remastered/releases/download/v1.0.0/Crash-Mutant-Island-Remastered-v1.0.0.zip"><strong>Download for Windows</strong></a> | <a href="https://github.com/RickyCage/crash-bandicoot-mutant-island-remastered/releases">All releases</a> | <a href="#portugues-brasil">Português (Brasil)</a></p>

## Watch the trailer / Assista ao trailer

<p align="center">
<a href="https://www.youtube.com/watch?v=FcJ8CF09iUk"><img src="https://img.youtube.com/vi/FcJ8CF09iUk/hqdefault.jpg" alt="Watch the Crash Bandicoot: Mutant Island Remastered trailer on Ghost Frame's YouTube channel" width="640"></a>
</p>
<p align="center"><a href="https://www.youtube.com/watch?v=FcJ8CF09iUk">▶ Watch on YouTube / Assistir no YouTube</a></p>


## About

Rediscover the classic J2ME mobile adventure on modern Windows PCs. This independent fan project brings the game to a native desktop runtime with modern display and input options, while aiming to preserve the original gameplay and visual identity.

**The original game JAR is required and is not included in this download.**

## Original game and compatibility

A native Windows port of Crash Bandicoot: Mutant Island, a J2ME (mobile Java) game. The port uses a native C++ runtime rather than a Java emulator, with modern display options and configurable controls.

**Status:** Remastered v1.0.0 is publicly available. Please report any issues on GitHub.

| Original | Launcher | You supply |
| --- | --- | --- |
| Nokia N80 build, 352x416, MIDlet 1.0.1 | `CrashMutantIsland.exe` | Your own compatible original `.jar` (that build) |

### Original MIDlet metadata

| Field | Value |
| --- | --- |
| MIDlet-Name | Crash Mutant Island |
| MIDlet-Version | 1.0.1 |
| MIDlet-Vendor | [ANDREW-LVIV] / Glu Mobile |
| MicroEdition-Configuration | CLDC-1.0 |
| MicroEdition-Profile | MIDP-1.0 |
| MIDlet entry point | Crashmi |

The metadata above is transcribed from the supplied original JAR manifest. Other builds are not confirmed compatible. The original game is not included; its rights remain with the respective owners.


## Features

| Feature | Description |
| --- | --- |
| Native execution | Windows 64-bit, no JVM required |
| Display | Windowed, maximized and fullscreen modes |
| Widescreen | 16:9 display support |
| Input | Keyboard and Xbox controller support |
| Controls | Customizable key and button mapping |
| Settings | Integrated Sound, Display, Keyboard, Gamepad and Controls menus |
| Graphics | Original, Bilinear, CRT, FSR 1 and CAS filters |
| Language | English and Brazilian Portuguese launcher with automatic detection |
| Distribution | Portable ZIP package |

## Download and installation

1. Download [version 1.0.0](https://github.com/RickyCage/crash-bandicoot-mutant-island-remastered/releases/tag/v1.0.0) and extract the entire ZIP.
2. Run **CrashMutantIsland.exe**.
3. Select your own legitimate compatible original J2ME JAR (Crash Bandicoot Mutant Island - Nokia N80, 352x416).
4. Choose 1x (windowed), 2x (maximized) or Fullscreen.
5. Press **Play**.

The launcher checks the selected JAR and copies it into the local game folder. No Java installation is necessary.

## Distribution contents

- Launcher and native Windows executables
- Required runtime resources and configuration
- Readme, provenance notice and third-party license
- SHA256 integrity information

The **v1.0.0 download** contains the compiled port; the game JAR is not included.

### Source code / Código-fonte

The native Windows port source and build tools, including the **DualShock 4 (PS4) development update**, are available in the [source branch](https://github.com/RickyCage/crash-bandicoot-mutant-island-remastered/tree/final-ps4-source-from-approved-build). See [building instructions](BUILDING.md) and [PS4 controls](CONTROLS-PS4.md) in that branch.

The existing **v1.0.0 release remains unchanged**. Original game assets and generated game code are not distributed in this repository; compiling requires your own compatible JAR.

## Português Brasil

Port nativo independente de Crash Bandicoot: Mutant Island para Windows 64 bits, desenvolvido por Ghost Frame, com suporte a controle Xbox, teclado configurável, tela cheia, widescreen e filtros gráficos.

### Como jogar

1. Baixe a versão v1.0.0 e extraia todo o ZIP.
2. Execute **CrashMutantIsland.exe**.
3. Selecione sua própria cópia legítima e compatível do JAR original (Crash Bandicoot Mutant Island - Nokia N80, 352x416).
4. Escolha o modo de tela e clique em **Jogar**.

O JAR original não acompanha o download. Não é necessário instalar Java.

## Credits and legal notice

- Ghost Frame — independent port and presentation.
- Original game — its respective developers, publishers and rights holders.
- j2me-port-kit — underlying porting toolkit.
- AMD FidelityFX — applicable third-party technology; see included license.

This is an unofficial fan project, not affiliated with or endorsed by the original rights holders. Rights to the original game, characters, reconstructed code and artwork remain with their respective owners. See the provenance notice and third-party license included in the release.

## Feedback

Report technical issues using the GitHub Issues tab. Include your Windows version, controller model if applicable, and steps to reproduce the issue. Do not upload original game files.
