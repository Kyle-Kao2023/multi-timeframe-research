UX_Structure_Plan.md  
AI Trading System – Full Product UX Architecture  
──────────────────────────────────────────────

┌──────────────────────────────────────────────┐
│ 1. Global Navigation & Layout Shell          │
└──────────────────────────────────────────────┘
├── App Shell (Next.js / React / shadcn-ui / Radix UI)
│   ├── Top Navigation Bar
│   │   ├── Logo / Product Name
│   │   ├── Primary Nav Tabs
│   │   │   ├── Live Trading (Home)
│   │   │   ├── Dashboard / Analytics
│   │   │   ├── Strategy Lab
│   │   │   ├── Memory Explorer
│   │   │   ├── Risk Center
│   │   │   ├── AgentFlow Studio
│   │   │   └── Settings
│   │   └── User Menu
│   │       ├── Profile
│   │       ├── API Keys
│   │       └── Logout
│   ├── Left Utility Sidebar (collapsible)
│   │   ├── Account Equity & Available Margin
│   │   ├── Daily PnL & Drawdown Indicator
│   │   ├── Current Market Regime Badge
│   │   └── Agent Mode Status (Auto / Semi / Observe)
│   └── Main Content Area
│       └── Routed Page Content (per active nav tab)
└── Global UI Elements
    ├── Toast / Notification System
    ├── Modal Layer (Radix Dialog)
    ├── Command Palette (Radix Command)
    └── Theme Switcher (Dark / Light / High-Contrast)

┌──────────────────────────────────────────────┐
│ 2. Login / Authentication Page               │
└──────────────────────────────────────────────┘
├── Centered Auth Card (shadcn Card)
│   ├── Logo + Product Title
│   ├── Subtitle: “Sign in to your AI Trading Copilot”
│   ├── Email Input (with validation)
│   ├── Password Input (show/hide toggle)
│   ├── “Sign In” Button
│   ├── “Forgot Password?” Link
│   └── OAuth Buttons (optional)
│       ├── “Continue with Google”
│       └── “Continue with GitHub”
└── Background Layer
    ├── Soft gradient
    └── Animated subtle “AI grid / candlestick matrix” motif

┌───────────────────────────────────────────────────────────┐
│ 3. Live Trading – AI Cockpit (HOME / Main TradingView UI) │
└───────────────────────────────────────────────────────────┘
├── Header Bar (within page)
│   ├── Page Title: “Live Trading”
│   ├── Market Selector (Dropdown)
│   │   ├── ETH / BTC / Other Pairs
│   │   └── Favorites
│   ├── Timeframe Selector (Segmented Control)
│   │   ├── 1m
│   │   ├── 5m
│   │   ├── 15m
│   │   ├── 1h
│   │   ├── 4H
│   │   └── 1D
│   ├── Agent Mode Toggle
│   │   ├── Observe Only
│   │   ├── Semi-Auto (requires confirm)
│   │   └── Full Auto
│   └── Connection / Sync Status Pill
│       ├── Exchange API status
│       └── Data feed status
├── Main 2-Column Layout
│   ├── Left: TradingView-Centric Chart Area (dominant)
│   │   ├── TradingView Chart Container
│   │   │   ├── Live price candles
│   │   │   ├── Volume bars
│   │   │   └── Crosshair / zoom / time controls
│   │   ├── Indicator Overlay Controls (Dock / Toolbar)
│   │   │   ├── Toggle: OB / FVG zones
│   │   │   ├── Toggle: Pivot Standard
│   │   │   ├── Toggle: Vegas Ribbon
│   │   │   ├── Toggle: SMA Color Shift
│   │   │   ├── Toggle: Linear Regression Channels
│   │   │   ├── Toggle: CCI + Divergence markers
│   │   │   └── Save / Load Indicator Layout Presets
│   │   ├── Screenshot & Parse Panel (Floating Button)
│   │   │   ├── “Capture chart” → sends to Vision engine
│   │   │   └── “View parsed structures” (bottom sheet)
│   │   └── Manual Annotations Layer
│   │       ├── Draw trendline / box / arrow
│   │       ├── Add text notes to candles / levels
│   │       └── Tag snapshot as “interesting setup”
│   └── Right: AI Agent Brain Console
│       ├── Tabs (Radix Tabs)
│       │   ├── Overview
│       │   ├── Reasoning
│       │   ├── Tools Log
│       │   └── Actions
│       ├── Overview Tab
│       │   ├── Current Market Read (HTF + LTF summary)
│       │   ├── Key Levels List (HTF zones / OB / FVG / Pivots)
│       │   └── “AI Summary” paragraph (plain language description)
│       ├── Reasoning Tab
│       │   ├── Collapsible “Chain-of-Thought” blocks
│       │   ├── Evidence badges (links to tools / features)
│       │   └── Highlight: Conflicting signals / uncertainties
│       ├── Tools Log Tab
│       │   ├── Chronological list of tool calls
│       │   │   ├── Tool name
│       │   │   ├── Inputs (symbol / tf / level)
│       │   │   └── Outputs (key metrics / JSON snippet)
│       │   └── Filter: by tool type (HTF / LTF / Orderflow / Memory)
│       └── Actions Tab
│           ├── Decision Cards List
│           │   ├── Each card:
│           │   │   ├── Setup type (Breakout / Reversal / Pullback)
│           │   │   ├── Direction (Long / Short / No Trade)
│           │   │   ├── Suggested Entry Zone
│           │   │   ├── SL / TP suggestion
│           │   │   ├── Confidence Score
│           │   │   ├── Linked reasoning summary
│           │   │   └── Buttons:
│           │   │       ├── Accept (execute / dry-run)
│           │   │       ├── Edit (open order ticket)
│           │   │       └── Reject (with optional reason tag)
│           └── Manual Order Ticket (shadcn Sheet)
│               ├── Mode: Live / Dry-run
│               ├── Side: Buy / Sell
│               ├── Order Type: Market / Limit / Stop
│               ├── Size input (with % of equity)
│               ├── Leverage selector
│               ├── SL/TP configuration
│               └── Confirm / Cancel buttons
├── Bottom Strip (Full-width)
│   ├── Order Book & Tape Panel (Radix Resizable Panel)
│   │   ├── L2 Depth Heatmap
│   │   ├── Best bid/ask
│   │   └── Live trade tape (color-coded buys/sells)
│   ├── CVD / Orderflow Metrics Mini-Charts
│   └── Open Positions & Orders Bar
│       ├── Current positions list
│       ├── Pending orders
│       └── Quick close / modify buttons
└── Floating Right Utility
    ├── “Ask the Agent” mini chat
    ├── “Snapshot to Memory” button
    └── “Compare with similar past setups” button

