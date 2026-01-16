import random
from datetime import datetime, timedelta
from typing import Dict, List, Any


def generate_random_metrics() -> Dict[str, Any]:
    """Generate random metrics data for the dashboard."""
    return {
        "timestamp": datetime.now().isoformat(),
        "cpu_usage": round(random.uniform(20, 95), 1),
        "memory_usage": round(random.uniform(30, 85), 1),
        "disk_usage": round(random.uniform(40, 90), 1),
        "network_in": round(random.uniform(10, 500), 2),
        "network_out": round(random.uniform(5, 300), 2),
        "active_users": random.randint(100, 5000),
        "requests_per_second": random.randint(50, 2000),
        "response_time_ms": round(random.uniform(10, 500), 1),
        "error_rate": round(random.uniform(0, 5), 2),
    }


def generate_sales_data() -> Dict[str, Any]:
    """Generate random sales metrics."""
    return {
        "timestamp": datetime.now().isoformat(),
        "total_revenue": round(random.uniform(10000, 100000), 2),
        "orders_today": random.randint(50, 500),
        "average_order_value": round(random.uniform(50, 200), 2),
        "conversion_rate": round(random.uniform(1, 8), 2),
        "cart_abandonment": round(random.uniform(40, 80), 1),
    }


def generate_traffic_data() -> Dict[str, Any]:
    """Generate random traffic metrics."""
    sources = ["organic", "direct", "referral", "social", "paid"]
    return {
        "timestamp": datetime.now().isoformat(),
        "page_views": random.randint(1000, 50000),
        "unique_visitors": random.randint(500, 20000),
        "bounce_rate": round(random.uniform(30, 70), 1),
        "session_duration": random.randint(60, 600),
        "traffic_sources": {source: random.randint(10, 40) for source in sources},
    }


def generate_time_series(hours: int = 24) -> List[Dict[str, Any]]:
    """Generate time series data for charts."""
    data = []
    now = datetime.now()
    for i in range(hours):
        timestamp = now - timedelta(hours=hours - i - 1)
        data.append({
            "timestamp": timestamp.isoformat(),
            "value": round(random.uniform(100, 1000), 2),
            "secondary_value": round(random.uniform(50, 500), 2),
        })
    return data


def generate_geographic_data() -> List[Dict[str, Any]]:
    """Generate geographic distribution data."""
    countries = [
        ("United States", "US"),
        ("United Kingdom", "GB"),
        ("Germany", "DE"),
        ("France", "FR"),
        ("India", "IN"),
        ("Japan", "JP"),
        ("Brazil", "BR"),
        ("Canada", "CA"),
    ]
    return [
        {
            "country": name,
            "code": code,
            "users": random.randint(100, 10000),
            "revenue": round(random.uniform(1000, 50000), 2),
        }
        for name, code in countries
    ]


def generate_alerts() -> List[Dict[str, Any]]:
    """Generate random system alerts."""
    alert_types = ["warning", "error", "info", "success"]
    messages = [
        ("High CPU usage detected", "warning"),
        ("Database backup completed", "success"),
        ("API rate limit approaching", "warning"),
        ("New user milestone reached", "info"),
        ("Payment gateway timeout", "error"),
        ("SSL certificate expiring soon", "warning"),
    ]

    selected = random.sample(messages, k=random.randint(1, 4))
    return [
        {
            "id": i,
            "message": msg,
            "type": alert_type,
            "timestamp": datetime.now().isoformat(),
        }
        for i, (msg, alert_type) in enumerate(selected)
    ]
