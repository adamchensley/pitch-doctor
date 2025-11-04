"""Coaching advice API routes."""

import logging
from typing import List

from fastapi import APIRouter, HTTPException, status

from ...models.coaching import CoachingRequest, CoachingResponse
from ...agents.coaching_agent import CoachingAgent
from ...utils.dynamodb import DynamoDBClient

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/coaching", tags=["Coaching"])

# Initialize agent and database client
coaching_agent = CoachingAgent()
db_client = DynamoDBClient()


@router.post("/analyze", response_model=CoachingResponse, status_code=status.HTTP_201_CREATED)
async def analyze_player(request: CoachingRequest):
    """
    Analyze player performance and get coaching recommendations.

    Args:
        request: Player analysis parameters

    Returns:
        Coaching analysis and recommendations
    """
    try:
        logger.info(f"Analyzing player {request.player_id}")

        # Get player information
        player = db_client.get_item("players", {"player_id": request.player_id})

        if not player:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Player {request.player_id} not found",
            )

        player_name = f"{player.get('first_name', '')} {player.get('last_name', '')}".strip()

        # Get coaching analysis from agent
        coaching_data = coaching_agent.analyze_player(
            player_id=request.player_id,
            player_name=player_name,
            age_group=request.age_group,
            performance_data=request.performance_data,
            recent_feedback=request.recent_feedback,
            focus_areas=request.focus_areas,
        )

        # Set the team_id
        coaching_data["team_id"] = request.team_id

        # Store in DynamoDB
        analysis_item = {
            "analysis_id": coaching_data["analysis_id"],
            "player_id": request.player_id,
            "team_id": request.team_id,
            "player_analysis": coaching_data["player_analysis"],
            "recommendations": coaching_data["recommendations"],
            "development_plan": coaching_data["development_plan"],
            "next_steps": coaching_data["next_steps"],
            "created_at": coaching_data["generated_at"],
            "updated_at": coaching_data["generated_at"],
        }

        db_client.put_item("coaching-analyses", analysis_item)

        logger.info(f"Successfully analyzed player {request.player_id}")
        return CoachingResponse(**coaching_data)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing player: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to analyze player: {str(e)}",
        )


@router.get("/player/{player_id}", response_model=List[CoachingResponse])
async def get_player_analyses(player_id: str, limit: int = 10):
    """
    Get coaching analyses for a specific player.

    Args:
        player_id: Player ID
        limit: Maximum number of analyses to return

    Returns:
        List of coaching analyses
    """
    try:
        analyses = db_client.query_items(
            "coaching-analyses",
            "player_id = :player_id",
            {":player_id": player_id},
            index_name="player-id-index",
        )

        # Sort by created_at and limit
        analyses_sorted = sorted(
            analyses, key=lambda x: x.get("created_at", ""), reverse=True
        )[:limit]

        return [CoachingResponse(**analysis) for analysis in analyses_sorted]

    except Exception as e:
        logger.error(f"Error retrieving player analyses: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve player analyses: {str(e)}",
        )


@router.get("/{analysis_id}", response_model=CoachingResponse)
async def get_analysis(analysis_id: str):
    """
    Get a specific coaching analysis by ID.

    Args:
        analysis_id: Analysis ID

    Returns:
        Coaching analysis details
    """
    try:
        analysis = db_client.get_item(
            "coaching-analyses", {"analysis_id": analysis_id}
        )

        if not analysis:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Analysis {analysis_id} not found",
            )

        return CoachingResponse(**analysis)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving analysis: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve analysis: {str(e)}",
        )


@router.delete("/{analysis_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_analysis(analysis_id: str):
    """
    Delete a coaching analysis.

    Args:
        analysis_id: Analysis ID
    """
    try:
        success = db_client.delete_item(
            "coaching-analyses", {"analysis_id": analysis_id}
        )

        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Analysis {analysis_id} not found",
            )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting analysis: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete analysis: {str(e)}",
        )
