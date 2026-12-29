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
- [x] Created and tested a repeatable asset-free RecompLauncher ZIP packer: `tools/package_recomplauncher.ps1`. A local RC2 ZIP contains exactly 4 entries, with 0 JARs and 0 original-game graphics; no public upload was performed.
- [x] Also prepared a **private-only** 8-file RecompLauncher ZIP from the owner's previously validated PS4 build, omitting the original JAR but containing private game-derived wooden-menu artwork. **NEVER publish that private ZIP**.

## Release blockers

- [ ] **Copyright and source provenance review:** confirm the right to redistribute any launcher artwork/icon/banner, original game-derived textures/font resources, modified port kit sources, and original game names/logos. The original JAR and derived translated code MUST NOT be included in the public source/release.
- [ ] **Dependency licenses:** confirm FidelityFX license notices and evaluate whether GPL-3.0 xBRZ sources are distributable as packaged, whether they are actually linked to this release, and whether additional license obligations apply. Current CMake/game does not list xBRZ sources as linked.
- [ ] **Visual parity and package preparation:** the clean source build uses font fallback when generated private JAR-derived metrics are not provided; reconstructing the exact original visual menu assets from the player's own JAR still needs an automated, tested local pipeline or an alternative independently authored asset strategy.
- [ ] **Player installation QA:** validate the future new Release ZIP with RecompLauncher installation, first-run JAR import, saves/config backup, upgrade, uninstall and controller behavior. The green build-local validation alone does not prove review approval or proper full release packaging.
- [ ] **Functional regression QA:** run extended gameplay through levels, compare visual filters and check all display/PS4/keyboard/Xbox controls. DS4 Bluetooth, native rumble, touchpad and motion functions have not been separately validated or implemented; decide whether to scope them out explicitly.
- [ ] Review the draft Pull Request, merge only when license and distribution audit is complete, and then submit to RecompLauncher.

Keep the owner's validated directory `Crash PS4 - VALIDADO 29-12-2026` **PRIVATE**: it contains an original game JAR. Never upload the entire directory or a ZIP of it. The public source must continue to require the player to provide their own game.
