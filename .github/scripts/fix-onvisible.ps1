param(
  [Parameter(Mandatory=$true)]
  [string[]]$Files
)

foreach ($Path in $Files) {
  Write-Host "Processing: $Path"
  $content = Get-Content $Path -Raw
  $original = $content
  
  # Step 1: Move OnVisible keyword inside Properties
  # Pattern: Properties: block followed by OnVisible at sibling level
  $content = $content -replace '(?m)^    OnVisible: \|-', '      OnVisible: |-'
  
  # Step 2: Re-indent the body lines
  $lines = $content -split "`n"
  $result = @()
  $inBlock = $false
  $changed = $false
  
  for ($i = 0; $i -lt $lines.Count; $i++) {
    $line = $lines[$i]
    
    if ($line -match '^      OnVisible: \|-$') {
      $inBlock = $true
      $result += $line
      continue
    }
    
    if ($inBlock) {
      if ($line -match '^    Children:' -or $line -match '^    ComponentDefinitions:') {
        $inBlock = $false
        $result += $line
        continue
      }
      
      # Add 2 spaces to body lines relative to current
      if ($line.Trim().Length -gt 0) {
        $newLine = "  " + $line
        $result += $newLine
      } else {
        $result += $line
      }
    } else {
      $result += $line
    }
  }
  
  $newContent = $result -join "`n"
  
  if ($newContent -ne $original) {
    $newContent | Set-Content $Path -NoNewline
    Write-Host "  -> Fixed"
  } else {
    Write-Host "  -> No change needed"
  }
}

Write-Host "Done."
