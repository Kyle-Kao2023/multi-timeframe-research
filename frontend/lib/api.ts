import { useState, useEffect } from 'react';

const API_BASE = 'http://localhost:8000';

export interface SystemStatus {
    status: string;
    active_symbol: string;
    balance: number;
    equity: number;
    position_size: number;
}

export interface TradeRequest {
    symbol: string;
    action: "BUY" | "SELL";
    quantity: number;
}

export const useSystemStatus = () => {
    const [status, setStatus] = useState<SystemStatus | null>(null);
    const [isConnected, setIsConnected] = useState(false);
    const [lastUpdated, setLastUpdated] = useState<Date>(new Date());

    useEffect(() => {
        const fetchStatus = async () => {
            try {
                const res = await fetch(`${API_BASE}/status`);
                if (res.ok) {
                    const data = await res.json();
                    setStatus(data);
                    setIsConnected(true);
                    setLastUpdated(new Date());
                } else {
                    setIsConnected(false);
                }
            } catch (e) {
                console.error("Failed to fetch status", e);
                setIsConnected(false);
            }
        };

        fetchStatus();
        const interval = setInterval(fetchStatus, 1000); // Poll every second
        return () => clearInterval(interval);
    }, []);

    return { status, isConnected, lastUpdated };
};

export const executeTrade = async (req: TradeRequest) => {
    const payload = {
        ...req,
        action: req.action === "BUY" ? 1 : 2
    };
    const res = await fetch(`${API_BASE}/trade`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
    });
    return res.json();
};
