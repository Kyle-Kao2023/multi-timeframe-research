內容包含：
✔ 系統架構
✔ 功能規格
✔ 技術規格
✔ 實現方式
✔ 模組流程
✔ 資料流
✔ 參考技術 / 論文 / Repo
✔ 未來擴展性考量


---

# 📄 **AI Trading MVP – Full Specification Document**

**Version 1.0 – 2025**
**Scope:** 覆蓋 MVP 系統功能（不含前端 UI 設計）

---

# **1. Overview**

本 MVP 的目標為打造一套「能看盤、能推理、能記憶、能行為」的智能交易系統：

* 能像人類交易員一樣從圖表與數據「理解市場結構」。
* 能進行多模態推理：視覺（chart）+ 數據（OHLCV）+ orderflow（LOB）。
* 能依據長期記憶（GraphRAG）學習並改善策略。
* 能使用安全 Dry-Run 來模擬真實交易行為。
* 能經過 Reinforcement Signals 漸漸形成穩定、一致的交易邏輯。

---

# **2. Core System Architecture**

```
    TradingView Screenshot + Market Data + Orderbook
                       │
                       ▼
             Perception Layer (Vision + Data)
                       │
                       ▼
          Multi-Timeframe Reasoning (HTF → LTF)
                       │
                       ▼
                   AgentFlow
            (LLM Strategy Orchestration)
                       │
                       ▼
              Action Layer (Dry-Run Engine)
                       │
                       ▼
                GraphRAG Long-Term Memory
                       │
                       ▼
            Reinforcement Learning Signals
```

---

# **3. System Modules**

## **3.1 Perception Layer – Market Understanding**

### **Capabilities**

* TradingView 截圖解析（OpenCV / YOLO）
* 時序模型（Kronos embedding）
* Orderflow 訊號（CVD, L2 depth, imbalance, sweep）
* 自動偵測指標狀態（OB/FVG、Pivot、Vegas、Regression、Divergence）

### **Technical Implementation**

| Component        | Description                      | Technology               |
| ---------------- | -------------------------------- | ------------------------ |
| Chart Capture    | Chromium Headless 自動截圖           | Puppeteer / Playwright   |
| Image Parsing    | K 棒、引線、箱體、指標等視覺元素辨識              | OpenCV / YOLO            |
| OHLCV Processing | 多時間框架 K 線聚合                      | Pandas / Polars          |
| Kronos Model     | High-resolution Kline Encoder    | Model from PDF / PyTorch |
| Orderflow        | L2 → imbalance + sweep detection | Python CEX API / Numpy   |

---

## **3.2 Multi-Timeframe Reasoning Engine**

### **Purpose**

* 將 1D→4H→1H→15m→5m→1m 訊號整合成「市場結構描述」
* 基於 HTF 建立：

  * 趨勢方向
  * OB/FVG 區
  * Pivot / Regression 傾向
* 基於 LTF 建立：

  * 微型流動性行為
  * 二次確認進場模式
  * 假突破偵測

### **技术實現**

* HTF Scaffolding 架構（Feature Graph）
* LTF Microstructure 掃描
* HTF-LTF Consistency Scoring（用於進場評分）

### **Reference**

* ICT / SMC Literature
* Multi-timeframe factor aggregation papers

---

## **3.3 AgentFlow Reasoning Layer**

### **Purpose**

主控系統的智能行為大腦：

* 整合 perception → 形成語意化市場理解
* 調用工具（Tool-Calling）進行推理
* 給出交易建議（做多 / 做空 / 停看）
* 產生 SL/TP 值與 trade confidence
* 記錄思考鏈（CoT）

### **Technical Implementation**

* AgentFlow pipeline orchestrator
* Tool registry:

  * get_HTF_structure()
  * get_LTF_microstructure()
  * detect_fvg()
  * orderflow_analysis()
  * Kronos_prediction()
  * query_memory()
* Reasoning graph（LLM chain-of-thought）

### **Reference**

