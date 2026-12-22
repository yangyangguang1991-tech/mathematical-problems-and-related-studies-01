param([int]$Digits=25, [int]$Gap=2)
$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'RadicalScan.cs') -CompilerOptions '/optimize','/checked+'
[RadicalScan]::Run($Digits,$Gap)
