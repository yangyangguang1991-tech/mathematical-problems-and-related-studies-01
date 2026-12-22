$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition (Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'k163a.cs')) -CompilerOptions '/optimize+'
[TernaryKernels]::Large()
