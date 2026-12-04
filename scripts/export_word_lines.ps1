<#
.SYNOPSIS
Export Microsoft Word continuous rendered line numbers and exact line text to a UTF-8 TSV map
(and optionally a matching continuous-line-numbered PDF) without modifying the source .docx.

.DESCRIPTION
Copies the input manuscript .docx to a temporary file, opens the copy invisibly in Microsoft Word
via COM (AddToRecentFiles = $false), verifies zero residual tracked revisions, activates continuous
line numbering (RestartMode = 0 / wdRestartContinuous, CountBy = 1, StartingNumber = 1) unless
-KeepExistingLineNumbering is specified (in which case existing continuous numbering is verified),
repaginates, optionally exports the matching PDF, and extracts every visual line from
Pages -> Rectangles -> Lines (MainTextStory).

Output TSV columns (UTF-8 without BOM, LF line endings):
  line_no   1-based continuous line number (0 for table rows or suppressed-line paragraphs)
  page_no   1-based page number
  para_id   1-based monotonic numbered body-paragraph index (0 for non-body/blank/table/suppressed)
  kind      body | table | suppressed | media_or_blank
  text      rendered text on that visual line (Word Chr(30)/Chr(31) normalized cleanly)
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$DocxPath,

    [Parameter(Mandatory = $true)]
    [string]$OutTsv,

    [Parameter(Mandatory = $false)]
    [string]$OutPdf = "",

    [switch]$KeepExistingLineNumbering
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Release-ComRef {
    param($Obj)
    if ($null -ne $Obj) {
        try { [void][System.Runtime.Interopservices.Marshal]::ReleaseComObject($Obj) } catch {}
    }
}

$resolvedSrc = (Resolve-Path -LiteralPath $DocxPath).Path
if (-not (Test-Path -LiteralPath $resolvedSrc -PathType Leaf)) {
    throw "Source manuscript file not found: $DocxPath"
}

$outTsvFull = [System.IO.Path]::GetFullPath($OutTsv)
$outTsvDir = [System.IO.Path]::GetDirectoryName($outTsvFull)
if ($outTsvDir -and -not (Test-Path -LiteralPath $outTsvDir)) {
    New-Item -ItemType Directory -Force -Path $outTsvDir | Out-Null
}

$outPdfFull = ""
if ($OutPdf -ne "") {
    $outPdfFull = [System.IO.Path]::GetFullPath($OutPdf)
    $outPdfDir = [System.IO.Path]::GetDirectoryName($outPdfFull)
    if ($outPdfDir -and -not (Test-Path -LiteralPath $outPdfDir)) {
        New-Item -ItemType Directory -Force -Path $outPdfDir | Out-Null
    }
}

$tempCopy = Join-Path ([System.IO.Path]::GetTempPath()) ("bopeng_linemap_" + [System.Guid]::NewGuid().ToString("N") + ".docx")
Copy-Item -LiteralPath $resolvedSrc -Destination $tempCopy -Force

$word = $null
$doc = $null
$rows = New-Object System.Collections.Generic.List[string]
$rows.Add("line_no`tpage_no`tpara_id`tkind`ttext")

