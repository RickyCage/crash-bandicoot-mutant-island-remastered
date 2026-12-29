# Create a Windows RecompLauncher candidate from an already compiled native source checkout.
# No original JAR, generated game data or extracted graphics are packaged.
param(
    [Parameter(Mandatory=$true)][string]$BuildDir,
    [Parameter(Mandatory=$true)][string]$OutputZip
)
$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$build = (Resolve-Path -LiteralPath $BuildDir).Path
$exe = Join-Path $build 'crash_mutant_island.exe'
$checker = Join-Path $build 'crash_mutant_island_check.exe'
$manifest = Join-Path $repo 'recomplauncher.json'
$license = Join-Path $repo 'kit\third_party\fidelityfx\LICENSE-FidelityFX-MIT.txt'
foreach ($required in @($exe, $checker, $manifest, $license)) {
    if (!(Test-Path -LiteralPath $required -PathType Leaf)) {
        throw "Missing required file: $required"
    }
}
$json = Get-Content -LiteralPath $manifest -Raw | ConvertFrom-Json
if ($json.format -ne 1 -or $json.start.program[0] -ne 'bin/crash_mutant_island.exe' -or
    $json.start.args[1] -ne '{input:game}' -or $json.saves[0] -ne '{data}/saves' -or
    $json.start.args[6] -ne '--art-dir' -or $json.start.args[7] -ne '{data}/menu-art') {
    throw 'recomplauncher.json does not match the verified launch contract.'
}
$destination = [IO.Path]::GetFullPath($OutputZip)
if (!$destination.EndsWith('.zip', [StringComparison]::OrdinalIgnoreCase)) {throw 'Output must be a ZIP'}
if ($destination.StartsWith($repo + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Do not place candidate ZIPs inside the public source checkout.'
}
$parent = Split-Path -Parent $destination
if (!(Test-Path -LiteralPath $parent -PathType Container)) {
    New-Item -ItemType Directory -Path $parent -Force | Out-Null
}
if (Test-Path -LiteralPath $destination) { throw "Candidate already exists, refusing overwrite: $destination" }
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$temp = $destination + '.incomplete'
if (Test-Path -LiteralPath $temp) {throw "Incomplete file exists: $temp"}
$readme = @'
Crash Bandicoot: Mutant Island Remastered - Windows x64 RecompLauncher candidate

Experimental / for testing only. No official RecompLauncher approval.
Use your lawfully obtained J2ME Crash Mutant Island 1.0.1, 352x416 original JAR.
The JAR and original game audio, textures, graphics, sprites and saves are NOT included.
The game program takes the JAR from the RecompLauncher input and uses its own game data.
Native Windows DualShock 4 USB and Xbox XInput controls are implemented.
At first launch, the local helper renders the ORIGINAL wood and sprite font from your own JAR
into RecompLauncher's private {data}/menu-art directory. No original game artwork is distributed.
This requires crash_mutant_island_check.exe next to the game executable.
Do not upload this candidate until licensing, visuals and full-install tests are cleared.
'@
$archive = [IO.Compression.ZipFile]::Open($temp, [IO.Compression.ZipArchiveMode]::Create)
try {
    foreach ($item in @(
        @{file=$manifest; name='recomplauncher.json'},
        @{file=$license; name='LICENSE-FidelityFX-MIT.txt'},
        @{file=$exe; name='bin/crash_mutant_island.exe'},
        @{file=$checker; name='bin/crash_mutant_island_check.exe'}
    )) {
        [IO.Compression.ZipFileExtensions]::CreateEntryFromFile(
            $archive, $item.file, $item.name, [IO.Compression.CompressionLevel]::Optimal
        ) | Out-Null
    }
    $entry = $archive.CreateEntry('README-RECOMP.txt')
    $writer = [IO.StreamWriter]::new($entry.Open(), [Text.UTF8Encoding]::new($false))
    try { $writer.Write($readme) } finally { $writer.Dispose() }
} finally { $archive.Dispose() }
$a = [IO.Compression.ZipFile]::OpenRead($temp)
try {
    $entries = @($a.Entries | Where-Object { $_.Name })
    $names = @($entries | ForEach-Object FullName)
    foreach ($required in @('recomplauncher.json','LICENSE-FidelityFX-MIT.txt','bin/crash_mutant_island.exe','bin/crash_mutant_island_check.exe','README-RECOMP.txt')) {
        if ($names -notcontains $required) {throw "Missing ZIP entry: $required"}
    }
    if ($entries.Count -ne 5) {throw 'Unexpected ZIP files'}
    foreach ($entry in $entries) {
        if ($entry.FullName -match '\\' -or $entry.FullName -match '(?i)\.(jar|jad|class|bmp|png|jpg|jpeg|mid|wav|ogg|rms|sav|ppm)$') {
            throw "Unsafe or malformed ZIP entry: $($entry.FullName)"
        }
    }
} finally { $a.Dispose() }
Move-Item -LiteralPath $temp -Destination $destination
Write-Output "OK: $destination"
Write-Output ("SHA256: " + (Get-FileHash -LiteralPath $destination -Algorithm SHA256).Hash)
Write-Output ("EXE_SHA256: " + (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash)
Write-Output 'FILES: 5 / GAME_JAR: 0 / EXTRACTED_ARTWORK: 0 / GENERATED_ON_PLAYER_PC: 1'
