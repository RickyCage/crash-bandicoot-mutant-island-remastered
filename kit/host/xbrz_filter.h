// Original xBRZ algorithm by Zenju (GPLv3), applied only to the native
// Windows presentation. The original game framebuffer/JAR stay unchanged.
#pragma once
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstring>
#include <future>
#include <thread>
#include <vector>
#include <windows.h>
#include "../third_party/xbrz/xbrz.h"

namespace j2mehost {
class XbrzFilter {
    std::vector<std::uint32_t> submitted_;
    std::vector<std::uint32_t> ready_;
    std::future<std::vector<std::uint32_t>> pending_;
    int width_ = 0, height_ = 0, factor_ = 0;
    ULONGLONG lastSubmit_ = 0;

    static void render(const std::vector<std::uint32_t>& src,
                       std::vector<std::uint32_t>& dst, int width, int height, int factor) {
        // xBRZ supports concurrent disjoint row slices. Four slices worked
        // better than eight on the target CPU and are pixel-identical to serial.
        const unsigned cores = std::max(1u, std::thread::hardware_concurrency());
        const int slices = height >= 128 ? int(std::min(4u, cores)) : 1;
        std::vector<std::thread> jobs;
        jobs.reserve(size_t(slices - 1));
        for (int i = 0; i + 1 < slices; ++i) {
            const int first = height * i / slices;
            const int last = height * (i + 1) / slices;
            jobs.emplace_back([&, first, last] {
                xbrz::scale(size_t(factor), src.data(), dst.data(), width, height,
                            xbrz::ColorFormat::ARGB_UNBUFFERED, xbrz::ScalerCfg(), first, last);
            });
        }
        xbrz::scale(size_t(factor), src.data(), dst.data(), width, height,
                    xbrz::ColorFormat::ARGB_UNBUFFERED, xbrz::ScalerCfg(),
                    height * (slices - 1) / slices, height);
        for (auto& job : jobs) job.join();
    }

public:
    // changed = true only when the Direct3D texture needs a new upload.
    const std::uint32_t* apply(const std::uint32_t* pixels, int width, int height,
                               int factor, bool& changed) {
        changed = false;
        if (!pixels || width <= 0 || height <= 0 || factor < 2 || factor > 4) return nullptr;
        const size_t n = size_t(width) * height;
        const bool resized = width_ != width || height_ != height || factor_ != factor;
        const ULONGLONG now = GetTickCount64();
        if (resized) {
            if (pending_.valid()) pending_.wait();
            pending_ = {};
            width_ = width; height_ = height; factor_ = factor;
            submitted_.assign(pixels, pixels + n);
            ready_.resize(n * size_t(factor) * factor);
            render(submitted_, ready_, width, height, factor);
            lastSubmit_ = now;
            changed = true;
            return ready_.data();
        }
        if (pending_.valid() &&
            pending_.wait_for(std::chrono::milliseconds(0)) == std::future_status::ready) {
            ready_ = pending_.get();
            changed = true;
        }
        // Keep at most one pending job; do not block the 60/120/240 Hz presenter
        // while an xBRZ upscale is being prepared on an internal worker thread.
        if (!pending_.valid() && now - lastSubmit_ >= 32 &&
            (submitted_.size() != n ||
             std::memcmp(submitted_.data(), pixels, n * sizeof(std::uint32_t)) != 0)) {
            submitted_.assign(pixels, pixels + n);
            auto snapshot = submitted_;
            lastSubmit_ = now;
            pending_ = std::async(std::launch::async,
                [snapshot = std::move(snapshot), width, height, factor]() {
                    std::vector<std::uint32_t> dst(size_t(width) * height * factor * factor);
                    render(snapshot, dst, width, height, factor);
                    return dst;
                });
        }
        return ready_.data();
    }
};
}
