
# ==========================================
# KRIKBUZZ LIVE - MATCH MANAGEMENT
# ==========================================
import requests
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session

from app.cricket_service import get_live_matches
from app.database import get_db
from app.models import Match, User

from app.schemas import (
    MatchCreate,
    MatchUpdate,
    MatchResponse
)

from app.auth import (
    get_current_user,
    get_admin_user
)


# ==========================================
# ROUTER CONFIGURATION
# ==========================================

router = APIRouter(
    prefix="/api/matches",
    tags=["Match Management"]
)


# ==========================================
# 1. CREATE NEW MATCH (ADMIN ONLY)
# ==========================================

@router.post(
    "/",
    response_model=MatchResponse,
    status_code=status.HTTP_201_CREATED
)
def create_match(
    match_data: MatchCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):

    team_a = match_data.team_a.strip()
    team_b = match_data.team_b.strip()

    if not team_a or not team_b:
        raise HTTPException(
            status_code=400,
            detail="Team names cannot be empty"
        )

    if team_a.lower() == team_b.lower():
        raise HTTPException(
            status_code=400,
            detail="Both teams cannot be the same"
        )

    new_match = Match(
        team_a=team_a,
        team_b=team_b,
        status="scheduled",
        current_innings=1,
        current_over=0,
        current_ball=0,
        runs=0,
        wickets=0,
        last_seq=0
    )

    db.add(new_match)
    db.commit()
    db.refresh(new_match)

    return new_match


# ==========================================
# 2. GET REAL LIVE CRICKET MATCHES
# ==========================================

@router.get("/live")
def get_real_live_matches():

    try:

        matches = get_live_matches()

        result = []

        for match in matches:

            teams = match.get("teams") or []
            scores = match.get("score") or []

            if len(teams) < 2:
                continue

            # Get latest available innings score
            latest_score = scores[-1] if scores else {}

            result.append({

                "id": match.get("id"),

                "name": match.get("name"),

                "team_a": teams[0],

                "team_b": teams[1],

                "status": "live",

                "match_status": match.get("status", ""),

                "runs": latest_score.get("r", 0),

                "wickets": latest_score.get("w", 0),

                "overs": latest_score.get("o", 0),

                "score": scores,

                "match_type": match.get("matchType"),

                "venue": match.get("venue"),

                "date": match.get("date")

            })

        return {
            "success": True,
            "total": len(result),
            "matches": result
        }

    except requests.exceptions.RequestException as error:

        raise HTTPException(
            status_code=502,
            detail=f"Cricket API connection error: {str(error)}"
        )

    except Exception as error:

        raise HTTPException(
            status_code=502,
            detail=f"Unable to fetch live matches: {str(error)}"
        )

# ==========================================
# GET REAL LIVE MATCHES FROM CRICKET API
# ==========================================

@router.get("/live")
def live_matches():

    try:

        matches = get_live_matches()

        return {
            "success": True,
            "source": "CricketData API",
            "total": len(matches),
            "matches": matches
        }

    except Exception as e:

        raise HTTPException(
            status_code=502,
            detail=f"Live cricket API error: {str(e)}"
        )
# ==========================================
# 3. GET ALL DATABASE MATCHES
# ==========================================

@router.get(
    "/",
    response_model=list[MatchResponse]
)
def get_all_matches(
    db: Session = Depends(get_db)
):

    matches = db.query(Match).order_by(
        Match.id.desc()
    ).all()

    return matches


# ==========================================
# 4. GET MATCH BY ID
# ==========================================

@router.get(
    "/{match_id}",
    response_model=MatchResponse
)
def get_match(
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

    return match


# ==========================================
# 5. UPDATE MATCH (ADMIN ONLY)
# ==========================================

@router.put(
    "/{match_id}",
    response_model=MatchResponse
)
def update_match(
    match_id: int,
    match_data: MatchUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if match is None:

        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    update_data = match_data.model_dump(
        exclude_unset=True
    )

    if "team_a" in update_data:
        update_data["team_a"] = update_data["team_a"].strip()

    if "team_b" in update_data:
        update_data["team_b"] = update_data["team_b"].strip()

    new_team_a = update_data.get(
        "team_a", match.team_a
    )

    new_team_b = update_data.get(
        "team_b", match.team_b
    )

    if not new_team_a or not new_team_b:

        raise HTTPException(
            status_code=400,
            detail="Team names cannot be empty"
        )

    if new_team_a.lower() == new_team_b.lower():

        raise HTTPException(
            status_code=400,
            detail="Both teams cannot be the same"
        )

    if "status" in update_data:

        allowed_statuses = [
            "scheduled",
            "live",
            "completed",
            "abandoned"
        ]

        if update_data["status"] not in allowed_statuses:

            raise HTTPException(
                status_code=400,
                detail="Invalid match status"
            )

    for key, value in update_data.items():

        setattr(match, key, value)

    db.commit()
    db.refresh(match)

    return match


# ==========================================
# 6. DELETE MATCH (ADMIN ONLY)
# ==========================================

@router.delete("/{match_id}")
def delete_match(
    match_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if match is None:

        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    db.delete(match)
    db.commit()

    return {
        "message": "Match deleted successfully",
        "match_id": match_id
    }


# ==========================================
# END OF MATCH MANAGEMENT
# ==========================================
