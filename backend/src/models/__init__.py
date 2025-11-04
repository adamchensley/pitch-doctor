"""Pydantic models for Pitch Doctor."""

from .player import Player, PlayerCreate, PlayerUpdate, PlayerPerformance
from .team import Team, TeamCreate, TeamUpdate
from .practice_plan import (
    PracticePlan,
    PracticePlanRequest,
    PracticePlanResponse,
    DrillActivity,
)
from .coaching import (
    CoachingRequest,
    CoachingResponse,
    PlayerAnalysis,
    CoachingRecommendation,
)
from .formation import (
    Formation,
    FormationRequest,
    FormationResponse,
    PlayerPosition,
)

__all__ = [
    "Player",
    "PlayerCreate",
    "PlayerUpdate",
    "PlayerPerformance",
    "Team",
    "TeamCreate",
    "TeamUpdate",
    "PracticePlan",
    "PracticePlanRequest",
    "PracticePlanResponse",
    "DrillActivity",
    "CoachingRequest",
    "CoachingResponse",
    "PlayerAnalysis",
    "CoachingRecommendation",
    "Formation",
    "FormationRequest",
    "FormationResponse",
    "PlayerPosition",
]
