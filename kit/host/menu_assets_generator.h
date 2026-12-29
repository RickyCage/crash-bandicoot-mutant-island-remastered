// Generates menu sprites only on the player's PC, using the player's own JAR.
// No original artwork is compiled or bundled with the public binary.
#pragma once
#include <array>
#include <algorithm>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <string>
#include <vector>

namespace menuassets {
namespace fs = std::filesystem;
inline constexpr char kAlphabet[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 /:.-+()#%*?_";
inline constexpr char kVersion[] = "jar-menu-assets-v2";

inline bool writeBmp(const fs::path& path, const std::vector<std::uint32_t>& pixels, int w, int h) {
    if (w <= 0 || h <= 0 || pixels.size() != std::size_t(w) * h) return false;
    const int stride = (w * 3 + 3) & ~3;
    const std::uint32_t size = std::uint32_t(54 + stride * h);
    std::ofstream out(path, std::ios::binary);
    if (!out) return false;
    auto put16 = [&out](std::uint16_t x) {
        const unsigned char v[] = {static_cast<unsigned char>(x), static_cast<unsigned char>(x >> 8)};
        out.write(reinterpret_cast<const char*>(v), 2);
    };
    auto put32 = [&out](std::uint32_t x) {
        const unsigned char v[] = {static_cast<unsigned char>(x), static_cast<unsigned char>(x >> 8),
                                   static_cast<unsigned char>(x >> 16), static_cast<unsigned char>(x >> 24)};
        out.write(reinterpret_cast<const char*>(v), 4);
    };
    put16(0x4d42); put32(size); put16(0); put16(0); put32(54);
    put32(40); put32(std::uint32_t(w)); put32(std::uint32_t(-h));
    put16(1); put16(24); put32(0); put32(std::uint32_t(stride * h));
    put32(2835); put32(2835); put32(0); put32(0);
    std::vector<unsigned char> row(std::size_t(stride), 0);
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            const std::uint32_t c = pixels[std::size_t(y) * w + x];
            row[std::size_t(x) * 3] = static_cast<unsigned char>(c);
            row[std::size_t(x) * 3 + 1] = static_cast<unsigned char>(c >> 8);
            row[std::size_t(x) * 3 + 2] = static_cast<unsigned char>(c >> 16);
        }
        out.write(reinterpret_cast<const char*>(row.data()), row.size());
    }
    return bool(out);
}

inline std::vector<std::uint32_t> crop(const std::vector<std::uint32_t>& pixels,
                                      int width, int height, int sx, int sy, int w, int h) {
    std::vector<std::uint32_t> result(std::size_t(w) * h, 0xff2656a6u);
    for (int y = 0; y < h; ++y) for (int x = 0; x < w; ++x) {
        const int px = sx + x, py = sy + y;
        if (px >= 0 && py >= 0 && px < width && py < height)
            result[std::size_t(y) * w + x] = pixels[std::size_t(py) * width + px];
    }
    return result;
}

inline bool generate(const fs::path& output,
                     const std::vector<std::uint32_t>& font, int fw, int fh,
                     const std::vector<std::uint32_t>& frame, const std::vector<std::uint32_t>& shifted, int w, int h, const std::string& jarHash) {
    if (fw != 480 || fh != 145 || w != 740 || h != 416 ||
        font.size() != std::size_t(fw) * fh || frame.size() != std::size_t(w) * h || shifted.size() != frame.size())
        return false;
    std::error_code ec;
    fs::create_directories(output, ec);
    if (ec) return false;
    // Metadata is built from the J2ME renderer's actual glyph pixels, not a
    // different desktop font. Coordinates are relative to the 480x145 atlas.
    std::ofstream metrics(output / "crash_original_font_metrics.txt", std::ios::binary);
    if (!metrics) return false;
    metrics << kVersion << '\n' << kAlphabet << '\n';
    for (std::size_t k = 0; k < sizeof(kAlphabet) - 1; ++k) {
        const int originX = int(k % 16) * 30, originY = int(k / 16) * 29;
        int left = 30, top = 29, right = 0, bottom = 0;
        for (int y = 0; y < 29; ++y) for (int x = 0; x < 30; ++x) {
            if ((font[std::size_t(originY + y) * fw + originX + x] & 0xffffffu) == 0xff00ffu) continue;
            left = std::min(left, x); top = std::min(top, y);
            right = std::max(right, x + 1); bottom = std::max(bottom, y + 1);
        }
        if (left == 30) metrics << originX << " " << originY << " 0 0 0 5\n";
        else metrics << originX + left << " " << originY + top << " "
                     << right - left << " " << bottom - top << " " << top - 8
                     << " " << right - left + 2 << "\n";
    }
    metrics.close();
    if (!metrics || !writeBmp(output / "crash_original_font.bmp", font, fw, fh)) return false;

    // The original J2ME pause/options menu is composed of repeated wood
    // planks. Sample blank rows from the game-rendered native menu.
    // Row 112 contains the first highlighted item in the initial screenshot.
    // Sample the same plank after shifting the selection down one row.
    std::vector<std::uint32_t> wood(std::size_t(w) * h, 0xff2656a6u);
    constexpr int sources[] = {86, 112, 139, 311, 338, 364};
    for (int band = 0, y = 5; y < h; y += 26, ++band) {
        const int sourceY = sources[band % 6];
        for (int delta = 0; delta < 26 && y + delta < h && sourceY + delta < h; ++delta)
            std::copy_n((sourceY == 112 ? shifted : frame).begin() + std::size_t(sourceY + delta) * w, w,
                        wood.begin() + std::size_t(y + delta) * w);
    }
    for (int y = 392; y < h; ++y)
        std::copy_n(frame.begin() + std::size_t(y) * w, w, wood.begin() + std::size_t(y) * w);
    if (!writeBmp(output / "crash_original_wood.bmp", wood, w, h)) return false;
    // Wumpa apples in the highlighted row, captured from the same user's
    // live J2ME menu screenshot (rather than downloaded image resources).
    if (!writeBmp(output / "crash_apple_left.bmp", crop(frame, w, h, 28, 112, 29, 27), 29, 27) ||
        !writeBmp(output / "crash_apple_right.bmp", crop(frame, w, h, 683, 112, 29, 27), 29, 27))
        return false;
    std::ofstream ready(output / "menu-ready.txt", std::ios::binary);
    ready << kVersion << '\n' << jarHash << '\n';
    return bool(ready);
}
inline bool valid(const fs::path& folder, const std::string& expectedJarHash) {
    std::ifstream marker(folder / "menu-ready.txt");
    std::string version;
    if (!std::getline(marker, version) || version != kVersion) return false;
    std::string jarHash;
    if (!std::getline(marker, jarHash) || jarHash != expectedJarHash) return false;
    for (const char* file : {"crash_original_wood.bmp", "crash_apple_left.bmp",
                              "crash_apple_right.bmp", "crash_original_font.bmp",
                              "crash_original_font_metrics.txt"}) {
        std::error_code ec;
        if (fs::file_size(folder / file, ec) < 100 || ec) return false;
    }
    return true;
}
} // namespace menuassets
