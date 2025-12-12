# Convert HTML file to PDF using Word
param(
    [string]$htmlPath,
    [string]$pdfPath
)

$ErrorActionPreference = "Stop"

try {
    Write-Host "Converting HTML to PDF using Word..."
    
    # Convert to absolute paths
    $htmlPath = [System.IO.Path]::GetFullPath($htmlPath)
    $pdfPath = [System.IO.Path]::GetFullPath($pdfPath)
    
    Write-Host "HTML file: $htmlPath"
    Write-Host "PDF output: $pdfPath"
    
    # Check if files exist
    if (-not (Test-Path $htmlPath)) {
        Write-Host "Error: HTML file not found: $htmlPath"
        exit 1
    }
    
    # Create Word application object
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    
    Write-Host "Word version: $($word.Version)"
    
    # Open HTML file in Word
    Write-Host "Opening HTML file..."
    $doc = $word.Documents.Open($htmlPath)
    
    # Save as PDF
    Write-Host "Saving as PDF..."
    $doc.SaveAs([ref]$pdfPath, [ref]17)  # 17 = wdFormatPDF
    
    Write-Host "PDF saved successfully: $pdfPath"
    
    # Clean up
    $doc.Close($false)
    $word.Quit()
    
    # Release COM objects
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($doc) | Out-Null
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    
    Write-Host "Conversion completed successfully!"
    
} catch {
    Write-Host "Error during conversion: $_"
    Write-Host "Error details: $($_.Exception.Message)"
    Write-Host "Stack trace: $($_.ScriptStackTrace)"
    exit 1
}