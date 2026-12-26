from fastapi import APIRouter

router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"]
)


@router.get("/")
def chat_home():
    return {
        "message": "Krikbuzz Chat API is working!"
    }