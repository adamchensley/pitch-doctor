"""Formation models."""

from typing import Optional, List, Dict
from pydantic import BaseModel, Field


class PlayerPosition(BaseModel):
    """Player position in a formation."""

    player_id: Optional[str] = None
    player_name: Optional[str] = None
    position: str = Field(..., description="Position name (e.g., CF, LW, CM)")
    x_coordinate: float = Field(..., ge=0, le=100, description="X position percentage")
    y_coordinate: float = Field(..., ge=0, le=100, description="Y position percentage")
    role_description: str = Field(..., description="Role and responsibilities")


class FormationRequest(BaseModel):
    """Request model for formation recommendations."""

    team_id: str = Field(..., description="Team ID")
    age_group: str = Field(..., description="e.g., U8, U10, U12")
    player_count: int = Field(..., ge=4, le=11, description="Number of field players")
    player_positions: Optional[List[Dict[str, str]]] = Field(
        None, description="Player IDs and preferred positions"
    )
    opponent_formation: Optional[str] = Field(
        None, description="Opponent's formation if known"
    )
    game_situation: Optional[str] = Field(
        None, description="e.g., attacking, defending, balanced"
    )
    special_considerations: Optional[str] = None


class FormationResponse(BaseModel):
    """Response model for formation recommendations."""

    formation_id: str
    team_id: str
    formation_name: str = Field(..., description="e.g., 4-3-3, 3-5-2")
    age_group: str
    positions: List[PlayerPosition]
    tactical_advice: str = Field(..., description="How to use this formation")
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    coaching_points: List[str] = Field(default_factory=list)
    alternative_formations: List[str] = Field(default_factory=list)
    generated_at: str


class Formation(BaseModel):
    """Complete formation model stored in database."""

    formation_id: str
    team_id: str
    coach_id: str
    formation_name: str
    age_group: str
    positions: List[PlayerPosition]
    tactical_advice: str
    strengths: List[str]
    weaknesses: List[str]
    coaching_points: List[str]
    notes: Optional[str] = None
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
