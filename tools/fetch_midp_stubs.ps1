# Downloads only MicroEmulator 2.0.4 compile-time stubs from Maven Central.
# They are third-party dependencies, not game files; verify each expected SHA-256.
# Example: .\tools\fetch_midp_stubs.ps1 -ToolsCache D:\CrashJ2METools
param([string]$ToolsCache = $env:J2PK_TOOLS)
$ErrorActionPreference = 'Stop'
if (-not $ToolsCache) {
    throw 'Pass -ToolsCache (recommended on your project drive) or set J2PK_TOOLS.'
}
$dest = Join-Path $ToolsCache 'midp-stubs'
New-Item -ItemType Directory -Path $dest -Force | Out-Null
$items = @(
    @{artifact='cldcapi11'; file='cldcapi11.jar'; sha='f86f41bfb4097e4bd9cdfeca528960f6977cbda0f5785342adef9909a6a3baef'},
    @{artifact='midpapi20'; file='midpapi20.jar'; sha='b7f6ed5e0344c7000643ecc114e6edff3587e8e77face546af0e12ffd6dbe826'},
    @{artifact='microemu-nokiaui'; file='nokiaui.jar'; sha='f2ed0f8526a5788091d1fd97d4e474c2ff777a1d94fade8f8396c9e5931ea9a8'}
)
foreach ($item in $items) {
    $out = Join-Path $dest $item.file
    $expected = $item.sha.ToUpperInvariant()
    if ((Test-Path -LiteralPath $out) -and (Get-FileHash -LiteralPath $out -Algorithm SHA256).Hash -eq $expected) {
        Write-Host "Verified $($item.file)"
        continue
    }
    $url = "https://repo.maven.apache.org/maven2/org/microemu/$($item.artifact)/2.0.4/$($item.artifact)-2.0.4.jar"
    $partial = "$out.download"
    try {
        Invoke-WebRequest -Uri $url -OutFile $partial -TimeoutSec 90
        $hash = (Get-FileHash -LiteralPath $partial -Algorithm SHA256).Hash
        if ($hash -ne $expected) { throw "$($item.file): SHA-256 mismatch: $hash" }
        Move-Item -LiteralPath $partial -Destination $out -Force
        Write-Host "Downloaded and verified $($item.file)"
    } finally {
        if (Test-Path -LiteralPath $partial) { Remove-Item -LiteralPath $partial -Force }
    }
}
Write-Host "Verified API stubs in $dest"
Write-Host 'These are LGPL-licensed MicroEmulator compile-time stubs; see https://central.sonatype.com/artifact/org.microemu/cldcapi11/2.0.4'
