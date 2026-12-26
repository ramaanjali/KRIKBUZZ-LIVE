
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    Text,
    Float
)

from sqlalchemy.orm import relationship

from .database import Base


def current_time():
    return datetime.now(timezone.utc)


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    hashed_password = Column(String(255), nullable=False)

    role = Column(String(20), default="fan", nullable=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime(timezone=True), default=current_time)

    predictions = relationship(
        "Prediction",
        back_populates="user"
    )


class Match(Base):

    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)

    team_a = Column(String(100), nullable=False)

    team_b = Column(String(100), nullable=False)

    status = Column(String(30), default="scheduled")

    current_innings = Column(Integer, default=1)

    current_over = Column(Integer, default=0)

    current_ball = Column(Integer, default=0)

    runs = Column(Integer, default=0)

    wickets = Column(Integer, default=0)

    target = Column(Integer, nullable=True)

    batting_team = Column(String(100), nullable=True)

    bowling_team = Column(String(100), nullable=True)

    last_seq = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), default=current_time)

    balls = relationship(
        "Ball",
        back_populates="match",
        cascade="all, delete-orphan"
    )


class Ball(Base):

    __tablename__ = "balls"

    id = Column(Integer, primary_key=True, index=True)

    match_id = Column(
        Integer,
        ForeignKey("matches.id"),
        nullable=False,
        index=True
    )

    seq = Column(Integer, nullable=False)

    innings = Column(Integer, nullable=False)

    over_number = Column(Integer, nullable=False)

    ball_number = Column(Integer, nullable=False)

    runs = Column(Integer, default=0)

    extras = Column(Integer, default=0)

    total_runs = Column(Integer, default=0)

    is_wicket = Column(Boolean, default=False)

    wicket_type = Column(String(50), nullable=True)

    batsman = Column(String(100), nullable=True)

    bowler = Column(String(100), nullable=True)

    commentary = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), default=current_time)

    match = relationship(
        "Match",
        back_populates="balls"
    )

    __table_args__ = (
        UniqueConstraint(
            "match_id",
            "seq",
            name="unique_match_sequence"
        ),
    )


class Prediction(Base):

    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    match_id = Column(
        Integer,
        ForeignKey("matches.id"),
        nullable=False
    )

    over_number = Column(Integer, nullable=False)

    bucket = Column(String(10), nullable=False)

    points = Column(Integer, default=0)

    is_correct = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), default=current_time)

    user = relationship(
        "User",
        back_populates="predictions"
    )

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "match_id",
            "over_number",
            name="one_prediction_per_user_per_over"
        ),
    )


class ChatMessage(Base):

    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)

    match_id = Column(
        Integer,
        ForeignKey("matches.id"),
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    username = Column(String(100), nullable=False)

    message = Column(Text, nullable=False)

    is_blocked = Column(Boolean, default=False)

    created_at = Column(DateTime(timezone=True), default=current_time)
