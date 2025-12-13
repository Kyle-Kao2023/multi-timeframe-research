# AI Trading MVP 系統架構與設計流程

> 完整的系統架構圖表與資料流程設計（使用 Mermaid）

---

## 目錄

1. [系統總覽架構圖](#1-系統總覽架構圖)
2. [五階段開發流程](#2-五階段開發流程)
3. [完整 Episode 執行流程](#3-完整-episode-執行流程)
4. [資料模型關係圖](#4-資料模型關係圖)
5. [服務層架構](#5-服務層架構)
6. [適配器模式設計](#6-適配器模式設計)
7. [API 端點路由圖](#7-api-端點路由圖)
8. [可重現性機制](#8-可重現性機制)
9. [時序圖：交易 Episode 完整流程](#9-時序圖交易-episode-完整流程)
10. [部署架構圖](#10-部署架構圖)

---

## 1. 系統總覽架構圖

```mermaid
graph TB
    subgraph "客戶端層"
        CLIENT[外部客戶端/UI]
    end

    subgraph "API 閘道層"
        FASTAPI[FastAPI 主應用<br/>trace_id 中間件<br/>CORS / 認證]
    end

    subgraph "路由層 (API Routers)"
        R_PERCEPTION[Perception Router<br/>/perception/*]
        R_AGENT[Agent Router<br/>/agent/*]
        R_EXECUTION[Execution Router<br/>/execution/*]
        R_MEMORY[Memory Router<br/>/memory/*]
        R_RL[RL Router<br/>/rl/*]
        R_CONFIG[Config Router<br/>/config/*]
        R_REPLAY[Replay Router<br/>/replay/*]
    end

    subgraph "協調層"
        ORCHESTRATOR[Episode Orchestrator<br/>原子性工作流程<br/>重試 & 補償]
    end

    subgraph "服務層 (Business Logic)"
        S_PERCEPTION[Perception Service<br/>視覺 + 市場狀態]
        S_AGENT[Agent Service<br/>交易提案生成]
        S_EXECUTION[Execution Service<br/>Dry-run 模擬]
        S_MEMORY[Memory Service<br/>Episode 儲存]
        S_RL[RL Service<br/>獎勵 & 策略提示]
        S_JOB[Job Manager<br/>異步任務管理]
    end

    subgraph "適配器層 (Adapter Interfaces)"
        A_MARKET[MarketDataProvider<br/>OHLCV + L2 資料]
        A_VISION[VisionParser<br/>圖表視覺分析]
        A_KRONOS[KronosModel<br/>時序預測]
        A_ORDERFLOW[OrderflowAnalyzer<br/>訂單流分析]
        A_LLM[AgentFlowClient<br/>LLM 推理]
        A_GRAPH[GraphMemoryStore<br/>圖記憶體]
        A_BLOB[BlobStore<br/>Artifact 儲存]
        A_POLICY[PolicyHintsStore<br/>策略提示]
    end

    subgraph "外部系統層"
        EXT_BINANCE[Binance API<br/>WebSocket + REST]
        EXT_REDIS[Redis<br/>快取 + 任務佇列]
        EXT_POSTGRES[(PostgreSQL<br/>Episode 資料)]
        EXT_NEO4J[(Neo4j<br/>圖記憶體)]
        EXT_LLM[OpenAI/Anthropic<br/>LLM API]
        EXT_S3[S3/MinIO<br/>Blob 儲存]
    end

    CLIENT --> FASTAPI
    FASTAPI --> R_PERCEPTION
    FASTAPI --> R_AGENT
    FASTAPI --> R_EXECUTION
    FASTAPI --> R_MEMORY
    FASTAPI --> R_RL
    FASTAPI --> R_CONFIG
    FASTAPI --> R_REPLAY

    R_PERCEPTION --> S_PERCEPTION
    R_AGENT --> S_AGENT
    R_EXECUTION --> S_EXECUTION
    R_MEMORY --> S_MEMORY
    R_RL --> S_RL

    ORCHESTRATOR --> S_PERCEPTION
    ORCHESTRATOR --> S_AGENT
    ORCHESTRATOR --> S_EXECUTION
    ORCHESTRATOR --> S_MEMORY
    ORCHESTRATOR --> S_RL

    S_PERCEPTION --> A_MARKET
    S_PERCEPTION --> A_VISION
    S_PERCEPTION --> A_KRONOS
    S_PERCEPTION --> A_ORDERFLOW
    S_AGENT --> A_LLM
    S_AGENT --> A_POLICY
    S_MEMORY --> A_GRAPH
    S_MEMORY --> A_BLOB
    S_RL --> A_POLICY
    S_PERCEPTION --> S_JOB
    S_AGENT --> S_JOB

    A_MARKET -.-> EXT_BINANCE
    A_MARKET -.-> EXT_REDIS
    A_LLM -.-> EXT_LLM
    A_GRAPH -.-> EXT_NEO4J
    A_GRAPH -.-> EXT_POSTGRES
    A_BLOB -.-> EXT_S3
    A_POLICY -.-> EXT_POSTGRES
    S_JOB -.-> EXT_REDIS

    style ORCHESTRATOR fill:#ff6b6b,stroke:#c92a2a,stroke-width:3px,color:#fff
    style FASTAPI fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style EXT_POSTGRES fill:#51cf66,stroke:#2f9e44,stroke-width:2px,color:#fff
    style EXT_REDIS fill:#ff8787,stroke:#fa5252,stroke-width:2px,color:#fff
    style EXT_NEO4J fill:#ffd43b,stroke:#f59f00,stroke-width:2px,color:#000
```

---

## 2. 五階段開發流程

```mermaid
graph LR
    subgraph "Phase 0: 骨架驗證"
        P0_START[開始] --> P0_1[建立專案結構]
        P0_1 --> P0_2[定義 Pydantic 模型]
        P0_2 --> P0_3[建立 ORM 模型]
        P0_3 --> P0_4[實作 FastAPI 路由]
        P0_4 --> P0_5[建立適配器介面]
        P0_5 --> P0_6[實作 Stub 適配器]
        P0_6 --> P0_7[建構協調器骨架]
        P0_7 --> P0_8[撰寫基礎測試]
        P0_8 --> P0_DONE{Phase 0<br/>完成 ✅}
    end

    subgraph "Phase 1: 真實資料整合"
        P1_START[開始 Phase 1] --> P1_1[實作 Binance<br/>MarketDataProvider]
        P1_1 --> P1_2[建立 Redis<br/>Orderbook Cache]
        P1_2 --> P1_3[實作時間對齊邏輯]
        P1_3 --> P1_4[接線 BlobStore]
        P1_4 --> P1_5[新增指數退避]
        P1_5 --> P1_DONE{Phase 1<br/>完成}
    end

    subgraph "Phase 2: 執行模擬器"
        P2_START[開始 Phase 2] --> P2_1[實作滑點模型]
        P2_1 --> P2_2[實作手續費計算]
        P2_2 --> P2_3[實作清算邏輯]
        P2_3 --> P2_4[強制執行風險防護]
        P2_4 --> P2_5[建立確定性測試]
        P2_5 --> P2_DONE{Phase 2<br/>完成}
    end

    subgraph "Phase 3: 代理推理"
        P3_START[開始 Phase 3] --> P3_1[整合真實 LLM API]
        P3_1 --> P3_2[實作工具呼叫]
        P3_2 --> P3_3[注入策略提示]
        P3_3 --> P3_4[新增超時 & 容錯]
        P3_4 --> P3_DONE{Phase 3<br/>完成}
    end

    subgraph "Phase 4: 記憶 & 學習"
        P4_START[開始 Phase 4] --> P4_1[整合 Neo4j<br/>GraphMemoryStore]
        P4_1 --> P4_2[實作相似度查詢]
        P4_2 --> P4_3[實作獎勵計算]
        P4_3 --> P4_4[生成策略提示]
        P4_4 --> P4_5[實作 A/B 重播]
        P4_5 --> P4_DONE{Phase 4<br/>完成 🎉}
    end

    P0_DONE -->|核准| P1_START
    P1_DONE -->|核准| P2_START
    P2_DONE -->|核准| P3_START
    P3_DONE -->|核准| P4_START

    style P0_DONE fill:#51cf66,stroke:#2f9e44,stroke-width:3px,color:#fff
    style P1_DONE fill:#ffd43b,stroke:#f59f00,stroke-width:2px,color:#000
    style P2_DONE fill:#ffd43b,stroke:#f59f00,stroke-width:2px,color:#000
    style P3_DONE fill:#ffd43b,stroke:#f59f00,stroke-width:2px,color:#000
    style P4_DONE fill:#ff6b6b,stroke:#c92a2a,stroke-width:3px,color:#fff
```

---

## 3. 完整 Episode 執行流程

```mermaid
flowchart TD
    START([開始 Episode]) --> INIT[生成 episode_id<br/>設定 trace_id]
    INIT --> BUILD_STATE[建構 Market State]

    BUILD_STATE --> FETCH_VISION{需要<br/>視覺資料?}
    FETCH_VISION -->|是| VISION_JOB[啟動視覺解析任務<br/>VisionParser]
    FETCH_VISION -->|否| FETCH_OHLCV
    VISION_JOB --> WAIT_VISION[等待任務完成]
    WAIT_VISION --> FETCH_OHLCV

    FETCH_OHLCV[獲取多時間框架 OHLCV<br/>MarketDataProvider] --> FETCH_L2[獲取 L2 Orderbook<br/>MarketDataProvider]
    FETCH_L2 --> ANALYZE_OF[分析訂單流<br/>OrderflowAnalyzer]
    ANALYZE_OF --> KRONOS[Kronos 預測<br/>KronosModel]
    KRONOS --> ALIGN[時間對齊驗證]
    ALIGN --> HASH[計算 data_version_hash]
    HASH --> SAVE_STATE[(儲存 MarketState<br/>至 DB)]

    SAVE_STATE --> FETCH_POLICY[獲取策略提示<br/>PolicyHintsStore]
    FETCH_POLICY --> PREPARE_TOOLS[準備可用工具列表<br/>從 ToolsConfig]
    PREPARE_TOOLS --> CALL_LLM[呼叫 LLM Agent<br/>AgentFlowClient]
    CALL_LLM --> RECORD_TOOLS[記錄工具呼叫<br/>tool_calls]
    RECORD_TOOLS --> GEN_PROPOSAL[生成交易提案<br/>TradeProposal]
    GEN_PROPOSAL --> SAVE_PROPOSAL[(儲存 Proposal<br/>至 DB)]

    SAVE_PROPOSAL --> CHECK_SKIP{提案類型<br/>是 skip?}
    CHECK_SKIP -->|是| BUILD_EPISODE_SKIP
    CHECK_SKIP -->|否| CHECK_RISK[檢查風險限制<br/>RiskConfig]

    CHECK_RISK --> RISK_OK{通過<br/>風險檢查?}
    RISK_OK -->|否| VIOLATION[記錄違規]
    VIOLATION --> BUILD_EPISODE_SKIP
    RISK_OK -->|是| SIM_ENTRY[模擬入場<br/>計算滑點 & 手續費]

    SIM_ENTRY --> SIM_EXECUTION[執行模擬<br/>追蹤 MAE/MFE]
    SIM_EXECUTION --> CHECK_LIQ{觸發<br/>清算?}
    CHECK_LIQ -->|是| LIQ_CLOSE[強制平倉]
    CHECK_LIQ -->|否| SIM_EXIT[模擬出場]
    LIQ_CLOSE --> CALC_PNL
    SIM_EXIT --> CALC_PNL[計算 PnL<br/>更新權益]

    CALC_PNL --> SAVE_RESULT[(儲存 TradeResult<br/>至 DB)]
    SAVE_RESULT --> BUILD_EPISODE

    BUILD_EPISODE_SKIP[建構 Episode<br/>outcome=skip] --> FINAL_EPISODE
    BUILD_EPISODE[建構 Episode<br/>連結所有 IDs] --> FINAL_EPISODE

    FINAL_EPISODE[新增版本資訊<br/>config_snapshot<br/>model_versions<br/>policy_hint_version] --> SAVE_ARTIFACTS{需要儲存<br/>artifacts?}

    SAVE_ARTIFACTS -->|是| BLOB_SAVE[儲存至 BlobStore<br/>截圖/日誌]
    SAVE_ARTIFACTS -->|否| SAVE_EPISODE
    BLOB_SAVE --> UPDATE_REFS[更新 artifact_refs]
    UPDATE_REFS --> SAVE_EPISODE

    SAVE_EPISODE[(儲存 Episode<br/>至 Postgres)] --> GRAPH_STORE[儲存至 Neo4j<br/>GraphMemoryStore]
    GRAPH_STORE --> EVALUATE[評估 Episode<br/>計算獎勵]
    EVALUATE --> GEN_HINTS[生成策略提示<br/>更新 PolicyHintsStore]
    GEN_HINTS --> SAVE_REWARD[(儲存 RewardSignal<br/>至 DB)]

    SAVE_REWARD --> LOG_COMPLETE[記錄完成日誌<br/>trace_id + episode_id]
    LOG_COMPLETE --> END([Episode 完成 ✅])

    BUILD_STATE -.->|錯誤| ERROR_HANDLER
    CALL_LLM -.->|錯誤| ERROR_HANDLER
    SIM_EXECUTION -.->|錯誤| ERROR_HANDLER
    SAVE_EPISODE -.->|錯誤| ERROR_HANDLER

    ERROR_HANDLER[錯誤處理<br/>重試機制] -->|重試| RETRY{重試<br/>次數 < 3?}
    RETRY -->|是| BACKOFF[指數退避]
    RETRY -->|否| COMPENSATION[補償機制<br/>儲存失敗 Episode]
    BACKOFF -.-> BUILD_STATE
    COMPENSATION --> END_ERROR([Episode 失敗 ❌])

    style START fill:#4dabf7,stroke:#1971c2,stroke-width:3px,color:#fff
    style END fill:#51cf66,stroke:#2f9e44,stroke-width:3px,color:#fff
    style END_ERROR fill:#ff6b6b,stroke:#c92a2a,stroke-width:3px,color:#fff
    style SAVE_STATE fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
    style SAVE_PROPOSAL fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
    style SAVE_RESULT fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
    style SAVE_EPISODE fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
    style SAVE_REWARD fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
```

---

## 4. 資料模型關係圖

```mermaid
erDiagram
    MARKET_STATE ||--o{ TRADE_PROPOSAL : generates
    MARKET_STATE ||--o{ EPISODE : contains
    TRADE_PROPOSAL ||--o{ TRADE_RESULT : executes
    TRADE_PROPOSAL ||--o{ EPISODE : includes
    TRADE_RESULT ||--o| EPISODE : produces
    EPISODE ||--o{ REWARD_SIGNAL : evaluates
    EPISODE }o--|| CONFIG_SNAPSHOT : uses
    EPISODE }o--|| POLICY_HINT_VERSION : applies

    MARKET_STATE {
        uuid market_state_id PK
        string symbol
        datetime ts_market_state
        datetime ts_ohlcv_snapshot
        datetime ts_orderflow_snapshot
        datetime ts_vision_snapshot
        string mode
        string env_id
        string profile_id
        jsonb ohlcv_blocks
        jsonb orderflow_block
        jsonb vision_block
        jsonb kronos_block
        string feature_schema_version
        string data_version_hash
        jsonb model_versions
        datetime created_at
    }

    TRADE_PROPOSAL {
        uuid proposal_id PK
        uuid market_state_id FK
        string side
        float size
        float leverage
        string entry_logic
        float entry_price
        float sl
        float tp
        float confidence
        text reasoning
        string reasoning_ref
        jsonb tool_calls
        datetime created_at
    }

    TRADE_RESULT {
        uuid result_id PK
        uuid proposal_id FK
        jsonb fills
        float pnl
        float pnl_pct
        float mae
        float mfe
        jsonb violations
        float equity_before
        float equity_after
        float latency_ms
        datetime created_at
    }

    EPISODE {
        uuid episode_id PK
        uuid market_state_id FK
        uuid proposal_id FK
        uuid result_id FK
        string symbol
        string env_id
        string profile_id
        string mode
        text agent_log
        string agent_log_ref
        jsonb tools_used
        string outcome
        text human_feedback
        jsonb tags
        jsonb artifact_refs
        jsonb config_snapshot
        string config_version_ref
        jsonb model_versions
        string policy_hint_version
        datetime created_at
    }

    REWARD_SIGNAL {
        int id PK
        uuid episode_id FK
        float score
        jsonb tags
        jsonb policy_hints
        string policy_hint_version
        datetime created_at
    }

    RISK_CONFIG {
        int id PK
        string env_id
        string profile_id
        float max_daily_loss
        float max_leverage
        int max_concurrent_trades
        int cooldown_seconds
        datetime created_at
        datetime updated_at
    }

    AGENT_MODES_CONFIG {
        int id PK
        string env_id
        string profile_id
        string current_mode
        jsonb allowed_modes
        datetime created_at
        datetime updated_at
    }

    TOOLS_CONFIG {
        int id PK
        string env_id
        string profile_id
        bool get_htf_structure
        bool get_ltf_microstructure
        bool kronos_predict
        bool analyze_orderflow
        bool query_memory
        datetime created_at
        datetime updated_at
    }

    JOB {
        string job_id PK
        string job_type
        string status
        jsonb input_data
        jsonb output_data
        text error
        string trace_id
        datetime created_at
        datetime updated_at
    }

    CONFIG_SNAPSHOT {
        string version
        jsonb risk_config
        jsonb agent_modes
        jsonb tools_config
    }

    POLICY_HINT_VERSION {
        string version
        jsonb hints
        string prompt_fragment
    }
```

---

## 5. 服務層架構

```mermaid
graph TB
    subgraph "服務層設計模式"
        subgraph "Perception Service"
            PS_IN[輸入: VisionParseJobRequest<br/>MarketStateRequest] --> PS_LOGIC[業務邏輯:<br/>1. 協調視覺解析<br/>2. 聚合多時間框架資料<br/>3. 時間對齊驗證<br/>4. 計算版本雜湊]
            PS_LOGIC --> PS_ADAPTERS[使用適配器:<br/>- VisionParser<br/>- MarketDataProvider<br/>- KronosModel<br/>- OrderflowAnalyzer]
            PS_ADAPTERS --> PS_OUT[輸出: VisionJobStatus<br/>MarketState]
        end

        subgraph "Agent Service"
            AS_IN[輸入: ProposeTradesRequest] --> AS_LOGIC[業務邏輯:<br/>1. 獲取策略提示<br/>2. 準備工具列表<br/>3. 呼叫 LLM<br/>4. 記錄工具呼叫]
            AS_LOGIC --> AS_ADAPTERS[使用適配器:<br/>- PolicyHintsStore<br/>- AgentFlowClient]
            AS_ADAPTERS --> AS_OUT[輸出: ProposeTradesResponse]
        end

        subgraph "Execution Service"
            ES_IN[輸入: ExecuteDryRunRequest] --> ES_LOGIC[業務邏輯:<br/>1. 模擬入場<br/>2. 追蹤 MAE/MFE<br/>3. 檢查清算<br/>4. 模擬出場<br/>5. 計算 PnL]
            ES_LOGIC --> ES_RULES[風險規則:<br/>- 檢查槓桿限制<br/>- 檢查每日虧損<br/>- 檢查冷卻時間]
            ES_RULES --> ES_OUT[輸出: TradeResult]
        end

        subgraph "Memory Service"
            MS_IN[輸入: StoreEpisodeRequest<br/>QuerySimilarRequest] --> MS_LOGIC[業務邏輯:<br/>1. 持久化 Episode<br/>2. 儲存至圖資料庫<br/>3. 相似度查詢]
            MS_LOGIC --> MS_ADAPTERS[使用適配器:<br/>- GraphMemoryStore<br/>- BlobStore]
            MS_ADAPTERS --> MS_OUT[輸出: StoreEpisodeResponse<br/>QuerySimilarResponse]
        end

        subgraph "RL Service"
            RS_IN[輸入: EvaluateEpisodeRequest] --> RS_LOGIC[業務邏輯:<br/>1. 計算獎勵<br/>2. 生成標籤<br/>3. 更新策略提示]
            RS_LOGIC --> RS_ADAPTERS[使用適配器:<br/>- PolicyHintsStore]
            RS_ADAPTERS --> RS_OUT[輸出: EvaluateEpisodeResponse<br/>PolicyHintsResponse]
        end
    end

    style PS_LOGIC fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style AS_LOGIC fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style ES_LOGIC fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style MS_LOGIC fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style RS_LOGIC fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
```

---

## 6. 適配器模式設計

```mermaid
classDiagram
    class MarketDataProvider {
        <<interface>>
        +get_snapshot(symbol, timestamp) Dict
        +get_history(symbol, timeframe, start, end) List
        +get_orderbook(symbol, timestamp, depth) Dict
    }

    class StubMarketDataProvider {
        +get_snapshot() Dict
        +get_history() List
        +get_orderbook() Dict
    }

    class BinanceMarketDataProvider {
        -rest_client: BinanceClient
        -ws_manager: WebSocketManager
        -redis_cache: Redis
        +get_snapshot() Dict
        +get_history() List
        +get_orderbook() Dict
        -cache_orderbook(data)
        -fetch_from_cache(symbol)
    }

    class VisionParser {
        <<interface>>
        +parse_chart(image_url, symbol, timestamp) VisionBlock
    }

    class StubVisionParser {
        +parse_chart() VisionBlock
    }

    class YOLOVisionParser {
        -model: YOLO
        -preprocessor: ImagePreprocessor
        +parse_chart() VisionBlock
        -detect_patterns(image)
        -extract_features(image)
    }

    class AgentFlowClient {
        <<interface>>
        +propose_trades(market_state, tools, policy_hints) Dict
    }

    class StubAgentFlowClient {
        +propose_trades() Dict
    }

    class OpenAIAgentFlowClient {
        -client: OpenAI
        -timeout: int
        +propose_trades() Dict
        -prepare_prompt(market_state, policy_hints)
        -execute_tool_calls(tools)
    }

    class GraphMemoryStore {
        <<interface>>
        +store_episode(episode, embedding) UUID
        +query_similar(embedding, graph_query, limit) List
        +get_episode(episode_id) Episode
    }

    class StubGraphMemoryStore {
        -memory_store: Dict
        +store_episode() UUID
        +query_similar() List
        +get_episode() Episode
    }

    class Neo4jGraphMemoryStore {
        -driver: Neo4jDriver
        -vector_index: VectorIndex
        +store_episode() UUID
        +query_similar() List
        +get_episode() Episode
        -create_episode_node(episode)
        -create_relationships(episode)
        -cosine_similarity(embedding1, embedding2)
    }

    MarketDataProvider <|.. StubMarketDataProvider : implements
    MarketDataProvider <|.. BinanceMarketDataProvider : implements
    VisionParser <|.. StubVisionParser : implements
    VisionParser <|.. YOLOVisionParser : implements
    AgentFlowClient <|.. StubAgentFlowClient : implements
    AgentFlowClient <|.. OpenAIAgentFlowClient : implements
    GraphMemoryStore <|.. StubGraphMemoryStore : implements
    GraphMemoryStore <|.. Neo4jGraphMemoryStore : implements

    note for MarketDataProvider "Protocol 介面定義\n可替換實作"
    note for BinanceMarketDataProvider "生產環境實作\nPhase 1"
    note for Neo4jGraphMemoryStore "生產環境實作\nPhase 4"
```

---

## 7. API 端點路由圖

```mermaid
graph LR
    subgraph "API 端點總覽"
        ROOT[/] --> HEALTH[/health]
        ROOT --> DOCS[/docs]

        subgraph "Perception 端點"
            P1[POST /perception/vision/parse_chart]
            P2[GET /perception/vision/jobs/:id]
            P3[POST /perception/market_state/build]
        end

        subgraph "Agent 端點"
            A1[POST /agent/propose_trades]
        end

        subgraph "Execution 端點"
            E1[POST /execution/dryrun/execute]
        end

        subgraph "Memory 端點"
            M1[POST /memory/store_episode]
            M2[POST /memory/query_similar]
        end

        subgraph "RL 端點"
            R1[POST /rl/evaluate_episode]
            R2[GET /rl/policy_hints]
        end

        subgraph "Config 端點"
            C1[GET /config/risk]
            C2[PUT /config/risk]
            C3[GET /config/agent_modes]
            C4[PUT /config/agent_modes]
            C5[GET /config/tools]
            C6[PUT /config/tools]
        end

        subgraph "Replay 端點"
            REP1[POST /replay/episode]
        end
    end

    P1 -.->|回傳| P1_RES[VisionParseJobResponse]
    P2 -.->|回傳| P2_RES[VisionJobStatus]
    P3 -.->|回傳| P3_RES[MarketState]
    A1 -.->|回傳| A1_RES[ProposeTradesResponse]
    E1 -.->|回傳| E1_RES[TradeResult]
    M1 -.->|回傳| M1_RES[StoreEpisodeResponse]
    M2 -.->|回傳| M2_RES[QuerySimilarResponse]
    R1 -.->|回傳| R1_RES[EvaluateEpisodeResponse]
    R2 -.->|回傳| R2_RES[PolicyHintsResponse]
    REP1 -.->|回傳| REP1_RES[ReplayEpisodeResponse]

    style P1 fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style P2 fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style P3 fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style A1 fill:#51cf66,stroke:#2f9e44,stroke-width:2px,color:#fff
    style E1 fill:#ff8787,stroke:#fa5252,stroke-width:2px,color:#fff
    style M1 fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
    style M2 fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
    style R1 fill:#ffd43b,stroke:#f59f00,stroke-width:2px,color:#000
    style R2 fill:#ffd43b,stroke:#f59f00,stroke-width:2px,color:#000
    style REP1 fill:#ff6b6b,stroke:#c92a2a,stroke-width:2px,color:#fff
```

---

## 8. 可重現性機制

```mermaid
graph TB
    subgraph "可重現性保證機制"
        E_START[Episode 開始] --> CAPTURE_CONFIG[擷取配置快照<br/>config_snapshot]
        CAPTURE_CONFIG --> CAPTURE_VERSIONS[記錄模型版本<br/>model_versions:<br/>- LLM: gpt-4-1106<br/>- Kronos: v2.3.1<br/>- Vision: yolo-v8]
        CAPTURE_VERSIONS --> CAPTURE_POLICY[記錄策略提示版本<br/>policy_hint_version:<br/>v1.2.5]
        CAPTURE_POLICY --> HASH_DATA[計算資料雜湊<br/>data_version_hash]
        HASH_DATA --> STORE_ARTIFACTS[儲存 Artifacts<br/>至 BlobStore]

        STORE_ARTIFACTS --> A1[截圖:<br/>s3://bucket/vision/ep123.png]
        STORE_ARTIFACTS --> A2[Agent 日誌:<br/>s3://bucket/logs/ep123.json]
        STORE_ARTIFACTS --> A3[市場資料:<br/>s3://bucket/ohlcv/ep123.parquet]

        A1 --> UPDATE_REFS[更新 artifact_refs]
        A2 --> UPDATE_REFS
        A3 --> UPDATE_REFS

        UPDATE_REFS --> SAVE_EPISODE[(儲存 Episode<br/>所有版本資訊)]

        SAVE_EPISODE --> REPLAY_LATER[未來重播]
        REPLAY_LATER --> FETCH_EPISODE[從 DB 獲取 Episode]
        FETCH_EPISODE --> RECONSTRUCT_CONFIG[重建配置<br/>從 config_snapshot]
        RECONSTRUCT_CONFIG --> LOAD_MODELS[載入相同版本模型<br/>從 model_versions]
        LOAD_MODELS --> FETCH_ARTIFACTS[獲取 Artifacts<br/>從 BlobStore]
        FETCH_ARTIFACTS --> RERUN[重新執行<br/>確定性結果]

        RERUN --> COMPARE{比較結果}
        COMPARE -->|相同| DETERMINISTIC[✅ 確定性重現]
        COMPARE -->|不同| DEBUG[🔍 除錯差異]
    end

    style CAPTURE_CONFIG fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style CAPTURE_VERSIONS fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style CAPTURE_POLICY fill:#4dabf7,stroke:#1971c2,stroke-width:2px,color:#fff
    style SAVE_EPISODE fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
    style DETERMINISTIC fill:#51cf66,stroke:#2f9e44,stroke-width:3px,color:#fff
```

---

## 9. 時序圖：交易 Episode 完整流程

```mermaid
sequenceDiagram
    actor User as 使用者/系統
    participant API as FastAPI
    participant Orch as Orchestrator
    participant Percept as Perception Service
    participant Agent as Agent Service
    participant Exec as Execution Service
    participant Mem as Memory Service
    participant RL as RL Service
    participant DB as PostgreSQL
    participant Redis as Redis
    participant LLM as LLM API

    User->>API: POST /orchestrator/run_episode
    activate API
    API->>Orch: run_episode(symbol, ts_range, mode)
    activate Orch

    Note over Orch: 生成 episode_id<br/>設定 trace_id

    Orch->>Percept: build_market_state()
    activate Percept
    Percept->>Redis: 檢查 L2 快取
    Redis-->>Percept: 快取未命中
    Percept->>Binance: 獲取 OHLCV + L2
    Binance-->>Percept: 市場資料
    Percept->>Redis: 快取 L2 資料
    Percept->>Percept: 時間對齊驗證
    Percept->>Percept: 計算 data_version_hash
    Percept->>DB: 儲存 MarketState
    DB-->>Percept: market_state_id
    Percept-->>Orch: MarketState
    deactivate Percept

    Orch->>Agent: propose_trades(market_state_id)
    activate Agent
    Agent->>DB: 獲取策略提示
    DB-->>Agent: policy_hints v1.2.5
    Agent->>LLM: 呼叫 LLM 帶工具
    LLM-->>Agent: 提案 + tool_calls
    Agent->>DB: 儲存 TradeProposal
    DB-->>Agent: proposal_id
    Agent-->>Orch: ProposeTradesResponse
    deactivate Agent

    alt 提案不是 skip
        Orch->>Exec: execute_dryrun(proposal_id)
        activate Exec
        Exec->>DB: 獲取風險配置
        DB-->>Exec: RiskConfig
        Exec->>Exec: 檢查風險限制
        Exec->>Exec: 模擬交易執行
        Exec->>Exec: 計算 PnL, MAE, MFE
        Exec->>DB: 儲存 TradeResult
        DB-->>Exec: result_id
        Exec-->>Orch: TradeResult
        deactivate Exec
    end

    Orch->>Orch: 建構 Episode 物件
    Note over Orch: 包含:<br/>- config_snapshot<br/>- model_versions<br/>- policy_hint_version<br/>- artifact_refs

    Orch->>Mem: store_episode(episode)
    activate Mem
    Mem->>DB: 儲存 Episode
    DB-->>Mem: episode_id
    Mem->>Neo4j: 建立圖節點 & 邊
    Neo4j-->>Mem: 成功
    Mem->>S3: 儲存 artifacts
    S3-->>Mem: artifact URLs
    Mem-->>Orch: StoreEpisodeResponse
    deactivate Mem

    Orch->>RL: evaluate_episode(episode_id)
    activate RL
    RL->>DB: 獲取 Episode
    DB-->>RL: Episode 資料
    RL->>RL: 計算獎勵分數
    RL->>RL: 生成策略提示更新
    RL->>DB: 儲存 RewardSignal
    RL->>DB: 更新 PolicyHintsStore
    DB-->>RL: 成功
    RL-->>Orch: EvaluateEpisodeResponse
    deactivate RL

    Orch-->>API: episode_id
    deactivate Orch
    API-->>User: 200 OK<br/>{episode_id: "uuid"}
    deactivate API

    Note over User,LLM: Episode 完成 ✅<br/>所有資料已持久化<br/>可重現 & 可重播
```

---

## 10. 部署架構圖

```mermaid
graph TB
    subgraph "生產環境部署架構"
        subgraph "負載均衡層"
            LB[Load Balancer<br/>Nginx/AWS ALB]
        end

        subgraph "應用層 (Kubernetes Pods)"
            API1[FastAPI Instance 1<br/>4 CPU / 8GB RAM]
            API2[FastAPI Instance 2<br/>4 CPU / 8GB RAM]
            API3[FastAPI Instance 3<br/>4 CPU / 8GB RAM]
        end

        subgraph "背景任務層"
            WORKER1[Celery Worker 1<br/>視覺解析]
            WORKER2[Celery Worker 2<br/>Episode 處理]
            WORKER3[Celery Worker 3<br/>RL 評估]
        end

        subgraph "快取層"
            REDIS_CLUSTER[Redis Cluster<br/>3 節點<br/>- L2 Orderbook 快取<br/>- 任務佇列<br/>- Session 儲存]
        end

        subgraph "資料庫層"
            PG_PRIMARY[(PostgreSQL Primary<br/>16 CPU / 64GB RAM<br/>SSD 1TB)]
            PG_REPLICA1[(PostgreSQL Replica 1<br/>讀取專用)]
            PG_REPLICA2[(PostgreSQL Replica 2<br/>讀取專用)]
        end

        subgraph "圖資料庫層"
            NEO4J_CLUSTER[(Neo4j Cluster<br/>3 節點<br/>GraphRAG 記憶體)]
        end

        subgraph "物件儲存層"
            S3[S3 / MinIO<br/>Artifact 儲存<br/>- 截圖<br/>- 日誌<br/>- 市場資料快照]
        end

        subgraph "監控層"
            PROMETHEUS[Prometheus<br/>度量收集]
            GRAFANA[Grafana<br/>視覺化儀表板]
            LOKI[Loki<br/>日誌聚合]
        end

        subgraph "外部服務"
            BINANCE[Binance API<br/>WebSocket + REST]
            OPENAI[OpenAI API<br/>GPT-4]
        end
    end

    LB --> API1
    LB --> API2
    LB --> API3

    API1 --> REDIS_CLUSTER
    API2 --> REDIS_CLUSTER
    API3 --> REDIS_CLUSTER

    API1 --> PG_PRIMARY
    API2 --> PG_REPLICA1
    API3 --> PG_REPLICA2

    PG_PRIMARY -.->|複製| PG_REPLICA1
    PG_PRIMARY -.->|複製| PG_REPLICA2

    API1 --> NEO4J_CLUSTER
    API2 --> NEO4J_CLUSTER
    API3 --> NEO4J_CLUSTER

    API1 --> S3
    API2 --> S3
    API3 --> S3

    REDIS_CLUSTER --> WORKER1
    REDIS_CLUSTER --> WORKER2
    REDIS_CLUSTER --> WORKER3

    WORKER1 --> PG_PRIMARY
    WORKER2 --> PG_PRIMARY
    WORKER3 --> PG_PRIMARY

    API1 --> BINANCE
    API2 --> BINANCE
    API3 --> BINANCE

    WORKER2 --> OPENAI

    API1 --> PROMETHEUS
    API2 --> PROMETHEUS
    API3 --> PROMETHEUS
    PROMETHEUS --> GRAFANA

    API1 --> LOKI
    API2 --> LOKI
    API3 --> LOKI

    style LB fill:#4dabf7,stroke:#1971c2,stroke-width:3px,color:#fff
    style PG_PRIMARY fill:#51cf66,stroke:#2f9e44,stroke-width:3px,color:#fff
    style REDIS_CLUSTER fill:#ff8787,stroke:#fa5252,stroke-width:2px,color:#fff
    style NEO4J_CLUSTER fill:#ffd43b,stroke:#f59f00,stroke-width:2px,color:#000
    style S3 fill:#9775fa,stroke:#7048e8,stroke-width:2px,color:#fff
```

---

## 補充說明

### 圖表使用方式

1. **在 VSCode 中預覽：**
   - 安裝 "Markdown Preview Mermaid Support" 擴充套件
   - 開啟此檔案並按 `Ctrl+Shift+V` (Windows) 或 `Cmd+Shift+V` (Mac)

2. **在 GitHub 中預覽：**
   - 直接推送至 GitHub，會自動渲染 Mermaid 圖表

3. **在線上編輯器：**
   - 訪問 https://mermaid.live/
   - 複製任何圖表程式碼進行編輯和匯出

### 圖表說明

- **圖 1 (系統總覽)**: 展示完整的系統架構分層
- **圖 2 (五階段)**: Phase 0-4 的開發流程與檢查點
- **圖 3 (Episode 流程)**: 詳細的業務邏輯流程，包含錯誤處理
- **圖 4 (資料模型)**: ER 圖展示資料庫 schema 與關係
- **圖 5 (服務層)**: 每個服務的職責與使用的適配器
- **圖 6 (適配器)**: UML 類別圖展示介面與實作
- **圖 7 (API 端點)**: 完整的 REST API 路由圖
- **圖 8 (可重現性)**: Episode 版本控制與重播機制
- **圖 9 (時序圖)**: 完整的請求-回應流程
- **圖 10 (部署)**: 生產環境的基礎設施架構

---

**文件版本：** 1.0.0
**最後更新：** 2025-12-12
**維護者：** AI Trading MVP 團隊
