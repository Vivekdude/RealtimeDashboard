# Real-time Analytics Dashboard

A live analytics dashboard built with **FastAPI** and **React**. Features WebSocket-powered real-time updates, beautiful charts, and comprehensive metrics.

## Features

- ⚡ **Real-time Updates** - WebSocket-powered live data streaming
- 📊 **Interactive Charts** - Line, bar, pie, and area charts
- 🌍 **Geographic Data** - User distribution by country
- 🔔 **Live Alerts** - System notifications and warnings
- 📱 **Responsive Design** - Works on all devices
- 🎨 **Dark Mode** - Easy on the eyes

## Metrics Tracked

- **System**: CPU, Memory, Disk, Network
- **Sales**: Revenue, Orders, Conversion Rate
- **Traffic**: Page Views, Sessions, Bounce Rate
- **Geographic**: Users and Revenue by Country

## Tech Stack

### Backend
- **FastAPI** - Async Python framework
- **WebSockets** - Real-time communication
- **Pydantic** - Data validation

### Frontend
- **React 18** - UI library
- **Recharts** - Chart components
- **Tailwind CSS** - Styling
- **TypeScript** - Type safety

## API Endpoints

### REST
- `GET /api/dashboard/metrics` - System metrics
- `GET /api/dashboard/sales` - Sales data
- `GET /api/dashboard/traffic` - Traffic stats
- `GET /api/dashboard/geographic` - Geographic data
- `GET /api/dashboard/alerts` - System alerts
- `GET /api/dashboard/summary` - All data combined

### WebSocket
- `WS /api/dashboard/ws` - Real-time updates (2s interval)

## Getting Started

**Backend:**
```bash
cd backend
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## Author

**Vivek Shukla** - Full Stack Developer
