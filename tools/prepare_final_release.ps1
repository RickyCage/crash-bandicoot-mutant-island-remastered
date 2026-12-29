$ErrorActionPreference = 'Stop'
$root = 'D:\Projetos\Crash Bandicoot portkit'
$from = Join-Path $root 'TESTE-Crash-Mutant-Island-v0.32-LAUNCHER-BILINGUE'
$final = Join-Path $root 'Crash Bandicoot Mutant Island Remastered - FINAL'
if (Test-Path $final) { throw "Refusing overwrite: $final" }
New-Item -ItemType Directory -Path $final, (Join-Path $final 'bin'), (Join-Path $final 'game') -Force | Out-Null
foreach ($file in @('CrashMutantIsland.exe','launcher.cfg','LICENSE-FidelityFX-MIT.txt','NOTICE.md')) {
    Copy-Item -LiteralPath (Join-Path $from $file) -Destination (Join-Path $final $file)
}
Copy-Item -LiteralPath (Join-Path $from 'game\CrashMutantIsland.jar') -Destination (Join-Path $final 'game\CrashMutantIsland.jar')
foreach ($file in @('crash_mutant_island.exe','crash_mutant_island_check.exe','Ghost Frame.png','crash_original_wood.bmp','crash_original_font.bmp','crash_apple_left.bmp','crash_apple_right.bmp')) {
    Copy-Item -LiteralPath (Join-Path $from "bin\$file") -Destination (Join-Path $final "bin\$file")
}
$readme = @'
CRASH BANDICOOT: MUTANT ISLAND REMASTERED
VERSAO FINAL PARA WINDOWS - 11/12/2026

EXECUTE: CrashMutantIsland.exe (launcher na pasta principal).

MODOS:
 1x       Janela normal.
 2x       Janela maximizada.
 Tela cheia / Fullscreen.

IDIOMA DO LAUNCHER:
 Automatico: acompanha o idioma de exibicao do Windows.
              Portugues -> Portugues; Ingles -> English;
              qualquer outro idioma -> English.
 Portugues:   Sempre em portugues.
 English:     Always in English.
 A preferencia fica registrada no launcher.cfg.
 Esta escolha nao altera o idioma do jogo J2ME.

NO JOGO:
 Menu inicial -> Opcoes abre o menu completo com:
 Som, Display, Teclado, Gamepad, Controles.
 F2 tambem abre as opcoes.
 Display -> Filtro Grafico:
 ORIGINAL / BILINEAR / CRT / FSR 1 / CAS.
 Original JAR mantido intacto.

CONTEUDO:
 CrashMutantIsland.exe     Launcher bilingue.
 bin/                     Executavel nativo, recursos visuais e verificador.
 game/CrashMutantIsland.jar Copia privada do JAR original do usuario.
 launcher.cfg             Preferencias do launcher.
 LICENSE-FidelityFX-MIT.txt e NOTICE.md  Avisos de autoria e licença.

IMPORTANTE SOBRE DISTRIBUICAO:
 O JAR e os recursos extraidos pertencem aos detentores dos direitos do jogo.
 Esta pasta e destinada ao uso pessoal do proprietario da copia original;
 nao a publique ou redistribua sem as autorizacoes necessarias.

CODIGO-FONTE / MANUTENCAO:
 Foi preservado em pasta separada de codigos do usuario no disco D:.
 Nao e necessario codigo-fonte para jogar. Nao renomeie bin ou game.
'@
Set-Content -LiteralPath (Join-Path $final 'LEIA-ME - VERSAO FINAL.txt') -Value $readme -Encoding UTF8
$srcJarHash = (Get-FileHash -Algorithm SHA256 (Join-Path $from 'game\CrashMutantIsland.jar')).Hash
$finalJarHash = (Get-FileHash -Algorithm SHA256 (Join-Path $final 'game\CrashMutantIsland.jar')).Hash
if ($srcJarHash -ne $finalJarHash -or $finalJarHash -ne '7A6363CBF04468FA294940E27AC643B6179CD9FA9E120A51437ADC5A547E60D7') {throw 'JAR HASH FAILED'}
foreach ($f in @('CrashMutantIsland.exe','bin\crash_mutant_island.exe')) {
    if ((Get-FileHash (Join-Path $from $f)).Hash -ne (Get-FileHash (Join-Path $final $f)).Hash) { throw "binary mismatch $f" }
}
Write-Output "FINAL_PATH=$final"
Write-Output "JAR_SHA256=$finalJarHash"
Get-ChildItem $final -Recurse -File | ForEach-Object { $_.FullName.Substring($final.Length+1) }
Write-Output 'FINAL_PACKAGE_COPY_AND_HASH_PASS'
