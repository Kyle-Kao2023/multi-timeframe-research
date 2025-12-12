import { Select, SelectTrigger, SelectValue, SelectContent, SelectItem } from '@/components/ui/select'
import { Button } from '@/components/ui/button'
import { Separator } from '@/components/ui/separator'
import { Settings, Camera, Maximize, Layers } from 'lucide-react'
import {
    DropdownMenu,
    DropdownMenuContent,
    DropdownMenuCheckboxItem,
    DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu"

export interface ChartHeaderProps {
    symbol: string
    timeframe: string
    indicators: Record<string, boolean>
    onSymbolChange: (value: string) => void
    onTimeframeChange: (value: string) => void
    onIndicatorChange: (key: string, value: boolean) => void
}

export function ChartHeader({
    symbol,
    timeframe,
    indicators,
    onSymbolChange,
    onTimeframeChange,
    onIndicatorChange
}: ChartHeaderProps) {
    const timeframes = ['1m', '5m', '15m', '1h', '4H', '1D']

    return (
        <div
            className="flex items-center gap-2 px-3 py-1 border-b select-none"
            style={{
                backgroundColor: '#131722',
                borderColor: '#2A2E39',
                height: '46px'
            }}
        >
            {/* Symbol Selector */}
            <Select value={symbol} onValueChange={onSymbolChange}>
                <SelectTrigger
                    className="w-[140px] h-[32px] text-sm font-medium border-none focus:ring-0 focus:ring-offset-0 gap-2 px-2 hover:bg-[#2A2E39] transition-colors"
                    style={{
                        backgroundColor: 'transparent',
                        color: '#D1D4DC'
                    }}
                >
                    <div className="flex items-center gap-2">
                        <img src={`https://assets.coincap.io/assets/icons/${symbol.replace('USDT', '').toLowerCase()}@2x.png`} className="w-5 h-5 rounded-full" onError={(e) => e.currentTarget.style.display = 'none'} />
                        <SelectValue />
                    </div>
                </SelectTrigger>
                <SelectContent
                    style={{
                        backgroundColor: '#1E222D',
                        borderColor: '#2A2E39',
                        color: '#D1D4DC'
                    }}
                >
                    <SelectItem value="BTCUSDT">BTC/USDT</SelectItem>
                    <SelectItem value="ETHUSDT">ETH/USDT</SelectItem>
                    <SelectItem value="BNBUSDT">BNB/USDT</SelectItem>
                    <SelectItem value="SOLUSDT">SOL/USDT</SelectItem>
                </SelectContent>
            </Select>

            <Separator orientation="vertical" className="h-6 mx-1 bg-[#2A2E39]" />

            {/* Timeframe Buttons */}
            <div className="flex items-center gap-0.5">
                {timeframes.map((tf) => (
                    <button
                        key={tf}
                        onClick={() => onTimeframeChange(tf)}
                        className={`
              px-2.5 py-1 text-[13px] font-medium rounded hover:bg-[#2A2E39] transition-colors
              ${timeframe === tf ? 'text-[#2962FF] bg-[#2A2E39]/50' : 'text-[#787B86]'}
            `}
                    >
                        {tf}
                    </button>
                ))}
            </div>

            <Separator orientation="vertical" className="h-6 mx-1 bg-[#2A2E39]" />

            {/* Indicators Menu */}
            <DropdownMenu>
                <DropdownMenuTrigger asChild>
                    <Button variant="ghost" size="sm" className="h-8 gap-1 text-[#787B86] hover:text-[#D1D4DC] hover:bg-[#2A2E39]">
                        <Layers className="w-4 h-4" />
                        <span className="text-xs">Indicators</span>
                    </Button>
                </DropdownMenuTrigger>
                <DropdownMenuContent align="end" className="w-48 bg-[#1E222D] border-[#2A2E39] text-[#D1D4DC]">
                    <DropdownMenuCheckboxItem
                        checked={indicators.vegas}
                        onCheckedChange={(checked) => onIndicatorChange('vegas', checked)}
                        className="focus:bg-[#2A2E39] focus:text-[#D1D4DC]"
                    >
                        Vegas Ribbon
                    </DropdownMenuCheckboxItem>
                    <DropdownMenuCheckboxItem
                        checked={indicators.pivots}
                        onCheckedChange={(checked) => onIndicatorChange('pivots', checked)}
                        className="focus:bg-[#2A2E39] focus:text-[#D1D4DC]"
                    >
                        Pivot Points
                    </DropdownMenuCheckboxItem>
                </DropdownMenuContent>
            </DropdownMenu>

            <Separator orientation="vertical" className="h-6 mx-1 bg-[#2A2E39]" />

            {/* Right Side Tools */}
            <div className="ml-auto flex items-center gap-1">
                <Button variant="ghost" size="icon" className="h-8 w-8 text-[#787B86] hover:text-[#D1D4DC] hover:bg-[#2A2E39]">
                    <Settings className="h-4 w-4" />
                </Button>
                <Button variant="ghost" size="icon" className="h-8 w-8 text-[#787B86] hover:text-[#D1D4DC] hover:bg-[#2A2E39]">
                    <Camera className="h-4 w-4" />
                </Button>
                <Button variant="ghost" size="icon" className="h-8 w-8 text-[#787B86] hover:text-[#D1D4DC] hover:bg-[#2A2E39]">
                    <Maximize className="h-4 w-4" />
                </Button>
            </div>
        </div>
    )
}
