# Nexa Realtime API

High-performance async **FastAPI** + **WebSocket** service for real-time event streaming, room-based pub/sub, and health telemetry.

## Features
- Async WebSocket connection manager with room broadcasting
- Pydantic v2 request/response validation
- Structured JSON logging & `/health` readiness probe
- Production-ready `Dockerfile`

## Quick Start
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
