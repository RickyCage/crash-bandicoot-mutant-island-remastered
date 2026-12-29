from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit")
host=root/"kit/host/host_win32.cpp"
glue=root/"native-port/cb/port/engine/engine_glue.cpp"
def patch(p,old,new):
 s=p.read_text(encoding="utf-8")
 if new in s:print("ALREADY",p.name);return
 n=s.count(old)
 if n!=1:raise RuntimeError(f"{p.name}: count={n}: {old[:100]!r}")
 bak=p.with_suffix(p.suffix+".before-diagnostic-v010")
 if not bak.exists():bak.write_text(s,encoding="utf-8")
 p.write_text(s.replace(old,new),encoding="utf-8")
 print("PATCHED",p.name)
# Stop unexplained normal game exits from being indistinguishable from a host crash.
patch(glue,
'void hostQuit() { g_quit = true; }',
'void hostQuit() { hostLog("DIAG: game requested exit via hostQuit"); g_quit = true; }')
patch(glue,
'    if (!sched::runTick()) g_quit = true;',
'    if (!sched::runTick()) { hostLog("DIAG: scheduler stopped at gameState=" + std::to_string(gameState())); g_quit = true; }')
patch(host,
'#include <cwchar>',
'#include <cwchar>\n#include <exception>')
patch(host,
'''long long g_tickCount = 0;
std::multimap<long long, std::wstring> g_shots;''',
'''long long g_tickCount = 0;
// The diagnostic file is local to this test build's bin directory, not a service.
std::wstring g_diagFile;
volatile long long g_diagTick = 0;
volatile LONG g_diagGameState = -1;
volatile LONG g_diagExceptionCode = 0;
double g_nextDiagSnapshot = 0.0;

void diagRaw(const wchar_t* label, DWORD exceptionCode = 0) {
    if (g_diagFile.empty()) return;
    HANDLE file = CreateFileW(g_diagFile.c_str(), FILE_APPEND_DATA, FILE_SHARE_READ,
                              nullptr, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, nullptr);
    if (file == INVALID_HANDLE_VALUE) return;
    char buffer[480];
    SYSTEMTIME when; GetLocalTime(&when);
    const int n = snprintf(buffer, sizeof(buffer),
        "[%04u-%02u-%02u %02u:%02u:%02u] %ls | tick=%lld state=%ld exception=0x%08lX\\r\\n",
        when.wYear, when.wMonth, when.wDay, when.wHour, when.wMinute, when.wSecond,
        label, g_diagTick, g_diagGameState, exceptionCode);
    if (n > 0) { DWORD written=0; WriteFile(file, buffer, static_cast<DWORD>(std::min(n, static_cast<int>(sizeof(buffer)-1))), &written, nullptr); }
    CloseHandle(file);
}
LONG WINAPI diagUnhandled(EXCEPTION_POINTERS* ex) {
    g_diagExceptionCode = ex && ex->ExceptionRecord ? ex->ExceptionRecord->ExceptionCode : 0;
    diagRaw(L"UNHANDLED WINDOWS EXCEPTION", g_diagExceptionCode);
    return EXCEPTION_CONTINUE_SEARCH; // keep Windows error reporting behavior
}
void diagTerminate() {
    diagRaw(L"UNHANDLED C++ TERMINATE", 0);
    std::abort();
}
std::multimap<long long, std::wstring> g_shots;''')
patch(host,
'''    defaultBindings(g_settings);
    g_saveDir = userDir();''',
'''    defaultBindings(g_settings);
    g_saveDir = userDir();
    // Crash diagnostic uses no resident task, Windows service or external monitor.
    g_diagFile = exeDir() + L"\\\\Crash-Diagnostico-v0.10.txt";
    SetUnhandledExceptionFilter(diagUnhandled);
    std::set_terminate(diagTerminate);
    diagRaw(L"GAME START REQUESTED");''')
patch(host,
'''            ++g_tickCount;
            gameapi::tick();
            afterTick();''',
'''            ++g_tickCount;
            g_diagTick = g_tickCount;
            gameapi::tick();
            g_diagGameState = gameapi::gameState();
            afterTick();''')
patch(host,
'''        if (t - fpsWindowStart >= 0.5) {''',
'''        if (t >= g_nextDiagSnapshot) {
            diagRaw(L"HEARTBEAT - game running");
            g_nextDiagSnapshot = t + 5.0;
        }
        if (t - fpsWindowStart >= 0.5) {''')
patch(host,
'''    timeEndPeriod(1);
    j2me::hd3d::setEnabled(false);''',
'''    diagRaw(g_quit ? L"GAME EXIT - window/host quit" : L"GAME EXIT - engine finished");
    timeEndPeriod(1);
    j2me::hd3d::setEnabled(false);''')
patch(host,
'''    g_music.midi.reset();
    saveSettings();''',
'''    g_music.midi.reset();
    saveSettings();
    if (!g_diagFile.empty()) {
        std::string lines;
        for (const auto& message : g_log) {
            if (message.find("DIAG:") == 0 || message.find("uncaught") != std::string::npos
                || message.find("exception") != std::string::npos || message.find("error") != std::string::npos) {
                lines += message + "\\n";
            }
        }
        if (!lines.empty()) {
            HANDLE f = CreateFileW(g_diagFile.c_str(), FILE_APPEND_DATA, FILE_SHARE_READ, nullptr, OPEN_ALWAYS, FILE_ATTRIBUTE_NORMAL, nullptr);
            if (f != INVALID_HANDLE_VALUE) {
                DWORD written=0; WriteFile(f, lines.data(), static_cast<DWORD>(lines.size()), &written, nullptr);
                CloseHandle(f);
            }
        }
    }''')
print("DIAGNOSTIC HOST installed. No game mechanics or graphics changed.")
