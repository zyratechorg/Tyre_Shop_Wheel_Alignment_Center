# Script to clean up the RTL buttons across all HTML files by removing the text "RTL" and leaving only the icon.

$files = Get-ChildItem -Filter *.html

foreach ($file in $files) {
    $c = Get-Content $file.FullName -Raw
    
    # Matches <button class="control-btn" id="rtl-toggle" ...> followed by icon, optional newlines/spaces, "RTL", optional spaces, and </button>
    $pattern1 = '(?si)<button class="control-btn" id="rtl-toggle" aria-label="Toggle RTL">\s*<i class="fas fa-exchange-alt me-1"></i>\s*RTL\s*</button>'
    $replacement = '<button class="control-btn" id="rtl-toggle" aria-label="Toggle RTL"><i class="fas fa-exchange-alt"></i></button>'
    
    if ($c -match $pattern1) {
        $c = $c -replace $pattern1, $replacement
        Write-Host "Updated RTL toggle button in $($file.Name)"
    }
    
    Set-Content $file.FullName $c -NoNewline
}
