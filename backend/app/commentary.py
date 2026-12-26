# ==========================================
# KRIKBUZZ LIVE - BALL BY BALL COMMENTARY
# ==========================================

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Match

router = APIRouter(
    prefix="/api/commentary",
    tags=["Ball By Ball Commentary"]
)


# ==========================================
# GET MATCH COMMENTARY
# ==========================================

@router.get("/{match_id}")
def get_commentary(
    match_id: int,
    db: Session = Depends(get_db)
):

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if match is None:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    return {
        "match_id": match.id,
        "team_a": match.team_a,
        "team_b": match.team_b,
        "innings": match.current_innings,
        "commentary": [],
        "message": "Commentary records will appear after ball-by-ball scoring is integrated."
    }


# ==========================================
# END COMMENTARY
# ==========================================