from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\launcher\launcher_main.cpp")
s=p.read_text(encoding="utf-8")
def replace(old,new):
 global s
 n=s.count(old)
 if n!=1:raise ValueError(f"expected 1 match got {n}: {old[:85]!r}")
 s=s.replace(old,new)
replace('#include "launcher/launcher_config.h"', '#include "launcher/launcher_config.h"\n#include "launcher/launcher_language.h"')
replace('constexpr int kPanelHeight = 248;', 'constexpr int kPanelHeight = 288;')
replace('constexpr int kVersionY = 186;\nconstexpr int kUpdateY = 208;', 'constexpr int kLanguageCaptionY = 186;\nconstexpr int kLanguageButtonsY = 208;\nconstexpr int kVersionY = 252;\nconstexpr int kUpdateY = 248;')
replace('    IDC_SCALE_FIRST = 1010,  // +0 => 2x, +1 => 3x windowed, +2 => fullscreen', '    IDC_SCALE_FIRST = 1010,  // windowed sizes and fullscreen\n    IDC_LANG_FIRST = 1020, // +0 Auto, +1 Portuguese, +2 English')
replace('    Button update;\n    Button display[kDisplayButtons];', '    Button update;\n    Button language[3];\n    Button display[kDisplayButtons];')
replace('void SetStatus(Impl& impl, const std::wstring& text, COLORREF color) {', '''j2me::launcher::InterfaceLanguage EffectiveLanguage(const Impl& impl) {
    return j2me::launcher::ResolveInterfaceLanguage(impl.config.language, GetUserDefaultUILanguage());
}
const wchar_t* L(const Impl& impl, const wchar_t* pt, const wchar_t* en) {
    return j2me::launcher::Localized(EffectiveLanguage(impl), pt, en);
}
void LocalizeButtonLabels(Impl& impl) {
    if (impl.chooseData.hwnd) SetWindowTextW(impl.chooseData.hwnd, L(impl, L"Escolher arquivo…", L"Choose file…"));
    if (impl.play.hwnd) SetWindowTextW(impl.play.hwnd, L(impl, L"Jogar", L"Play"));
    if (impl.update.hwnd) SetWindowTextW(impl.update.hwnd, L(impl, L"Atualizar", L"Update"));
    if (impl.display[kScaleCount].hwnd)
        SetWindowTextW(impl.display[kScaleCount].hwnd, L(impl, L"Tela cheia", L"Fullscreen"));
    const wchar_t* captions[] = {L(impl, L"Automático", L"Auto detect"),
                                  L"Português", L"English"};
    for (int i = 0; i < 3; ++i)
        if (impl.language[i].hwnd) SetWindowTextW(impl.language[i].hwnd, captions[i]);
}
void SetStatus(Impl& impl, const std::wstring& text, COLORREF color) {''')
replace('void Refresh(Impl& impl) {\n    const bool busy', '''void Refresh(Impl& impl) {
    LocalizeButtonLabels(impl);
    const bool busy''')
replace('    // The update button exists only when there is actually an update:', '''    const std::string choices[] = {"auto", "pt", "en"};
    for (int i = 0; i < 3; ++i) {
        impl.language[i].style.selected = impl.config.language == choices[i];
        EnableWindow(impl.language[i].hwnd, !busy);
        InvalidateRect(impl.language[i].hwnd, nullptr, FALSE);
    }
    // The update button exists only when there is actually an update:''')
replace('    dialog->SetTitle(L"Select your " GAME_GAME_TITLE L" .jar");\n    const COMDLG_FILTERSPEC filter[] = {{L"J2ME game (*.jar)", L"*.jar"}, {L"All files", L"*.*"}};', '''    // The picker is independent of the game's own language choice.
    dialog->SetTitle(L"Select J2ME .jar / Selecionar jogo J2ME .jar");
    const COMDLG_FILTERSPEC filter[] = {{L"J2ME game (*.jar)", L"*.jar"}, {L"All files / Todos os arquivos", L"*.*"}};''')
