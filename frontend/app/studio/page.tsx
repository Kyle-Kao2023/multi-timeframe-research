"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Separator } from "@/components/ui/separator"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Textarea } from "@/components/ui/textarea"

// Node types based on AgentFlow architecture
const NODE_CATEGORIES = {
    agents: [
        { id: 'planner', name: 'Planner', description: 'Analyzes query and generates next step plan' },
        { id: 'executor', name: 'Executor', description: 'Generates and executes tool commands' },
        { id: 'verifier', name: 'Verifier', description: 'Verifies context and determines if goal is met' },
        { id: 'generator', name: 'Generator', description: 'Generates final output from memory' },
    ],
    tools: [
        { id: 'python_coder', name: 'Python Coder', description: 'Execute Python code' },
        { id: 'google_search', name: 'Google Search', description: 'Search Google' },
        { id: 'wikipedia_search', name: 'Wikipedia Search', description: 'Search Wikipedia' },
        { id: 'web_search', name: 'Web Search', description: 'General web search' },
        { id: 'base_generator', name: 'Base Generator', description: 'Base LLM generation' },
    ],
    control: [
        { id: 'condition', name: 'Condition', description: 'Conditional branching' },
        { id: 'loop', name: 'Loop', description: 'Repeat execution' },
        { id: 'memory', name: 'Memory', description: 'Store/retrieve from memory' },
    ]
}

interface FlowNode {
    id: string
    type: string
    name: string
    x: number
    y: number
    config: Record<string, any>
}

