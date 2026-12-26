$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition (Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'neighbors.cs')) -CompilerOptions '/optimize+'
[Neighbors]::Compare()