* Repository: [https://github.com/lupantech/AgentFlow](https://github.com/lupantech/AgentFlow)
* Tool-oriented LLM frameworks
* Alpha Arena usage experiences

---

## **3.4 Dry-Run Execution Engine**

### **Purpose**

沙盒交易引擎，可模擬：

* Slippage
* 手續費
* 清算（leverage 時尤為重要）
* 市場 impact
* Orderbook-based fill rate

### **Behavior Output**

* Entry price
* Exit price
* Max adverse excursion (MAE)
* Max favorable excursion (MFE)
* Realistic PnL
* Trade metadata → 存入 GraphRAG Memory

### **Technical Implementation**

* Backtest-like FIFO fill simulator
* Orderbook-based slippage emulator
* Per-trade max drawdown calculator

### **Reference**

* VectorBT
* Backtrader
* Market microstructure simulation papers

---

## **3.5 GraphRAG Memory Engine**

### **Purpose**

建立 AI 的 **交易長期記憶**。

每個 Episode 包含：

* Chart snapshot
* All extracted features (HTF, LTF, orderflow)
* AgentFlow reasoning text
* Trade action
* Outcome
* Similarity links
* Human reinforcement tags

### **Capabilities**

* Query similar setups
* Visualize memory graph
* Avoid重複犯錯
* 強化成功模式
* 形成「風格化交易策略」

### **Technical Implementation**

* Microsoft GraphRAG pipeline
* Node: episode
* Edge: similarity（embedding + graph relation）
* Memory replay for training agent

### **Reference**

* GraphRAG: [https://github.com/microsoft/graphrag](https://github.com/microsoft/graphrag)
* Episodic RL memory papers

---

## **3.6 Reinforcement Layer**

### **Purpose**

讓 AgentFlow 的行為逐步符合交易邏輯，而非隨意判斷。

### **Reward / Penalty Examples**

| 行為                | 回饋 |
| ----------------- | -- |
| Good Entry        | +2 |
| Bad Entry         | –3 |
| Good Skip         | +1 |
| Overtrade         | –2 |
| Violate Risk Rule | –5 |

### **Technical Implementation**

* Human feedback annotation
* Memory-based behavioral scoring
* Reward model shaping agent prompts
* Policy constraints injected into agent

### **Reference**

* RLHF papers
* Offline RL for Finance research
* AlphaTrade Behavioral RL studies

---

# **4. Functional Specifications**

## **4.1 Core Functions**

| Function                 | Description                        |
| ------------------------ | ---------------------------------- |
| Chart Vision Parsing     | 自動解析 TV 圖像，取得技術結構                  |
| Multi-TF Market Analysis | 合併 1D/4H/1H/15m/5m/1m              |
| AgentFlow Reasoning      | 交易建議、策略推理、風控分析                     |
| Orderflow Engine         | 偵測 sweep、吸收、fake breakout          |
| Dry-Run Trading          | 模擬真實市場行為                           |
| GraphRAG Memory          | 儲存 + 查詢 + 分析過往 setup               |
| RL Signal Feedback       | 修正 agent 交易風格與行為                   |
| Human Override           | 人類可對 agent 做 annotation 與 feedback |

---

# **5. Data Flow Specification**

```
1. TradingView Screenshot → Vision Engine (OpenCV)
2. OHLCV → Multi-TF Aggregator
3. L2 Orderbook → Orderflow Engine
4. Kronos → LTF Behavior Prediction
5. Combined Features → AgentFlow
6. AgentFlow Output → Action Layer (Dry-run)
7. Trade Episode → GraphRAG Memory
8. Memory → RL Reward Model → AgentFlow Prompt Modifier
```

---

# **6. API / Internal Interfaces**

| Module         | Input           | Output                  |
| -------------- | --------------- | ----------------------- |
| Vision API     | image           | feature_json            |
| HTF Engine     | ohlcv           | htf_structure           |
| LTF Engine     | ohlcv           | microstructure          |
| Kronos Engine  | sequences       | embedding/prediction    |
| Orderflow API  | L2 data         | sweep/imbalance metrics |
| AgentFlow      | text + features | proposed_action         |
| Dry-Run Engine | action          | trade_stats             |
| Memory Engine  | episode         | memory_node_id          |
| RL Layer       | episode outcome | policy_modifier         |

---

# **7. Technology Stack**

### **Backend / Core**

* Python (FastAPI)
* PyTorch（Kronos、Vision、embedding 工作）
* OpenCV + YOLO
* Polars / Pandas
* Redis（state management）
* Postgres（storage for episodes）
* Neo4j（GraphRAG nodes）

### **ML / Agent**

* AgentFlow
* GraphRAG
* HF Transformers
* LLM Tool Use Framework

### **External Data**

* Binance REST + Websocket
* TradingView chart capture

---

# **8. Non-Functional Requirements**

### **Performance**

* Screenshot parsing: <500ms
* AgentFlow reasoning: <1500ms
* Orderbook processing: real-time (<200ms)

### **Safety**

* No real trading without explicit enable
* Stop-loss boundary enforcement
* RL reward must not drift agent to reckless trades

### **Scalability**

* Memory episodes up to 1M nodes
* Re-trainable memory embeddings

### **Maintainability**

* Modular tool registry
* Pluggable models（Kronos 可替換）

---

# **9. MVP Deliverables Checklist**

| Item               | Description       | Status |
| ------------------ | ----------------- | ------ |
| Vision Engine      | TV 看盤解析           | MVP    |
| Multi-TF Engine    | 市場結構識別            | MVP    |
| Orderflow Engine   | imbalance + sweep | MVP    |
| Kronos Integration | LTF modeling      | MVP    |
| AgentFlow          | 推理框架              | MVP    |
| Dry-Run Simulator  | 行為沙盒              | MVP    |
| GraphRAG Memory    | Episode graph     | MVP    |
| RL Reward System   | 行為校正              | MVP    |

---

# **10. References**

### **Libraries / Repo**

* AgentFlow: [https://github.com/lupantech/AgentFlow](https://github.com/lupantech/AgentFlow)
* GraphRAG: [https://github.com/microsoft/graphrag](https://github.com/microsoft/graphrag)
* OpenCV: [https://opencv.org](https://opencv.org)
* YOLOv8: [https://github.com/ultralytics/ultralytics](https://github.com/ultralytics/ultralytics)
* VectorBT: [https://github.com/polakowo/vectorbt](https://github.com/polakowo/vectorbt)

### **Papers / Research**

* Chronos / Kronos Kline Modeling (user PDF 103910.pdf)
* Market Microstructure Studies
* Episodic Memory RL
* Meta-RL Training
* Time-series embedding papers

---

# ✔ 文件結束（Spec v1）