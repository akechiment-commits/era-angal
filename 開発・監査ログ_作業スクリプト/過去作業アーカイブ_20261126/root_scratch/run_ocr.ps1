Add-Type -AssemblyName System.Runtime.WindowsRuntime
[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.FileAccessMode, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.Streams.IRandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
[Windows.Graphics.Imaging.SoftwareBitmap, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
[Windows.Globalization.Language, Windows.Globalization, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrEngine, Windows.Media.Ocr, ContentType = WindowsRuntime] | Out-Null
[Windows.Media.Ocr.OcrResult, Windows.Media.Ocr, ContentType = WindowsRuntime] | Out-Null

$asTaskGeneric = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' }

function Await($op, $type) {
    $m = $asTaskGeneric.MakeGenericMethod($type)
    $t = $m.Invoke($null, @($op))
    $t.Wait()
    return $t.Result
}

function Do-Ocr($imgpath) {
    $fileOp = [Windows.Storage.StorageFile]::GetFileFromPathAsync($imgpath)
    $file = Await $fileOp ([Windows.Storage.StorageFile])
    $streamOp = $file.OpenAsync([Windows.Storage.FileAccessMode]::Read)
    $stream = Await $streamOp ([Windows.Storage.Streams.IRandomAccessStream])
    $decOp = [Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)
    $decoder = Await $decOp ([Windows.Graphics.Imaging.BitmapDecoder])
    $bmpOp = $decoder.GetSoftwareBitmapAsync()
    $bitmap = Await $bmpOp ([Windows.Graphics.Imaging.SoftwareBitmap])
    
    $lang = [Windows.Globalization.Language]::new('ja')
    $engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage($lang)
    $recOp = $engine.RecognizeAsync($bitmap)
    $result = Await $recOp ([Windows.Media.Ocr.OcrResult])
    return $result.Text
}

$p1 = 'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.user_uploaded\media_1793114440684_3fbeaebb.png'
$p2 = 'C:\Users\guile\.gemini\antigravity\brain\32c1cde0-7679-4334-92ef-6958cb1d4987\.user_uploaded\media_1793114656791_71251c5c.png'

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$t1 = Do-Ocr $p1
$t2 = Do-Ocr $p2

Set-Content -Path 'scratch/p1_ocr.txt' -Value $t1 -Encoding UTF8
Set-Content -Path 'scratch/p2_ocr.txt' -Value $t2 -Encoding UTF8
Write-Output 'Done OCR'
