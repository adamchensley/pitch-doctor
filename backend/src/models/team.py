"""Team models."""

from typing import Optional, List
from pydantic import BaseModel, Field


class TeamBase(BaseModel):
    """Base team model."""

    name: str = Field(..., min_length=1, max_length=100)
    age_group: str = Field(..., description="e.g., U8, U10, U12, U14, etc.")
    skill_level: str = Field(..., description="recreational, competitive, elite")
    season: str = Field(..., description="e.g., Fall 2024, Spring 2025")
    practice_days: List[str] = Field(default_factory=list, description="Days of week")
    practice_duration: int = Field(
        60, ge=30, le=180, description="Practice duration in minutes"
    )


class TeamCreate(TeamBase):
    """Model for creating a new team."""

    coach_id: str = Field(..., description="Coach/user ID")


class TeamUpdate(BaseModel):
    """Model for updating a team."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    age_group: Optional[str] = None
    skill_level: Optional[str] = None
    season: Optional[str] = None
    practice_days: Optional[List[str]] = None
    practice_duration: Optional[int] = Field(None, ge=30, le=180)


class Team(TeamBase):
    """Complete team model."""

    team_id: str
    coach_id: str
    player_count: int = 0
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
