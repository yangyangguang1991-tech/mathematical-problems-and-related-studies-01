param([ValidateSet("flats","interval","widths")][string]$Part="flats",[string]$Destination)
$ErrorActionPreference="Stop"
if (-not $Destination) { $Destination=(Get-Location).Path }
$outDir=[IO.Path]::GetFullPath($Destination)
if (-not [IO.Directory]::Exists($outDir)) { [void][IO.Directory]::CreateDirectory($outDir) }
if ($Part -eq "flats") {
    Add-Type -Path @((Join-Path $PSScriptRoot 'VerifyFlats.cs'),(Join-Path $PSScriptRoot 'VerifyLabels.cs')) -CompilerOptions '/optimize+'
    $writer=[IO.StringWriter]::new()
    $savedWriter=[Console]::Out
    [Console]::SetOut($writer)
    try { [VerifyLabels]::Run() } finally { [Console]::SetOut($savedWriter) }
    [IO.File]::WriteAllText((Join-Path $outDir 'rowspaces.txt'),$writer.ToString())
} elseif ($Part -eq 'widths') {
    Add-Type -Path (Join-Path $PSScriptRoot 'interval/interval_diameter.cs') -CompilerOptions '/optimize+'
    [PositiveDiameterProof]::RunBoundary(55,51,$true,(Join-Path $outDir 'all55.txt'),25,55)
    [PositiveDiameterProof]::RunBoundary(63,56,$false,(Join-Path $outDir 'prefix58.txt'),13,58)
    [PositiveDiameterProof]::RunBoundary(63,59,$false,(Join-Path $outDir 'prefix63.txt'),13,63)
} else {
    $intervalDir=Join-Path $PSScriptRoot 'interval'
    foreach ($file in @('smooth','layers','rank2diam','diameter')) {
        Add-Type -Path (Join-Path $intervalDir ("interval_"+$file+".cs")) -CompilerOptions '/optimize+'
    }
    [IntervalSmoothCheck]::Run(288,(Join-Path $outDir 'smooth288.txt'))
    [IntervalSmoothCheck]::RunWithSecondPrime(1000,5,(Join-Path $outDir 'prime5.txt'))
    [RankTwoIntegerDiameter]::Run(213,(Join-Path $outDir 'diam213.txt'))
    [RankTwoIntegerDiameter]::Run(214,(Join-Path $outDir 'diam214.txt'))
    [LargePrimeIntervalProof]::Run(55,(Join-Path $outDir 'endpoint55.txt'))
    [PositiveDiameterProof]::RunFast(50,$true,(Join-Path $outDir 'unrestricted50.txt'))
}
