"""Practice plan models."""

from typing import Optional, List
from pydantic import BaseModel, Field


class DrillActivity(BaseModel):
    """A single drill or activity in a practice plan."""

    name: str = Field(..., description="Name of the drill/activity")
    duration: int = Field(..., ge=1, description="Duration in minutes")
    description: str = Field(..., description="Detailed description")
    objectives: List[str] = Field(
        default_factory=list, description="Learning objectives"
    )
    equipment: List[str] = Field(default_factory=list, description="Required equipment")
    setup: str = Field(..., description="How to set up the drill")
    instructions: str = Field(..., description="How to run the drill")
    variations: List[str] = Field(
        default_factory=list, description="Drill variations"
    )
    coaching_points: List[str] = Field(
        default_factory=list, description="Key coaching points"
    )


class PracticePlanRequest(BaseModel):
    """Request model for generating a practice plan."""

    team_id: str = Field(..., description="Team ID")
    age_group: str = Field(..., description="e.g., U8, U10, U12")
    skill_level: str = Field(..., description="beginner, intermediate, advanced")
    duration: int = Field(60, ge=30, le=180, description="Practice duration in minutes")
    focus_areas: List[str] = Field(
        default_factory=list, description="Skills to focus on (e.g., passing, dribbling)"
    )
    player_count: int = Field(12, ge=4, le=30, description="Number of players")
    available_equipment: List[str] = Field(
        default_factory=list, description="Available equipment"
    )
    field_size: Optional[str] = Field(None, description="Field dimensions")
    special_requirements: Optional[str] = Field(
        None, description="Any special requirements or notes"
    )


class PracticePlanResponse(BaseModel):
    """Response model for a generated practice plan."""

    plan_id: str
    team_id: str
    title: str
    age_group: str
    skill_level: str
    duration: int
    focus_areas: List[str]
    activities: List[DrillActivity]
    total_activities: int
    equipment_list: List[str]
    coaching_tips: List[str] = Field(default_factory=list)
    generated_at: str


class PracticePlan(BaseModel):
    """Complete practice plan model stored in database."""

    plan_id: str
    team_id: str
    coach_id: str
    title: str
    age_group: str
    skill_level: str
    duration: int
    focus_areas: List[str]
    activities: List[DrillActivity]
    equipment_list: List[str]
    coaching_tips: List[str]
    notes: Optional[str] = None
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
