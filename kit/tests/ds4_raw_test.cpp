// Synthetic USB and Bluetooth input reports for native DualShock 4 Raw Input.
#include "win32_ds4_raw.h"
#include <cassert>
#include <cmath>
#include <cstdint>
int main() {
    using namespace j2mehost;
    assert(isSonyDualShock4(0x054c, 0x09cc));
    assert(isSonyDualShock4(0x054c, 0x05c4));
    assert(!isSonyDualShock4(0x045e, 0x09cc));
    PadState p{};
    const std::uint8_t neutral[10] = {1, 127, 128, 127, 128, 8, 0, 0, 0, 0};
    assert(decodeDualShock4Raw(neutral, sizeof(neutral), p));
    assert(p.buttons == 0 && std::fabs(p.lx) < .02f && std::fabs(p.ly) < .02f);
    const std::uint8_t active[10] = {1, 255, 0, 128, 128, 0x31, 0x21, 0, 0, 0};
    assert(decodeDualShock4Raw(active, sizeof(active), p));
    assert((p.buttons & (PadA | PadX)) == (PadA | PadX));
    assert((p.buttons & PadUp) && (p.buttons & PadRight));
    assert((p.buttons & PadLB) && (p.buttons & PadStart));
    assert(p.lx > .99f && p.ly > .99f);
    std::uint8_t bt[80] = {};
    bt[0] = 0x11; bt[1] = 0xc0; bt[2] = 0;
    bt[3] = 0; bt[4] = 255;
    bt[7] = 0xc4; // D-pad S, Circle+Triangle
    bt[8] = 0x06; // R1 + L2
    assert(decodeDualShock4Raw(bt, sizeof(bt), p));
    assert((p.buttons & PadDown) && (p.buttons & PadB) && (p.buttons & PadY));
    assert((p.buttons & PadRB) && (p.buttons & PadLT));
    assert(p.lx < -.99f && p.ly < -.99f);
    const std::uint8_t bad[] = {0xff, 0, 0, 0};
    assert(!decodeDualShock4Raw(bad, sizeof(bad), p));
    return 0;
}