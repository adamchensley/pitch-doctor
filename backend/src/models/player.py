"""Player models."""

from typing import Optional, List
from datetime import date
from pydantic import BaseModel, Field


class PlayerPerformance(BaseModel):
    """Player performance data."""

    skill: str = Field(..., description="Skill being evaluated")
    rating: int = Field(..., ge=1, le=5, description="Rating from 1-5")
    notes: Optional[str] = Field(None, description="Additional notes")
    assessed_date: str = Field(..., description="Assessment date")


class PlayerBase(BaseModel):
    """Base player model."""

    first_name: str = Field(..., min_length=1, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)
    date_of_birth: date
    preferred_position: Optional[str] = None
    alternate_positions: List[str] = Field(default_factory=list)
    jersey_number: Optional[int] = Field(None, ge=0, le=99)
    skill_level: str = Field(..., description="beginner, intermediate, advanced")
    notes: Optional[str] = None


class PlayerCreate(PlayerBase):
    """Model for creating a new player."""

    team_id: str = Field(..., description="Team ID")


class PlayerUpdate(BaseModel):
    """Model for updating a player."""

    first_name: Optional[str] = Field(None, min_length=1, max_length=50)
    last_name: Optional[str] = Field(None, min_length=1, max_length=50)
    date_of_birth: Optional[date] = None
    preferred_position: Optional[str] = None
    alternate_positions: Optional[List[str]] = None
    jersey_number: Optional[int] = Field(None, ge=0, le=99)
    skill_level: Optional[str] = None
    notes: Optional[str] = None


class Player(PlayerBase):
    """Complete player model."""

    player_id: str
    team_id: str
    age: Optional[int] = None
    performance_history: List[PlayerPerformance] = Field(default_factory=list)
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
