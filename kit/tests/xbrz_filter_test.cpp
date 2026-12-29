#include "../host/xbrz_filter.h"
#include <cassert>
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <vector>

int main() {
    constexpr int w = 87, h = 159;
    std::vector<std::uint32_t> input(std::size_t(w) * h);
    for (int y = 0; y < h; ++y)
        for (int x = 0; x < w; ++x) {
            const int band = (x / 7 + y / 11 + ((x * y) % 13)) % 6;
            input[std::size_t(y) * w + x] = 0xff000000u |
                (std::uint32_t(band * 39) << 16) |
                (std::uint32_t((x * 9) % 256) << 8) |
                std::uint32_t((y * 11) % 256);
        }
    j2mehost::XbrzFilter cache;
    for (int factor = 2; factor <= 4; ++factor) {
        std::vector<std::uint32_t> ref(input.size() * std::size_t(factor) * factor);
        xbrz::scale(std::size_t(factor), input.data(), ref.data(), w, h,
                    xbrz::ColorFormat::ARGB_UNBUFFERED);
        bool changed = false;
        const auto* output = cache.apply(input.data(), w, h, factor, changed);
        if (!changed || !output) return 1;
        if (!std::equal(ref.begin(), ref.end(), output)) return 2; // parallel == serial
        const auto* again = cache.apply(input.data(), w, h, factor, changed);
        if (changed || again != output) return 3; // cached
    }
    // A changed frame must be prepared asynchronously and eventually match
    // the exact serial xBRZ result, without blocking the presentation path.
    input[140] ^= 0x00ffffffu;
    std::vector<std::uint32_t> expected(input.size() * 16);
    xbrz::scale(4, input.data(), expected.data(), w, h, xbrz::ColorFormat::ARGB_UNBUFFERED);
    std::this_thread::sleep_for(std::chrono::milliseconds(40));
    bool changed = false;
    cache.apply(input.data(), w, h, 4, changed); // enqueue background job
    if (changed) return 4;
    for (int tries = 0; tries < 100; ++tries) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        const auto* output = cache.apply(input.data(), w, h, 4, changed);
        if (changed) return std::equal(expected.begin(), expected.end(), output) ? 0 : 5;
    }
    return 6;
}
