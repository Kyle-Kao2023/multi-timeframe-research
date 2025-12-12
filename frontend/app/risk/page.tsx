"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Separator } from "@/components/ui/separator"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Badge } from "@/components/ui/badge"

export default function RiskCenterPage() {
    return (
        <div className="flex flex-col h-full overflow-auto">
            {/* Header */}
            <div className="border-b px-6 py-4">
                <h1 className="text-2xl font-bold">Risk Center</h1>
            </div>

            <div className="p-6 space-y-6">
                {/* Global Risk Settings */}
                <Card>
                    <CardHeader>
                        <CardTitle>Global Risk Settings</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="grid grid-cols-2 gap-4">
                            <div className="space-y-2">
                                <Label>Max Daily Loss ($)</Label>
                                <Input type="number" placeholder="500" />
                            </div>
                            <div className="space-y-2">
                                <Label>Max Account Drawdown (%)</Label>
                                <Input type="number" placeholder="15" />
                            </div>
                            <div className="space-y-2">
                                <Label>Max Concurrent Positions</Label>
                                <Input type="number" placeholder="3" />
                            </div>
                            <div className="space-y-2">
                                <Label>Global Leverage Cap</Label>
                                <Input type="number" placeholder="5" />
                            </div>
                        </div>
                        <Button className="mt-4">Save Settings</Button>
                    </CardContent>
                </Card>

                {/* Strategy-Level Limits */}
                <Card>
                    <CardHeader>
                        <CardTitle>Strategy-Level Limits</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <div className="space-y-4">
                            {['Breakout Master', 'Reversal Hunter', 'Trend Follower'].map((strategy, i) => (
                                <div key={i} className="flex items-center justify-between p-3 rounded-lg border">
                                    <div>
                                        <div className="font-medium">{strategy}</div>
                                        <div className="text-xs text-muted-foreground">Capital: 33% | Daily Loss Cap: $150</div>
                                    </div>
                                    <Badge variant={i === 0 ? 'default' : 'outline'}>
                                        {i === 0 ? 'Enabled' : 'Disabled'}
                                    </Badge>
                                </div>
                            ))}
                        </div>
                    </CardContent>
                </Card>

                {/* Violations Timeline */}
                <Card>
                    <CardHeader>
                        <CardTitle>Recent Violations</CardTitle>
                    </CardHeader>
                    <CardContent>
                        <ScrollArea className="h-48">
                            <div className="space-y-2">
                                <div className="p-3 rounded-lg border border-destructive/50 bg-destructive/10">
                                    <div className="flex items-center justify-between">
                                        <div>
                                            <div className="font-medium text-sm">Daily Loss Limit Exceeded</div>
                                            <div className="text-xs text-muted-foreground">2024-11-20 14:32 UTC</div>
                                        </div>
                                        <Button variant="link" size="sm">View Context</Button>
                                    </div>
                                </div>
                            </div>
                        </ScrollArea>
                    </CardContent>
                </Card>

                {/* Control Switches */}
                <div className="flex items-center gap-4">
                    <Button variant="destructive">Pause All Auto-Trading</Button>
                    <Button variant="outline">Enable Observe-Only Mode</Button>
                </div>
            </div>
        </div>
    )
}