try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0  # wdAlertsNone

    # 4th arg AddToRecentFiles = $false so temp copies never pollute Word's Recent list
    $doc = $word.Documents.Open($tempCopy, $false, $false, $false)

    # Guard: refuse manuscripts with unresolved tracked revisions
    if ($doc.Revisions.Count -gt 0) {
        throw ("Source manuscript contains {0} unresolved tracked revision(s). Accept all changes and pass the final clean manuscript .docx." -f $doc.Revisions.Count)
    }

    if ($doc.AutoHyphenation) {
        Write-Warning "AutoHyphenation is enabled in this manuscript; Word omits automatic line-break hyphens from Range.Text, which may split wrapped words."
    }

    if ($KeepExistingLineNumbering) {
        $secIdx = 0
        foreach ($sec in $doc.Sections) {
            $secIdx++
            $ln = $sec.PageSetup.LineNumbering
            if (-not $ln.Active -or $ln.RestartMode -ne 0 -or $ln.CountBy -ne 1) {
                throw ("Section {0} does not have active continuous CountBy=1 line numbering (Active={1}, RestartMode={2}, CountBy={3}). Omit -KeepExistingLineNumbering to normalize on the temporary copy." -f $secIdx, $ln.Active, $ln.RestartMode, $ln.CountBy)
            }
            Release-ComRef $ln
            Release-ComRef $sec
        }
    } else {
        foreach ($sec in $doc.Sections) {
            $ln = $sec.PageSetup.LineNumbering
            $ln.Active = $true
            $ln.StartingNumber = 1
            $ln.CountBy = 1
            $ln.RestartMode = 0  # wdRestartContinuous
            Release-ComRef $ln
            Release-ComRef $sec
        }
    }

    try {
        $doc.ActiveWindow.View.Type = 3  # wdPrintView
    } catch {}
    $doc.Repaginate()

    if ($outPdfFull -ne "") {
        # 17 = wdExportFormatPDF
        $doc.ExportAsFixedFormat($outPdfFull, 17)
    }

    $pane = $doc.ActiveWindow.Panes.Item(1)
    $pages = $pane.Pages
    $pageCount = $pages.Count
    $lineNo = 0
    $bodyParaId = 0
    $lastBodyParaStart = -1

    for ($pi = 1; $pi -le $pageCount; $pi++) {
        $page = $pages.Item($pi)
        $rects = $page.Rectangles
        $rectCount = $rects.Count
        for ($ri = 1; $ri -le $rectCount; $ri++) {
            $rect = $rects.Item($ri)
            $rectType = $rect.RectangleType
            if ($rectType -ne 0) {
                Release-ComRef $rect
                continue
            }
            $lines = $null
            try { $lines = $rect.Lines } catch { $lines = $null }
            if ($null -eq $lines) {
                Release-ComRef $rect
                continue
            }
            $lineCount = $lines.Count
            for ($li = 1; $li -le $lineCount; $li++) {
                $lineObj = $lines.Item($li)
                $rng = $lineObj.Range
                $storyType = $rng.StoryType
                if ($storyType -ne 1) {
                    Release-ComRef $rng
                    Release-ComRef $lineObj
                    continue
                }

                $inTable = [bool]$rng.Information(12)  # wdWithInTable
                $noLineNum = $false
                $paraStart = -1
                $p1 = $null
                try {
                    $p1 = $rng.Paragraphs.Item(1)
                    $paraStart = [int]$p1.Range.Start
                    $noLineNum = ([int]$p1.Format.NoLineNumber -ne 0)
                } catch {
                    $noLineNum = $false
                } finally {
                    Release-ComRef $p1
                }

                # Normalize Word special hyphen characters before whitespace cleanup:
                #   Chr(30) = non-breaking hyphen -> '-'
                #   Chr(31) = optional hyphen at line end -> '-', inline -> ''
                $rawText = [string]$rng.Text
                $rawText = $rawText -replace "\x1e", "-"
                $rawText = $rawText -replace "\x1f(?=[\r\n\x0b\x0c]*$)", "-"
                $rawText = $rawText -replace "\x1f", ""
                $cleanText = ($rawText -replace "[\r\n\t\a\x0b\x0c\x01]+", " ").Trim()

                $kind = "body"
                $assignedLineNo = 0
                $assignedParaId = 0
                if ($inTable) {
                    $kind = "table"
                } elseif ($noLineNum) {
                    $kind = "suppressed"
                } else {
                    $lineNo++
                    $assignedLineNo = $lineNo
                    if ($cleanText -eq "") {
                        $kind = "media_or_blank"
                    } else {
                        if ($paraStart -ge 0 -and $paraStart -ne $lastBodyParaStart) {
                            $bodyParaId++
                            $lastBodyParaStart = $paraStart
                        }
                        $assignedParaId = $bodyParaId
                    }
                }

                $rows.Add("$assignedLineNo`t$pi`t$assignedParaId`t$kind`t$cleanText")
                Release-ComRef $rng
                Release-ComRef $lineObj
            }
            Release-ComRef $lines
            Release-ComRef $rect
        }
        Release-ComRef $rects
        Release-ComRef $page
    }
    Release-ComRef $pages
    Release-ComRef $pane

    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText($outTsvFull, ($rows -join "`n") + "`n", $utf8NoBom)
    Write-Output ("EXPORTED_LINES={0} PAGES={1} TSV={2}" -f $lineNo, $pageCount, $outTsvFull)
} finally {
    if ($null -ne $doc) {
        try { $doc.Close([ref]0) } catch {}
        Release-ComRef $doc
    }
    if ($null -ne $word) {
        try { $word.Quit([ref]0) } catch {}
        Release-ComRef $word
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
    if (Test-Path -LiteralPath $tempCopy) {
        Remove-Item -LiteralPath $tempCopy -Force -ErrorAction SilentlyContinue
    }
}
