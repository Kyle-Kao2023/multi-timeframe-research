# 🤖 AI Trading MVP - AgentFlow Edition

> An AI-powered trading system with advanced chart analysis and agentflow-based decision making

## 🎯 專案概述

這是一個基於 AgentFlow 架構的 AI 交易系統 MVP，結合了：
- ✅ **實時 K線圖表** - 高仿 TradingView 的專業圖表
- ✅ **多時間框架分析** - 1m, 5m, 15m, 1h, 4H, 1D
- ✅ **自定義技術指標** - Vegas Ribbon, Pivots, 以及更多
- ✅ **AI 決策引擎** - Kronos 引擎提供智能交易建議
- ✅ **實時數據源** - 整合 Binance WebSocket 和 REST API

## 🚀 快速開始

### 前置需求

- Python 3.10+ (推薦 3.12)
- Node.js 18+ (推薦 24+)
- npm 9+

### 安裝步驟

#### 1. 克隆專案

```bash
git clone <repository-url>
cd mvp
```

#### 2. 設置 Python 環境

```bash
# 創建虛擬環境
python -m venv .venv

# 啟動虛擬環境
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1

# Linux/Mac:
source .venv/bin/activate

# 安裝依賴
pip install -r requirements.txt
```

#### 3. 設置前端

```bash
cd frontend
npm install
```

#### 4. 啟動應用

**Terminal 1 - Backend:**
```bash
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

訪問 `http://localhost:3000`

## 📂 專案結構

```
mvp/
├── frontend/              # Next.js 前端應用
│   ├── app/              # 頁面路由
│   ├── components/       # React 組件
│   │   ├── trading/     # 交易相關組件
│   │   │   └── KLineChart/  # K線圖表組件 ⭐
│   │   └── ui/          # UI 組件庫 (Shadcn)
│   └── lib/             # 工具函數和數據源
├── src/                  # Python Backend
│   ├── agentflow_adapter/  # Agent流程適配
│   ├── env/             # 交易環境
│   ├── kronos/          # AI 決策引擎
│   ├── orderflow/       # 訂單流分析
│   └── vision/          # 視覺分析
└── main.py              # Backend 入口
```

## 🎨 主要功能

### 📊 實時圖表系統

- **TradingView 風格界面** - 專業深色主題
- **多交易對支持** - BTC, ETH, BNB, SOL 等
- **實時數據更新** - WebSocket 連接
- **歷史數據載入** - 500+ 根 K線
- **自定義指標** - 可擴展的指標系統

### 🤖 AI 決策系統

- **Kronos 引擎** - 深度學習決策模型
- **多時間框架分析** - HTF + LTF 綜合判斷
- **訂單流分析** - 市場微觀結構分析
- **風險管理** - 智能止損和倉位管理

## 🔧 技術棧

### Frontend
- Next.js 16
- React 19
- TypeScript
- Tailwind CSS
- Shadcn UI
- KLineCharts 9.8.12

### Backend
- Python 3.12
- FastAPI
- PyTorch (Kronos 引擎)
- Pandas, NumPy
- OpenCV (視覺分析)

### 數據源
- Binance API (REST + WebSocket)
- 自定義 Datafeed 適配器

## 📚 文檔

- [專案遷移指南](./PROJECT_MIGRATION_GUIDE.md)
- [KLineChart 修復報告](./klinechart_fix_walkthrough.md)
- [UI/UX 規範](./UI_UX_SPECIFICATION_STRICT.md)

## 🐛 故障排除

### K線圖不顯示數據

1. 檢查瀏覽器 Console (F12)
2. 確認看到 "Loaded XXX historical candles" 日誌
3. 訪問 `http://localhost:3000/test-datafeed.html` 測試 API 連接
4. 檢查防火牆是否阻擋 Binance API

### Python 依賴安裝失敗

**TA-Lib**:
```bash
# Windows: 下載 wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/#ta-lib
pip install TA_Lib-0.4.XX-cpXX-cpXX-win_amd64.whl
```

**PyTorch**:
```bash
# CPU 版本
pip install torch torchvision torchaudio

# GPU 版本 (CUDA)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 🔐 環境配置

**重要：首次使用請先配置環境變數！**

1. 複製範例文件：
```bash
cp .env.example .env
```

2. 編輯 `.env` 文件，填入您的 API Keys：
```bash
# GitHub Token (用於程式碼分析)
GITHUB_TOKEN=your_github_token_here

# Binance API (如需實盤交易)
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key

# 環境
NODE_ENV=development
```

**安全提醒**：
- ⚠️ 絕對不要將 `.env` 文件提交到 Git
- ⚠️ 已包含在 `.gitignore` 中
- ✅ 只提交 `.env.example` 範例文件

## 📈 路線圖

- [x] K線圖表基礎功能
- [x] 實時數據訂閱
- [x] 歷史數據載入
- [x] 基礎技術指標
- [ ] Order Blocks (OB) 檢測
- [ ] Fair Value Gaps (FVG) 標記
- [ ] 多時間框架視圖
- [ ] 交易執行引擎
- [ ] 回測系統
- [ ] 績效分析面板

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📝 版本

**當前版本**: 0.1.0  
**最後更新**: 2025-11-28

## 📄 License

MIT License

---

**Made with ❤️ by Antigravity AI Team**
