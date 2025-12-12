# Shadcn UI Component Mapping for Northstar Agentflow

This document maps each UI section from the UX Structure Plan to the appropriate Shadcn UI components.

---

## 1. Global Navigation & Layout Shell

### App Shell
- **Navigation Menu** → `NavigationMenu`
- **Top Navigation Bar** → `NavigationMenu` + `Tabs`
- **Logo/Product Name** → Custom component with `Button` (variant: ghost)
- **User Menu** → `DropdownMenu` + `Avatar`
- **Profile/API Keys/Logout** → `DropdownMenuItem`

### Left Utility Sidebar
- **Collapsible Sidebar** → `Sheet` or `Collapsible`
- **Account Equity Display** → `Card` + `CardHeader` + `CardContent`
- **Daily PnL Indicator** → `Badge` + `Progress`
- **Market Regime Badge** → `Badge`
- **Agent Mode Status** → `ToggleGroup` or `RadioGroup`

### Global UI Elements
- **Toast/Notification System** → `Toast` + `Toaster`
- **Modal Layer** → `Dialog` + `DialogContent`
- **Command Palette** → `Command` + `CommandDialog`
- **Theme Switcher** → `DropdownMenu` + `Switch`

---

## 2. Login / Authentication Page

### Centered Auth Card
- **Auth Card Container** → `Card` + `CardHeader` + `CardContent` + `CardFooter`
- **Logo + Title** → Custom component
- **Subtitle** → `CardDescription`
- **Email Input** → `Input` + `Label` + `Form`
- **Password Input** → `Input` (type: password) + `Label` + `Button` (toggle visibility)
- **Sign In Button** → `Button` (variant: default)
- **Forgot Password Link** → `Button` (variant: link)
- **OAuth Buttons** → `Button` (variant: outline)

### Background Layer
- **Gradient Background** → Custom CSS/Tailwind

---

## 3. Live Trading – AI Cockpit (TradingView UI)

### Header Bar
- **Page Title** → `h1` with Tailwind classes
- **Market Selector** → `Select` + `SelectTrigger` + `SelectContent`
- **Timeframe Selector** → `ToggleGroup` or `Tabs`
- **Agent Mode Toggle** → `RadioGroup` + `RadioGroupItem`
- **Connection Status Pill** → `Badge`

### Main 2-Column Layout
- **Layout Container** → `ResizablePanelGroup` + `ResizablePanel` + `ResizableHandle`

#### Left: TradingView Chart Area
- **Chart Container** → Custom TradingView integration
- **Indicator Overlay Controls** → `Toolbar` (custom) + `Checkbox` + `Switch`
- **Screenshot Panel** → `Button` (floating) + `Sheet` (bottom)
- **Manual Annotations** → Custom drawing tools
- **Save/Load Presets** → `DropdownMenu` + `DropdownMenuItem`

#### Right: AI Agent Brain Console
- **Tabs Container** → `Tabs` + `TabsList` + `TabsTrigger` + `TabsContent`
- **Overview Tab**:
  - Market Summary → `Card` + `CardContent`
  - Key Levels List → `ScrollArea` + `Separator`
  - AI Summary → `Alert` or `Card`
- **Reasoning Tab**:
  - Chain-of-Thought Blocks → `Accordion` + `AccordionItem` + `AccordionTrigger` + `AccordionContent`
  - Evidence Badges → `Badge`
  - Conflict Highlights → `Alert` (variant: warning)
- **Tools Log Tab**:
  - Tool Calls List → `ScrollArea` + `Card`
  - Filter Controls → `Select` + `Checkbox`
  - JSON Snippet → `Code` block with `ScrollArea`
- **Actions Tab**:
  - Decision Cards → `Card` + `CardHeader` + `CardTitle` + `CardContent` + `CardFooter`
  - Setup Type Badge → `Badge`
  - Confidence Score → `Progress` or custom gauge
  - Action Buttons → `Button` (Accept/Edit/Reject)
  - Manual Order Ticket → `Sheet` + `Form` + `Input` + `Select` + `Slider`