replace('        if (ask) SetStatus(impl, Widen(check.error), kBad);','''        if (ask) SetStatus(impl, L(impl, L"Arquivo JAR inválido ou incompatível. ", L"Invalid or incompatible JAR. ") + Widen(check.error), kBad);''')
replace('''        const std::wstring message =
            L"This JAR is not the verified build:\\n" + Widen(j2me::launcher::ExpectedJarName()) +
            L"\\n\\nIt has the expected resources, so it may still work, but it has not been "
            L"tested.\\nUse it anyway?";
        if (MessageBoxW(impl.hwnd, message.c_str(), GAME_LAUNCHER_TITLE,''','''        const std::wstring message =
            std::wstring(L(impl, L"Este JAR não é a versão verificada:\\n", L"This JAR is not the verified build:\\n")) +
            Widen(j2me::launcher::ExpectedJarName()) +
            L(impl, L"\\n\\nEle contém os recursos esperados, mas não foi testado.\\nUsar mesmo assim?",
                    L"\\n\\nIt has the expected resources, but has not been tested.\\nUse it anyway?");
        if (MessageBoxW(impl.hwnd, message.c_str(), GAME_LAUNCHER_TITLE,''')
replace('SetStatus(impl, L"Nothing changed.", kMuted);','SetStatus(impl, L(impl, L"Nenhuma alteração realizada.", L"Nothing changed."), kMuted);')
replace('''              check.verified ? L"Game file installed. Ready to play."
                             : L"Game file installed (an unverified build). Ready to play.",''','''              check.verified ? L(impl, L"Jogo instalado. Pronto para jogar.", L"Game file installed. Ready to play.")
                             : L(impl, L"Jogo instalado (versão não verificada).", L"Game file installed (an unverified build). Ready to play."),''')
replace('SetStatus(impl, L"The game file is missing or damaged. Choose your .jar again.", kBad);','SetStatus(impl, L(impl, L"Arquivo do jogo ausente ou danificado. Selecione o .jar novamente.", L"The game file is missing or damaged. Choose your .jar again."), kBad);')
replace('''        SetStatus(impl, GAME_GAME_EXE_W L" is missing from this folder; the install "
                        L"looks incomplete. Re-extract the download.",
                  kBad);''','''        SetStatus(impl, std::wstring(GAME_GAME_EXE_W) +
                         L(impl, L" não foi encontrado. Extraia novamente os arquivos.",
                                 L" is missing. Re-extract the download."), kBad);''')
replace('SetStatus(impl, L"Couldn\'t start the game.", kBad);', 'SetStatus(impl, L(impl, L"Não foi possível iniciar o jogo.", L"Couldn\'t start the game."), kBad);')
replace('''SetStatus(impl, L"The game closed with an error (exit code " + std::to_wstring(exitCode) + L").", kBad);''','''SetStatus(impl, std::wstring(L(impl, L"O jogo foi encerrado com erro (código ", L"The game closed with an error (exit code ")) +
                       std::to_wstring(exitCode) + L").", kBad);''')
replace('SetStatus(impl, L"Welcome back.", kMuted);', 'SetStatus(impl, L(impl, L"Bem-vindo de volta.", L"Welcome back."), kMuted);')
replace('''impl.jarOk && !impl.jarVerified ? L"GAME FILE   ·   UNVERIFIED BUILD"
                                                             : L"GAME FILE"''','''impl.jarOk && !impl.jarVerified
                     ? L(impl, L"ARQUIVO DO JOGO   ·   NÃO VERIFICADO", L"GAME FILE   ·   UNVERIFIED BUILD")
                     : L(impl, L"ARQUIVO DO JOGO", L"GAME FILE")''')
replace('''                     L"Not set — choose your " GAME_GAME_TITLE L" .jar to begin.");''','''                     std::wstring(L(impl, L"Não definido — selecione o arquivo .jar.", L"Not set — choose your .jar to begin.")));''')
replace('''                 impl.S(18), L"DISPLAY   ·   WINDOWED SIZE OR FULLSCREEN");''','''                 impl.S(18), L(impl, L"TELA   ·   JANELA OU TELA CHEIA", L"DISPLAY   ·   WINDOWED SIZE OR FULLSCREEN"));''')
replace('''    DrawTextLine(dc, impl.captionFont, RGB(84, 82, 120), margin, impl.P(kVersionY),''','''    DrawTextLine(dc, impl.captionFont, kCaption, margin, impl.P(kLanguageCaptionY),
                 impl.S(410), impl.S(18), L(impl, L"IDIOMA DO LAUNCHER", L"LAUNCHER LANGUAGE"));
    DrawTextLine(dc, impl.captionFont, RGB(84, 82, 120), margin, impl.P(kVersionY),''')
replace('''    ShowWindow(impl.update.hwnd, SW_HIDE);  // only shown when one exists
    for (int i = 0; i < kDisplayButtons; ++i) {''','''    ShowWindow(impl.update.hwnd, SW_HIDE);  // only shown when one exists
    const int langX[] = {kMargin, kMargin + 112, kMargin + 256};
    const int langW[] = {104, 136, 96};
    for (int i = 0; i < 3; ++i)
        MakeButton(impl, impl.language[i], L"", IDC_LANG_FIRST + i,
                   impl.S(langX[i]), impl.P(kLanguageButtonsY),
                   langW[i], 28, ButtonStyle{});
    for (int i = 0; i < kDisplayButtons; ++i) {''')
