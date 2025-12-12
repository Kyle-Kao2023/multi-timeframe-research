# AI Trading MVP - 專案打包腳本
# 使用方法: .\package-project.ps1

$ErrorActionPreference = "Continue"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  AI Trading MVP - 專案打包工具" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 設置路徑
$projectRoot = "C:\Users\user\Documents\mvp"
$desktopPath = [Environment]::GetFolderPath("Desktop")
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$backupName = "mvp-backup-$timestamp"
$backupPath = Join-Path $desktopPath $backupName
$zipPath = Join-Path $desktopPath "$backupName.zip"

Write-Host "專案路徑: $projectRoot" -ForegroundColor Yellow
Write-Host "備份路徑: $backupPath" -ForegroundColor Yellow
Write-Host "壓縮檔名: $zipPath" -ForegroundColor Yellow
Write-Host ""

# 詢問用戶選擇打包方式
Write-Host "請選擇打包方式:" -ForegroundColor Green
Write-Host "1. Git 方式 (推薦 - 需要先設置 git remote)" -ForegroundColor White
Write-Host "2. 壓縮檔案 (直接創建 .zip)" -ForegroundColor White
Write-Host "3. 兩者都執行" -ForegroundColor White
Write-Host ""
$choice = Read-Host "請輸入選項 (1/2/3)"

# Git 打包
if ($choice -eq "1" -or $choice -eq "3") {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "  Git 初始化與提交" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    
    Set-Location $projectRoot
    
    # 檢查是否已經是 git repo
    if (Test-Path ".git") {
        Write-Host "✓ Git repository 已存在" -ForegroundColor Green
    } else {
        Write-Host "初始化 Git repository..." -ForegroundColor Yellow
        git init
        Write-Host "✓ Git 初始化完成" -ForegroundColor Green
    }
    
    # 添加所有文件
    Write-Host "添加文件到 Git..." -ForegroundColor Yellow
    git add .
    
    # 提交
    Write-Host "提交變更..." -ForegroundColor Yellow
    git commit -m "Backup commit - $timestamp" -m "Project ready for migration"
    
    Write-Host ""
    Write-Host "✓ Git 提交完成！" -ForegroundColor Green
    Write-Host ""
    Write-Host "接下來請執行以下命令來推送到遠端:" -ForegroundColor Yellow
    Write-Host "  git remote add origin <your-repo-url>" -ForegroundColor White
    Write-Host "  git push -u origin main" -ForegroundColor White
    Write-Host ""
}

# 壓縮打包
if ($choice -eq "2" -or $choice -eq "3") {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "  創建壓縮備份" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    
    # 創建臨時備份目錄
    Write-Host "創建備份目錄..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $backupPath -Force | Out-Null
    
    # 排除的目錄列表
    $excludeDirs = @(
        "node_modules",
        ".venv",
        "venv",
        ".next",
        "__pycache__",
        ".git"
    )
    
    # 複製文件（排除大型目錄）
    Write-Host "複製專案文件（排除大型依賴目錄）..." -ForegroundColor Yellow
    
    Get-ChildItem -Path $projectRoot | ForEach-Object {
        $itemName = $_.Name
        $shouldExclude = $false
        
        foreach ($excludeDir in $excludeDirs) {
            if ($itemName -eq $excludeDir) {
                Write-Host "  跳過: $itemName" -ForegroundColor Gray
                $shouldExclude = $true
                break
            }
        }
        
        if (-not $shouldExclude) {
            Write-Host "  複製: $itemName" -ForegroundColor White
            Copy-Item -Path $_.FullName -Destination $backupPath -Recurse -Force
        }
    }
    
    Write-Host ""
    Write-Host "壓縮備份..." -ForegroundColor Yellow
    
    # 壓縮
    Compress-Archive -Path "$backupPath\*" -DestinationPath $zipPath -CompressionLevel Optimal -Force
    
    # 刪除臨時目錄
    Remove-Item -Path $backupPath -Recurse -Force
    
    # 獲取檔案大小
    $zipSize = (Get-Item $zipPath).Length / 1MB
    $zipSizeFormatted = "{0:N2} MB" -f $zipSize
    
    Write-Host ""
    Write-Host "✓ 壓縮完成！" -ForegroundColor Green
    Write-Host "  檔案位置: $zipPath" -ForegroundColor White
    Write-Host "  檔案大小: $zipSizeFormatted" -ForegroundColor White
    Write-Host ""
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  打包完成摘要" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "✓ 專案已準備好遷移！" -ForegroundColor Green
Write-Host ""
Write-Host "新電腦設置步驟:" -ForegroundColor Yellow
Write-Host "1. 安裝 Python 3.12+ 和 Node.js 24+" -ForegroundColor White
Write-Host "2. 解壓/Clone 專案" -ForegroundColor White
Write-Host "3. 參考 README.md 進行設置" -ForegroundColor White
Write-Host "4. 詳細步驟請查看專案遷移指南" -ForegroundColor White
Write-Host ""
Write-Host "相關文檔:" -ForegroundColor Yellow
Write-Host "  - README.md (專案說明)" -ForegroundColor White
Write-Host "  - PROJECT_MIGRATION_GUIDE.md (詳細遷移指南)" -ForegroundColor White
Write-Host "  - requirements.txt (Python 依賴)" -ForegroundColor White
Write-Host "  - frontend/package.json (Frontend 依賴)" -ForegroundColor White
Write-Host ""

# 詢問是否要打開檔案所在位置
$openFolder = Read-Host "是否要打開備份檔案所在位置? (Y/N)"
if ($openFolder -eq "Y" -or $openFolder -eq "y") {
    explorer $desktopPath
}

Write-Host ""
Write-Host "按任意鍵退出..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
