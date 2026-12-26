from sqlalchemy.orm import Session
from fastapi import HTTPException

from .models import Match, Ball


def add_ball(
    db: Session,
    match_id: int,
    runs: int = 0,
    extras: int = 0,
    is_wicket: bool = False,
    wicket_type: str = None,
    batsman: str = None,
    bowler: str = None,
    commentary: str = None
):
    # Find match
    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if not match:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    if match.status == "completed":
        raise HTTPException(
            status_code=400,
            detail="Match is already completed"
        )

    if runs < 0 or extras < 0:
        raise HTTPException(
            status_code=400,
            detail="Runs and extras cannot be negative"
        )

    # Calculate legal delivery
    is_extra_delivery = extras > 0

    if is_extra_delivery:
        legal_ball = False
    else:
        legal_ball = True

    # Ball sequence
    match.last_seq += 1

    ball_number = match.current_ball + 1

    total_runs = runs + extras

    # Save ball
    ball = Ball(
        match_id=match.id,
        seq=match.last_seq,
        innings=match.current_innings,
        over_number=match.current_over,
        ball_number=ball_number,
        runs=runs,
        extras=extras,
        total_runs=total_runs,
        is_wicket=is_wicket,
        wicket_type=wicket_type,
        batsman=batsman,
        bowler=bowler,
        commentary=commentary
    )

    db.add(ball)

    # Update match score
    match.runs += total_runs

    if is_wicket:
        match.wickets += 1

    # Update legal balls
    if legal_ball:
        match.current_ball += 1

    # Complete over after 6 legal balls
    over_completed = False

    if match.current_ball == 6:
        match.current_over += 1
        match.current_ball = 0
        over_completed = True

    db.commit()
    db.refresh(ball)
    db.refresh(match)

    return {
        "message": "Ball recorded successfully",
        "match_id": match.id,
        "team_a": match.team_a,
        "team_b": match.team_b,
        "runs": match.runs,
        "wickets": match.wickets,
        "current_over": match.current_over,
        "current_ball": match.current_ball,
        "over_completed": over_completed,
        "ball": {
            "sequence": ball.seq,
            "runs": ball.runs,
            "extras": ball.extras,
            "total_runs": ball.total_runs,
            "is_wicket": ball.is_wicket
        }
    }


def get_match_score(db: Session, match_id: int):

    match = db.query(Match).filter(
        Match.id == match_id
    ).first()

    if not match:
        raise HTTPException(
            status_code=404,
            detail="Match not found"
        )

    return {
        "match_id": match.id,
        "team_a": match.team_a,
        "team_b": match.team_b,
        "status": match.status,
        "innings": match.current_innings,
        "runs": match.runs,
        "wickets": match.wickets,
        "overs": f"{match.current_over}.{match.current_ball}",
        "target": match.target
    }


def get_over_runs(db: Session, match_id: int, over_number: int):

    balls = db.query(Ball).filter(
        Ball.match_id == match_id,
        Ball.innings == 1,
        Ball.over_number == over_number
    ).all()

    if not balls:
        raise HTTPException(
            status_code=404,
            detail="No balls found for this over"
        )

    if not any(ball.ball_number == 6 for ball in balls):
        raise HTTPException(
            status_code=400,
            detail="Over is not completed"
        )

    total_runs = sum(
        ball.total_runs for ball in balls
    )

    return {
        "match_id": match_id,
        "over_number": over_number,
        "total_runs": total_runs,
        "total_balls": len(balls),
        "completed": True
    }