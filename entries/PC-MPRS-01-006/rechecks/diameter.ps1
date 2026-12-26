param([int]$Index=56)
$ErrorActionPreference="Stop"
$source=Join-Path $PSScriptRoot '../appendix/interval/interval_diameter.cs'
Add-Type -Path $source -CompilerOptions '/optimize+'
$dest = [IO.Path]::GetTempFileName()
try {
    if ($Index -lt 56 -or $Index -gt 69) {throw "Unsupported diameter."}
    [PositiveDiameterProof]::RunBoundary($Index,$Index,$true,$dest,14,$Index)
    $lines=[IO.File]::ReadAllLines($dest)
    if ($lines[-1] -notmatch 'MPTQ=0$') {throw ($lines -join [Environment]::NewLine)}
    foreach($line in $lines){Write-Output ($line -replace ' seconds=.*$','')}
} finally { [IO.File]::Delete($dest) }