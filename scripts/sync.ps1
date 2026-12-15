<#
Pull the latest skills from GitHub, then re-link and verify.
Safe to run any time. Never discards local changes: if the repo has
uncommitted edits or cannot fast-forward, it skips the pull and says so.
#>
param([string[]]$Domains = @())
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Push-Location $repo
try {
  $dirty = git status --porcelain
  if ($dirty) { Write-Host 'sync: local changes present, pull skipped (commit or stash first)' }
  else {
    $out = git pull --ff-only 2>&1
    if ($LASTEXITCODE -ne 0) { Write-Host "sync: pull failed -> $out" } else { Write-Host "sync: $($out | Select-Object -Last 1)" }
  }
} finally { Pop-Location }
& (Join-Path $PSScriptRoot 'install.ps1') -Domains $Domains
