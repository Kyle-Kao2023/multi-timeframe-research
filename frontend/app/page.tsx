"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Separator } from "@/components/ui/separator"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"
import dynamic from 'next/dynamic'

const KLineChart = dynamic(
  () => import('@/components/trading/KLineChart'),
  { ssr: false }
)

type AgentMode = 'observe' | 'semi' | 'full'

export default function LiveTradingPage() {
  const [agentMode, setAgentMode] = useState<AgentMode>('semi')
  const [activeTab, setActiveTab] = useState('overview')

  return (
    <div className="flex flex-col h-full">
      {/* Header */}
      <div className="flex items-center justify-between border-b px-6 py-4 bg-background">
        <h1 className="text-2xl font-bold">Live Trading</h1>
        <div className="flex items-center gap-4">
          <Badge variant="outline" className="bg-green-500/10 text-green-500 border-green-500/20">Connected</Badge>
        </div>
      </div>

      {/* Main Content: 2-Column Layout */}
      <div className="flex flex-1 overflow-hidden">
        {/* Left: Chart Area */}
        <div className="flex-1 p-0 bg-[#0D111C]">
          <KLineChart />
        </div>
        {/* Right: AI Agent Brain Console */}
        <div className="w-96 border-l">
          <Tabs value={activeTab} onValueChange={setActiveTab} className="h-full flex flex-col">
            <TabsList className="w-full grid grid-cols-4">
              <TabsTrigger value="overview">Overview</TabsTrigger>
              <TabsTrigger value="reasoning">Reasoning</TabsTrigger>
              <TabsTrigger value="tools">Tools</TabsTrigger>
              <TabsTrigger value="actions">Actions</TabsTrigger>
            </TabsList>

            <TabsContent value="overview" className="flex-1 overflow-auto p-4 space-y-4">
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">Market Summary</CardTitle>
                </CardHeader>
                <CardContent className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">HTF Trend:</span>
                    <Badge variant="outline">Bullish</Badge>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">LTF Structure:</span>
                    <span>Higher Lows</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Volatility:</span>
                    <span>Medium</span>
                  </div>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">Key Levels</CardTitle>
                </CardHeader>
                <CardContent className="space-y-2 text-xs">
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Resistance:</span>
                    <span className="font-mono">2,475.00</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">Support:</span>
                    <span className="font-mono">2,425.00</span>
                  </div>
                  <Separator />
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">OB Zone:</span>
                    <span className="font-mono">2,440-2,445</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-muted-foreground">FVG:</span>
                    <span className="font-mono">2,455-2,460</span>
                  </div>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">AI Summary</CardTitle>
                </CardHeader>
                <CardContent className="text-xs text-muted-foreground">
                  Market is in a bullish trend on HTF with strong support at 2,425. LTF showing consolidation near 2,450.
                  Order flow indicates slight buying pressure. Waiting for breakout confirmation above 2,460 or rejection at 2,475.
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="reasoning" className="flex-1 overflow-auto p-4 space-y-2">
              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">Chain-of-Thought #1</CardTitle>
                </CardHeader>
                <CardContent className="text-xs space-y-2">
                  <p className="text-muted-foreground">
                    Analyzing HTF context: 4H timeframe shows bullish trend with higher highs and higher lows.
                    Daily pivot at 2,430 is holding as support.
                  </p>
                  <div className="flex gap-2">
                    <Badge variant="outline" className="text-xs">HTF Support</Badge>
                    <Badge variant="outline" className="text-xs">Pivot Hold</Badge>
                  </div>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle className="text-sm">Chain-of-Thought #2</CardTitle>
                </CardHeader>
                <CardContent className="text-xs space-y-2">
                  <p className="text-muted-foreground">
                    LTF (5m) shows consolidation pattern. No clear rejection yet. Order flow is neutral with slight buy bias.
                  </p>
                  <div className="flex gap-2">
                    <Badge variant="outline" className="text-xs">LTF Consolidation</Badge>
                    <Badge variant="outline" className="text-xs">Neutral OF</Badge>
                  </div>
                </CardContent>
              </Card>
            </TabsContent>

            <TabsContent value="tools" className="flex-1 overflow-auto p-4 space-y-2">
              <ScrollArea className="h-full">
                {[
                  { name: 'check_htf_support', result: 'Strong support at 2,425' },
                  { name: 'check_ltf_rejection', result: 'No rejection detected' },
                  { name: 'check_orderflow_alignment', result: 'Slight buy bias' },
                  { name: 'query_memory', result: 'Found 3 similar setups, 67% win rate' },
                ].map((tool, i) => (
                  <Card key={i} className="mb-2">
                    <CardHeader className="p-3">
                      <CardTitle className="text-xs font-mono">{tool.name}</CardTitle>
                    </CardHeader>
                    <CardContent className="p-3 pt-0 text-xs text-muted-foreground">
                      {tool.result}
                    </CardContent>
                  </Card>
                ))}
              </ScrollArea>
            </TabsContent>

            <TabsContent value="actions" className="flex-1 overflow-auto p-4 space-y-4">
              <Card>
                <CardHeader>
                  <div className="flex items-center justify-between">
                    <CardTitle className="text-sm">Breakout Long Setup</CardTitle>
                    <Badge variant="default">Confidence: 72%</Badge>
                  </div>
                </CardHeader>
                <CardContent className="space-y-3">
                  <div className="space-y-2 text-sm">
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Entry:</span>
                      <span className="font-mono">2,460.00</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Stop Loss:</span>
                      <span className="font-mono text-red-500">2,445.00</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Take Profit:</span>
                      <span className="font-mono text-green-500">2,490.00</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Risk/Reward:</span>
                      <span className="font-bold">1:2</span>
                    </div>
                  </div>
                  <Separator />
                  <div className="flex gap-2">
                    <Button size="sm" className="flex-1">Accept</Button>
                    <Button size="sm" variant="outline" className="flex-1">Edit</Button>
                    <Button size="sm" variant="ghost">Reject</Button>
                  </div>
                </CardContent>
              </Card>

              <Button className="w-full" variant="outline">
                Manual Order Ticket
              </Button>
            </TabsContent>
          </Tabs>
        </div >
      </div >

      {/* Bottom Strip: Positions & Order Book */}
      <div className="border-t">
        <div className="grid grid-cols-2 divide-x">
          <div className="p-4">
            <h3 className="text-sm font-medium mb-2">Open Positions</h3>
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead className="text-xs">Symbol</TableHead>
                  <TableHead className="text-xs">Side</TableHead>
                  <TableHead className="text-xs">Size</TableHead>
                  <TableHead className="text-xs">Entry</TableHead>
                  <TableHead className="text-xs">PnL</TableHead>
                  <TableHead className="text-xs">Actions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                <TableRow>
                  <TableCell className="text-xs">ETHUSDT</TableCell>
                  <TableCell><Badge variant="default" className="text-xs">Long</Badge></TableCell>
                  <TableCell className="text-xs">0.5 ETH</TableCell>
                  <TableCell className="text-xs font-mono">2,440.00</TableCell>
                  <TableCell className="text-xs text-green-500">+$5.00</TableCell>
                  <TableCell>
                    <Button size="sm" variant="ghost" className="h-6 text-xs">Close</Button>
                  </TableCell>
                </TableRow>
              </TableBody>
            </Table>
          </div>

          <div className="p-4">
            <h3 className="text-sm font-medium mb-2">Order Book (L2)</h3>
            <div className="space-y-1">
              {[
                { price: '2,452.50', size: '12.5', side: 'ask' },
                { price: '2,451.00', size: '8.2', side: 'ask' },
                { price: '2,450.50', size: '15.7', side: 'ask' },
                { price: '2,449.50', size: '10.3', side: 'bid' },
                { price: '2,449.00', size: '18.9', side: 'bid' },
                { price: '2,448.50', size: '7.1', side: 'bid' },
              ].map((order, i) => (
                <div key={i} className="flex justify-between text-xs">
                  <span className={order.side === 'ask' ? 'text-red-500' : 'text-green-500'}>
                    {order.price}
                  </span>
                  <span className="text-muted-foreground">{order.size}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div >
    </div >
  )
}
