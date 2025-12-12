'use client'

import { useState, useEffect, useRef } from 'react'
import { ChartCanvas, ChartCanvasHandle } from './ChartCanvas'
import { ChartHeader } from './ChartHeader'
import { CustomDatafeed, Period, SymbolInfo } from '@/lib/datafeed'

export default function KLineChart() {
    const [symbol, setSymbol] = useState('BTCUSDT')
    const [timeframe, setTimeframe] = useState('15m')
    const [indicators, setIndicators] = useState<Record<string, boolean>>({
        vegas: false,
        pivots: false
    })
    const chartRef = useRef<ChartCanvasHandle>(null)
    const datafeedRef = useRef<CustomDatafeed | null>(null)

    // Helper to convert timeframe to Period
    const getPeriod = (tf: string): Period => {
        const periodMap: Record<string, Period> = {
            '1m': { multiplier: 1, timespan: 'minute', text: '1m' },
            '5m': { multiplier: 5, timespan: 'minute', text: '5m' },
            '15m': { multiplier: 15, timespan: 'minute', text: '15m' },
            '1h': { multiplier: 1, timespan: 'hour', text: '1h' },
            '4H': { multiplier: 4, timespan: 'hour', text: '4H' },
            '1D': { multiplier: 1, timespan: 'day', text: '1D' }
        }
        return periodMap[tf] || { multiplier: 15, timespan: 'minute', text: '15m' }
    }

    // Helper to create symbol info
    const getSymbolInfo = (ticker: string): SymbolInfo => {
        let name = ticker
        let shortName = ticker.replace('USDT', '')
        let pricePrecision = 2
        let volumePrecision = 6

        if (ticker.includes('BTC')) {
            name = 'Bitcoin'
            shortName = 'BTC'
        } else if (ticker.includes('ETH')) {
            name = 'Ethereum'
            shortName = 'ETH'
        } else if (ticker.includes('BNB')) {
            name = 'Binance Coin'
            shortName = 'BNB'
        } else if (ticker.includes('SOL')) {
            name = 'Solana'
            shortName = 'SOL'
        }

        return {
            ticker,
            name,
            shortName,
            exchange: 'Binance',
            market: 'Crypto',
            priceCurrency: 'USDT',
            type: 'crypto',
            pricePrecision,
            volumePrecision
        }
    }

    // Helper to get period in milliseconds
    const getPeriodInMs = (period: Period): number => {
        const multiplier = period.multiplier
        const timespan = period.timespan

        if (timespan === 'minute') return multiplier * 60 * 1000
        if (timespan === 'hour') return multiplier * 60 * 60 * 1000
        if (timespan === 'day') return multiplier * 24 * 60 * 60 * 1000

        return 15 * 60 * 1000 // default 15m
    }

    // Initialize datafeed
    useEffect(() => {
        datafeedRef.current = new CustomDatafeed()
    }, [])

    // Handle Indicator Changes
    useEffect(() => {
        const chart = chartRef.current?.getInstance()
        if (!chart) return

        // Vegas Ribbon
        if (indicators.vegas) {
            chart.createIndicator('VegasRibbon', false, { id: 'vegas' })
        } else {
            chart.removeIndicator('vegas')
        }

        // Pivots
        if (indicators.pivots) {
            chart.createIndicator('Pivots', false, { id: 'pivots' })
        } else {
            chart.removeIndicator('pivots')
        }
    }, [indicators])

    // Load historical data and subscribe to real-time updates
    useEffect(() => {
        const chart = chartRef.current?.getInstance()
        if (!chart || !datafeedRef.current) return

        const period = getPeriod(timeframe)
        const symbolInfo = getSymbolInfo(symbol)

        // Load historical data first
        const loadHistoricalData = async () => {
            try {
                const now = Date.now()
                // Load last 500 candles
                const from = now - (500 * getPeriodInMs(period))
                const to = now

                const historicalData = await datafeedRef.current!.getHistoryKLineData(
                    symbolInfo,
                    period,
                    from,
                    to
                )

                if (historicalData && historicalData.length > 0) {
                    console.log(`Loaded ${historicalData.length} historical candles for ${symbol}`)
                    chart.applyNewData(historicalData)
                } else {
                    console.warn('No historical data loaded')
                }
            } catch (error) {
                console.error('Failed to load historical data:', error)
            }
        }

        loadHistoricalData()

        // Subscribe to real-time updates
        const subscription = datafeedRef.current.subscribe(
            symbolInfo,
            period,
            (newData) => {
                chart.updateData(newData)
            }
        )

        return () => {
            subscription.unsubscribe()
        }
    }, [symbol, timeframe])

    const handleIndicatorChange = (key: string, value: boolean) => {
        setIndicators(prev => ({ ...prev, [key]: value }))
    }

    return (
        <div className="flex flex-col w-full h-full bg-[#0D111C]">
            <ChartHeader
                symbol={symbol}
                timeframe={timeframe}
                indicators={indicators}
                onSymbolChange={setSymbol}
                onTimeframeChange={setTimeframe}
                onIndicatorChange={handleIndicatorChange}
            />
            <div className="flex-1 w-full overflow-hidden">
                <ChartCanvas
                    ref={chartRef}
                    symbol={symbol}
                    timeframe={timeframe}
                />
            </div>
        </div>
    )
}
