# ==========================================
# KRIKBUZZ LIVE - PLAYER STATISTICS
# ==========================================

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Match

router = APIRouter(
    prefix="/api/player-stats",
    tags=["Player Statistics"]
)


# ==========================================
# GET PLAYER STATISTICS
# ==========================================

@router.get("/{player_name}")
def get_player_stats(
    player_name: str,
    db: Session = Depends(get_db)
):

    # Placeholder until ball-by-ball player records
    # are added to the database.

    return {
        "player": player_name,
        "runs": 0,
        "balls_faced": 0,
        "wickets": 0,
        "overs_bowled": 0,
        "strike_rate": 0,
        "economy_rate": 0,
        "message": "Player statistics module is ready. "
                   "Connect player performance records to enable live statistics."
    }


# ==========================================
# END PLAYER STATISTICS
# ==========================================