<#
Install (link) skills from this repo into Claude Code's skill folder.
  Global skills  -> ~/.claude/skills/<name>          (always)
  Domain skills  -> same place, only with -Domains a,b
  Project skills -> <project>/.claude/skills/<name>  (with -Project <path> -ProjectName <name>)
Links are junctions on Windows (no admin needed). Safe by design:
  - never overwrites a real folder it did not create
  - only removes links that point inside this repo
#>
param(
  [string]$Target = (Join-Path $HOME '.claude\skills'),
  [string[]]$Domains = @(),
  [string]$Project,
  [string]$ProjectName,
  [switch]$DryRun
)
$ErrorActionPreference = 'Stop'
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
if ($Project) { $Target = Join-Path $Project '.claude\skills' }

function Get-SkillDirs([string]$root) {
  if (-not (Test-Path $root)) { return @() }
  Get-ChildItem $root -Recurse -Filter SKILL.md -File | ForEach-Object { $_.Directory }
}

$sources = @()
if ($Project) {
  if (-not $ProjectName) { throw '-Project needs -ProjectName (folder under skills/project/)' }
  $sources += Get-SkillDirs (Join-Path $repo "skills\project\$ProjectName")
} else {
  $sources += Get-SkillDirs (Join-Path $repo 'skills\global')
  foreach ($d in $Domains) { $sources += Get-SkillDirs (Join-Path $repo "skills\domain\$d") }
}

if (-not (Test-Path $Target)) { if (-not $DryRun) { New-Item -ItemType Directory -Path $Target | Out-Null } }

function Get-LinkTarget($item) { if ($item.LinkType) { @($item.Target)[0] } else { $null } }
$ok = 0; $skipped = @(); $fixed = 0; $seen = @{}

foreach ($s in $sources) {
  $name = $s.Name
  if ($seen[$name]) { throw "Duplicate skill name '$name' in repo" }
  $seen[$name] = $true
  $link = Join-Path $Target $name
  if (Test-Path $link) {
    $item = Get-Item $link -Force
    $t = Get-LinkTarget $item
    if ($t -and ($t.TrimEnd('\') -ieq $s.FullName.TrimEnd('\'))) { $ok++; continue }
    if ($t -and $t.StartsWith($repo, [StringComparison]::OrdinalIgnoreCase)) {
      if (-not $DryRun) { [IO.Directory]::Delete($link, $false) }   # relink moved skill
      $fixed++
    } else { $skipped += "$name (existing unmanaged folder, left alone)"; continue }
  }
  if (-not $DryRun) { New-Item -ItemType Junction -Path $link -Target $s.FullName | Out-Null }
  $ok++
}

# remove stale links that point into this repo but whose target is gone
$stale = 0
if (Test-Path $Target) {
  Get-ChildItem $Target -Force -Directory | ForEach-Object {
    $t = Get-LinkTarget $_
    if ($t -and $t.StartsWith($repo, [StringComparison]::OrdinalIgnoreCase) -and -not (Test-Path (Join-Path $t 'SKILL.md'))) {
      if (-not $DryRun) { [IO.Directory]::Delete($_.FullName, $false) }
      $stale++
    }
  }
}

# verify discovery: every linked skill must expose SKILL.md with matching name
$bad = @()
if (-not $DryRun) {
  foreach ($s in $sources) {
    $f = Join-Path (Join-Path $Target $s.Name) 'SKILL.md'
    if (-not (Test-Path $f)) { if (-not ($skipped -match "^$($s.Name) ")) { $bad += "$($s.Name): SKILL.md not reachable" }; continue }
    $head = (Get-Content $f -TotalCount 6) -join "`n"
    if ($head -notmatch "(?m)^name:\s*['""]?$([regex]::Escape($s.Name))['""]?\s*$") { if (-not ($skipped -match "^$($s.Name) ")) { $bad += "$($s.Name): name mismatch" } }
  }
}
Write-Host ("install: linked={0} relinked={1} stale_removed={2} skipped={3} problems={4}{5}" -f $ok, $fixed, $stale, $skipped.Count, $bad.Count, $(if ($DryRun) { ' (dry run)' } else { '' }))
$skipped | ForEach-Object { Write-Host "  skipped: $_" }
$bad | ForEach-Object { Write-Host "  PROBLEM: $_" }
if ($bad.Count) { exit 1 }
