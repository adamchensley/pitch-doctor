"""Practice plan API routes."""

import logging
from typing import List
from datetime import datetime

from fastapi import APIRouter, HTTPException, status
import uuid

from ...models.practice_plan import (
    PracticePlanRequest,
    PracticePlanResponse,
    PracticePlan,
)
from ...agents.practice_plan_agent import PracticePlanAgent
from ...utils.dynamodb import DynamoDBClient

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/practice-plans", tags=["Practice Plans"])

# Initialize agent and database client
practice_plan_agent = PracticePlanAgent()
db_client = DynamoDBClient()


@router.post("/generate", response_model=PracticePlanResponse, status_code=status.HTTP_201_CREATED)
async def generate_practice_plan(request: PracticePlanRequest):
    """
    Generate a new practice plan using AI.

    Args:
        request: Practice plan generation parameters

    Returns:
        Generated practice plan
    """
    try:
        logger.info(f"Generating practice plan for team {request.team_id}")

        # Generate the practice plan using the agent
        plan_data = practice_plan_agent.generate_practice_plan(
            age_group=request.age_group,
            skill_level=request.skill_level,
            duration=request.duration,
            focus_areas=request.focus_areas,
            player_count=request.player_count,
            available_equipment=request.available_equipment,
            field_size=request.field_size,
            special_requirements=request.special_requirements,
        )

        # Set the team_id and other fields
        plan_data["team_id"] = request.team_id
        plan_data["age_group"] = request.age_group
        plan_data["skill_level"] = request.skill_level

        # Store in DynamoDB
        plan_item = {
            "plan_id": plan_data["plan_id"],
            "team_id": request.team_id,
            "coach_id": "coach_id_placeholder",  # TODO: Get from authentication
            "title": plan_data["title"],
            "age_group": request.age_group,
            "skill_level": request.skill_level,
            "duration": plan_data["duration"],
            "focus_areas": plan_data["focus_areas"],
            "activities": [activity for activity in plan_data["activities"]],
            "equipment_list": plan_data["equipment_list"],
            "coaching_tips": plan_data["coaching_tips"],
            "created_at": plan_data["generated_at"],
            "updated_at": plan_data["generated_at"],
        }

        db_client.put_item("practice-plans", plan_item)

        logger.info(f"Successfully generated practice plan {plan_data['plan_id']}")
        return PracticePlanResponse(**plan_data)

    except Exception as e:
        logger.error(f"Error generating practice plan: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate practice plan: {str(e)}",
        )


@router.get("/{plan_id}", response_model=PracticePlan)
async def get_practice_plan(plan_id: str):
    """
    Get a specific practice plan by ID.

    Args:
        plan_id: Practice plan ID

    Returns:
        Practice plan details
    """
    try:
        plan = db_client.get_item("practice-plans", {"plan_id": plan_id})

        if not plan:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Practice plan {plan_id} not found",
            )

        return PracticePlan(**plan)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving practice plan: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve practice plan: {str(e)}",
        )


@router.get("", response_model=List[PracticePlan])
async def list_practice_plans(team_id: str, limit: int = 20):
    """
    List practice plans for a team.

    Args:
        team_id: Team ID
        limit: Maximum number of plans to return

    Returns:
        List of practice plans
    """
    try:
        plans = db_client.query_items(
            "practice-plans",
            "team_id = :team_id",
            {":team_id": team_id},
            index_name="team-id-index",
        )

        # Sort by created_at and limit
        plans_sorted = sorted(
            plans, key=lambda x: x.get("created_at", ""), reverse=True
        )[:limit]

        return [PracticePlan(**plan) for plan in plans_sorted]

    except Exception as e:
        logger.error(f"Error listing practice plans: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to list practice plans: {str(e)}",
        )


@router.delete("/{plan_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_practice_plan(plan_id: str):
    """
    Delete a practice plan.

    Args:
        plan_id: Practice plan ID
    """
    try:
        success = db_client.delete_item("practice-plans", {"plan_id": plan_id})

        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Practice plan {plan_id} not found",
            )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting practice plan: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete practice plan: {str(e)}",
        )
