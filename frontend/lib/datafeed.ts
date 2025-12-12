/**
 * Custom Datafeed for KLineChart Pro
 * Implements the datafeed interface for custom data sources
 * Uses Binance Public API
 */

export interface SymbolInfo {
    ticker: string
    name?: string
    shortName?: string
    exchange?: string
    market?: string
    pricePrecision?: number
    volumePrecision?: number
    priceCurrency?: string
    type?: string
    logo?: string
}

export interface Period {
    multiplier: number
    timespan: string
    text: string
}

export interface KLineData {
    timestamp: number
    open: number
    high: number
    low: number
    close: number
    volume: number
    turnover?: number
}

export type DatafeedSubscribeCallback = (data: KLineData) => void

export interface DatafeedSubscription {
    unsubscribe: () => void
}

export class CustomDatafeed {
    private subscriptions: Map<string, WebSocket> = new Map()

    /**
     * Search for symbols
     * @param search - Search query
     * @returns Promise with array of symbol info
     */
    async searchSymbols(search?: string): Promise<SymbolInfo[]> {
        // Mock symbol search - in production, this would query an API
        const symbols: SymbolInfo[] = [
            {
                ticker: 'BTCUSDT',
                name: 'Bitcoin',
                shortName: 'BTC',
                exchange: 'Binance',
                market: 'Crypto',
                priceCurrency: 'USDT',
                type: 'crypto',
                pricePrecision: 2,
                volumePrecision: 6
            },
            {
                ticker: 'ETHUSDT',
                name: 'Ethereum',
                shortName: 'ETH',
                exchange: 'Binance',
                market: 'Crypto',
                priceCurrency: 'USDT',
                type: 'crypto',
                pricePrecision: 2,
                volumePrecision: 6
            },
            {
                ticker: 'BNBUSDT',
                name: 'Binance Coin',
                shortName: 'BNB',
                exchange: 'Binance',
                market: 'Crypto',
                priceCurrency: 'USDT',
                type: 'crypto',
                pricePrecision: 2,
                volumePrecision: 6
            },
            {
                ticker: 'SOLUSDT',
                name: 'Solana',
                shortName: 'SOL',
                exchange: 'Binance',
                market: 'Crypto',
                priceCurrency: 'USDT',
                type: 'crypto',
                pricePrecision: 2,
                volumePrecision: 6
            }
        ]

        if (search) {
            const lowerSearch = search.toLowerCase()
            return symbols.filter(s =>
                s.ticker.toLowerCase().includes(lowerSearch) ||
                s.name?.toLowerCase().includes(lowerSearch) ||
                s.shortName?.toLowerCase().includes(lowerSearch)
            )
        }

        return symbols
    }

    /**
     * Get historical K-line data
     * @param symbol - Symbol information
     * @param period - Time period
     * @param from - Start timestamp (ms)
     * @param to - End timestamp (ms)
     * @returns Promise with K-line data array
     */
    async getHistoryKLineData(
        symbol: SymbolInfo,
        period: Period,
        from: number,
        to: number
    ): Promise<KLineData[]> {
        const interval = this.getBinanceInterval(period)
        const symbolStr = symbol.ticker

        // Binance limit is 1000 per request
        const limit = 1000

        try {
            const url = `https://api.binance.com/api/v3/klines?symbol=${symbolStr}&interval=${interval}&startTime=${from}&endTime=${to}&limit=${limit}`
            const response = await fetch(url)
            const data = await response.json()

            if (Array.isArray(data)) {
                return data.map((item: any) => ({
                    timestamp: item[0],
                    open: parseFloat(item[1]),
                    high: parseFloat(item[2]),
                    low: parseFloat(item[3]),
                    close: parseFloat(item[4]),
                    volume: parseFloat(item[5]),
                    turnover: parseFloat(item[7])
                }))
            }
            return []
        } catch (error) {
            console.error('Error fetching history data:', error)
            return []
        }
    }

    /**
     * Subscribe to real-time data updates
     * @param symbol - Symbol information
     * @param period - Time period
     * @param callback - Callback function to receive updates
     */
    subscribe(
        symbol: SymbolInfo,
        period: Period,
        callback: DatafeedSubscribeCallback
    ): DatafeedSubscription {
        const key = `${symbol.ticker}-${period.text}`

        // Clear any existing subscription for this key
        this.unsubscribe(symbol, period)

        const interval = this.getBinanceInterval(period)
        const symbolStr = symbol.ticker.toLowerCase()

        const ws = new WebSocket(`wss://stream.binance.com:9443/ws/${symbolStr}@kline_${interval}`)

        ws.onmessage = (event) => {
            try {
                const message = JSON.parse(event.data)
                if (message.e === 'kline') {
                    const k = message.k
                    const klineData: KLineData = {
                        timestamp: k.t,
                        open: parseFloat(k.o),
                        high: parseFloat(k.h),
                        low: parseFloat(k.l),
                        close: parseFloat(k.c),
                        volume: parseFloat(k.v),
                        turnover: parseFloat(k.q)
                    }
                    callback(klineData)
                }
            } catch (error) {
                console.error('WebSocket message error:', error)
            }
        }

        this.subscriptions.set(key, ws)

        return {
            unsubscribe: () => {
                ws.close()
                this.subscriptions.delete(key)
            }
        }
    }

    /**
     * Unsubscribe from real-time data updates
     * @param symbol - Symbol information
     * @param period - Time period
     */
    unsubscribe(symbol: SymbolInfo, period: Period): void {
        const key = `${symbol.ticker}-${period.text}`
        const ws = this.subscriptions.get(key)
        if (ws) {
            ws.close()
            this.subscriptions.delete(key)
        }
    }

    /**
     * Convert period to Binance interval string
     */
    private getBinanceInterval(period: Period): string {
        const multiplier = period.multiplier
        const timespan = period.timespan

        if (timespan === 'minute') return `${multiplier}m`
        if (timespan === 'hour') return `${multiplier}h`
        if (timespan === 'day') return `${multiplier}d`
        if (timespan === 'week') return `${multiplier}w`
        if (timespan === 'month') return `${multiplier}M`

        return '15m'
    }
}
