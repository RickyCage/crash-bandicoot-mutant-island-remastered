# Release checklist — FINAL + PS4 source branch

## Completed

- [x] Select the actual owner-approved FINAL distribution as the source of truth.
- [x] Make immutable original FINAL plus separate test distribution and source copies.
- [x] Integrate the physically validated PS4 Raw Input implementation only.
- [x] Keep original game menu source and display settings unchanged.
- [x] Build MSVC Release successfully, 7/7 automated tests pass.
- [x] Check original FINAL distribution: 15/16 files unchanged; only game EXE replaced in the test copy.
- [x] Confirm user acceptance of PS4 controller working perfectly in this test copy.
- [x] Prepare a separate source-only Git branch with original game JAR, derived C++, Java and artwork excluded.
- [x] Create a private Recomp Launcher local-build test folder and ZIP from the **exact owner-approved FINAL + PS4 executable**, original wooden-menu files and manifest; do not upload this copyrighted-artwork test package.
- [x] Smoke-test the private local-build folder using the player's own JAR: game stayed running, settings file was created, and the package contained **zero JAR files**.
- [x] Add a source-integrity guard and CI workflow: verify original FINAL menu code hasn't changed, block accidental inclusion of original game files, and check the launch/save manifest.
- [x] Check current Recomp Launcher documentation: public code, release ZIP with its manifest, and no shipped game assets are required for listing. A private local-build test is not public-release validation.

## Pending — do NOT publish a new official Release yet

- [ ] Confirm policy and licensing for publishing the translated port and launcher components, icon/banner and third-party dependencies.
- [ ] Decide and test a legal way to retain **exact original wooden UI/bitmap glyph appearance** for external players without uploading proprietary game assets. Do not silently substitute a redesigned menu.
- [ ] Build and test an installation bundle that corresponds exactly to this final-based source branch, with required resources accounted for.
- [ ] Test full gameplay, menus, Display settings, saves/load, controller Xbox/PS4, install/reinstall and Recomp Launcher import.
- [ ] Merge only after source and distributable parity are established, then submit for Recomp Launcher review.

Keep `main`, the original v1.0.0 release, the actual FINAL directory and the private JAR untouched.
