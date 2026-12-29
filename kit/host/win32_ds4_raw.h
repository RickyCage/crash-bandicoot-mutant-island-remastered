// Decode native DualShock 4 HID reports supplied by Windows Raw Input.
// USB 0x01 and Bluetooth extended 0x11 are decoded; no DS4Windows required.
#pragma once
#include "host_core.h"
#include <cstdint>
#include <cstddef>

namespace j2mehost {
inline bool isSonyDualShock4(unsigned vendor, unsigned product) {
    return vendor == 0x054c && (product == 0x05c4 || product == 0x09cc || product == 0x0ba0);
}
inline bool decodeDualShock4Raw(const std::uint8_t* bytes, std::size_t length, PadState& pad) {
    if (!bytes || length < 10) return false;
    std::size_t offset = 0;
    if (bytes[0] == 0x01) {
        offset = 1; // USB report 0x01, or Bluetooth short report 0x01.
    } else if (bytes[0] == 0x11 && length >= 13) {
        offset = 3; // Bluetooth extended 0x11 (two extra header bytes).
    } else {
        return false;
    }
    if (length < offset + 9) return false;
    const auto axis = [](std::uint8_t v) -> float {
        return (static_cast<float>(v) - 127.5f) / 127.5f;
    };
    pad = {};
    pad.lx = axis(bytes[offset]);
    pad.ly = -axis(bytes[offset + 1]); // J2ME expects up-positive Y.
    const std::uint8_t face = bytes[offset + 4];
    const std::uint8_t triggers = bytes[offset + 5];
    const unsigned hat = face & 0x0f;
    // Clockwise: N, NE, E, SE, S, SW, W, NW. Hat 8 = released.
    if (hat <= 7) {
        if (hat == 7 || hat <= 1) pad.buttons |= PadUp;
        if (hat >= 1 && hat <= 3) pad.buttons |= PadRight;
        if (hat >= 3 && hat <= 5) pad.buttons |= PadDown;
        if (hat >= 5 && hat <= 7) pad.buttons |= PadLeft;
    }
    if (face & 0x10) pad.buttons |= PadX; // Square
    if (face & 0x20) pad.buttons |= PadA; // Cross
    if (face & 0x40) pad.buttons |= PadB; // Circle
    if (face & 0x80) pad.buttons |= PadY; // Triangle
    if (triggers & 0x01) pad.buttons |= PadLB;
    if (triggers & 0x02) pad.buttons |= PadRB;
    if ((triggers & 0x04) || bytes[offset + 7] > 60) pad.buttons |= PadLT;
    if ((triggers & 0x08) || bytes[offset + 8] > 60) pad.buttons |= PadRT;
    if (triggers & 0x10) pad.buttons |= PadBack;  // Share
    if (triggers & 0x20) pad.buttons |= PadStart; // Options
    if (triggers & 0x40) pad.buttons |= PadLS;
    if (triggers & 0x80) pad.buttons |= PadRS;
    return true;
}
} // namespace j2mehost
