"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Separator } from "@/components/ui/separator"

export default function MemoryExplorerPage() {
    return (
        <div className="flex flex-col h-full">
            {/* Header */}
            <div className="flex items-center gap-4 p-4 border-b">
                <Input placeholder="Search episodes..." className="max-w-md" />
                <Button variant="outline">Filters</Button>
            </div>

            {/* Main Content */}
            <div className="flex flex-1 overflow-hidden">
                {/* Graph View Placeholder */}
                <div className="flex-1 p-4">
                    <Card className="h-full">
                        <CardContent className="h-full flex items-center justify-center p-6">
                            <div className="text-center space-y-4">
                                <div className="text-xl font-bold">Memory Graph Visualization</div>
                                <div className="text-sm text-muted-foreground max-w-md">
                                    Graph visualization of trading episodes and their relationships will be displayed here using React Flow or D3.js
                                </div>
                            </div>
                        </CardContent>
                    </Card>
                </div>

                {/* Episode List */}
                <div className="w-96 border-l">
                    <ScrollArea className="h-full p-4">
                        <div className="space-y-2">
                            {[
                                { id: 9982, type: 'Breakout Long', result: 'Win', pnl: '+$45' },
                                { id: 9981, type: 'Reversal Short', result: 'Win', pnl: '+$32' },
                                { id: 9980, type: 'Trend Follow', result: 'Loss', pnl: '-$18' },
                                { id: 9979, type: 'Breakout Long', result: 'Win', pnl: '+$52' },
                            ].map((episode) => (
                                <Card key={episode.id} className="cursor-pointer hover:bg-accent/50">
                                    <CardHeader className="p-3">
                                        <div className="flex items-center justify-between">
                                            <CardTitle className="text-sm">Episode #{episode.id}</CardTitle>
                                            <Badge variant={episode.result === 'Win' ? 'default' : 'destructive'}>
                                                {episode.result}
                                            </Badge>
                                        </div>
                                    </CardHeader>
                                    <CardContent className="p-3 pt-0">
                                        <div className="flex items-center justify-between text-xs">
                                            <span className="text-muted-foreground">{episode.type}</span>
                                            <span className={episode.result === 'Win' ? 'text-green-500' : 'text-red-500'}>
                                                {episode.pnl}
                                            </span>
                                        </div>
                                    </CardContent>
                                </Card>
                            ))}
                        </div>
                    </ScrollArea>
                </div>
            </div>
        </div>
    )
}
