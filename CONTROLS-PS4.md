# PlayStation 4 controller (DualShock 4) — experimental native input

The Windows port now has a **WinMM joystick fallback** for a DualShock 4 reported to Windows as `Wireless Controller` or `DUALSHOCK 4`. It works alongside the existing XInput path, **without requiring DS4Windows** on supported Windows drivers. When an XInput device is present, it takes priority so virtual Xbox devices are not doubled.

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

**Current limitation:** no native vibration, right-stick action, touchpad or motion input is implemented. Bluetooth and USB depend on how the controller/driver exposes the WinMM joystick. Some drivers may only expose DS4 via HID, in which case a HID/SDL backend is still needed.

## Validation

- Native x64 C++ build succeeded with the private, previously generated game source.
- All **6/6 automated tests passed**, including synthetic DualShock 4 button, D-pad diagonals, stick center, and full travel.
- A **real physical DualShock 4 via USB and Bluetooth has not yet been tested**. Do not advertise full plug-and-play compatibility as confirmed.
- The public Release v1.0.0 is unchanged and therefore does not contain this experimental functionality.

## Physical acceptance test

On a Windows PC, connect the DualShock 4 via USB without DS4Windows, then separately via Bluetooth. In the new development build check movement, jump, options, pause, D-pad, stick center/deadzone, disconnection, reconnection, and that Xbox control input still works. Report the recognized product name and Windows version if it does not connect.
