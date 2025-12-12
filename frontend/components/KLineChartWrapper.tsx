"use client"

import { useEffect, useRef } from 'react'
import { KLineChartPro } from '@klinecharts/pro'
import '@klinecharts/pro/dist/klinecharts-pro.css'
import { CustomDatafeed } from '@/lib/datafeed'
import type { Period as CustomPeriod, SymbolInfo as CustomSymbolInfo } from '@/lib/datafeed'

interface KLineChartWrapperProps {
    symbol: string
    timeframe: '1m' | '5m' | '15m' | '1h' | '4H' | '1D'
    indicators: {
        orderBlocks: boolean
        fvg: boolean
        pivots: boolean
        vegasRibbon: boolean
    }
    onSnapshot?: (imageData: string) => void
}

export default function KLineChartWrapper({
    symbol,
    timeframe,
    indicators,
    onSnapshot
}: KLineChartWrapperProps) {
    const chartContainerRef = useRef<HTMLDivElement>(null)
    const chartInstanceRef = useRef<KLineChartPro | null>(null)
    const datafeedRef = useRef<CustomDatafeed | null>(null)

    // Helper to convert timeframe to Period
    const getPeriod = (tf: string): CustomPeriod => {
        const periodMap: Record<string, CustomPeriod> = {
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
    const getSymbolInfo = (ticker: string): CustomSymbolInfo => {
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

    // Initialize chart
    useEffect(() => {
        if (!chartContainerRef.current) return

        const datafeed = new CustomDatafeed()
        datafeedRef.current = datafeed

        const chart = new KLineChartPro({
            container: chartContainerRef.current,
            symbol: getSymbolInfo(symbol),
            period: getPeriod(timeframe),
            periods: [
                { multiplier: 1, timespan: 'minute', text: '1m' },
                { multiplier: 5, timespan: 'minute', text: '5m' },
                { multiplier: 15, timespan: 'minute', text: '15m' },
                { multiplier: 1, timespan: 'hour', text: '1h' },
                { multiplier: 4, timespan: 'hour', text: '4H' },
                { multiplier: 1, timespan: 'day', text: '1D' }
            ],
            theme: 'dark',
            locale: 'en-US',
            datafeed: datafeed as any,
            styles: {
                grid: {
                    show: true,
                    horizontal: { show: true, size: 1, color: '#292929', style: 'solid' },
                    vertical: { show: true, size: 1, color: '#292929', style: 'solid' }
                },
                candle: {
                    type: 'candle_solid',
                    bar: {
                        upColor: '#26a69a',
                        downColor: '#ef5350',
                        upBorderColor: '#26a69a',
                        downBorderColor: '#ef5350',
                        upWickColor: '#26a69a',
                        downWickColor: '#ef5350'
                    }
                }
            }
        })

        chartInstanceRef.current = chart

        return () => {
            if (chartInstanceRef.current) {
                // @ts-ignore
                chartInstanceRef.current.dispose?.()
                chartInstanceRef.current = null
            }
        }
    }, [])

    // Update symbol/period
    useEffect(() => {
        if (!chartInstanceRef.current) return

        const currentSymbol = chartInstanceRef.current.getSymbol()
        const currentPeriod = chartInstanceRef.current.getPeriod()

        const newPeriod = getPeriod(timeframe)
        const newSymbolInfo = getSymbolInfo(symbol)

        if (currentSymbol?.ticker !== symbol) {
            chartInstanceRef.current.setSymbol(newSymbolInfo as any)
        }

        if (currentPeriod?.text !== newPeriod.text) {
            chartInstanceRef.current.setPeriod(newPeriod as any)
        }

    }, [symbol, timeframe])

    // Handle indicators
    useEffect(() => {
        if (!chartInstanceRef.current) return

        // For now, just log indicator changes
        // KLineChartPro doesn't expose createIndicator directly
        // Custom indicators would need to be implemented differently
        console.log('Indicators updated:', indicators)

        // TODO: Implement custom overlays using the underlying chart instance
        // This requires accessing chart.getChart() or similar method from KLineChartPro

    }, [indicators])

    return (
        <div className="relative w-full h-full">
            <div
                ref={chartContainerRef}
                className="w-full h-full klinechart-pro-container"
                style={{
                    backgroundColor: '#1a1a1a',
                    minHeight: '400px'
                }}
            />
        </div>
    )
}
