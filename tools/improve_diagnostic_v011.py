from pathlib import Path
r=Path(r"D:\Projetos\Crash Bandicoot portkit")
host=r/"kit/host/host_win32.cpp"
sched=r/"kit/host/engine_sched.cpp"
def patch(file,old,new):
 s=file.read_text(encoding="utf-8")
 if new in s: print("ALREADY",file.name); return
 assert s.count(old)==1, (file.name,s.count(old),old[:80])
 bak=file.with_suffix(file.suffix+".before-diag-v011")
 if not bak.exists():bak.write_text(s,encoding="utf-8")
 file.write_text(s.replace(old,new),encoding="utf-8")
 print("PATCHED",file.name)
patch(sched,
'''void gameThread(void*) {
    try {
        if (g_runnable != nullptr) g_config.run(g_runnable);''',
'''void gameThread(void*) {
    hostLog("DIAG: game fiber entered");
    bool normalCompletion = false;
    try {
        if (g_runnable != nullptr) g_config.run(g_runnable);''')
patch(sched,
'''    } catch (JavaThrow& e) {
        hostLog("game thread ended: " + jutf8(e.ex->toString()));
    }
    g_threadDone = true;''',
'''        normalCompletion = true;
    } catch (JavaThrow& e) {
        hostLog("DIAG: UNCAUGHT GAME THREAD JAVA EXCEPTION: " + jutf8(e.ex->toString()));
    } catch (const std::exception& e) {
        hostLog(std::string("DIAG: UNCAUGHT GAME THREAD C++ EXCEPTION: ") + e.what());
    } catch (...) {
        hostLog("DIAG: UNCAUGHT GAME THREAD UNKNOWN EXCEPTION");
    }
    if (normalCompletion) hostLog("DIAG: GAME THREAD RETURNED NORMALLY");
    g_threadDone = true;''')
patch(host,
'#include <exception>',
'''#include <exception>
#include <dbghelp.h>
#pragma comment(lib, "dbghelp.lib")
namespace j2me { extern void (*g_throwHook)(const char* kind); }''')
patch(host,
'''void diagTerminate() {
    diagRaw(L"UNHANDLED C++ TERMINATE", 0);
    std::abort();
}
std::multimap<long long, std::wstring> g_shots;''',
'''void diagTerminate() {
    diagRaw(L"UNHANDLED C++ TERMINATE", 0);
    std::abort();
}
// Keep the last Java throw sites to diagnose gameplay failures even when caught.
// Crash's J2ME runtime uses this hook before raising JavaThrow.
LONG g_javaThrowCount = 0;
void diagJavaThrow(const char* kind) {
    if (g_javaThrowCount++ > 800) return; // avoid excessive logs on pathological loops
    char line[512];
    const int n = snprintf(line, sizeof(line), "DIAG: JAVA THROW #%ld %s tick=%lld gameState=%ld",
                           g_javaThrowCount, kind ? kind : "unknown", g_diagTick, g_diagGameState);
    if (n > 0) j2me::hostLog(line);
    // Record raw call addresses of throw origin in the diagnostic, for later PDB lookup.
    // No symbol loading is performed here (it could perturb the timing of the game).
    if (g_diagFile.empty()) return;
    void* frames[10] = {};
    const USHORT count = CaptureStackBackTrace(1, 10, frames, nullptr);
    HANDLE f = CreateFileW(g_diagFile.c_str(), FILE_APPEND_DATA, FILE_SHARE_READ,
                           nullptr, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, nullptr);
    if (f == INVALID_HANDLE_VALUE) return;
    char out[512]; int at = snprintf(out, sizeof(out),
        "JAVA THROW %s tick=%lld state=%ld stack:", kind ? kind : "unknown", g_diagTick, g_diagGameState);
    for (USHORT i=0; i<count && i<8 && at>0 && at<350; ++i)
        at += snprintf(out+at, sizeof(out)-at, " %p", frames[i]);
    if (at>0 && at<490) { out[at++]='\\r';out[at++]='\\n';DWORD written=0;WriteFile(f,out,static_cast<DWORD>(at),&written,nullptr); }
    CloseHandle(f);
}
std::multimap<long long, std::wstring> g_shots;''')
patch(host,
'''    std::set_terminate(diagTerminate);
    diagRaw(L"GAME START REQUESTED");''',
'''    std::set_terminate(diagTerminate);
    j2me::g_throwHook = diagJavaThrow;
    diagRaw(L"GAME START REQUESTED");''')
print("Diagnostic v0.11 adds game thread reason and Java throw stacks")
