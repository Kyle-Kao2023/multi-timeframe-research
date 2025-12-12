# AI Trading MVP - 新電腦快速設置腳本
# 使用方法: 將此文件放在專案根目錄，然後執行 .\setup-new-computer.ps1

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  AI Trading MVP - 快速設置工具" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 獲取專案根目錄
$projectRoot = $PSScriptRoot
Set-Location $projectRoot

Write-Host "專案路徑: $projectRoot" -ForegroundColor Yellow
Write-Host ""

# 檢查 Python
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Step 1: 檢查環境" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python 未安裝或不在 PATH 中" -ForegroundColor Red
    Write-Host "請安裝 Python 3.10+ from https://www.python.org/" -ForegroundColor Yellow
    exit 1
}

# 檢查 Node.js
try {
    $nodeVersion = node --version 2>&1
    Write-Host "✓ Node.js: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Node.js 未安裝或不在 PATH 中" -ForegroundColor Red
    Write-Host "請安裝 Node.js 18+ from https://nodejs.org/" -ForegroundColor Yellow
    exit 1
}

# 檢查 npm
try {
    $npmVersion = npm --version 2>&1
    Write-Host "✓ npm: v$npmVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ npm 未找到" -ForegroundColor Red
    exit 1
}

Write-Host ""

# 設置 Python 環境
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Step 2: 設置 Python 環境" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

if (Test-Path ".venv") {
    Write-Host "虛擬環境已存在，跳過創建" -ForegroundColor Yellow
} else {
    Write-Host "創建 Python 虛擬環境..." -ForegroundColor Yellow
    python -m venv .venv
    Write-Host "✓ 虛擬環境創建完成" -ForegroundColor Green
}

Write-Host ""
Write-Host "啟動虛擬環境..." -ForegroundColor Yellow

# 檢查執行政策
$executionPolicy = Get-ExecutionPolicy
if ($executionPolicy -eq "Restricted") {
    Write-Host "需要設置執行政策來啟動虛擬環境" -ForegroundColor Yellow
    Write-Host "執行: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor White
    $setPolicyChoice = Read-Host "是否現在設置? (Y/N)"
    if ($setPolicyChoice -eq "Y" -or $setPolicyChoice -eq "y") {
        Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
        Write-Host "✓ 執行政策已更新" -ForegroundColor Green
    }
}

# 啟動虛擬環境並安裝依賴
Write-Host ""
Write-Host "安裝 Python 依賴..." -ForegroundColor Yellow
Write-Host "(這可能需要幾分鐘時間)" -ForegroundColor Gray
Write-Host ""

& .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Python 依賴安裝完成" -ForegroundColor Green
} else {
    Write-Host "⚠ 部分依賴可能安裝失敗，請檢查上方錯誤訊息" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "常見問題:" -ForegroundColor Yellow
    Write-Host "  - TA-Lib: 需要手動下載 wheel 文件" -ForegroundColor White
    Write-Host "  - PyTorch: 可能需要指定 CUDA 版本" -ForegroundColor White
}

Write-Host ""

# 設置前端
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Step 3: 設置前端環境" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Set-Location "frontend"

if (Test-Path "node_modules") {
    Write-Host "node_modules 已存在，跳過安裝" -ForegroundColor Yellow
    $reinstall = Read-Host "是否要重新安裝? (Y/N)"
    if ($reinstall -eq "Y" -or $reinstall -eq "y") {
        Write-Host "刪除舊的 node_modules..." -ForegroundColor Yellow
        Remove-Item -Recurse -Force node_modules -ErrorAction SilentlyContinue
        npm install
    }
} else {
    Write-Host "安裝前端依賴..." -ForegroundColor Yellow
    Write-Host "(這可能需要幾分鐘時間)" -ForegroundColor Gray
    Write-Host ""
    npm install
}

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ 前端依賴安裝完成" -ForegroundColor Green
} else {
    Write-Host "✗ 前端依賴安裝失敗" -ForegroundColor Red
    Set-Location ..
    exit 1
}

Set-Location ..

Write-Host ""

# 檢查環境變量
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Step 4: 環境配置" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

if (Test-Path ".env") {
    Write-Host "✓ .env 文件已存在" -ForegroundColor Green
} else {
    Write-Host "⚠ 未找到 .env 文件" -ForegroundColor Yellow
    $createEnv = Read-Host "是否創建預設 .env 文件? (Y/N)"
    if ($createEnv -eq "Y" -or $createEnv -eq "y") {
        @"
# Binance API (可選)
# BINANCE_API_KEY=your_api_key_here
# BINANCE_SECRET_KEY=your_secret_key_here

# 環境設置
NODE_ENV=development
"@ | Out-File -FilePath ".env" -Encoding UTF8
        Write-Host "✓ .env 文件已創建" -ForegroundColor Green
    }
}

Write-Host ""

# 完成
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  設置完成！" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "✓ 所有設置已完成！" -ForegroundColor Green
Write-Host ""
Write-Host "啟動應用程序:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Backend (Terminal 1):" -ForegroundColor White
Write-Host "   .\.venv\Scripts\Activate.ps1" -ForegroundColor Gray
Write-Host "   python main.py" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Frontend (Terminal 2):" -ForegroundColor White
Write-Host "   cd frontend" -ForegroundColor Gray
Write-Host "   npm run dev" -ForegroundColor Gray
Write-Host ""
Write-Host "3. 訪問: http://localhost:3000" -ForegroundColor White
Write-Host ""
Write-Host "更多資訊請查看 README.md" -ForegroundColor Yellow
Write-Host ""

# 詢問是否立即啟動
$startNow = Read-Host "是否現在啟動前端開發服務器? (Y/N)"
if ($startNow -eq "Y" -or $startNow -eq "y") {
    Write-Host ""
    Write-Host "啟動 Frontend..." -ForegroundColor Green
    Set-Location frontend
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "npm run dev"
    Set-Location ..
    Write-Host "✓ Frontend 已在新視窗啟動" -ForegroundColor Green
    Write-Host ""
    Write-Host "現在可以手動啟動 Backend:" -ForegroundColor Yellow
    Write-Host "  .\.venv\Scripts\Activate.ps1" -ForegroundColor White
    Write-Host "  python main.py" -ForegroundColor White
}

Write-Host ""
Write-Host "按任意鍵退出..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
