"""Formation API routes."""

import logging
from typing import List

from fastapi import APIRouter, HTTPException, status

from ...models.formation import FormationRequest, FormationResponse, Formation
from ...agents.formation_agent import FormationAgent
from ...utils.dynamodb import DynamoDBClient

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/formations", tags=["Formations"])

# Initialize agent and database client
formation_agent = FormationAgent()
db_client = DynamoDBClient()


@router.post("/recommend", response_model=FormationResponse, status_code=status.HTTP_201_CREATED)
async def recommend_formation(request: FormationRequest):
    """
    Get formation recommendations using AI.

    Args:
        request: Formation recommendation parameters

    Returns:
        Formation recommendation
    """
    try:
        logger.info(f"Recommending formation for team {request.team_id}")

        # Get formation recommendation from agent
        formation_data = formation_agent.recommend_formation(
            age_group=request.age_group,
            player_count=request.player_count,
            player_positions=request.player_positions,
            opponent_formation=request.opponent_formation,
            game_situation=request.game_situation,
            special_considerations=request.special_considerations,
        )

        # Set the team_id and age_group
        formation_data["team_id"] = request.team_id
        formation_data["age_group"] = request.age_group

        # Store in DynamoDB
        formation_item = {
            "formation_id": formation_data["formation_id"],
            "team_id": request.team_id,
            "coach_id": "coach_id_placeholder",  # TODO: Get from authentication
            "formation_name": formation_data["formation_name"],
            "age_group": request.age_group,
            "positions": formation_data["positions"],
            "tactical_advice": formation_data["tactical_advice"],
            "strengths": formation_data["strengths"],
            "weaknesses": formation_data["weaknesses"],
            "coaching_points": formation_data["coaching_points"],
            "created_at": formation_data["generated_at"],
            "updated_at": formation_data["generated_at"],
        }

        db_client.put_item("formations", formation_item)

        logger.info(f"Successfully recommended formation {formation_data['formation_id']}")
        return FormationResponse(**formation_data)

    except Exception as e:
        logger.error(f"Error recommending formation: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to recommend formation: {str(e)}",
        )


@router.get("/{formation_id}", response_model=Formation)
async def get_formation(formation_id: str):
    """
    Get a specific formation by ID.

    Args:
        formation_id: Formation ID

    Returns:
        Formation details
    """
    try:
        formation = db_client.get_item("formations", {"formation_id": formation_id})

        if not formation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Formation {formation_id} not found",
            )

        return Formation(**formation)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving formation: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve formation: {str(e)}",
        )


@router.get("", response_model=List[Formation])
async def list_formations(team_id: str, limit: int = 20):
    """
    List formations for a team.

    Args:
        team_id: Team ID
        limit: Maximum number of formations to return

    Returns:
        List of formations
    """
    try:
        formations = db_client.query_items(
            "formations",
            "team_id = :team_id",
            {":team_id": team_id},
            index_name="team-id-index",
        )

        # Sort by created_at and limit
        formations_sorted = sorted(
            formations, key=lambda x: x.get("created_at", ""), reverse=True
        )[:limit]

        return [Formation(**formation) for formation in formations_sorted]

    except Exception as e:
        logger.error(f"Error listing formations: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to list formations: {str(e)}",
        )


@router.delete("/{formation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_formation(formation_id: str):
    """
    Delete a formation.

    Args:
        formation_id: Formation ID
    """
    try:
        success = db_client.delete_item("formations", {"formation_id": formation_id})

        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Formation {formation_id} not found",
            )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting formation: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete formation: {str(e)}",
        )