export default function AgentFlowStudioPage() {
    const [nodes, setNodes] = useState<FlowNode[]>([
        { id: 'start', type: 'start', name: 'Start', x: 100, y: 200, config: {} },
        { id: 'planner-1', type: 'planner', name: 'Planner', x: 300, y: 200, config: { model: 'qwen-2.5-7b', temperature: 0.7 } },
        { id: 'executor-1', type: 'executor', name: 'Executor', x: 500, y: 200, config: { model: 'qwen-2.5-7b' } },
        { id: 'verifier-1', type: 'verifier', name: 'Verifier', x: 700, y: 200, config: {} },
        { id: 'end', type: 'end', name: 'End', x: 900, y: 200, config: {} },
    ])
    const [selectedNode, setSelectedNode] = useState<FlowNode | null>(nodes[1])
    const [flowName, setFlowName] = useState('Trading Agent Flow')
    const [flowStatus, setFlowStatus] = useState<'draft' | 'running' | 'deployed'>('draft')

    const handleNodeClick = (node: FlowNode) => {
        setSelectedNode(node)
    }

    const handleConfigChange = (key: string, value: any) => {
        if (!selectedNode) return

        const updatedNodes = nodes.map(node =>
            node.id === selectedNode.id
                ? { ...node, config: { ...node.config, [key]: value } }
                : node
        )
        setNodes(updatedNodes)
        setSelectedNode({ ...selectedNode, config: { ...selectedNode.config, [key]: value } })
    }

    const handleTestFlow = () => {
        setFlowStatus('running')
        setTimeout(() => setFlowStatus('draft'), 3000)
    }

    const handleDeploy = () => {
        setFlowStatus('deployed')
    }

    const getNodeColor = (type: string) => {
        switch (type) {
            case 'planner': return 'border-slate-400'
            case 'executor': return 'border-slate-500'
            case 'verifier': return 'border-slate-600'
            case 'generator': return 'border-slate-700'
            case 'start': return 'border-slate-300'
            case 'end': return 'border-slate-800'
            default: return 'border-border'
        }
    }

    return (
        <div className="flex flex-col h-full">
            {/* Header */}
            <div className="flex items-center justify-between border-b px-6 py-3">
                <div className="flex items-center gap-4">
                    <Button variant="ghost" size="sm">
                        Back
                    </Button>
                    <Separator orientation="vertical" className="h-6" />
                    <div>
                        <h1 className="text-lg font-bold">{flowName}</h1>
                        <p className="text-xs text-muted-foreground capitalize">{flowStatus}</p>
                    </div>
                </div>
                <div className="flex items-center gap-2">
                    <Button variant="ghost" size="sm">Settings</Button>
                    <Button variant="ghost" size="sm">Evaluate</Button>
                    <Button variant="ghost" size="sm">Export</Button>
                    <Button variant="outline" size="sm" onClick={handleTestFlow}>
                        {flowStatus === 'running' ? 'Running...' : 'Test Flow'}
                    </Button>
                    <Button size="sm" onClick={handleDeploy}>Deploy</Button>
                </div>
            </div>

            {/* Main Content: 3-Panel Layout */}
            <div className="flex flex-1 overflow-hidden">
                {/* Left: Node Library */}
                <div className="w-64 border-r bg-muted/20">
                    <ScrollArea className="h-full p-4">
                        <div className="space-y-4">
                            <div>
                                <h3 className="text-sm font-medium mb-3">Core Agents</h3>
                                <div className="space-y-2">
                                    {NODE_CATEGORIES.agents.map((agent) => (
                                        <Card key={agent.id} className="cursor-move hover:shadow-md transition-shadow">
                                            <CardHeader className="p-3">
                                                <CardTitle className="text-xs">{agent.name}</CardTitle>
                                                <p className="text-[10px] text-muted-foreground mt-1">{agent.description}</p>
                                            </CardHeader>
                                        </Card>
                                    ))}
                                </div>
                            </div>

                            <Separator />

                            <div>
                                <h3 className="text-sm font-medium mb-3">Tools</h3>
                                <div className="space-y-2">
                                    {NODE_CATEGORIES.tools.map((tool) => (
                                        <Card key={tool.id} className="cursor-move hover:shadow-md transition-shadow bg-muted/50">
                                            <CardHeader className="p-2">
                                                <CardTitle className="text-xs">{tool.name}</CardTitle>
                                            </CardHeader>
                                        </Card>
                                    ))}
                                </div>
                            </div>

                            <Separator />

                            <div>
                                <h3 className="text-sm font-medium mb-3">Control Flow</h3>
                                <div className="space-y-2">
                                    {NODE_CATEGORIES.control.map((control) => (
                                        <Card key={control.id} className="cursor-move hover:shadow-md transition-shadow">
                                            <CardHeader className="p-2">
                                                <CardTitle className="text-xs">{control.name}</CardTitle>
                                            </CardHeader>
                                        </Card>
                                    ))}
                                </div>
                            </div>
                        </div>
                    </ScrollArea>
                </div>

                {/* Center: Visual Flow Canvas */}
                <div className="flex-1 bg-muted/5 relative overflow-auto">
                    {/* Canvas Grid Background */}
                    <div className="absolute inset-0" style={{
                        backgroundImage: `
              linear-gradient(to right, hsl(var(--border)) 1px, transparent 1px),
              linear-gradient(to bottom, hsl(var(--border)) 1px, transparent 1px)
            `,
                        backgroundSize: '20px 20px',
                        opacity: 0.3
                    }} />

                    {/* Flow Nodes */}
                    <div className="relative p-8">
                        {nodes.map((node) => (
                            <div
                                key={node.id}
                                className="absolute cursor-pointer"
                                style={{ left: `${node.x}px`, top: `${node.y}px` }}
                                onClick={() => handleNodeClick(node)}
                            >
                                <Card className={`w-48 bg-background shadow-lg ${getNodeColor(node.type)} ${selectedNode?.id === node.id ? 'ring-2 ring-primary' : ''}`}>
                                    <CardHeader className="p-3">
                                        <div className="flex items-center justify-between">
                                            <CardTitle className="text-sm">{node.name}</CardTitle>
                                            <Badge variant="outline" className="text-[10px]">{node.type}</Badge>
                                        </div>
                                    </CardHeader>
                                    {Object.keys(node.config).length > 0 && (
                                        <CardContent className="p-3 pt-0">
                                            <div className="space-y-1 text-[10px] text-muted-foreground">
                                                {Object.entries(node.config).slice(0, 2).map(([key, value]) => (
                                                    <div key={key}>{key}: {String(value)}</div>
                                                ))}
                                            </div>
                                        </CardContent>
                                    )}
                                </Card>
                            </div>
                        ))}

                        {/* Connection Lines */}
                        <svg className="absolute inset-0 pointer-events-none" style={{ width: '100%', height: '100%' }}>
                            {nodes.slice(0, -1).map((node, i) => {
                                const nextNode = nodes[i + 1]
                                return (
                                    <path
                                        key={`${node.id}-${nextNode.id}`}
                                        d={`M ${node.x + 192} ${node.y + 40} L ${nextNode.x} ${nextNode.y + 40}`}
                                        stroke="hsl(var(--border))"
                                        strokeWidth="2"
                                        fill="none"
                                        markerEnd="url(#arrowhead)"
                                    />
                                )
                            })}
                            <defs>
                                <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
                                    <polygon points="0 0, 10 3, 0 6" fill="hsl(var(--border))" />
                                </marker>
                            </defs>
                        </svg>
                    </div>

                    {/* Canvas Controls */}
                    <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex items-center gap-2 bg-background border rounded-lg p-2 shadow-lg">
                        <Button variant="ghost" size="sm">Zoom Out</Button>
                        <Separator orientation="vertical" className="h-4" />
                        <span className="text-xs text-muted-foreground">100%</span>
                        <Separator orientation="vertical" className="h-4" />
                        <Button variant="ghost" size="sm">Zoom In</Button>
                        <Separator orientation="vertical" className="h-4" />
                        <Button variant="ghost" size="sm">Fit</Button>
                    </div>
                </div>

                {/* Right: Node Inspector */}
                <div className="w-80 border-l bg-background">
                    <Tabs defaultValue="config" className="h-full flex flex-col">
                        <TabsList className="w-full grid grid-cols-2">
                            <TabsTrigger value="config">Configuration</TabsTrigger>
                            <TabsTrigger value="logs">Execution Log</TabsTrigger>
                        </TabsList>

                        <TabsContent value="config" className="flex-1 overflow-auto p-4 space-y-4">
                            {selectedNode ? (
                                <Card>
                                    <CardHeader>
                                        <CardTitle className="text-sm">Node Configuration</CardTitle>
                                    </CardHeader>
                                    <CardContent className="space-y-4">
                                        <div className="space-y-2">
                                            <Label className="text-xs">Node Type</Label>
                                            <Input value={selectedNode.type} disabled className="text-xs" />
                                        </div>

                                        <div className="space-y-2">
                                            <Label className="text-xs">Node Name</Label>
                                            <Input
                                                value={selectedNode.name}
                                                onChange={(e) => {
                                                    const updatedNodes = nodes.map(n =>
                                                        n.id === selectedNode.id ? { ...n, name: e.target.value } : n
                                                    )
                                                    setNodes(updatedNodes)
                                                    setSelectedNode({ ...selectedNode, name: e.target.value })
                                                }}
                                                className="text-xs"
                                            />
                                        </div>

                                        {selectedNode.type !== 'start' && selectedNode.type !== 'end' && (
                                            <>
                                                <Separator />

                                                <div className="space-y-2">
                                                    <Label className="text-xs">Model</Label>
                                                    <Select
                                                        value={selectedNode.config.model || 'qwen-2.5-7b'}
                                                        onValueChange={(value) => handleConfigChange('model', value)}
                                                    >
                                                        <SelectTrigger className="text-xs">
                                                            <SelectValue />
                                                        </SelectTrigger>
                                                        <SelectContent>
                                                            <SelectItem value="qwen-2.5-7b">Qwen 2.5 7B</SelectItem>
                                                            <SelectItem value="gpt-4o">GPT-4o</SelectItem>
                                                            <SelectItem value="claude-3">Claude 3</SelectItem>
                                                        </SelectContent>
                                                    </Select>
                                                </div>

                                                <div className="space-y-2">
                                                    <Label className="text-xs">Temperature</Label>
                                                    <Input
                                                        type="number"
                                                        step="0.1"
                                                        min="0"
                                                        max="2"
                                                        value={selectedNode.config.temperature || 0.7}
                                                        onChange={(e) => handleConfigChange('temperature', parseFloat(e.target.value))}
                                                        className="text-xs"
                                                    />
                                                </div>

                                                <div className="space-y-2">
                                                    <Label className="text-xs">Max Tokens</Label>
                                                    <Input
                                                        type="number"
                                                        value={selectedNode.config.maxTokens || 4000}
                                                        onChange={(e) => handleConfigChange('maxTokens', parseInt(e.target.value))}
                                                        className="text-xs"
                                                    />
                                                </div>

                                                <div className="space-y-2">
                                                    <Label className="text-xs">System Prompt</Label>
                                                    <Textarea
                                                        value={selectedNode.config.systemPrompt || ''}
                                                        onChange={(e) => handleConfigChange('systemPrompt', e.target.value)}
                                                        className="min-h-[100px] text-xs"
                                                        placeholder="Enter system prompt..."
                                                    />
                                                </div>
                                            </>
                                        )}
                                    </CardContent>
                                </Card>
                            ) : (
                                <div className="text-center text-sm text-muted-foreground p-8">
                                    Select a node to configure
                                </div>
                            )}
                        </TabsContent>

                        <TabsContent value="logs" className="flex-1 overflow-auto p-4">
                            <ScrollArea className="h-full">
                                <div className="space-y-2 text-xs font-mono">
                                    <div className="text-muted-foreground">[12:45:32] Flow initialized</div>
                                    <div className="text-muted-foreground">[12:45:33] Planner agent started</div>
                                    <div className="text-muted-foreground">[12:45:35] Query analysis complete</div>
                                    <div className="text-muted-foreground">[12:45:36] Tool: check_htf_support</div>
                                    <div className="text-muted-foreground">[12:45:37] Result: Strong support at 2425</div>
                                    <div className="text-muted-foreground">[12:45:38] Executor agent started</div>
                                    <div className="text-muted-foreground">[12:45:39] Command generated</div>
                                    <div className="text-muted-foreground">[12:45:40] Verifier agent started</div>
                                    <div className="text-muted-foreground">[12:45:41] Context verified: STOP</div>
                                    <div className="text-muted-foreground">[12:45:42] Flow completed successfully</div>
                                </div>
                            </ScrollArea>
                        </TabsContent>
                    </Tabs>
                </div>
            </div>

            {/* Bottom: Execution Status Bar */}
            <div className="border-t px-6 py-2 bg-muted/20">
                <div className="flex items-center justify-between text-xs">
                    <div className="flex items-center gap-4">
                        <Badge variant={flowStatus === 'deployed' ? 'default' : 'outline'}>
                            {flowStatus === 'running' ? 'Running' : flowStatus === 'deployed' ? 'Deployed' : 'Draft'}
                        </Badge>
                        <span className="text-muted-foreground">
                            {nodes.length} nodes | Last modified: 2 minutes ago
                        </span>
                    </div>
                    <div className="flex items-center gap-2">
                        <Button variant="outline" size="sm" onClick={handleTestFlow}>
                            Test Flow
                        </Button>
                        <Button size="sm" onClick={handleDeploy}>
                            Deploy to Live
                        </Button>
                    </div>
                </div>
            </div>
        </div>
    )
}
