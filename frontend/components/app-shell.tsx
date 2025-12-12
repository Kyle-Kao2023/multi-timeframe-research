"use client"

import { useState } from "react"
import Link from "next/link"
import { usePathname } from "next/navigation"
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"
import { Button } from "@/components/ui/button"
import {
    DropdownMenu,
    DropdownMenuContent,
    DropdownMenuItem,
    DropdownMenuLabel,
    DropdownMenuSeparator,
    DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu"
import { Tabs, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { Badge } from "@/components/ui/badge"
import { Card, CardContent } from "@/components/ui/card"

type AgentMode = 'observe' | 'semi' | 'full'

export function AppShell({ children }: { children: React.ReactNode }) {
    const pathname = usePathname()
    const [agentMode, setAgentMode] = useState<AgentMode>('semi')

    // Don't show shell on login page
    if (pathname === "/login") {
        return <>{children}</>
    }

    return (
        <div className="flex flex-col h-screen bg-background text-foreground">
            {/* Top Navigation Bar */}
            <header className="border-b border-border">
                <div className="flex items-center justify-between px-6 py-3">
                    <div className="flex items-center gap-6">
                        <Link href="/" className="text-xl font-bold">
                            Northstar Agentflow
                        </Link>

                        <Tabs value={pathname} className="w-auto">
                            <TabsList>
                                <TabsTrigger value="/" asChild>
                                    <Link href="/">Live Trading</Link>
                                </TabsTrigger>
                                <TabsTrigger value="/dashboard" asChild>
                                    <Link href="/dashboard">Dashboard</Link>
                                </TabsTrigger>
                                <TabsTrigger value="/lab" asChild>
                                    <Link href="/lab">Strategy Lab</Link>
                                </TabsTrigger>
                                <TabsTrigger value="/memory" asChild>
                                    <Link href="/memory">Memory</Link>
                                </TabsTrigger>
                                <TabsTrigger value="/risk" asChild>
                                    <Link href="/risk">Risk</Link>
                                </TabsTrigger>
                                <TabsTrigger value="/studio" asChild>
                                    <Link href="/studio">AgentFlow</Link>
                                </TabsTrigger>
                                <TabsTrigger value="/settings" asChild>
                                    <Link href="/settings">Settings</Link>
                                </TabsTrigger>
                            </TabsList>
                        </Tabs>
                    </div>

                    <DropdownMenu>
                        <DropdownMenuTrigger asChild>
                            <Button variant="ghost" className="relative h-10 w-10 rounded-full">
                                <Avatar>
                                    <AvatarImage src="/avatar.png" alt="User" />
                                    <AvatarFallback>NS</AvatarFallback>
                                </Avatar>
                            </Button>
                        </DropdownMenuTrigger>
                        <DropdownMenuContent align="end">
                            <DropdownMenuLabel>My Account</DropdownMenuLabel>
                            <DropdownMenuSeparator />
                            <DropdownMenuItem>Profile</DropdownMenuItem>
                            <DropdownMenuItem>API Keys</DropdownMenuItem>
                            <DropdownMenuSeparator />
                            <DropdownMenuItem>
                                <Link href="/login">Logout</Link>
                            </DropdownMenuItem>
                        </DropdownMenuContent>
                    </DropdownMenu>
                </div>
            </header>

            {/* Left Sidebar */}
            <div className="flex flex-1 overflow-hidden">
                <aside className="w-64 border-r border-border p-4 space-y-4">
                    <Card>
                        <CardContent className="p-4">
                            <div className="text-sm text-muted-foreground">Account Equity</div>
                            <div className="text-2xl font-bold">$10,450.00</div>
                            <div className="text-xs text-muted-foreground mt-1">+2.5% today</div>
                        </CardContent>
                    </Card>

                    <Card>
                        <CardContent className="p-4">
                            <div className="text-sm text-muted-foreground mb-2">Daily PnL</div>
                            <div className="text-lg font-bold">+$245.50</div>
                            <div className="w-full bg-secondary h-2 rounded-full mt-2">
                                <div className="bg-primary h-2 rounded-full" style={{ width: '65%' }}></div>
                            </div>
                        </CardContent>
                    </Card>

                    <div className="space-y-2">
                        <div className="text-sm font-medium">Market Regime</div>
                        <Badge variant="outline">Bullish Trend</Badge>
                    </div>

                    <div className="space-y-2">
                        <div className="text-sm font-medium">Agent Mode</div>
                        <div className="flex flex-col gap-2">
                            <Button
                                variant={agentMode === 'observe' ? 'default' : 'outline'}
                                size="sm"
                                className="justify-start"
                                onClick={() => setAgentMode('observe')}
                            >
                                Observe Only
                            </Button>
                            <Button
                                variant={agentMode === 'semi' ? 'default' : 'outline'}
                                size="sm"
                                className="justify-start"
                                onClick={() => setAgentMode('semi')}
                            >
                                Semi-Auto
                            </Button>
                            <Button
                                variant={agentMode === 'full' ? 'default' : 'outline'}
                                size="sm"
                                className="justify-start"
                                onClick={() => setAgentMode('full')}
                            >
                                Full Auto
                            </Button>
                        </div>
                    </div>
                </aside>

                {/* Main Content Area */}
                <main className="flex-1 overflow-auto">
                    {children}
                </main>
            </div>
        </div>
    )
}
