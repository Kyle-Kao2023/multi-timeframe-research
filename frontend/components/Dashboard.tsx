import React, { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Activity, TrendingUp, DollarSign, BarChart2, Zap } from "lucide-react";
import { useSystemStatus, executeTrade } from '@/lib/api';
import { DecisionCard } from './DecisionCard';

export default function Dashboard() {
    const { status, isConnected, lastUpdated } = useSystemStatus();
    const [activeTab, setActiveTab] = useState("overview");

    // Mock Data for UI Visualization (Simulating "Zero Hallucination" Context)
    const recentTrades = [
        { id: "TX-9821", symbol: "ETHUSDT", side: "LONG", entry: 3150.20, exit: 3210.50, pnl: "+1.9%", status: "CLOSED" },
        { id: "TX-9822", symbol: "BTCUSDT", side: "SHORT", entry: 64200.00, exit: 63800.00, pnl: "+0.6%", status: "CLOSED" },
        { id: "TX-9823", symbol: "SOLUSDT", side: "LONG", entry: 145.20, exit: 144.80, pnl: "-0.3%", status: "CLOSED" },
        { id: "TX-9824", symbol: "ETHUSDT", side: "LONG", entry: 3215.00, exit: null, pnl: "+0.2%", status: "OPEN" },
    ];

    return (
        <div className="min-h-screen bg-slate-950 text-slate-50 p-6 font-sans selection:bg-blue-500/30">
            {/* Header Section */}
            <header className="flex items-center justify-between mb-8">
                <div className="flex items-center gap-4">
                    <div className="h-10 w-10 rounded-lg bg-blue-600 flex items-center justify-center shadow-lg shadow-blue-900/20">
                        <Zap className="h-6 w-6 text-white" />
                    </div>
                    <div>
                        <h1 className="text-2xl font-bold tracking-tight text-white">Northstar AI</h1>
                        <p className="text-sm text-slate-400">Autonomous Trading System V1</p>
                    </div>
                </div>

                <div className="flex items-center gap-4">
                    <div className="flex items-center gap-2 px-3 py-1.5 bg-slate-900 rounded-full border border-slate-800">
                        <div className={`h-2 w-2 rounded-full ${isConnected ? 'bg-green-500 shadow-[0_0_8px_rgba(34,197,94,0.6)]' : 'bg-red-500'}`} />
                        <span className="text-xs font-medium text-slate-300">{isConnected ? 'System Online' : 'Disconnected'}</span>
                    </div>
                    <Avatar>
                        <AvatarImage src="/ai-avatar.png" />
                        <AvatarFallback className="bg-blue-900 text-blue-200">AI</AvatarFallback>
                    </Avatar>
                </div>
            </header>

            {/* Main Bento Grid Layout */}
            <Tabs defaultValue="overview" className="space-y-6" onValueChange={setActiveTab}>
                <div className="flex items-center justify-between">
                    <TabsList className="bg-slate-900 border border-slate-800">
                        <TabsTrigger value="overview">Overview</TabsTrigger>
                        <TabsTrigger value="analytics">Analytics</TabsTrigger>
                        <TabsTrigger value="decisions">Live Decisions</TabsTrigger>
                        <TabsTrigger value="settings">Settings</TabsTrigger>
                    </TabsList>
                    <div className="text-xs text-slate-500 font-mono">
                        Last Update: {lastUpdated.toLocaleTimeString()}
                    </div>
                </div>

                <TabsContent value="overview" className="space-y-6">
                    {/* Top Stats Row */}
                    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
                        <Card className="bg-slate-900 border-slate-800">
                            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                                <CardTitle className="text-sm font-medium text-slate-400">Total PnL</CardTitle>
                                <DollarSign className="h-4 w-4 text-green-500" />
                            </CardHeader>
                            <CardContent>
                                <div className="text-2xl font-bold text-white">+$12,450.20</div>
                                <p className="text-xs text-green-500 flex items-center mt-1">
                                    <TrendingUp className="h-3 w-3 mr-1" /> +14.2% this month
                                </p>
                            </CardContent>
                        </Card>
                        <Card className="bg-slate-900 border-slate-800">
                            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                                <CardTitle className="text-sm font-medium text-slate-400">Win Rate</CardTitle>
                                <Activity className="h-4 w-4 text-blue-500" />
                            </CardHeader>
                            <CardContent>
                                <div className="text-2xl font-bold text-white">68.4%</div>
                                <p className="text-xs text-slate-500 mt-1">Last 100 trades</p>
                            </CardContent>
                        </Card>
                        <Card className="bg-slate-900 border-slate-800">
                            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                                <CardTitle className="text-sm font-medium text-slate-400">Active Positions</CardTitle>
                                <BarChart2 className="h-4 w-4 text-purple-500" />
                            </CardHeader>
                            <CardContent>
                                <div className="text-2xl font-bold text-white">3</div>
                                <p className="text-xs text-slate-500 mt-1">Exposure: 45%</p>
                            </CardContent>
                        </Card>
                        <Card className="bg-slate-900 border-slate-800">
                            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                                <CardTitle className="text-sm font-medium text-slate-400">AI Confidence</CardTitle>
                                <Zap className="h-4 w-4 text-yellow-500" />
                            </CardHeader>
                            <CardContent>
                                <div className="text-2xl font-bold text-white">High</div>
                                <p className="text-xs text-slate-500 mt-1">Market Regime: Trending</p>
                            </CardContent>
                        </Card>
                    </div>

                    {/* Middle Section: Chart & Decisions */}
                    <div className="grid gap-4 md:grid-cols-7 lg:grid-cols-7">
                        {/* Main Chart Area (Span 4) */}
                        <Card className="col-span-4 bg-slate-900 border-slate-800 h-[500px] flex flex-col">
                            <CardHeader>
                                <CardTitle className="text-white">Market Overview</CardTitle>
                                <CardDescription>ETH/USDT • 1H Timeframe</CardDescription>
                            </CardHeader>
                            <CardContent className="flex-1 flex items-center justify-center bg-slate-950/50 m-6 rounded-lg border border-slate-800 border-dashed">
                                <div className="text-center space-y-2">
                                    <BarChart2 className="h-12 w-12 text-slate-700 mx-auto" />
                                    <p className="text-slate-500">TradingView Chart Integration Pending</p>
                                    <Button variant="outline" size="sm" className="mt-2">Connect API</Button>
                                </div>
                            </CardContent>
                        </Card>

                        {/* Live Decisions Feed (Span 3) */}
                        <Card className="col-span-3 bg-slate-900 border-slate-800 h-[500px] flex flex-col">
                            <CardHeader>
                                <CardTitle className="text-white flex items-center gap-2">
                                    <Zap className="h-4 w-4 text-yellow-500" />
                                    AI Decisions
                                </CardTitle>
                                <CardDescription>Real-time trade proposals</CardDescription>
                            </CardHeader>
                            <CardContent className="flex-1 p-0">
                                <ScrollArea className="h-[400px] px-6">
                                    <div className="space-y-4 pb-6">
                                        {/* Mock Decision Cards */}
                                        <DecisionCard
                                            symbol="ETHUSDT"
                                            direction="LONG"
                                            confidence={0.85}
                                            reasoning={["RSI Oversold divergence", "Support bounce at 3150", "Volume spike on M5"]}
                                            onApprove={() => executeTrade({ symbol: "ETHUSDT", action: "BUY", quantity: 1.0 })}
                                            onReject={() => console.log("Rejected")}
                                        />
                                        <DecisionCard
                                            symbol="BTCUSDT"
                                            direction="WAIT"
                                            confidence={0.45}
                                            reasoning={["Choppy price action", "Approaching resistance at 65k", "Low volume"]}
                                            onApprove={() => { }}
                                            onReject={() => { }}
                                        />
                                    </div>
                                </ScrollArea>
                            </CardContent>
                        </Card>
                    </div>

                    {/* Bottom Section: Recent Trades Table */}
                    <Card className="bg-slate-900 border-slate-800">
                        <CardHeader>
                            <CardTitle className="text-white">Recent Activity</CardTitle>
                        </CardHeader>
                        <CardContent>
                            <Table>
                                <TableHeader>
                                    <TableRow className="border-slate-800 hover:bg-slate-900">
                                        <TableHead className="text-slate-400">ID</TableHead>
                                        <TableHead className="text-slate-400">Symbol</TableHead>
                                        <TableHead className="text-slate-400">Side</TableHead>
                                        <TableHead className="text-slate-400">Entry</TableHead>
                                        <TableHead className="text-slate-400">Exit</TableHead>
                                        <TableHead className="text-slate-400">PnL</TableHead>
                                        <TableHead className="text-slate-400">Status</TableHead>
                                    </TableRow>
                                </TableHeader>
                                <TableBody>
                                    {recentTrades.map((trade) => (
                                        <TableRow key={trade.id} className="border-slate-800 hover:bg-slate-800/50">
                                            <TableCell className="font-mono text-slate-500">{trade.id}</TableCell>
                                            <TableCell className="font-bold text-white">{trade.symbol}</TableCell>
                                            <TableCell>
                                                <Badge variant={trade.side === 'LONG' ? 'default' : 'destructive'} className="text-xs">
                                                    {trade.side}
                                                </Badge>
                                            </TableCell>
                                            <TableCell className="font-mono text-slate-300">${trade.entry.toFixed(2)}</TableCell>
                                            <TableCell className="font-mono text-slate-300">{trade.exit ? `$${trade.exit.toFixed(2)}` : '-'}</TableCell>
                                            <TableCell className={`font-bold ${trade.pnl.startsWith('+') ? 'text-green-400' : 'text-red-400'}`}>
                                                {trade.pnl}
                                            </TableCell>
                                            <TableCell>
                                                <div className="flex items-center gap-2">
                                                    {trade.status === 'OPEN' && <div className="h-1.5 w-1.5 rounded-full bg-green-500 animate-pulse" />}
                                                    <span className="text-slate-300 text-sm">{trade.status}</span>
                                                </div>
                                            </TableCell>
                                        </TableRow>
                                    ))}
                                </TableBody>
                            </Table>
                        </CardContent>
                    </Card>
                </TabsContent>

                <TabsContent value="analytics">
                    <div className="flex items-center justify-center h-[400px] text-slate-500">
                        Analytics Module Coming Soon
                    </div>
                </TabsContent>
            </Tabs>
        </div>
    );
}
