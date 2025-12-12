"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { Separator } from "@/components/ui/separator"

export default function SettingsPage() {
    return (
        <div className="flex flex-col h-full overflow-auto">
            {/* Header */}
            <div className="border-b px-6 py-4">
                <h1 className="text-2xl font-bold">Settings</h1>
            </div>

            <div className="p-6">
                <Tabs defaultValue="account">
                    <TabsList>
                        <TabsTrigger value="account">Account</TabsTrigger>
                        <TabsTrigger value="integrations">Integrations</TabsTrigger>
                        <TabsTrigger value="agent">Agent Behavior</TabsTrigger>
                        <TabsTrigger value="ui">UI Preferences</TabsTrigger>
                    </TabsList>

                    <TabsContent value="account" className="space-y-4">
                        <Card>
                            <CardHeader>
                                <CardTitle>Profile Information</CardTitle>
                            </CardHeader>
                            <CardContent className="space-y-4">
                                <div className="space-y-2">
                                    <Label>Email</Label>
                                    <Input type="email" placeholder="user@example.com" />
                                </div>
                                <div className="space-y-2">
                                    <Label>Password</Label>
                                    <Input type="password" />
                                    <Button variant="outline" size="sm">Change Password</Button>
                                </div>
                                <Separator />
                                <div className="flex items-center justify-between">
                                    <div>
                                        <div className="font-medium">Two-Factor Authentication</div>
                                        <div className="text-xs text-muted-foreground">Add an extra layer of security</div>
                                    </div>
                                    <Button variant="outline" size="sm">Enable 2FA</Button>
                                </div>
                            </CardContent>
                        </Card>
                    </TabsContent>

                    <TabsContent value="integrations" className="space-y-4">
                        <Card>
                            <CardHeader>
                                <CardTitle>Exchange API Keys</CardTitle>
                            </CardHeader>
                            <CardContent className="space-y-4">
                                <div className="space-y-2">
                                    <Label>Exchange</Label>
                                    <Input placeholder="Binance" />
                                </div>
                                <div className="space-y-2">
                                    <Label>API Key</Label>
                                    <Input type="password" placeholder="Enter API key" />
                                </div>
                                <div className="space-y-2">
                                    <Label>API Secret</Label>
                                    <Input type="password" placeholder="Enter API secret" />
                                </div>
                                <Button>Add Exchange</Button>
                            </CardContent>
                        </Card>
                    </TabsContent>

                    <TabsContent value="agent" className="space-y-4">
                        <Card>
                            <CardHeader>
                                <CardTitle>Agent Behavior</CardTitle>
                            </CardHeader>
                            <CardContent className="space-y-4">
                                <div className="space-y-2">
                                    <Label>Default Reasoning Depth</Label>
                                    <Input type="number" placeholder="5" />
                                </div>
                                <div className="space-y-2">
                                    <Label>Memory Retention (days)</Label>
                                    <Input type="number" placeholder="90" />
                                </div>
                                <div className="space-y-2">
                                    <Label>Default Trading Mode</Label>
                                    <div className="flex gap-2">
                                        <Button variant="outline" size="sm">Observe</Button>
                                        <Button variant="default" size="sm">Semi-Auto</Button>
                                        <Button variant="outline" size="sm">Full Auto</Button>
                                    </div>
                                </div>
                            </CardContent>
                        </Card>
                    </TabsContent>

                    <TabsContent value="ui" className="space-y-4">
                        <Card>
                            <CardHeader>
                                <CardTitle>UI Preferences</CardTitle>
                            </CardHeader>
                            <CardContent className="space-y-4">
                                <div className="space-y-2">
                                    <Label>Theme</Label>
                                    <div className="flex gap-2">
                                        <Button variant="outline" size="sm">Light</Button>
                                        <Button variant="default" size="sm">Dark</Button>
                                        <Button variant="outline" size="sm">System</Button>
                                    </div>
                                </div>
                                <div className="space-y-2">
                                    <Label>Density</Label>
                                    <div className="flex gap-2">
                                        <Button variant="outline" size="sm">Compact</Button>
                                        <Button variant="default" size="sm">Comfortable</Button>
                                    </div>
                                </div>
                            </CardContent>
                        </Card>
                    </TabsContent>
                </Tabs>
            </div>
        </div>
    )
}
