/**
 * Chart Utilities for KLineChart
 * Provides data generation, indicator calculations, and helper functions
 */

export interface KLineData {
    timestamp: number
    open: number
    high: number
    low: number
    close: number
    volume: number
    [key: string]: any  // Allow additional properties for klinecharts compatibility
}

/**
 * Generate mock candlestick data for testing
 */
export function generateMockKlineData(
    count: number = 200,
    basePrice: number = 2450,
    timeframe: '1m' | '5m' | '15m' | '1h' | '4H' | '1D' = '15m'
): KLineData[] {
    const data: KLineData[] = []
    const now = Date.now()
    const interval = formatTimeframeToMs(timeframe)

    let currentPrice = basePrice

    for (let i = count - 1; i >= 0; i--) {
        const timestamp = now - (i * interval)

        // Simulate price movement with some randomness and trend
        const volatility = basePrice * 0.002 // 0.2% volatility
        const trend = Math.sin(i / 20) * volatility * 2 // Slight trend

        const open = currentPrice
        const change = (Math.random() - 0.48) * volatility + trend
        const close = open + change

        const high = Math.max(open, close) + Math.random() * volatility * 0.5
        const low = Math.min(open, close) - Math.random() * volatility * 0.5

        const volume = Math.random() * 100 + 50

        data.push({
            timestamp,
            open: Number(open.toFixed(2)),
            high: Number(high.toFixed(2)),
            low: Number(low.toFixed(2)),
            close: Number(close.toFixed(2)),
            volume: Number(volume.toFixed(2))
        })

        currentPrice = close
    }

    return data
}

/**
 * Convert timeframe string to milliseconds
 */
export function formatTimeframeToMs(timeframe: string): number {
    const map: Record<string, number> = {
        '1m': 60 * 1000,
        '5m': 5 * 60 * 1000,
        '15m': 15 * 60 * 1000,
        '1h': 60 * 60 * 1000,
        '4H': 4 * 60 * 60 * 1000,
        '1D': 24 * 60 * 60 * 1000
    }
    return map[timeframe] || 60 * 1000
}

/**
 * Calculate pivot points (traditional floor pivots)
 */
export interface PivotLevels {
    pp: number  // Pivot Point
    r1: number  // Resistance 1
    r2: number  // Resistance 2
    r3: number  // Resistance 3
    s1: number  // Support 1
    s2: number  // Support 2
    s3: number  // Support 3
}

export function calculatePivotPoints(
    high: number,
    low: number,
    close: number
): PivotLevels {
    const pp = (high + low + close) / 3
    const r1 = 2 * pp - low
    const s1 = 2 * pp - high
    const r2 = pp + (high - low)
    const s2 = pp - (high - low)
    const r3 = high + 2 * (pp - low)
    const s3 = low - 2 * (high - pp)

    return {
        pp: Number(pp.toFixed(2)),
        r1: Number(r1.toFixed(2)),
        r2: Number(r2.toFixed(2)),
        r3: Number(r3.toFixed(2)),
        s1: Number(s1.toFixed(2)),
        s2: Number(s2.toFixed(2)),
        s3: Number(s3.toFixed(2))
    }
}

/**
 * Detect Order Blocks (simplified version)
 * An order block is the last opposite-colored candle before a strong move
 */
export interface OrderBlock {
    timestamp: number
    high: number
    low: number
    type: 'bullish' | 'bearish'
}

export function calculateOrderBlocks(data: KLineData[]): OrderBlock[] {
    const blocks: OrderBlock[] = []
    const threshold = 0.005 // 0.5% move threshold

    for (let i = 2; i < data.length - 2; i++) {
        const current = data[i]
        const next = data[i + 1]
        const nextNext = data[i + 2]

        const currentChange = (current.close - current.open) / current.open
        const nextChange = (next.close - next.open) / next.open
        const nextNextChange = (nextNext.close - nextNext.open) / nextNext.open

        // Bullish OB: down candle followed by strong up move
        if (currentChange < 0 && nextChange > threshold && nextNextChange > 0) {
            blocks.push({
                timestamp: current.timestamp,
                high: current.high,
                low: current.low,
                type: 'bullish'
            })
        }

        // Bearish OB: up candle followed by strong down move
        if (currentChange > 0 && nextChange < -threshold && nextNextChange < 0) {
            blocks.push({
                timestamp: current.timestamp,
                high: current.high,
                low: current.low,
                type: 'bearish'
            })
        }
    }

    return blocks
}

/**
 * Detect Fair Value Gaps (FVG)
 * A gap where candle[i-2] doesn't overlap with candle[i]
 */
export interface FairValueGap {
    timestamp: number
    gapHigh: number
    gapLow: number
    type: 'bullish' | 'bearish'
}

export function calculateFVG(data: KLineData[]): FairValueGap[] {
    const gaps: FairValueGap[] = []

    for (let i = 2; i < data.length; i++) {
        const prev2 = data[i - 2]
        const prev1 = data[i - 1]
        const current = data[i]

        // Bullish FVG: gap up (prev2.high < current.low)
        if (prev2.high < current.low) {
            gaps.push({
                timestamp: prev1.timestamp,
                gapHigh: current.low,
                gapLow: prev2.high,
                type: 'bullish'
            })
        }

        // Bearish FVG: gap down (prev2.low > current.high)
        if (prev2.low > current.high) {
            gaps.push({
                timestamp: prev1.timestamp,
                gapHigh: prev2.low,
                gapLow: current.high,
                type: 'bearish'
            })
        }
    }

    return gaps
}

/**
 * Get the latest price from kline data
 */
export function getLatestPrice(data: KLineData[]): number {
    if (data.length === 0) return 0
    return data[data.length - 1].close
}

/**
 * Format price for display
 */
export function formatPrice(price: number, decimals: number = 2): string {
    return price.toFixed(decimals)
}

/**
 * Calculate Vegas Ribbon (EMA 144 & 169)
 */
export interface VegasRibbon {
    ema144: number
    ema169: number
}

export function calculateVegasRibbon(data: KLineData[]): VegasRibbon[] {
    const ribbon: VegasRibbon[] = []
    const closePrices = data.map(d => d.close)

    const ema144 = calculateEMA(closePrices, 144)
    const ema169 = calculateEMA(closePrices, 169)

    for (let i = 0; i < data.length; i++) {
        ribbon.push({
            ema144: ema144[i] || 0,
            ema169: ema169[i] || 0
        })
    }

    return ribbon
}

function calculateEMA(data: number[], period: number): number[] {
    const k = 2 / (period + 1)
    const emaArray: number[] = []

    // Simple MA for the first value
    let sum = 0
    for (let i = 0; i < period && i < data.length; i++) {
        sum += data[i]
    }

    if (data.length < period) {
        return new Array(data.length).fill(0)
    }

    let ema = sum / period
    // Fill initial values with 0 or null until period is reached
    for (let i = 0; i < period - 1; i++) {
        emaArray.push(0)
    }
    emaArray.push(ema)

    // Calculate EMA for the rest
    for (let i = period; i < data.length; i++) {
        ema = (data[i] - ema) * k + ema
        emaArray.push(ema)
    }

    return emaArray
}
