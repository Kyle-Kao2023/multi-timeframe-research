"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Separator } from "@/components/ui/separator"
import { ScrollArea } from "@/components/ui/scroll-area"

export default function StrategyLabPage() {
    return (
        <div className="flex h-full">
            {/* Left Panel: Strategy Builder */}
            <div className="w-80 border-r p-4 space-y-4">
                <div className="flex items-center justify-between">
                    <h2 className="text-lg font-bold">Strategies</h2>
                    <Button size="sm">New Strategy</Button>
                </div>

                <ScrollArea className="h-[calc(100vh-200px)]">
                    <div className="space-y-2">
                        {['Breakout Master', 'Reversal Hunter', 'Trend Follower'].map((strategy, i) => (
                            <Card key={i} className="cursor-pointer hover:bg-accent/50">
                                <CardHeader className="p-3">
                                    <CardTitle className="text-sm">{strategy}</CardTitle>
                                    <Badge variant={i === 0 ? 'default' : 'outline'} className="w-fit">
                                        {i === 0 ? 'Active' : 'Inactive'}
                                    </Badge>
                                </CardHeader>
                            </Card>
                        ))}
                    </div>
                </ScrollArea>

                <Card>
                    <CardHeader>
                        <CardTitle className="text-sm">Configuration</CardTitle>
                    </CardHeader>
                    <CardContent className="space-y-4">
                        <div className="space-y-2">
                            <Label>Strategy Name</Label>
                            <Input placeholder="Enter strategy name" />
                        </div>
                        <div className="space-y-2">
                            <Label>Risk per Trade (%)</Label>
                            <Input type="number" placeholder="1.0" />
                        </div>
                        <div className="space-y-2">
                            <Label>Max Daily Trades</Label>
                            <Input type="number" placeholder="10" />
                        </div>
                        <Button className="w-full">Run Backtest</Button>
                    </CardContent>
                </Card>
            </div>

            {/* Right Panel: Results */}
            <div className="flex-1 p-6">
                <Tabs defaultValue="summary">
                    <TabsList>
                        <TabsTrigger value="summary">Summary</TabsTrigger>
                        <TabsTrigger value="charts">Charts</TabsTrigger>
                        <TabsTrigger value="trades">Trades</TabsTrigger>
                    </TabsList>

                    <TabsContent value="summary" className="space-y-4">
                        <div className="grid grid-cols-3 gap-4">
                            <Card>
                                <CardHeader className="pb-2">
                                    <CardTitle className="text-sm text-muted-foreground">Win Rate</CardTitle>
                                </CardHeader>
                                <CardContent>
                                    <div className="text-3xl font-bold">65.2%</div>
                                </CardContent>
                            </Card>
                            <Card>
                                <CardHeader className="pb-2">
                                    <CardTitle className="text-sm text-muted-foreground">Profit Factor</CardTitle>
                                </CardHeader>
                                <CardContent>
                                    <div className="text-3xl font-bold">2.1</div>
                                </CardContent>
                            </Card>
                            <Card>
                                <CardHeader className="pb-2">
                                    <CardTitle className="text-sm text-muted-foreground">Max Drawdown</CardTitle>
                                </CardHeader>
                                <CardContent>
                                    <div className="text-3xl font-bold">-8.2%</div>
                                </CardContent>
                            </Card>
                        </div>

                        <Card>
                            <CardHeader>
                                <CardTitle>Backtest Results</CardTitle>
                            </CardHeader>
                            <CardContent className="space-y-2 text-sm">
                                <div className="flex justify-between">
                                    <span className="text-muted-foreground">Total Trades:</span>
                                    <span>142</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-muted-foreground">Winning Trades:</span>
                                    <span>93</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-muted-foreground">Losing Trades:</span>
                                    <span>49</span>
                                </div>
                                <Separator />
                                <div className="flex justify-between">
                                    <span className="text-muted-foreground">Avg Win:</span>
                                    <span className="text-green-500">$45.20</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-muted-foreground">Avg Loss:</span>
                                    <span className="text-red-500">-$21.50</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-muted-foreground">Avg RR:</span>
                                    <span>1:2.1</span>
                                </div>
                            </CardContent>
                        </Card>
                    </TabsContent>

                    <TabsContent value="charts">
                        <Card>
                            <CardHeader>
                                <CardTitle>Performance Charts</CardTitle>
                            </CardHeader>
                            <CardContent className="h-96 flex items-center justify-center">
                                <div className="text-center space-y-2">
                                    <div className="text-sm text-muted-foreground">
                                        Chart visualization will be integrated here
                                    </div>
                                </div>
                            </CardContent>
                        </Card>
                    </TabsContent>

                    <TabsContent value="trades">
                        <Card>
                            <CardHeader>
                                <CardTitle>Trade History</CardTitle>
                            </CardHeader>
                            <CardContent>
                                <div className="text-sm text-muted-foreground text-center py-8">
                                    Trade history table will be displayed here
                                </div>
                            </CardContent>
                        </Card>
                    </TabsContent>
                </Tabs>
            </div>
        </div>
    )
}
