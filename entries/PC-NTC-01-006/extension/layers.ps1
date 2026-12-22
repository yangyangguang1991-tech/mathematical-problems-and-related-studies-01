param([int]$From=1, [int]$Through=100)
$ErrorActionPreference = 'Stop'
$file=Join-Path (Get-Location).Path "layers-$From-$Through.txt"
if (Test-Path -LiteralPath $file) { throw 'Select a directory without an existing output file.' }
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'layers.cs') -Raw) -CompilerOptions '/optimize+'
[LayerEnumeration]::Check()
[LayerEnumeration]::Range($From,$Through,$file)