replace('''            else if (id == IDC_UPDATE) button = &impl->update;
            else if (id >= IDC_SCALE_FIRST''','''            else if (id == IDC_UPDATE) button = &impl->update;
            else if (id >= IDC_LANG_FIRST && id < IDC_LANG_FIRST + 3)
                button = &impl->language[id - IDC_LANG_FIRST];
            else if (id >= IDC_SCALE_FIRST''')
replace('''            } else if (id >= IDC_SCALE_FIRST && id < IDC_SCALE_FIRST + kDisplayButtons) {''','''            } else if (id >= IDC_LANG_FIRST && id < IDC_LANG_FIRST + 3) {
                const char* values[] = {"auto", "pt", "en"};
                impl->config.language = values[id - IDC_LANG_FIRST];
                Save(*impl);
                if (impl->updateState == UpdateState::Available)
                    impl->updateNote = std::wstring(L(*impl, L"Versão ", L"Version ")) +
                        Widen(impl->availableRelease.version) + L(*impl, L" disponível", L" is available");
                SetStatus(*impl, impl->jarOk ? L(*impl, L"Pronto para jogar.", L"Ready to play.")
                                             : L(*impl, L"Selecione o arquivo .jar do jogo.", L"Choose the game's .jar file."), kMuted);
                Refresh(*impl);
            } else if (id >= IDC_SCALE_FIRST && id < IDC_SCALE_FIRST + kDisplayButtons) {''')
replace('''                impl->updateNote = L"Starting…";''','''                impl->updateNote = L(*impl, L"Iniciando…", L"Starting…");''')
replace('''                SetStatus(*impl, L"Updating to " + Widen(impl->availableRelease.tag) +
                                     L". Please don't close this window.",
                          kCaption);''','''                SetStatus(*impl, std::wstring(L(*impl, L"Atualizando para ", L"Updating to ")) +
                                     Widen(impl->availableRelease.tag) +
                                     L(*impl, L". Não feche esta janela.", L". Please don't close this window."),
                          kCaption);''')
replace('''                impl->updateNote = L"Version " + Widen(result->release.version) + L" is available";''','''                impl->updateNote = std::wstring(L(*impl, L"Versão ", L"Version ")) +
                    Widen(result->release.version) + L(*impl, L" disponível", L" is available");''')
replace('''                impl->updateNote = L"Downloading " + FormatSize(progress.bytesSoFar) + L" of " +
                                   FormatSize(progress.bytesTotal);''','''                impl->updateNote = std::wstring(L(*impl, L"Baixando ", L"Downloading ")) +
                    FormatSize(progress.bytesSoFar) + L(*impl, L" de ", L" of ") + FormatSize(progress.bytesTotal);''')
replace('''                SetStatus(*impl, L"The update failed: " + Widen(done->error), kBad);''','''                SetStatus(*impl, std::wstring(L(*impl, L"Falha na atualização: ", L"The update failed: ")) + Widen(done->error), kBad);''')
replace('''                          L"Updated to " + Widen(done->tag) +
                              L". Close and reopen the launcher to use it.",''','''                          std::wstring(L(*impl, L"Atualizado para ", L"Updated to ")) + Widen(done->tag) +
                              L(*impl, L". Feche e abra o launcher novamente.", L". Close and reopen the launcher to use it."),''')
replace('''                SetStatus(*impl, L"Please wait — files are being replaced right now.", kBad);''','''                SetStatus(*impl, L(*impl, L"Aguarde — os arquivos estão sendo substituídos.", L"Please wait — files are being replaced right now."), kBad);''')
replace('''        SetStatus(impl, L"Ready to play.", kMuted);''','''        SetStatus(impl, L(impl, L"Pronto para jogar.", L"Ready to play."), kMuted);''')
replace('''                  GAME_LAUNCHER_TITLE L" doesn't include the game itself. Point it at "
                  L"your own copy of " GAME_BUILD_HINT L" to get started.",''','''                  std::wstring(GAME_LAUNCHER_TITLE) +
                  L(impl, L" não inclui o jogo. Selecione sua própria cópia .jar para começar.",
                          L" doesn't include the game. Select your own .jar copy to begin."),''')
p.write_text(s,encoding="utf-8")
print("PASS all launcher localization substitutions",len(s.splitlines()))
