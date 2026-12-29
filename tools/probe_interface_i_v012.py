"""Add a headless test for the exact Java i interface dispatch (ap/ab/z)."""
from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\host\engine_check.cpp")
s=p.read_text(encoding="utf-8")
if "--probe-interface-i" in s: print("already");raise SystemExit()
bk=p.with_suffix(".cpp.before-i-probe-v012")
if not bk.exists():bk.write_text(s,encoding="utf-8")
def patch(old,new):
 global s
 assert s.count(old)==1, (old,s.count(old))
 s=s.replace(old,new)
patch('#include "engine_api.h"','#include "engine_api.h"\n#include "game_gen.h"')
patch('bool describe = false, interpolation = false, inputBuffer = false, verifyReplay = false, optionsMenu = false, portrait = false;',
'bool describe = false, interpolation = false, inputBuffer = false, verifyReplay = false, optionsMenu = false, portrait = false, probeInterfaceI = false;')
patch('else if (a == "--describe") describe = true;',
'else if (a == "--describe") describe = true;\n        else if (a == "--probe-interface-i") probeInterfaceI = true;')
patch('    gameapi::start(seed, true);\n    if (!fontsPath.empty()) {',
'''    gameapi::start(seed, true);
    if (probeInterfaceI) {
        try {
            using namespace j2me;
            auto ap0 = Ref<ap>(new ap());
            auto ab0 = Ref<ab>(new ab());
            auto z0 = Ref<z>(new z());
            Ref<Object> grabber = jcast<Ref<Object>>(ap0);
            Ref<Object> abObj = jcast<Ref<Object>>(ab0);
            Ref<Object> zObj = jcast<Ref<Object>>(z0);
            if (s::portIActive(grabber) != false || s::portIAction(grabber, false) != 46) {
                std::fprintf(stderr, "FAIL: ap interface i bridge\\n"); return 7;
            }
            if (s::portIActive(abObj) != false || s::portIAction(abObj, false) != 45) {
                std::fprintf(stderr, "FAIL: ab interface i bridge\\n"); return 8;
            }
            if (s::portIActive(zObj) != true || s::portIAction(zObj, false) != 66) {
                std::fprintf(stderr, "FAIL: z interface i bridge\\n"); return 9;
            }
            std::printf("PASS: Java interface i virtual methods on grabber ap and enemies ab/z\\n");
            return 0;
        } catch (j2me::JavaThrow& e) {
            std::fprintf(stderr, "FAIL: interface i Java exception: %s\\n",
                         j2me::jutf8(e.ex->toString()).c_str());
            return 10;
        }
    }
    if (!fontsPath.empty()) {''')
p.write_text(s,encoding="utf-8")
print("installed explicit interface i regression test")
