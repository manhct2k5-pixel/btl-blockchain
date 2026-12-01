$ErrorActionPreference='Stop'
$guideOutput=[System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../artifacts/huong_dan_demo'))
$guideDocPath=Join-Path $guideOutput 'Huong_dan_chay_va_thuyet_trinh_demo_Decentraland_DAO.docx'
$guideQa=Join-Path $guideOutput 'qa'
New-Item -ItemType Directory -Path $guideQa -Force | Out-Null
$guideApp=$null
$guideDocument=$null
$guideNoSave=0
try {
    $guideApp=New-Object -ComObject Word.Application
    $guideApp.DisplayAlerts=0
    $guideApp.AutomationSecurity=3
    $guideDocument=$guideApp.Documents.Open($guideDocPath,$false,$true,$false)
    $guideDocument.ActiveWindow.View.Type=3
    $guideDocument.Repaginate()
    $guidePages=$guideDocument.ActiveWindow.Panes.Item(1).Pages
    Write-Output ('Pages: '+$guidePages.Count)
    for($guidePageNo=1;$guidePageNo -le $guidePages.Count;$guidePageNo++){
        $guideBits=$guidePages.Item($guidePageNo).EnhMetaFileBits
        [System.IO.File]::WriteAllBytes((Join-Path $guideQa ('page-'+$guidePageNo+'.emf')),[byte[]]$guideBits)
        Write-Output ('Rendered '+$guidePageNo)
    }
    $guideCount=$guideDocument.ComputeStatistics(2)
    Set-Content -LiteralPath (Join-Path $guideQa 'page_count.txt') -Value $guideCount
    Write-Output 'All pages exported'
} finally {
    if($guideDocument){$guideDocument.Close([ref]$guideNoSave)}
    if($guideApp){$guideApp.Quit([ref]$guideNoSave)}
}
