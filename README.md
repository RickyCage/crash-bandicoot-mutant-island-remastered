# Crash Bandicoot: Mutant Island Remastered (unofficial Windows port)

This repository prepares the **original, owner-approved FINAL Windows edition** with one functional addition: native DualShock 4 (PS4) USB control support. The original wooden pause/options menu, glyphs, filters, resolution settings, launcher behavior and other game features are intentionally not redesigned.

**Status:** source preparation under review. This is a fan-made, unofficial project, not an official Activision release or an approved Recomp Launcher listing.

## What you need

Your own lawfully obtained original J2ME *Crash Bandicoot: Mutant Island* 1.0.1 Nokia N80 352×416 `.jar`. Original game code, resources and derived assets are **not** committed here.

The source contains the translation/build tools and Windows port. Original J2ME code is generated only on the builder's machine from their own JAR; see [BUILDING.md](BUILDING.md). No original-game images or audio should be uploaded to this public repository.

## Controls

Keyboard, Xbox/XInput, and DualShock 4 USB via Windows Raw Input (with fallback for recognized WinMM joystick devices). The owner tested a physical Sony DualShock 4 with the original FINAL game and confirmed it works. Bluetooth and native vibration have not been separately validated.

## Release and Recomp Launcher

The checked-in `recomplauncher.json` describes JAR import, launching, and managed saves. The manifest alone does not make the project an approved Recomp Launcher title.

**Do not treat the draft source branch or an asset-free compilation as a verified visual replacement for the original FINAL version.** The existing FINAL package uses locally generated original wooden-menu artwork and an original sprite-font atlas; those must remain private pending a legally appropriate distribution method. See [FINAL_PS4_STATUS.md](FINAL_PS4_STATUS.md).

Original FINAL and existing v1.0.0 Release have **not** been replaced.
