"""Practice Plan Generator Agent using Amazon Bedrock."""

import json
import logging
from typing import Dict, Any
from datetime import datetime
import uuid

from .base_agent import BaseAgent
from ..models.practice_plan import PracticePlanResponse, DrillActivity

logger = logging.getLogger(__name__)


class PracticePlanAgent(BaseAgent):
    """Agent for generating youth soccer practice plans."""

    def __init__(self):
        """Initialize the Practice Plan Agent."""
        super().__init__("PracticePlanAgent")

    def get_system_prompt(self) -> str:
        """Get the system prompt for practice plan generation."""
        return """You are an expert youth soccer coach with extensive experience in player development and practice planning. Your role is to generate comprehensive, age-appropriate practice plans for youth soccer teams.

When generating practice plans, consider:
1. Age-appropriate activities and skill progression
2. Proper warm-up and cool-down sequences
3. Balance between technical skills, tactical understanding, and game play
4. Player engagement and fun
5. Safety considerations
6. Equipment availability
7. Time management across activities

For younger age groups (U6-U8):
- Focus on fun, basic motor skills, and ball familiarity
- Use games and playful activities
- Keep explanations simple and demonstrations clear
- Plan for shorter attention spans

For middle age groups (U10-U12):
- Introduce more technical skill work
- Begin tactical concepts
- Balance skill development with competitive games
- Encourage decision-making

For older age groups (U14+):
- Advanced technical and tactical training
- Position-specific work
- Game-realistic scenarios
- Physical conditioning components

IMPORTANT: Respond ONLY with valid JSON in the following format:
{
  "title": "Practice plan title",
  "focus_areas": ["skill1", "skill2"],
  "activities": [
    {
      "name": "Activity name",
      "duration": 15,
      "description": "Detailed description",
      "objectives": ["objective1", "objective2"],
      "equipment": ["item1", "item2"],
      "setup": "Setup instructions",
      "instructions": "How to run the activity",
      "variations": ["variation1", "variation2"],
      "coaching_points": ["point1", "point2"]
    }
  ],
  "equipment_list": ["all", "equipment", "needed"],
  "coaching_tips": ["tip1", "tip2"]
}

Do not include any explanation or text outside the JSON structure."""

    def process_response(self, response: str) -> Dict[str, Any]:
        """
        Process the generated practice plan response.

        Args:
            response: Raw JSON response from the model

        Returns:
            Structured PracticePlanResponse
        """
        try:
            # Extract JSON from response
            plan_data = self._extract_json_from_response(response)

            if not plan_data:
                raise ValueError("Could not extract valid JSON from response")

            # Validate and create activity objects
            activities = []
            for activity_data in plan_data.get("activities", []):
                activity = DrillActivity(**activity_data)
                activities.append(activity)

            # Calculate total duration
            total_duration = sum(activity.duration for activity in activities)

            # Create the response object
            plan_response = PracticePlanResponse(
                plan_id=str(uuid.uuid4()),
                team_id="",  # Will be set by the API handler
                title=plan_data.get("title", "Soccer Practice Plan"),
                age_group="",  # Will be set by the API handler
                skill_level="",  # Will be set by the API handler
                duration=total_duration,
                focus_areas=plan_data.get("focus_areas", []),
                activities=activities,
                total_activities=len(activities),
                equipment_list=plan_data.get("equipment_list", []),
                coaching_tips=plan_data.get("coaching_tips", []),
                generated_at=datetime.utcnow().isoformat(),
            )

            return plan_response.model_dump()

        except Exception as e:
            logger.error(f"Error processing practice plan response: {e}")
            logger.debug(f"Raw response: {response}")
            raise

    def generate_practice_plan(
        self,
        age_group: str,
        skill_level: str,
        duration: int,
        focus_areas: list[str],
        player_count: int,
        available_equipment: list[str],
        field_size: str = None,
        special_requirements: str = None,
    ) -> Dict[str, Any]:
        """
        Generate a practice plan based on the given parameters.

        Args:
            age_group: Age group (e.g., U8, U10, U12)
            skill_level: Skill level (beginner, intermediate, advanced)
            duration: Practice duration in minutes
            focus_areas: Skills to focus on
            player_count: Number of players
            available_equipment: Available equipment
            field_size: Field dimensions
            special_requirements: Any special requirements

        Returns:
            Generated practice plan
        """
        user_prompt = f"""Generate a {duration}-minute practice plan for a {age_group} {skill_level} soccer team.

Team Details:
- Age Group: {age_group}
- Skill Level: {skill_level}
- Number of Players: {player_count}
- Practice Duration: {duration} minutes
- Focus Areas: {', '.join(focus_areas) if focus_areas else 'General development'}
- Available Equipment: {', '.join(available_equipment) if available_equipment else 'Standard equipment (balls, cones, goals)'}
{f"- Field Size: {field_size}" if field_size else ""}
{f"- Special Requirements: {special_requirements}" if special_requirements else ""}

Please create a comprehensive practice plan that:
1. Starts with an appropriate warm-up (10-15 minutes)
2. Includes 2-3 main activities focused on the specified areas
3. Incorporates a small-sided game or scrimmage
4. Ends with a cool-down and review (5-10 minutes)

Make sure activities are age-appropriate and engaging for the players."""

        additional_context = {
            "age_group": age_group,
            "skill_level": skill_level,
            "duration": duration,
            "focus_areas": focus_areas,
        }

        return self.invoke_model(
            user_prompt=user_prompt,
            additional_context=additional_context,
            temperature=0.8,  # Slightly higher for creativity
        )
