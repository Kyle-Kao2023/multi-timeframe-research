import { registerIndicator, Indicator, KLineData, LineType } from 'klinecharts'
import { calculateVegasRibbon, calculatePivotPoints, calculateOrderBlocks, calculateFVG } from '@/lib/chart-utils'

// Helper type to match chart-utils expectation
interface UtilsKLineData {
    timestamp: number
    open: number
    high: number
    low: number
    close: number
    volume: number
    [key: string]: any
}

export function registerCustomIndicators() {
    // 1. Vegas Ribbon
    registerIndicator({
        name: 'VegasRibbon',
        shortName: 'Vegas',
        calc: (dataList: KLineData[]) => {
            return calculateVegasRibbon(dataList as unknown as UtilsKLineData[])
        },
        series: 'price' as any, // Cast to avoid strict type check issues
        figures: [
            { key: 'ema144', title: 'EMA144: ', type: 'line' },
            { key: 'ema169', title: 'EMA169: ', type: 'line' }
        ],
        styles: {
            lines: [
                { style: 'solid', color: '#00B8D4', size: 1 } as any, // Cyan
                { style: 'solid', color: '#E040FB', size: 1 } as any  // Purple
            ]
        }
    })

    // 2. Pivot Points
    registerIndicator({
        name: 'Pivots',
        shortName: 'Pivots',
        calc: (dataList: KLineData[]) => {
            const utilsData = dataList as unknown as UtilsKLineData[]
            return utilsData.map((kline, i) => {
                const prev = utilsData[i - 1] || kline
                return calculatePivotPoints(prev.high, prev.low, prev.close)
            })
        },
        series: 'price' as any,
        figures: [
            { key: 'pp', title: 'PP: ', type: 'line' },
            { key: 'r1', title: 'R1: ', type: 'line' },
            { key: 's1', title: 'S1: ', type: 'line' }
        ],
        styles: {
            lines: [
                { style: 'dash', color: '#FFFFFF', size: 1 } as any,
                { style: 'dash', color: '#EF5350', size: 1 } as any,
                { style: 'dash', color: '#66BB6A', size: 1 } as any
            ]
        }
    })

    // 3. Order Blocks
    registerIndicator({
        name: 'OrderBlocks',
        shortName: 'OB',
        calc: (dataList: KLineData[]) => {
            const utilsData = dataList as unknown as UtilsKLineData[]
            const blocks = calculateOrderBlocks(utilsData)
            const result = new Array(dataList.length).fill(null)

            blocks.forEach(block => {
                const index = dataList.findIndex(d => d.timestamp === block.timestamp)
                if (index !== -1) {
                    result[index] = block
                }
            })
            return result
        },
        series: 'price' as any,
        draw: ({ ctx, barSpace, visibleRange, indicator, xAxis, yAxis }) => {
            const { result } = indicator
            const dataList = result

            for (let i = 0; i < dataList.length; i++) {
                const block = dataList[i]
                if (!block) continue

                const x1 = xAxis.convertToPixel(i)
                const xEnd = xAxis.convertToPixel(Math.min(i + 50, dataList.length - 1))

                const y1 = yAxis.convertToPixel(block.high)
                const y2 = yAxis.convertToPixel(block.low)

                const color = block.type === 'bullish' ? 'rgba(8, 153, 129, 0.25)' : 'rgba(242, 54, 69, 0.25)'
                const borderColor = block.type === 'bullish' ? '#089981' : '#F23645'

                ctx.fillStyle = color
                ctx.strokeStyle = borderColor
                ctx.lineWidth = 1

                ctx.beginPath()
                ctx.rect(x1, y1, xEnd - x1, y2 - y1)
                ctx.fill()
                ctx.stroke()
            }
            return false
        }
    })

    // 4. Fair Value Gaps (FVG)
    registerIndicator({
        name: 'FVG',
        shortName: 'FVG',
        calc: (dataList: KLineData[]) => {
            const utilsData = dataList as unknown as UtilsKLineData[]
            const gaps = calculateFVG(utilsData)
            const result = new Array(dataList.length).fill(null)

            gaps.forEach(gap => {
                const index = dataList.findIndex(d => d.timestamp === gap.timestamp)
                if (index !== -1) {
                    result[index] = gap
                }
            })
            return result
        },
        series: 'price' as any,
        draw: ({ ctx, barSpace, visibleRange, indicator, xAxis, yAxis }) => {
            const { result } = indicator
            const dataList = result

            for (let i = 0; i < dataList.length; i++) {
                const gap = dataList[i]
                if (!gap) continue

                const x1 = xAxis.convertToPixel(i)
                const x2 = xAxis.convertToPixel(Math.min(i + 20, dataList.length - 1))

                const y1 = yAxis.convertToPixel(gap.gapHigh)
                const y2 = yAxis.convertToPixel(gap.gapLow)

                const color = gap.type === 'bullish' ? 'rgba(8, 153, 129, 0.15)' : 'rgba(242, 54, 69, 0.15)'

                ctx.fillStyle = color
                ctx.fillRect(x1, y1, x2 - x1, y2 - y1)
            }
            return false
        }
    })
}
