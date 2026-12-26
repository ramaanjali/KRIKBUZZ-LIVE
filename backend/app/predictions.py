# ==========================================
# KRIKBUZZ LIVE - PREDICTIONS MODULE
# ==========================================

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import Prediction, Match, User, Ball
from .database import get_db
from .models import Prediction, Match, User
from .schemas import PredictionCreate
from .auth import get_current_user, get_admin_user


router = APIRouter(
    prefix="/api/predictions",
    tags=["Predictions"]
)


# ==========================================
# 1. SUBMIT PREDICTION
# ==========================================

@router.post("/", status_code=status.HTTP_201_CREATED)
def submit_prediction(
    data: PredictionCreate,
    match_id: int,
    over_number: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if not match:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    if match.status != "live":
        raise HTTPException(
            status_code=400,
            detail="Predictions are allowed only for live matches"
        )

    if over_number < 1:
        raise HTTPException(
            status_code=400,
            detail="Invalid over number"
        )

    existing = db.query(Prediction).filter(
        Prediction.user_id == current_user.id,
        Prediction.match_id == match_id,
        Prediction.over_number == over_number
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Prediction already submitted for this over"
        )

    prediction = Prediction(
        user_id=current_user.id,
        match_id=match_id,
        over_number=over_number,
        bucket=data.bucket,
        points=0,
        is_correct=False
    )

    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    return {
        "message": "Prediction submitted successfully",
        "prediction": {
            "id": prediction.id,
            "match_id": prediction.match_id,
            "over_number": prediction.over_number,
            "bucket": prediction.bucket,
            "points": prediction.points
        }
    }


# ==========================================
# 2. GET MY PREDICTIONS
# ==========================================

@router.get("/my")
def get_my_predictions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    predictions = db.query(Prediction).filter(
        Prediction.user_id == current_user.id
    ).order_by(
        Prediction.created_at.desc()
    ).all()

    return {
        "total": len(predictions),
        "predictions": predictions
    }


# ==========================================
# 3. GET MATCH PREDICTIONS
# ==========================================

@router.get("/match/{match_id}")
def get_match_predictions(
    match_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if not match:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    predictions = db.query(Prediction).filter(
        Prediction.match_id == match_id
    ).all()

    return {
        "match_id": match_id,
        "total_predictions": len(predictions),
        "predictions": predictions
    }


# ==========================================
# 4. GET PREDICTION DETAILS
# ==========================================

@router.get("/{prediction_id}")
def get_prediction_details(
    prediction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    prediction = db.query(Prediction).filter(
        Prediction.id == prediction_id,
        Prediction.user_id == current_user.id
    ).first()

    if not prediction:
        raise HTTPException(
            status_code=404,
            detail="Prediction not found"
        )

    return prediction


# ==========================================
# 5. CALCULATE PREDICTION RESULT
# ADMIN ONLY
# ==========================================

@router.post("/calculate/{match_id}/{over_number}")
def calculate_prediction_points(
    match_id: int,
    over_number: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if not match:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    if match.status != "completed" and match.current_over <= over_number:
        raise HTTPException(
            status_code=400,
            detail="Over must be completed before calculating points"
        )

    balls = db.query(
        func.sum(Ball.total_runs)
    ).filter(
        Ball.match_id == match_id,
        Ball.innings == match.current_innings,
        Ball.over_number == over_number
    ).scalar() or 0

    if balls <= 5:
        actual_bucket = "0-5"
    elif balls <= 10:
        actual_bucket = "6-10"
    else:
        actual_bucket = "11+"

    predictions = db.query(Prediction).filter(
        Prediction.match_id == match_id,
        Prediction.over_number == over_number
    ).all()

    correct_count = 0

    for prediction in predictions:

        prediction.is_correct = (
            prediction.bucket == actual_bucket
        )

        prediction.points = (
            10 if prediction.is_correct else 0
        )

        if prediction.is_correct:
            correct_count += 1

    db.commit()

    return {
        "message": "Prediction results calculated",
        "match_id": match_id,
        "over_number": over_number,
        "actual_bucket": actual_bucket,
        "total_predictions": len(predictions),
        "correct_predictions": correct_count
    }


# ==========================================
# 6. PREDICTION HISTORY
# ==========================================

@router.get("/history")
def prediction_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    predictions = db.query(Prediction).filter(
        Prediction.user_id == current_user.id
    ).order_by(
        Prediction.created_at.desc()
    ).all()

    total = len(predictions)

    correct = sum(
        1 for p in predictions if p.is_correct
    )

    accuracy = (
        round((correct / total) * 100, 2)
        if total else 0
    )

    return {
        "total_predictions": total,
        "correct_predictions": correct,
        "accuracy_percentage": accuracy,
        "history": predictions
    }