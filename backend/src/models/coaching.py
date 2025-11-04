"""Coaching advice models."""

from typing import Optional, List, Dict
from pydantic import BaseModel, Field


class PlayerAnalysis(BaseModel):
    """Analysis of a player's performance."""

    player_id: str
    player_name: str
    strengths: List[str] = Field(default_factory=list)
    areas_for_improvement: List[str] = Field(default_factory=list)
    skill_ratings: Dict[str, int] = Field(default_factory=dict)
    overall_assessment: str


class CoachingRecommendation(BaseModel):
    """Coaching recommendation for a player."""

    category: str = Field(..., description="e.g., technical, tactical, physical, mental")
    priority: str = Field(..., description="high, medium, low")
    recommendation: str = Field(..., description="The coaching advice")
    drills: List[str] = Field(default_factory=list, description="Suggested drills")
    expected_timeline: Optional[str] = Field(
        None, description="Expected improvement timeline"
    )


class CoachingRequest(BaseModel):
    """Request model for coaching advice."""

    player_id: str = Field(..., description="Player ID")
    team_id: str = Field(..., description="Team ID")
    performance_data: Dict[str, int] = Field(
        ..., description="Skill ratings (1-5 scale)"
    )
    recent_feedback: Optional[str] = Field(None, description="Recent observations")
    focus_areas: List[str] = Field(
        default_factory=list, description="Areas to focus coaching on"
    )
    age_group: str = Field(..., description="Player's age group")


class CoachingResponse(BaseModel):
    """Response model for coaching advice."""

    analysis_id: str
    player_id: str
    team_id: str
    player_analysis: PlayerAnalysis
    recommendations: List[CoachingRecommendation]
    development_plan: str = Field(
        ..., description="Overall development plan summary"
    )
    next_steps: List[str] = Field(
        default_factory=list, description="Immediate action items"
    )
    generated_at: str

    class Config:
        from_attributes = True
