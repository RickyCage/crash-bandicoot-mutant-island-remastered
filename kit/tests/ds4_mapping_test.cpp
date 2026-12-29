// Synthetic DS4/WinMM tests: no controller hardware required.
#include "win32_ds4.h"
#include <cassert>
#include <cmath>
int main() {
    using namespace j2mehost;
    assert(isDualShock4(L"Wireless Controller"));
    assert(isDualShock4(L"DUALSHOCK 4 Wireless Controller"));
    assert(!isDualShock4(L"Xbox 360 Controller"));
    assert(!isDualShock4(L"Generic USB Joystick"));
    JOYCAPSW caps{};
    caps.wXmin = 0; caps.wXmax = 65535;
    caps.wYmin = 0; caps.wYmax = 65535;
    JOYINFOEX s{};
    s.dwSize = sizeof(s);
    s.dwFlags = JOY_RETURNALL;
    s.dwXpos = 32767; s.dwYpos = 32767;
    s.dwPOV = JOY_POVCENTERED;
    auto pad = ds4ToPad(s, caps);
    assert(pad.buttons == 0);
    assert(std::fabs(pad.lx) < 0.001f && std::fabs(pad.ly) < 0.001f);
    s.dwButtons = (1u << 1) | (1u << 9) | (1u << 4); // Cross, Options, L1
    s.dwPOV = 4500; // up + right diagonal
    pad = ds4ToPad(s, caps);
    assert((pad.buttons & PadA) != 0);
    assert((pad.buttons & PadStart) != 0);
    assert((pad.buttons & PadLB) != 0);
    assert((pad.buttons & PadUp) != 0);
    assert((pad.buttons & PadRight) != 0);
    assert((pad.buttons & PadDown) == 0);
    s.dwButtons = (1u << 0) | (1u << 2) | (1u << 3); // Square, Circle, Triangle
    s.dwPOV = 18000; // down
    s.dwXpos = 65535; s.dwYpos = 0;
    pad = ds4ToPad(s, caps);
    assert((pad.buttons & (PadX | PadB | PadY)) == (PadX | PadB | PadY));
    assert((pad.buttons & PadDown) != 0);
    assert(pad.lx > .99f && pad.ly > .99f);
    s.dwXpos = 0; s.dwYpos = 65535;
    pad = ds4ToPad(s, caps);
    assert(pad.lx < -.99f && pad.ly < -.99f);
    return 0;
}
