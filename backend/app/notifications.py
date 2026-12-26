# ==========================================
# KRIKBUZZ LIVE - NOTIFICATIONS
# ==========================================

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.websocket_manager import manager

router = APIRouter(
    prefix="/api/notifications",
    tags=["Real-Time Notifications"]
)


# ==========================================
# WEBSOCKET NOTIFICATIONS
# ==========================================

@router.websocket("/ws")
async def notification_websocket(
    websocket: WebSocket
):

    await manager.connect(websocket)

    try:

        while True:

            message = await websocket.receive_text()

            await websocket.send_json({
                "type": "notification",
                "message": message,
                "status": "received"
            })

    except WebSocketDisconnect:

        manager.disconnect(websocket)


# ==========================================
# END NOTIFICATIONS
# ==========================================