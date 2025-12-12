import React from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardFooter } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Check, X } from "lucide-react"

interface DecisionCardProps {
    symbol: string;
    direction: 'LONG' | 'SHORT' | 'WAIT';
    confidence: number;
    reasoning: string[];
    onApprove: () => void;
    onReject: () => void;
}

export const DecisionCard: React.FC<DecisionCardProps> = ({
    symbol,
    direction,
    confidence,
    reasoning,
    onApprove,
    onReject,
}) => {
    const isLong = direction === 'LONG';
    const isWait = direction === 'WAIT';

    const badgeVariant = isWait ? "secondary" : isLong ? "default" : "destructive";

    return (
        <Card className="w-full max-w-md border-slate-800 bg-slate-950 text-slate-200">
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-lg font-bold text-white">{symbol} AI Decision</CardTitle>
                <Badge variant={badgeVariant} className="text-sm font-bold px-3">
                    {direction}
                </Badge>
            </CardHeader>

            <CardContent className="space-y-4 pt-4">
                {/* Confidence Bar */}
                <div className="space-y-2">
                    <div className="flex justify-between text-sm text-slate-400">
                        <span>Confidence</span>
                        <span>{(confidence * 100).toFixed(0)}%</span>
                    </div>
                    <div className="h-2 w-full rounded-full bg-slate-800">
                        <div
                            className={`h-2 rounded-full transition-all ${isLong ? 'bg-green-500' : isWait ? 'bg-slate-500' : 'bg-red-500'}`}
                            style={{ width: `${confidence * 100}%` }}
                        />
                    </div>
                </div>

                {/* Reasoning List */}
                <div className="space-y-2">
                    <h4 className="text-sm font-semibold text-slate-300">Reasoning:</h4>
                    <ul className="space-y-1 text-sm text-slate-400">
                        {reasoning.map((r, i) => (
                            <li key={i} className="flex items-start gap-2">
                                <span className="mt-1.5 h-1.5 w-1.5 rounded-full bg-slate-600 shrink-0" />
                                {r}
                            </li>
                        ))}
                    </ul>
                </div>
            </CardContent>

            {!isWait && (
                <CardFooter className="flex gap-3 pt-2">
                    <Button
                        variant="outline"
                        className="flex-1 border-slate-700 hover:bg-slate-800 hover:text-white"
                        onClick={onReject}
                    >
                        <X className="mr-2 h-4 w-4" />
                        Reject
                    </Button>
                    <Button
                        className={`flex-1 font-bold ${isLong ? 'bg-blue-600 hover:bg-blue-500' : 'bg-red-600 hover:bg-red-500'}`}
                        onClick={onApprove}
                    >
                        <Check className="mr-2 h-4 w-4" />
                        Approve & Execute
                    </Button>
                </CardFooter>
            )}
        </Card>
    );
};
