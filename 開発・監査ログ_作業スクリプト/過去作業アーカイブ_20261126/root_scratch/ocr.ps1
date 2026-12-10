
[Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Globalization.Language, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile, Windows.Foundation, ContentType = WindowsRuntime] | Out-Null

function Get-OcrText([string]) {
     = [Windows.Storage.StorageFile]::GetFileFromPathAsync().GetAwaiter().GetResult()
     = .OpenAsync([Windows.Storage.FileAccessMode]::Read).GetAwaiter().GetResult()
     = [Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync().GetAwaiter().GetResult()
     = .GetSoftwareBitmapAsync().GetAwaiter().GetResult()
     = [Windows.Globalization.Language]::new('ja')
     = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage()
     = .RecognizeAsync().GetAwaiter().GetResult()
    return .Text
}

 = 'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.user_uploaded\media_1793114440684_3fbeaebb.png'
 = 'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.user_uploaded\media_1793114656791_71251c5c.png'

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
Write-Output '=== P1 OCR ==='
Get-OcrText 
Write-Output '=== P2 OCR ==='
Get-OcrText 