### Bottom Strip
- **Resizable Panel** → `ResizablePanelGroup` (horizontal)
- **Order Book Panel** → `Table` + `ScrollArea`
- **CVD Charts** → Custom chart components
- **Positions Bar** → `Table` + `Button` (quick actions)

### Floating Right Utility
- **Ask Agent Chat** → `Popover` + `Input` + `ScrollArea`
- **Snapshot Button** → `Button` (floating)
- **Compare Button** → `Button` + `Dialog`

---

## 4. Dashboard / Analytics Overview

### Header
- **Page Title** → `h1`
- **Date Range Selector** → `Popover` + `Calendar` + `Button`

### KPI Row
- **KPI Cards** → `Card` + `CardHeader` + `CardTitle` + `CardContent`
- **Metrics Display** → Custom number formatting with `Badge` for change indicators

### Charts Section
- **Chart Containers** → `Card` + `CardContent`
- **Charts** → Custom chart library (Recharts/Chart.js) wrapped in Shadcn `Card`

### Table Section
- **Stats Tables** → `Table` + `TableHeader` + `TableBody` + `TableRow` + `TableCell`
- **Sorting** → `Button` (in table headers)
- **Pagination** → `Pagination` (if needed)

### Insights Panel
- **Insights List** → `Card` + `ScrollArea` + `Separator`

---

## 5. Strategy Lab (Backtest & Builder)

### Header
- **Page Title** → `h1`
- **New Strategy Button** → `Button` + `Dialog` (for creation form)
- **Import/Export** → `DropdownMenu` + `DropdownMenuItem`

### Left: Strategy Builder Panel
- **Strategy List** → `ScrollArea` + `RadioGroup` or `Accordion`
- **Selected Strategy Config** → `Card` + `Form`
- **Modules Checklist** → `Checkbox` + `Label`
- **Parameters Editor** → `Slider` + `Input` + `Select`
- **Risk Profile** → `Card` + `Input` + `Slider`
- **Run Backtest Button** → `Button` (variant: default)

### Right: Backtest Results Panel
- **Result Summary** → `Card` + `CardHeader` + `CardContent`
- **Charts** → Custom charts in `Card`
- **Trades Explorer**:
  - Filter Controls → `Select` + `Input`
  - Trades Table → `Table` + `ScrollArea`
  - Episode Links → `Button` (variant: link)

### Promotion Banner
- **Banner** → `Alert` + `Button`

---

## 6. Memory Explorer (GraphRAG Frontend)

### Header
- **Page Title** → `h1`
- **Search** → `Input` (with search icon)
- **Filters** → `Select` + `Checkbox` + `Popover`

### Main: Graph View + List
- **Layout** → `ResizablePanelGroup`
- **Graph View** → Custom canvas/D3.js component
- **Episode List**:
  - List Container → `ScrollArea` + `Card`
  - Sort Controls → `Select`
  - Episode Items → `Card` (clickable)

### Episode Drawer
- **Side Panel** → `Sheet` + `SheetContent`
- **Snapshot Preview** → `AspectRatio` + `img`
- **AI Reasoning Log** → `Accordion` + `ScrollArea`
- **Feature Summary** → `Card` + `Separator`
- **Trade Outcome** → `Badge` + metrics display
- **Human Notes** → `Textarea`
- **Training Toggle** → `Switch` + `Label`

---

## 7. Risk Center

### Global Risk Settings
- **Settings Form** → `Form` + `Card`
- **Numeric Inputs** → `Input` (type: number) + `Label`
- **Leverage Cap** → `Slider` + `Label`

### Strategy-Level Limits
- **Allocation Table** → `Table` + `Input` (inline editing)
- **Enable/Disable Toggles** → `Switch`

### Violations Timeline
- **Timeline List** → `ScrollArea` + `Card`
- **Violation Items** → `Alert` (variant: destructive) + `Button` (link to context)

