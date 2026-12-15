from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from pydantic import BaseModel
from typing import Dict, Set

app = FastAPI(title="Nexa Realtime API", version="1.0.0")


class RoomManager:
    def __init__(self) -> None:
        self.rooms: Dict[str, Set[WebSocket]] = {}

    async def connect(self, room: str, ws: WebSocket) -> None:
        await ws.accept()
        self.rooms.setdefault(room, set()).add(ws)

    def disconnect(self, room: str, ws: WebSocket) -> None:
        if room in self.rooms:
            self.rooms[room].discard(ws)

    async def broadcast(self, room: str, message: str) -> None:
        for ws in list(self.rooms.get(room, set())):
            await ws.send_text(message)


manager = RoomManager()


class HealthResponse(BaseModel):
    status: str
    active_rooms: int


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok", active_rooms=len(manager.rooms))


@app.websocket("/ws/{room}")
async def websocket_endpoint(ws: WebSocket, room: str) -> None:
    await manager.connect(room, ws)
    try:
        while True:
            data = await ws.receive_text()
            await manager.broadcast(room, data)
    except WebSocketDisconnect:
        manager.disconnect(room, ws)
