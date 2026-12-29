# Release and RecompLauncher submission checklist

Status: **draft / not yet approved** (29 December 2026).

## Confirmed

- [x] RecompLauncher local Format 1 manifest accepted, with player's JAR as input, game start and managed save folder.
- [x] User confirmed that physical DualShock 4 works in the development build.
- [x] User confirmed that the original wooden pause/options menu labels are visible again in development test 3.
- [x] Separate validated local test copy preserved on the owner's D: drive; original v1.0.0 FINAL remains untouched.
- [x] Clean JAR -> Java -> native C++ translation from checked-in public source plus the owner's own JAR succeeded. 49 generated C++ files exactly matched the existing private generation.
- [x] Clean Windows x64 build completed; seven out of seven CTests passed with current development sources.
- [x] Two headless engine-state runs matched the published checker trace (180 and 240 ticks, different seeds).
- [x] Updated the asset-free packer `tools/package_recomplauncher.ps1` to include the on-player native menu asset generator. A separately assembled RC4 ZIP passed verification: 5 files, zero JARs and zero original-game graphics; nothing has been publicly uploaded.
- [x] Also prepared a **private-only** 8-file RecompLauncher ZIP from the owner's previously validated PS4 build, omitting the original JAR but containing private game-derived wooden-menu artwork. **NEVER publish that private ZIP**.

## Release blockers

- [ ] **Copyright and source provenance review:** confirm the right to redistribute any launcher artwork/icon/banner, original game-derived textures/font resources, modified port kit sources, and original game names/logos. The original JAR and derived translated code MUST NOT be included in the public source/release.
- [ ] **Dependency licenses:** confirm FidelityFX license notices and evaluate whether GPL-3.0 xBRZ sources are distributable as packaged, whether they are actually linked to this release, and whether additional license obligations apply. Current CMake/game does not list xBRZ sources as linked.
- [x] **Private asset generation implemented and technically tested:** the user's own JAR generates the menu font atlas, glyph metrics, wood background and Wumpa sprites on the player's PC on first launch, never bundling them in the ZIP. The JAR hash keys the cache. The new atlas is pixel-for-pixel identical to the earlier private atlas; wood differs by approximately 1.94% of pixels.
- [x] **Extracted RC4 distribution smoke-tested:** the five-file public candidate ZIP was unpacked in an isolated folder and launched with the owner's own JAR; its bundled helper generated all six private menu files in the chosen `{data}`-style menu folder. The game process remained running until deliberately closed. ZIP includes no JAR or artwork.
- [ ] **Visual parity confirmation:** user must verify that the auto-generated wooden menu looks and behaves like the previously approved build. Tune wood capture if necessary.
- [ ] **Player installation QA:** RC4 now includes both native host and its private-JAR artwork generator; the host was directly tested with the user's original JAR and created all six cache files on first launch. RC4 ZIP verification passed (5 entries, 0 JARs, 0 original graphics). Still validate RC3 in the RecompLauncher UI, first-run JAR import, saves/config backup, upgrade, uninstall and controller behavior. Green build-local validation alone does not prove official review approval.
- [ ] **Functional regression QA:** run extended gameplay through levels, compare visual filters and check all display/PS4/keyboard/Xbox controls. DS4 Bluetooth, native rumble, touchpad and motion functions have not been separately validated or implemented; decide whether to scope them out explicitly.
- [ ] Review the draft Pull Request, merge only when license and distribution audit is complete, and then submit to RecompLauncher.

Keep the owner's validated directory `Crash PS4 - VALIDADO 29-12-2026` **PRIVATE**: it contains an original game JAR. Never upload the entire directory or a ZIP of it. The public source must continue to require the player to provide their own game.
