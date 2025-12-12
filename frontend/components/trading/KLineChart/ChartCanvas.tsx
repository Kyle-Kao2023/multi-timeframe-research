'use client'

import { useEffect, useRef, forwardRef, useImperativeHandle } from 'react'
import { init, dispose, Chart } from 'klinecharts'
import { tradingViewStyles } from './styles'
import { registerCustomIndicators } from './indicators'

registerCustomIndicators()

export interface ChartCanvasProps {
    symbol: string
    timeframe: string
}

export interface ChartCanvasHandle {
    getInstance: () => Chart | null
}

export const ChartCanvas = forwardRef<ChartCanvasHandle, ChartCanvasProps>(({ symbol, timeframe }, ref) => {
    const containerRef = useRef<HTMLDivElement>(null)
    const chartRef = useRef<Chart | null>(null)

    useImperativeHandle(ref, () => ({
        getInstance: () => chartRef.current
    }))

    useEffect(() => {
        if (!containerRef.current) return

        // Initialize chart
        const chart = init(containerRef.current, {
            styles: tradingViewStyles,
            timezone: 'Asia/Shanghai' // Default to user's timezone or configurable
        })

        chartRef.current = chart

        // Set background color to match TradingView
        containerRef.current.style.backgroundColor = '#0D111C'

        return () => {
            dispose(containerRef.current!)
        }
    }, [])

    return (
        <div
            ref={containerRef}
            className="w-full h-full"
            style={{ backgroundColor: '#0D111C' }}
        />
    )
})

ChartCanvas.displayName = 'ChartCanvas'