### Control Switches
- **Pause Trading** → `Button` (variant: destructive) + `AlertDialog` (confirmation)
- **Observe Mode** → `Switch` (large, prominent)

---

## 8. AgentFlow Studio – Node-Based Flow Builder

### Header
- **Page Title** → `h1`
- **Flow Selector** → `Select`
- **Flow Actions** → `DropdownMenu` + `DropdownMenuItem`
- **Run Controls** → `Button` group + `DropdownMenu`

### Main Layout: Three Panels
- **Panel Container** → `ResizablePanelGroup` (3 panels)

#### Left: Node Library Panel
- **Categories** → `Accordion` + `AccordionItem`
- **Node Items** → Draggable `Card` components
- **Scroll Container** → `ScrollArea`

#### Center: Flow Canvas
- **Canvas** → Custom React Flow or similar library
- **Zoom/Pan Controls** → Custom toolbar with `Button`
- **Node Cards** → Custom components styled with Shadcn patterns
- **Error Markers** → `Badge` (variant: destructive)

#### Right: Node Configuration Panel
- **Inspector Container** → `Card` + `ScrollArea`
- **Node Title** → `CardHeader` + `CardTitle`
- **Parameters Form** → `Form` + `Input` + `Slider` + `Select` + `Switch`
- **Advanced Config** → `Collapsible` + `Textarea` (JSON editor)
- **Test Node Button** → `Button`
- **Output Preview** → `Card` + `Code` block

### Bottom: Flow Execution Log
- **Log Panel** → `ResizablePanel` (collapsible)
- **Run History** → `Table` + `ScrollArea`
- **Errors List** → `Alert` (variant: destructive) + `ScrollArea`

---

## 9. Settings Page

### Tabs Container
- **Tabs** → `Tabs` + `TabsList` + `TabsTrigger` + `TabsContent`

### Account Tab
- **Profile Form** → `Form` + `Input` + `Label`
- **Password Management** → `Input` (type: password) + `Button`
- **2FA** → `Switch` + `Dialog` (setup flow)

### Integrations Tab
- **API Keys Management** → `Table` + `Button` + `Dialog` (add/edit)
- **Webhook Endpoints** → `Input` + `Button` + `Card`
- **Data Providers** → `Select` + `Switch`

### Agent Behavior Tab
- **Settings Form** → `Form` + `Card`
- **Reasoning Depth** → `Slider` + `Label`
- **Tool Preferences** → `Checkbox` + `Label`
- **Memory Policy** → `Select`
- **Default Mode** → `RadioGroup`

### UI Preferences Tab
- **Theme Selector** → `RadioGroup` or `ToggleGroup`
- **Density** → `RadioGroup`
- **Chart Defaults** → `Form` + various inputs
- **Keyboard Shortcuts** → `Table` (read-only) + `Dialog` (customize)

---

## 10. Shared UI Components (Design System)

