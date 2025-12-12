# GitHub 上傳指南

## 重要安全提醒

**在上傳之前，請再次確認以下事項：**

### 1. API Keys 安全檢查

- ✅ `.env` 文件已被 `.gitignore` 排除
- ✅ 已創建 `.env.example` 作為配置範例
- ✅ `.gitignore` 已配置排除所有敏感文件

**請執行以下命令驗證 .env 不會被提交：**

```bash
git check-ignore .env
```

如果返回 `.env`，表示該文件已被正確忽略。

### 2. 檢查是否有敏感信息

```bash
# 搜索可能的 API keys
git grep -i "api.*key" | grep -v ".example" | grep -v "your_"

# 搜索可能的 tokens
git grep -i "token" | grep -v ".example" | grep -v "your_"
```

如果發現任何真實的 keys 或 tokens，請立即執行：

```bash
git rm --cached <文件名>
git commit --amend
```

## 上傳到 GitHub

### 方法 1: 使用 GitHub CLI (推薦)

1. 安裝 GitHub CLI（如果尚未安裝）：
   - Windows: `winget install GitHub.cli`
   - Mac: `brew install gh`
   - Linux: 參考 https://cli.github.com/

2. 登入 GitHub：
```bash
gh auth login
```

3. 創建新的 GitHub 倉庫並推送：
```bash
# 創建公開倉庫
gh repo create ai-trading-mvp --public --source=. --push

# 或創建私有倉庫
gh repo create ai-trading-mvp --private --source=. --push
```

### 方法 2: 使用 Git 命令行

1. 在 GitHub 網站上創建新倉庫：
   - 訪問 https://github.com/new
   - 倉庫名稱: `ai-trading-mvp`（或您喜歡的名稱）
   - 描述: AI-powered trading system with real-time charts
   - **不要**初始化 README、.gitignore 或 license（我們已經有了）

2. 添加遠程倉庫並推送：
```bash
# 替換 YOUR_USERNAME 為您的 GitHub 用戶名
git remote add origin https://github.com/YOUR_USERNAME/ai-trading-mvp.git

# 推送到 GitHub
git push -u origin master
```

3. 如果使用 SSH（推薦）：
```bash
git remote add origin git@github.com:YOUR_USERNAME/ai-trading-mvp.git
git push -u origin master
```

## 設置完成後

### 1. 驗證上傳成功

訪問您的 GitHub 倉庫頁面，確認：
- [x] 所有文件都已上傳
- [x] `.env` 文件不在倉庫中
- [x] `.env.example` 文件存在
- [x] README.md 正確顯示

### 2. 在新電腦上克隆專案

```bash
# 克隆倉庫
git clone https://github.com/YOUR_USERNAME/ai-trading-mvp.git
cd ai-trading-mvp

# 設置環境變數
cp .env.example .env
nano .env  # 或使用其他編輯器填入真實的 API keys

# 安裝 Python 依賴
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 安裝前端依賴
cd frontend
npm install

# 啟動應用
# Terminal 1:
python main.py

# Terminal 2:
cd frontend
npm run dev
```

### 3. 設置 GitHub Secrets（用於 CI/CD）

如果您計劃使用 GitHub Actions，請在倉庫設置中添加以下 secrets：

1. 進入倉庫 → Settings → Secrets and variables → Actions
2. 添加以下 secrets：
   - `BINANCE_API_KEY`
   - `BINANCE_SECRET_KEY`
   - `GITHUB_TOKEN`（GitHub 自動提供）

## 後續開發建議

### 1. 設置分支保護

- 進入 Settings → Branches
- 添加規則保護 `master` 分支
- 要求 PR review 才能合併

### 2. 創建開發分支

```bash
git checkout -b develop
git push -u origin develop
```

### 3. 使用 Pull Request 工作流程

```bash
# 創建功能分支
git checkout -b feature/new-indicator
# ... 開發 ...
git add .
git commit -m "Add new indicator feature"
git push -u origin feature/new-indicator
# 在 GitHub 上創建 Pull Request
```

## 排除故障

### 如果不小心提交了敏感信息

**立即執行以下步驟：**

1. **撤銷 API Keys**：
   - 立即在相應平台（Binance、GitHub 等）撤銷所有已洩漏的 keys

2. **從歷史記錄中移除**：
```bash
# 使用 git-filter-repo（推薦）
pip install git-filter-repo
git filter-repo --path .env --invert-paths

# 或使用 BFG Repo-Cleaner
# 下載: https://rtyley.github.io/bfg-repo-cleaner/
java -jar bfg.jar --delete-files .env
git reflog expire --expire=now --all && git gc --prune=now --aggressive

# 強制推送（警告：這會改寫歷史）
git push --force
```

3. **重新生成所有 API Keys**

### 推送被拒絕

```bash
# 如果遠程有更新
git pull --rebase origin master
git push
```

### 大文件問題

如果遇到文件過大錯誤：

```bash
# 使用 Git LFS
git lfs install
git lfs track "*.psd"
git lfs track "*.mp4"
git add .gitattributes
git commit -m "Configure Git LFS"
```

## 項目統計

```bash
# 查看代碼統計
git ls-files | wc -l                    # 文件數量
git ls-files | xargs wc -l              # 代碼行數
```

## 相關資源

- [GitHub 文檔](https://docs.github.com/)
- [Git 最佳實踐](https://git-scm.com/book/en/v2)
- [.gitignore 生成器](https://gitignore.io/)
- [GitHub CLI 文檔](https://cli.github.com/manual/)

---

**準備就緒！您的專案已經整理完畢，可以安全地上傳到 GitHub 了。**

祝開發順利！
