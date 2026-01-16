from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import List
import asyncio
import json
from app.services.data_generator import (
    generate_random_metrics,
    generate_sales_data,
    generate_traffic_data,
    generate_time_series,
    generate_geographic_data,
    generate_alerts,
)

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except:
                pass


manager = ConnectionManager()


@router.get("/metrics")
async def get_metrics():
    """Get current system metrics."""
    return generate_random_metrics()


@router.get("/sales")
async def get_sales():
    """Get current sales metrics."""
    return generate_sales_data()


@router.get("/traffic")
async def get_traffic():
    """Get current traffic metrics."""
    return generate_traffic_data()


@router.get("/time-series")
async def get_time_series(hours: int = 24):
    """Get time series data for charts."""
    return generate_time_series(hours)


@router.get("/geographic")
async def get_geographic():
    """Get geographic distribution data."""
    return generate_geographic_data()


@router.get("/alerts")
async def get_alerts():
    """Get current system alerts."""
    return generate_alerts()


@router.get("/summary")
async def get_summary():
    """Get all dashboard data at once."""
    return {
        "metrics": generate_random_metrics(),
        "sales": generate_sales_data(),
        "traffic": generate_traffic_data(),
        "geographic": generate_geographic_data(),
        "alerts": generate_alerts(),
    }


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates."""
    await manager.connect(websocket)
    try:
        while True:
            data = {
                "type": "update",
                "metrics": generate_random_metrics(),
                "sales": generate_sales_data(),
                "alerts": generate_alerts(),
            }
            await websocket.send_text(json.dumps(data))
            await asyncio.sleep(2)
    except WebSocketDisconnect:
        manager.disconnect(websocket)
