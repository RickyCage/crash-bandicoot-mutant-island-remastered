"""CI guard: never ship original J2ME files or silently replace approved FINAL menu.

This verifies the *tracked files* and manifest, not distribution rights. Existing
launcher artwork must still be independently reviewed before a public release.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
APPROVED_UI_SHA256 = "32c471e9bfecf57cf170516e037e597e97786824a6dbab8d96ea9328a09cbe9d"
GUARD = """#if __has_include("crash_original_font_metrics.h")
#include "crash_original_font_metrics.h"
#else
// Build-time fallback only: private JAR-derived font metrics are NOT public.
// The original font is loaded when the owner builds with the original header.
struct CrashGlyphMetric { int x,y,w,h,dy,advance; };
static const std::string kCrashOriginalAlphabet = "";
static constexpr CrashGlyphMetric kCrashOriginalGlyphs[] = {{0,0,0,0,0,0}};
#endif"""
ORIGINAL_INCLUDE = '#include "crash_original_font_metrics.h"'

def fail(message: str) -> None:
    raise AssertionError(message)

def tracked() -> list[str]:
    data = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"])
    return [p.decode("utf-8").replace("\\", "/") for p in data.split(b"\x00") if p]

def verify() -> None:
    files = tracked()
    forbidden_dirs = (
        "roms/", "cb/src/", "cb/decompiled/", "cb/extracted/", "cb/analysis/",
        "cb/port/gen/", "cb/port/build/", "cb/port/dist/",
    )
    forbidden_exts = (
        ".jar", ".jad", ".class", ".exe", ".dll", ".rms", ".sav", ".ppm",
        ".bmp", ".wav", ".mid", ".ogg", ".mp3", ".7z", ".zip", ".pdb",
    )
    allowed_art = {
        "assets/banner.png", "cb/port/launcher/assets/banner.jpg",
        "cb/port/launcher/assets/crashmutantisland.ico",
    }
    for path in files:
        lower = path.lower()
        if lower.startswith(forbidden_dirs) or lower.endswith(forbidden_exts):
            fail(f"Original game/build artifact tracked: {path}")
        if lower.endswith((".png", ".jpg", ".jpeg", ".ico")) and path not in allowed_art:
            fail(f"Unreviewed image tracked: {path}")
    for path in (
        "kit/build/build.bat", "kit/build/vcvars.bat",
        "kit/build/vcenv.py", "kit/host/win32_ds4_raw.h",
        "kit/tests/ds4_raw_test.cpp", "recomplauncher.json",
    ):
        if path not in files:
            fail(f"Missing critical source/build file: {path}")
    if "kit/host/menu_assets_generator.h" in files:
        fail("Experimental menu reconstruction must not return")
    ui = (ROOT / "cb/port/engine/crash_options_ui.h").read_text(encoding="utf-8")
    if ui.count(GUARD) != 1:
        fail("Unexpected modifications to original font include guard")
    approved = ui.replace(GUARD, ORIGINAL_INCLUDE).replace("\r\n", "\n")
    actual = hashlib.sha256(approved.encode("utf-8")).hexdigest()
    if actual != APPROVED_UI_SHA256:
        fail("Menu code differs from the owner-approved FINAL; do not redesign it")
    manifest = json.loads((ROOT / "recomplauncher.json").read_text(encoding="utf-8"))
    start = manifest["start"]
    if manifest.get("format") != 1:
        fail("Wrong Recomp Launcher manifest format")
    if start.get("program") != ["bin/crash_mutant_island.exe"]:
        fail("Wrong game executable path")
    expected_args = ["--jar", "{input:game}", "--save-dir", "{data}/saves",
                     "--config", "{data}/settings.ini"]
    if start.get("args") != expected_args or manifest.get("saves") != ["{data}/saves"]:
        fail("Recomp Launcher launch/save contract changed")
    print(f"PUBLIC SOURCE PASS: {len(files)} tracked files, no original game files")
    print("APPROVED MENU PASS: source matches the original FINAL aside from build guard")
    print("MANIFEST PASS: JAR input, original native EXE and managed saves")
    print("NOTE: Existing launcher artwork and licensing still require human review.")

if __name__ == "__main__":
    try:
        verify()
    except (AssertionError, OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        print(f"PUBLIC SOURCE FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
