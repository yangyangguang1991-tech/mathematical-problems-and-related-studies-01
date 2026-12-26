$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'SmallPrime.cs') -CompilerOptions '/optimize'
Add-Type -Path (Join-Path $PSScriptRoot 'Intervals.cs') -CompilerOptions '/optimize'
[SmallJointPrime]::Run()
[RationalAffineReview]::Run(31,-14)