┌──────────────────────────────────────────────┐
│ 4. Dashboard / Analytics Overview            │
└──────────────────────────────────────────────┘
├── Header
│   ├── Page Title: “Dashboard & Analytics”
│   └── Date Range Selector
├── KPI Row
│   ├── Total Return (selectable period)
│   ├── Max Drawdown
│   ├── Winrate & Avg RR
│   └── # of Trades (live vs dry-run)
├── Charts Section
│   ├── Equity Curve Chart
│   ├── Daily PnL Bar Chart
│   └── Strategy Contribution Pie / Bar
├── Table Section
│   ├── Per-Strategy Stats Table
│   └── Per-Asset Stats Table
└── Insights Panel
    ├── “Best performing setups” list
    └── “Most dangerous patterns” list

┌──────────────────────────────────────────────┐
│ 5. Strategy Lab (Backtest & Builder)         │
└──────────────────────────────────────────────┘
├── Header
│   ├── Page Title: “Strategy Lab”
│   ├── New Strategy Button
│   └── Import / Export Config
├── Left: Strategy Builder Panel
│   ├── Strategy List (existing strategies)
│   ├── Selected Strategy Config
│   │   ├── Name & Description
│   │   ├── Modules Checklist
│   │   │   ├── Trend Module (MA / Vegas / Regression)
│   │   │   ├── Structure Module (box / SNR)
│   │   │   ├── OB / FVG Module
│   │   │   ├── Volume / CCI / Divergence Module
│   │   │   ├── Orderflow Module
│   │   │   └── Filters (time-of-day / volatility / regime)
│   │   ├── Parameters Editor (sliders / numeric inputs)
│   │   └── Risk Profile
│   │       ├── Per-trade risk %
│   │       ├── Max daily trades
│   │       └── Max drawdown
│   └── Run Backtest Button
├── Right: Backtest Results Panel
│   ├── Top: Result Summary
│   │   ├── Winrate / Profit Factor
│   │   ├── Avg RR
│   │   └── Max DD & recovery time
│   ├── Middle: Charts
│   │   ├── PnL curve
│   │   ├── Drawdown curve
│   │   └── Distribution of trade returns
│   └── Bottom: Trades Explorer
│       ├── Filter (by setup / outcome / asset)
│       └── Trades table with link to Memory episodes
└── Promotion Banner
    └── “Promote this strategy to Live Agent” button

┌──────────────────────────────────────────────┐
│ 6. Memory Explorer (GraphRAG Frontend)       │
└──────────────────────────────────────────────┘
├── Header
│   ├── Page Title: “Memory Explorer”
│   ├── Search (free text + tags)
│   └── Filters
│       ├── Setup type
│       ├── Win / Loss / BE
│       ├── Time period
│       └── Asset
├── Main: Graph View + List
│   ├── Graph View (Radix + canvas)
│   │   ├── Nodes = episodes
│   │   └── Edges = similarity / shared pattern / shared regime
│   └── Episode List
│       ├── Sort by PnL / recency / similarity
│       └── Click → open Episode Drawer
└── Episode Drawer (Side Panel)
    ├── TV Snapshot preview
    ├── AI Reasoning log
    ├── Feature summary (HTF / LTF / orderflow / Kronos)
    ├── Trade outcome (if executed)
    ├── Human notes / feedback
    └── “Use as example for training” toggle

