# DualShock 4 support in the owner-approved FINAL edition

The PS4 input system was transplanted into the **original FINAL native host**. The game menu and settings renderer were not changed.

- Sony DualShock 4 USB Raw Input (known VID 054C, PID 09CC/05C4/0BA0).
- Recognized WinMM fallback where supported.
- Existing XInput devices (Xbox and virtual Xbox controllers) take priority.
- Square = X, Cross = A, Circle = B, Triangle = Y; L1/R1, L2/R2, Share, Options, D-pad and left stick mapped to the port's existing gamepad actions.
- The test owner confirmed a real physical DS4 works perfectly in the FINAL + PS4 Windows build.
- 7/7 native tests passed. Native DS4 rumble, touchpad, motion and Bluetooth pairing have **not** been independently confirmed.

The public source adds only DS4 input handling and unit tests. No new visual layout or menu content is part of the implementation.
