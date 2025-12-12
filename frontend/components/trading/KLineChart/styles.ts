export const tradingViewStyles = {
    grid: {
        show: true,
        horizontal: {
            show: true,
            size: 1,
            color: '#1E222D',        // Very subtle grid lines
            style: 'solid' as const,
            dashValue: [2, 2]
        },
        vertical: {
            show: true,
            size: 1,
            color: '#1E222D',
            style: 'solid' as const,
            dashValue: [2, 2]
        }
    },

    candle: {
        type: 'candle_solid' as const,      // Solid candles
        bar: {
            upColor: '#089981',      // TradingView Green
            downColor: '#F23645',    // TradingView Red
            upBorderColor: '#089981',
            downBorderColor: '#F23645',
            upWickColor: '#089981',
            downWickColor: '#F23645',
            noChangeColor: '#787B86'
        }
    },

    technicalIndicator: {
        margin: {
            top: 0.2,
            bottom: 0.1
        },
        bar: {
            upColor: '#089981',
            downColor: '#F23645',
            noChangeColor: '#787B86'
        },
        line: {
            size: 1,
            colors: ['#FF9800', '#F23645', '#2962FF', '#089981', '#E91E63']
        }
    },

    xAxis: {
        show: true,
        height: 26,
        axisLine: {
            show: true,
            color: '#2A2E39',
            size: 1
        },
        tickText: {
            show: true,
            color: '#787B86',
            size: 11,
            family: '-apple-system, BlinkMacSystemFont, "Trebuchet MS", Roboto, Ubuntu, sans-serif',
            weight: 'normal',
            paddingTop: 4,
            paddingBottom: 4
        },
        tickLine: {
            show: true,
            size: 1,
            length: 3,
            color: '#2A2E39'
        }
    },

    yAxis: {
        show: true,
        width: 58,
        type: 'normal' as const,
        position: 'right' as const,
        inside: false,
        reverse: false,
        axisLine: {
            show: true,
            color: '#2A2E39',
            size: 1
        },
        tickText: {
            show: true,
            color: '#787B86',
            size: 11,
            family: '-apple-system, BlinkMacSystemFont, "Trebuchet MS", Roboto, Ubuntu, sans-serif',
            weight: 'normal',
            paddingLeft: 4,
            paddingRight: 4
        },
        tickLine: {
            show: true,
            size: 1,
            length: 3,
            color: '#2A2E39'
        }
    },

    crosshair: {
        show: true,
        horizontal: {
            show: true,
            line: {
                show: true,
                style: 'dash' as const,
                dashValue: [4, 2],
                size: 1,
                color: '#787B86'
            },
            text: {
                show: true,
                color: '#FFFFFF',
                size: 11,
                family: '-apple-system, BlinkMacSystemFont, "Trebuchet MS", Roboto, Ubuntu, sans-serif',
                weight: 'bold',
                paddingLeft: 4,
                paddingRight: 4,
                paddingTop: 2,
                paddingBottom: 2,
                backgroundColor: '#2962FF', // Blue background for price label
                borderRadius: 2
            }
        },
        vertical: {
            show: true,
            line: {
                show: true,
                style: 'dash' as const,
                dashValue: [4, 2],
                size: 1,
                color: '#787B86'
            },
            text: {
                show: true,
                color: '#FFFFFF',
                size: 11,
                family: '-apple-system, BlinkMacSystemFont, "Trebuchet MS", Roboto, Ubuntu, sans-serif',
                weight: 'bold',
                paddingLeft: 4,
                paddingRight: 4,
                paddingTop: 2,
                paddingBottom: 2,
                backgroundColor: '#2962FF', // Blue background for time label
                borderRadius: 2
            }
        }
    },

    overlay: {
        point: {
            color: '#2962FF',
            borderColor: '#2962FF',
            borderSize: 1,
            radius: 4,
            activeColor: '#2962FF',
            activeBorderColor: '#2962FF',
            activeBorderSize: 1,
            activeRadius: 6
        },
        line: {
            style: 'solid' as const,
            color: '#2962FF',
            size: 1,
            dashValue: [2, 2]
        },
        rect: {
            style: 'fill' as const,
            color: 'rgba(41, 98, 255, 0.25)',
            borderColor: '#2962FF',
            borderSize: 1,
            borderRadius: 0,
            borderDashValue: [2, 2]
        },
        polygon: {
            style: 'fill' as const,
            color: 'rgba(41, 98, 255, 0.25)',
            borderColor: '#2962FF',
            borderSize: 1,
            borderDashValue: [2, 2]
        },
        circle: {
            style: 'fill' as const,
            color: 'rgba(41, 98, 255, 0.25)',
            borderColor: '#2962FF',
            borderSize: 1,
            borderDashValue: [2, 2]
        },
        arc: {
            style: 'solid' as const,
            color: '#2962FF',
            size: 1,
            dashValue: [2, 2]
        },
        text: {
            style: 'fill' as const,
            color: '#D1D4DC',
            size: 12,
            family: '-apple-system, BlinkMacSystemFont, "Trebuchet MS", Roboto, Ubuntu, sans-serif',
            weight: 'normal',
            offset: [0, 0]
        }
    }
}