┌──────────────────────────────────────────────┐
│ 7. Risk Center                               │
└──────────────────────────────────────────────┘
├── Global Risk Settings
│   ├── Max daily loss
│   ├── Max account drawdown
│   ├── Max concurrent positions
│   └── Global leverage cap
├── Strategy-Level Limits
│   ├── Per-strategy capital allocation
│   ├── Per-strategy daily loss cap
│   └── Enable / disable experimental strategies
├── Violations Timeline
│   ├── List of risk rule breaches
│   ├── Context snapshot link (to Memory)
│   └── AI auto-response (what the agent did)
└── Control Switches
    ├── “Pause all auto-trading”
    └── “Observe-only mode” toggle

┌──────────────────────────────────────────────────────────────┐
│ 8. AgentFlow Studio – Node-Based Flow Builder (n8n-style)    │
└──────────────────────────────────────────────────────────────┘
├── Header
│   ├── Page Title: “AgentFlow Studio”
│   ├── Flow Selector (dropdown)
│   │   ├── Live Trading Flow
│   │   ├── Dry-Run Evaluation Flow
│   │   └── Experimental Flow(s)
│   ├── Flow Actions
│   │   ├── New Flow
│   │   ├── Duplicate
│   │   ├── Save
│   │   └── Save as Version
│   └── Run Controls
│       ├── Test with snapshot
│       ├── Dry-run execution
│       └── Stop / Reset
├── Main Layout: Three Panels
│   ├── Left: Node Library Panel
│   │   ├── Categories
│   │   │   ├── Perception Nodes
│   │   │   │   ├── Load Market Data
│   │   │   │   ├── Parse Chart Screenshot
│   │   │   │   └── Read Orderflow Snapshot
│   │   │   ├── Feature Nodes
│   │   │   │   ├── HTF Aggregation
│   │   │   │   ├── LTF Microstructure
│   │   │   │   ├── OB/FVG Detection
│   │   │   │   └── Regime Classification
│   │   │   ├── Tool Nodes
│   │   │   │   ├── Check HTF support
│   │   │   │   ├── Check LTF rejection
│   │   │   │   ├── Check orderflow alignment
│   │   │   │   └── Query Memory (GraphRAG)
│   │   │   ├── Decision Nodes
│   │   │   │   ├── Score setup
│   │   │   │   └── Choose action (trade / wait / reduce size)
│   │   │   ├── Action Nodes
│   │   │   │   ├── Place order
│   │   │   │   ├── Modify order
│   │   │   │   └── Close position
│   │   │   └── Utility Nodes
│   │   │       ├── If / Else
│   │   │       ├── Delay / Wait
│   │   │       └── Log / Notify
│   │   └── Drag & Drop behavior (Radix Scroll + Draggable components)
│   ├── Center: Flow Canvas
│   │   ├── Zoom / pan controls
│   │   ├── Node cards with ports (inputs / outputs)
│   │   ├── Connectors (lines) with arrows indicating data flow
│   │   ├── Highlight of currently active path (when running)
│   │   └── Error markers on invalid / missing connections
│   └── Right: Node Configuration Panel (Inspector)
│       ├── Node Title & Description
│       ├── Parameters Form (shadcn Form)
│       │   ├── Numeric inputs
│       │   ├── Toggles
│       │   ├── Dropdowns (e.g., TF selection, risk multipliers)
│       │   └── Advanced JSON config (collapsible)
│       ├── Test Node Button
│       └── Output Preview (last run)
└── Bottom: Flow Execution Log
    ├── Run history
    ├── Per-node execution times
    └── Errors / Warnings list

┌──────────────────────────────────────────────┐
│ 9. Settings Page                             │
└──────────────────────────────────────────────┘
├── Tabs (Radix Tabs)
│   ├── Account
│   ├── Integrations
│   ├── Agent Behavior
│   └── UI Preferences
├── Account Tab
│   ├── Profile info
│   └── Password / 2FA management
├── Integrations Tab
│   ├── Exchange API keys management
│   ├── Webhook endpoints
│   └── Data providers
├── Agent Behavior Tab
│   ├── Default reasoning depth
│   ├── Tool usage preferences
│   ├── Memory retention policy
│   └── Default trading mode on login
└── UI Preferences Tab
    ├── Theme (dark / light / system)
    ├── Density (compact / comfortable)
    ├── Chart defaults
    └── Keyboard shortcuts

┌──────────────────────────────────────────────┐
│ 10. Shared UI Components (Design System)     │
└──────────────────────────────────────────────┘
├── Buttons (primary / secondary / ghost / destructive)
├── Cards (stat cards / info cards / decision cards)
├── Tables (paginated / sortable / filterable)
├── Dialogs (confirmations / config modals)
├── Drawers / Sheets (side panels)
├── Tabs (content switching)
├── Accordions (collapsible reasoning blocks)
├── Tooltips / Popovers (quick hints)
└── Badges (status / regimes / risk levels)

──────────────────────────────────────────────
End of UX Structure Plan
