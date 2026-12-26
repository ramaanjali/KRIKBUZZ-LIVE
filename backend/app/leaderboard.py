from fastapi import APIRouter

router = APIRouter(
    prefix="/api/leaderboard",
    tags=["Leaderboard"]
)


@router.get("/")
def get_leaderboard():
    return {
        "message": "Krikbuzz Leaderboard API is working!",
        "leaderboard": []
    }