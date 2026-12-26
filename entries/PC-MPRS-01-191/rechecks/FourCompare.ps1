$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'FourCompare.cs')
$tree = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'tree43.json') | ConvertFrom-Json
foreach ($item in $tree.records) {
    [FourCompare]::Step([int]$item.h,[int[]]$item.P,[int[]]$item.s)
}
[FourCompare]::Finish()
