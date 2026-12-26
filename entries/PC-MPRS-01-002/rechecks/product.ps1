param([int]$Digits=24, [int]$Gap=2)
$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'ProductTest.cs') -CompilerOptions '/optimize','/checked+'
[ProductTest]::Run($Digits,$Gap)
