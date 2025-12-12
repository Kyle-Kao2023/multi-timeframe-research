# Northstar Design System: "AI Tech Startup" Aesthetic

Based on the "Shadcn MCP + Cursor/Cline" workflow, we define our visual language as follows.

## 1. Core Philosophy
- **"Vibe Coding"**: We describe the outcome, AI builds the implementation using standard blocks.
- **Radical Consistency**: Every component MUST use `components/ui` primitives. No ad-hoc HTML.
- **Functional Density**: High information density (trading data) but with clean, breathable spacing.

## 2. Visual Tokens

### Colors (Dark Mode Default)
- **Background**: `bg-slate-950` (Deep Space)
- **Surface**: `bg-slate-900` (Card Surface)
- **Border**: `border-slate-800` (Subtle Separation)
- **Primary**: `text-white` / `bg-blue-600` (Action)
- **Muted**: `text-slate-400` (Secondary Info)
- **Accents**:
    - `text-green-400` (Profit/Success)
    - `text-red-400` (Loss/Danger)
    - `text-blue-400` (AI/System)

### Typography
- **Font**: `Inter` (via `next/font`) or `Geist Mono` for data.
- **Headings**: Bold, tracking-tight.
- **Data**: Monospace, tabular nums.

### Layout Patterns
- **Bento Grids**: Dashboard layouts composed of rectangular, modular cards.
- **Glassmorphism**: Subtle `bg-opacity` and `backdrop-blur` for overlays.
- **Micro-Interactions**: Hover states on all interactive elements (`hover:bg-slate-800`).

## 3. Component Rules (The "Shadcn Rule")
1.  **Never** write `<button className="...">`. **Always** use `<Button variant="...">`.
2.  **Never** write `<div className="card">`. **Always** use `<Card>`.
3.  **Never** write `<span className="badge">`. **Always** use `<Badge>`.

## 4. Future Components (To Implement)
- [ ] **Command Menu (`cmdk`)**: For "AI Command Center" feel.
- [ ] **Data Table**: For trade history.
- [ ] **Sheet/Sidebar**: For settings and context.
- [ ] **Toast**: For notifications.