### Core Components Used Throughout
- **Buttons** → `Button` (variants: default, secondary, ghost, destructive, outline, link)
- **Cards** → `Card` + `CardHeader` + `CardTitle` + `CardDescription` + `CardContent` + `CardFooter`
- **Tables** → `Table` + `TableHeader` + `TableBody` + `TableRow` + `TableHead` + `TableCell` + `TableCaption`
- **Dialogs** → `Dialog` + `DialogTrigger` + `DialogContent` + `DialogHeader` + `DialogTitle` + `DialogDescription` + `DialogFooter`
- **Drawers/Sheets** → `Sheet` + `SheetTrigger` + `SheetContent` + `SheetHeader` + `SheetTitle` + `SheetDescription` + `SheetFooter`
- **Tabs** → `Tabs` + `TabsList` + `TabsTrigger` + `TabsContent`
- **Accordions** → `Accordion` + `AccordionItem` + `AccordionTrigger` + `AccordionContent`
- **Tooltips** → `Tooltip` + `TooltipTrigger` + `TooltipContent` + `TooltipProvider`
- **Popovers** → `Popover` + `PopoverTrigger` + `PopoverContent`
- **Badges** → `Badge` (variants: default, secondary, destructive, outline)
- **Forms** → `Form` + `FormField` + `FormItem` + `FormLabel` + `FormControl` + `FormDescription` + `FormMessage`
- **Inputs** → `Input` + `Textarea` + `Label`
- **Selects** → `Select` + `SelectTrigger` + `SelectValue` + `SelectContent` + `SelectItem` + `SelectGroup` + `SelectLabel`
- **Checkboxes** → `Checkbox` + `Label`
- **Radio Groups** → `RadioGroup` + `RadioGroupItem` + `Label`
- **Switches** → `Switch` + `Label`
- **Sliders** → `Slider` + `Label`
- **Progress** → `Progress`
- **Separators** → `Separator`
- **Scroll Areas** → `ScrollArea` + `ScrollBar`
- **Avatars** → `Avatar` + `AvatarImage` + `AvatarFallback`
- **Alerts** → `Alert` + `AlertTitle` + `AlertDescription`
- **Calendars** → `Calendar`
- **Command** → `Command` + `CommandInput` + `CommandList` + `CommandEmpty` + `CommandGroup` + `CommandItem` + `CommandSeparator` + `CommandDialog`
- **Context Menus** → `ContextMenu` + `ContextMenuTrigger` + `ContextMenuContent` + `ContextMenuItem`
- **Dropdown Menus** → `DropdownMenu` + `DropdownMenuTrigger` + `DropdownMenuContent` + `DropdownMenuItem` + `DropdownMenuCheckboxItem` + `DropdownMenuRadioItem` + `DropdownMenuLabel` + `DropdownMenuSeparator` + `DropdownMenuShortcut` + `DropdownMenuGroup` + `DropdownMenuSub`
- **Hover Cards** → `HoverCard` + `HoverCardTrigger` + `HoverCardContent`
- **Navigation Menus** → `NavigationMenu` + `NavigationMenuList` + `NavigationMenuItem` + `NavigationMenuTrigger` + `NavigationMenuContent` + `NavigationMenuLink`
- **Resizable Panels** → `ResizablePanelGroup` + `ResizablePanel` + `ResizableHandle`
- **Toggle Groups** → `ToggleGroup` + `ToggleGroupItem`
- **Collapsible** → `Collapsible` + `CollapsibleTrigger` + `CollapsibleContent`
- **Aspect Ratio** → `AspectRatio`
- **Skeleton** → `Skeleton` (for loading states)

---

## Additional Components Needed (Not in Standard Shadcn)

These will need custom implementation or third-party libraries:

1. **TradingView Chart Widget** → TradingView Lightweight Charts or Advanced Charts
2. **Graph Visualization** → React Flow, D3.js, or Cytoscape.js
3. **Recharts/Chart.js** → For analytics charts
4. **Code Editor** → Monaco Editor or CodeMirror (for JSON/Pine Script)
5. **Heatmap** → Custom component for order book depth
6. **Draggable Components** → @dnd-kit/core for node-based flow builder
7. **Virtual Scrolling** → @tanstack/react-virtual for large lists
8. **Data Grid** → @tanstack/react-table for advanced table features

---

## Component Installation Priority

### Phase 1: Core (Already Installed)
- Button, Card, Badge, Input, Label, Tabs, Avatar, Scroll Area, Separator, Table

### Phase 2: Forms & Interactions
- Form, Select, Checkbox, Radio Group, Switch, Slider, Textarea

### Phase 3: Overlays & Navigation
- Dialog, Sheet, Popover, Tooltip, Dropdown Menu, Navigation Menu, Command

### Phase 4: Advanced Layouts
- Resizable Panel, Collapsible, Accordion, Toggle Group

### Phase 5: Specialized
- Calendar, Alert, Progress, Hover Card, Context Menu, Aspect Ratio, Skeleton

---

**End of Component Mapping**
