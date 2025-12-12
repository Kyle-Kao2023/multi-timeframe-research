import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Button } from "@/components/ui/button"
import { Separator } from "@/components/ui/separator"
import Link from "next/link"

export default function LoginPage() {
    return (
        <div className="flex min-h-screen items-center justify-center bg-background p-4">
            <Card className="w-full max-w-md">
                <CardHeader className="space-y-1">
                    <CardTitle className="text-2xl font-bold">Northstar Agentflow</CardTitle>
                    <CardDescription>Sign in to your AI Trading Copilot</CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                    <div className="space-y-2">
                        <Label htmlFor="email">Email</Label>
                        <Input id="email" type="email" placeholder="name@example.com" />
                    </div>
                    <div className="space-y-2">
                        <Label htmlFor="password">Password</Label>
                        <Input id="password" type="password" />
                    </div>
                    <Button className="w-full" asChild>
                        <Link href="/">Sign In</Link>
                    </Button>
                    <Button variant="link" className="w-full">
                        Forgot Password?
                    </Button>

                    <div className="relative">
                        <div className="absolute inset-0 flex items-center">
                            <Separator />
                        </div>
                        <div className="relative flex justify-center text-xs uppercase">
                            <span className="bg-card px-2 text-muted-foreground">Or continue with</span>
                        </div>
                    </div>

                    <div className="grid grid-cols-2 gap-4">
                        <Button variant="outline">Google</Button>
                        <Button variant="outline">GitHub</Button>
                    </div>
                </CardContent>
                <CardFooter className="flex flex-col space-y-2">
                    <div className="text-xs text-muted-foreground text-center">
                        Server Online v1.0.0
                    </div>
                    <div className="text-xs text-muted-foreground text-center space-x-2">
                        <Link href="#" className="hover:text-foreground">Privacy</Link>
                        <span>|</span>
                        <Link href="#" className="hover:text-foreground">Terms</Link>
                    </div>
                </CardFooter>
            </Card>
        </div>
    )
}
