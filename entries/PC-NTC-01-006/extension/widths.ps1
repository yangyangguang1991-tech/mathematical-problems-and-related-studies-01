param([int]$Through=70, [int]$From=70)
$ErrorActionPreference="Stop"
if ($Through -lt $From -or $From -lt 70 -or $Through -gt 79) { throw "Use a subinterval of 70 through 79." }
$code=Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot "../appendix/interval/interval_diameter.cs")
foreach ($pair in @(@("if(s<=3)","if(s<=4)"),@("Pop(keep)>=4","Pop(keep)>=5"),@("b/p-(a-1)/p<=3","b/p-(a-1)/p<=4"))) {
    if ($code.Split([string[]]@($pair[0]),[StringSplitOptions]::None).Length -ne 2) { throw "Check the input source." }
    $code=$code.Replace($pair[0],$pair[1])
}
if (-not ("PositiveDiameterProof" -as [type])) {
    Add-Type -TypeDefinition $code -CompilerOptions "/optimize+"
} else {
    throw "Start in a fresh PowerShell process."
}
$log=Join-Path (Get-Location).Path "widths-$From-$Through.txt"
if (Test-Path -LiteralPath $log) { throw "Select a working directory without an existing output file." }
[PositiveDiameterProof]::RunBoundary($Through,$From,$true,$log,16,$Through)
Get-Content -LiteralPath $log | ForEach-Object { $_ -replace " seconds=.*","" }
