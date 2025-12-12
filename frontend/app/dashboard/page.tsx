"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table"

export default function DashboardPage() {
    return (
        <div className="flex flex-col h-full overflow-auto">
            {/* Header */}
            <div className="flex items-center justify-between border-b px-6 py-4">
                <h1 className="text-2xl font-bold">Dashboard & Analytics</h1>
                <Button variant="outline">
                    Select Date Range
                </Button>
            </div>

            {/* KPI Row */}
            <div className="grid grid-cols-4 gap-4 p-6">
                <Card>
                    <CardHeader className="pb-2">
                        <CardTitle className="text-sm text-muted-foreground">Total Return</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-3xl font-bold">+24.5%</div>
                        <Badge variant="default" className="mt-2 bg-green-500">+2.1% vs last period</Badge>
                    </CardContent>
                </Card>

                <Card>
                    <CardHeader className="pb-2">
                        <CardTitle className="text-sm text-muted-foreground">Max Drawdown</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-3xl font-bold">-8.2%</div>
                        <p className="text-xs text-muted-foreground mt-2">Within acceptable range</p>
                    </CardContent>
                </Card>

                <Card>
                    <CardHeader className="pb-2">
                        <CardTitle className="text-sm text-muted-foreground">Win Rate</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-3xl font-bold">65.2%</div>
                        <p className="text-xs text-muted-foreground mt-2">Avg RR: 1:2.1</p>
                    </CardContent>
                </Card>

                <Card>
                    <CardHeader className="pb-2">
                        <CardTitle className="text-sm text-muted-foreground">Total Trades</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="text-3xl font-bold">142</div>
                        <p className="text-xs text-muted-foreground mt-2">87 live / 55 dry-run</p>
                    </CardContent>
                </Card>
            </div>

            {/* Charts Section */}
            <div className="grid grid-cols-2 gap-4 px-6 pb-6">
                <Card>
                    <CardHeader>
                        <CardTitle>Equity Curve</CardTitle>
                    </CardHeader>
                    <CardContent className="h-64 flex items-center justify-center">
                        <div className="text-center space-y-2">
                            <div className="text-sm text-muted-foreground">
                                Equity curve chart will be integrated here using Recharts
                            </div>
                        </div>
                    </CardContent>
                </Card>

                <Card>
                    <CardHeader>
                        <CardTitle>Daily PnL</CardTitle>
                    </CardHeader>
                    <CardContent className="h-64 flex items-center justify-center">
                        <div className="text-center space-y-2">
                            <div className="text-sm text-muted-foreground">
                                Daily PnL bar chart will be integrated here
                            </div>
                        </div>
                    </CardContent>
                </Card>
            </div>

            {/* Tables Section */}
            <div className="px-6 pb-6 space-y-4">
                <Card>
                    <CardHeader>
                        <CardTitle>Per-Strategy Stats</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <Table>
                            <TableHeader>
                                <TableRow>
                                    <TableHead>Strategy Name</TableHead>
                                    <TableHead>Trades</TableHead>
                                    <TableHead>Win Rate</TableHead>
                                    <TableHead>Avg RR</TableHead>
                                    <TableHead>PnL</TableHead>
                                    <TableHead>Status</TableHead>
                                </TableRow>
                            </TableHeader>
                            <TableBody>
                                <TableRow>
                                    <TableCell className="font-medium">Breakout Master</TableCell>
                                    <TableCell>45</TableCell>
                                    <TableCell>68.9%</TableCell>
                                    <TableCell>1:2.3</TableCell>
                                    <TableCell className="text-green-500">+$1,245.50</TableCell>
                                    <TableCell><Badge variant="default">Active</Badge></TableCell>
                                </TableRow>
                                <TableRow>
                                    <TableCell className="font-medium">Reversal Hunter</TableCell>
                                    <TableCell>32</TableCell>
                                    <TableCell>62.5%</TableCell>
                                    <TableCell>1:1.8</TableCell>
                                    <TableCell className="text-green-500">+$890.20</TableCell>
                                    <TableCell><Badge variant="default">Active</Badge></TableCell>
                                </TableRow>
                                <TableRow>
                                    <TableCell className="font-medium">Trend Follower</TableCell>
                                    <TableCell>65</TableCell>
                                    <TableCell>58.5%</TableCell>
                                    <TableCell>1:2.5</TableCell>
                                    <TableCell className="text-green-500">+$2,105.80</TableCell>
                                    <TableCell><Badge variant="default">Active</Badge></TableCell>
                                </TableRow>
                            </TableBody>
                        </Table>
                    </CardContent>
                </Card>

                <div className="grid grid-cols-2 gap-4">
                    <Card>
                        <CardHeader>
                            <CardTitle className="text-sm">Best Performing Setups</CardTitle>
                        </CardHeader>
                        <CardContent className="space-y-2">
                            {[
                                { name: 'HTF Support + LTF Rejection', winRate: '78%', trades: 23 },
                                { name: 'OB Breakout with Volume', winRate: '72%', trades: 18 },
                                { name: 'FVG Fill + Pivot Hold', winRate: '69%', trades: 15 },
                            ].map((setup, i) => (
                                <div key={i} className="flex items-center justify-between p-2 rounded-lg bg-muted/50">
                                    <div>
                                        <div className="text-sm font-medium">{setup.name}</div>
                                        <div className="text-xs text-muted-foreground">{setup.trades} trades</div>
                                    </div>
                                    <Badge variant="default" className="bg-green-500">{setup.winRate}</Badge>
                                </div>
                            ))}
                        </CardContent>
                    </Card>

                    <Card>
                        <CardHeader>
                            <CardTitle className="text-sm">Most Dangerous Patterns</CardTitle>
                        </CardHeader>
                        <CardContent className="space-y-2">
                            {[
                                { name: 'False Breakout (No Volume)', winRate: '35%', trades: 12 },
                                { name: 'Counter-Trend without HTF', winRate: '42%', trades: 9 },
                                { name: 'Late Entry (FOMO)', winRate: '38%', trades: 14 },
                            ].map((setup, i) => (
                                <div key={i} className="flex items-center justify-between p-2 rounded-lg bg-muted/50">
                                    <div>
                                        <div className="text-sm font-medium">{setup.name}</div>
                                        <div className="text-xs text-muted-foreground">{setup.trades} trades</div>
                                    </div>
                                    <Badge variant="destructive">{setup.winRate}</Badge>
                                </div>
                            ))}
                        </CardContent>
                    </Card>
                </div>
            </div>
        </div>
    )
}
