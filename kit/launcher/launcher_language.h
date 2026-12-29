#pragma once
#include <string>
#include <windows.h>

namespace j2me::launcher {
enum class InterfaceLanguage { English, Portuguese };

// Resolve Windows *display/UI language*, not regional formatting or keyboard.
// Other languages deliberately fall back to English, never to a random locale.
inline InterfaceLanguage ResolveInterfaceLanguage(const std::string& preference, LANGID windowsUi) {
    if (preference == "pt") return InterfaceLanguage::Portuguese;
    if (preference == "en") return InterfaceLanguage::English;
    return PRIMARYLANGID(windowsUi) == LANG_PORTUGUESE
               ? InterfaceLanguage::Portuguese : InterfaceLanguage::English;
}
inline const wchar_t* Localized(InterfaceLanguage lang, const wchar_t* pt, const wchar_t* en) {
    return lang == InterfaceLanguage::Portuguese ? pt : en;
}
}
