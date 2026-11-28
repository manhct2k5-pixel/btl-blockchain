param([string]$CapVp = '100000')
$projectRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
& python (Join-Path $projectRoot 'tools/run_dao_dataset.py') --data $PSScriptRoot --cap-vp $CapVp
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "Chart: $(Join-Path $PSScriptRoot 'results/comparison.html')"
