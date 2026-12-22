$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition (Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'adjacent.cs')) -CompilerOptions '/optimize+'
[Adjacent]::Run(37)
