# PlayStation 4 controller (DualShock 4) — experimental native input

The Windows port now has a **native Windows Raw Input HID path** for Sony DualShock 4 controllers (VID 054C, PID 05C4/09CC/0BA0), with a secondary WinMM joystick fallback. It works alongside the existing XInput path, **without requiring DS4Windows** on supported Windows drivers. When an XInput device is present, it takes priority so virtual Xbox devices are not doubled. This Raw Input path replaces the original experimental WinMM-only attempt, which failed to recognize the owner's physical USB controller.

## Button mapping

| PS4 | Internal binding (Xbox labels in settings) |
| --- | --- |
| Cross | A |
| Circle | B |
| Square | X |
| Triangle | Y |
| L1 / R1 | LB / RB |
| L2 / R2 | LT / RT |
| Share | Back |
| Options | Start |
| L3 / R3 | LS / RS |
| D-pad | Directional buttons |
| Left analog stick | Movement |

**Current limitation:** no native vibration, right-stick action, touchpad or motion input is implemented. USB uses the Windows HID Raw Input device when available; extended Bluetooth report 0x11 has a decoder but has not been tested on actual Bluetooth hardware. WinMM is only a secondary fallback.

## Validation

- Native x64 C++ build succeeded with the private, previously generated game source.
- All **7/7 automated tests passed**, including synthetic DualShock 4 HID USB/Bluetooth report decoding, WinMM mappings, D-pad diagonals, stick center and full travel.
- The owner's actual USB DualShock 4 (Sony VID 054C, PID 09CC, HID usage 0x05) was enumerated, and a separate Windows Raw Input probe captured **873 genuine 64-byte USB reports** in about 3.5 seconds. This verifies OS-level report access. The project owner subsequently **confirmed that the physical DualShock 4 works inside the game in local test build 3**. Bluetooth-specific pairing and reconnection are not separately confirmed.
- The previous WinMM-only test failed to recognize the same controller. The Raw Input implementation in local test build 3 is **confirmed working by the owner**. Do not generalize that single hardware result to all DS4 hardware and Bluetooth environments.
- The public Release v1.0.0 and original FINAL build remain unchanged. This experimental functionality is only in a separate local test package and development branch.

## Physical acceptance test

On a Windows PC, connect the DualShock 4 via USB without DS4Windows, then separately via Bluetooth. In the new development build check movement, jump, options, pause, D-pad, stick center/deadzone, disconnection, reconnection, and that Xbox control input still works. Report the recognized product name and Windows version if it does not connect.

## Menu regression fixed in test 3

The first DS4 test build showed a wooden menu with no labels because the sanitized public build intentionally excluded the JAR-derived `crash_original_font_metrics.h`, but the UI entered the custom sprite-font path whenever `crash_original_font.bmp` existed. The missing glyph alphabet meant nothing was drawn. The host now switches to Windows-font fallback when glyph metadata is unavailable. For the owner's private test binary, the original locally generated font-metrics header is supplied privately during compilation, restoring the original Crash glyphs. No game-derived header has been committed. The change was rebuilt with **7/7 tests passing**, and the owner's original FINAL binary hash was verified unchanged. **The owner visually confirmed the pause/options menu is restored in local test build 3.**
