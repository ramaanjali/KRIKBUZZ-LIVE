
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):

    email: EmailStr

    password: str


class UserResponse(BaseModel):

    id: int

    name: str

    email: EmailStr

    role: str

    is_active: bool

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):

    access_token: str

    token_type: str

    user: UserResponse


class MatchCreate(BaseModel):

    team_a: str

    team_b: str


class PredictionCreate(BaseModel):

    bucket: str = Field(pattern=r"^(0-5|6-10|11\+)$")


class ChatCreate(BaseModel):

    text: str = Field(min_length=1, max_length=500)


class AskMatchRequest(BaseModel):

    question: str = Field(min_length=2, max_length=500)


class BallResponse(BaseModel):

    seq: int

    innings: int

    over_number: int

    ball_number: int

    runs: int

    extras: int

    total_runs: int

    is_wicket: bool

    commentary: Optional[str] = None

    class Config:
        from_attributes = True


# ==============================
# MATCH MANAGEMENT SCHEMAS
# ==============================

class MatchUpdate(BaseModel):

    team_a: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    team_b: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    status: Optional[str] = None


class MatchResponse(BaseModel):

    id: int

    team_a: str

    team_b: str

    status: str

    current_innings: int

    current_over: int

    current_ball: int

    runs: int

    wickets: int

    target: Optional[int] = None

    batting_team: Optional[str] = None

    bowling_team: Optional[str] = None

    created_at: datetime

    class Config:
        from_attributes = True


# ==========================================
# MATCH UPDATE SCHEMA
# ==========================================

class MatchUpdate(BaseModel):

    team_a: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    team_b: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    status: Optional[str] = None


# ==========================================
# MATCH RESPONSE SCHEMA
# ==========================================

class MatchResponse(BaseModel):

    id: int

    team_a: str

    team_b: str

    status: str

    current_innings: int

    current_over: int

    current_ball: int

    runs: int

    wickets: int

    target: Optional[int] = None

    batting_team: Optional[str] = None

    bowling_team: Optional[str] = None

    created_at: datetime

    class Config:
        from_attributes = True




class BallCreate(BaseModel):
    runs: int = Field(default=0, ge=0, le=6)
    extras: int = Field(default=0, ge=0)
    extra_type: Optional[str] = None
    is_wicket: bool = False
    wicket_type: Optional[str] = None
    batsman: Optional[str] = None
    bowler: Optional[str] = None
    commentary: Optional[str] = None