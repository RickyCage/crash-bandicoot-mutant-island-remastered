// DualShock 4 fallback for the Win32 host via WinMM joystick polling.
// XInput remains preferred (e.g. when DS4Windows emulates an Xbox controller).
// WinMM exposes DS4 USB/Bluetooth devices as "Wireless Controller" on many drivers.
// No third-party driver or DS4Windows installation is required for recognized devices.
#pragma once
#include "host_core.h"
#include <windows.h>
#include <mmsystem.h>
#include <algorithm>
#include <cwctype>
#include <string>

namespace j2mehost {
inline bool isDualShock4(const wchar_t* product) {
    if (!product) return false;
    std::wstring name(product);
    std::transform(name.begin(), name.end(), name.begin(),
                   [](wchar_t c) { return static_cast<wchar_t>(std::towlower(c)); });
    return name.find(L"wireless controller") != std::wstring::npos ||
           name.find(L"dualshock 4") != std::wstring::npos ||
           name.find(L"dualshock4") != std::wstring::npos;
}
inline float ds4Axis(DWORD value, UINT min, UINT max, bool invert = false) {
    if (max <= min) return 0.f;
    const double v = std::clamp((static_cast<double>(value) - min) /
                                    (static_cast<double>(max) - min), 0.0, 1.0);
    return static_cast<float>(invert ? 1.0 - v * 2.0 : v * 2.0 - 1.0);
}
inline PadState ds4ToPad(const JOYINFOEX& state, const JOYCAPSW& caps) {
    PadState pad{};
    // Standard DirectInput button order: Square, Cross, Circle, Triangle,
    // L1, R1, L2, R2, Share, Options, L3, R3.
    const DWORD buttons = state.dwButtons;
    const auto button = [buttons](int index) { return (buttons & (1u << index)) != 0; };
    if (button(0)) pad.buttons |= PadX;     // Square -> Xbox X
    if (button(1)) pad.buttons |= PadA;     // Cross -> Xbox A
    if (button(2)) pad.buttons |= PadB;     // Circle -> Xbox B
    if (button(3)) pad.buttons |= PadY;     // Triangle -> Xbox Y
    if (button(4)) pad.buttons |= PadLB;
    if (button(5)) pad.buttons |= PadRB;
    if (button(6)) pad.buttons |= PadLT;
    if (button(7)) pad.buttons |= PadRT;
    if (button(8)) pad.buttons |= PadBack;  // Share
    if (button(9)) pad.buttons |= PadStart; // Options
    if (button(10)) pad.buttons |= PadLS;
    if (button(11)) pad.buttons |= PadRS;

    // POV is hundredths of a degree; 0=up, 9000=right. Diagonals work.
    if (state.dwPOV != JOY_POVCENTERED && state.dwPOV <= 35999) {
        const DWORD p = state.dwPOV;
        if (p >= 31500 || p < 4500) pad.buttons |= PadUp;
        if (p >= 4500 && p < 13500) pad.buttons |= PadRight;
        if (p >= 13500 && p < 22500) pad.buttons |= PadDown;
        if (p >= 22500 && p < 31500) pad.buttons |= PadLeft;
    }
    pad.lx = ds4Axis(state.dwXpos, caps.wXmin, caps.wXmax);
    pad.ly = ds4Axis(state.dwYpos, caps.wYmin, caps.wYmax, true);
    return pad;
}
} // namespace j2mehost
