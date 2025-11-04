"""Individual Coaching Advisor Agent using Amazon Bedrock."""

import json
import logging
from typing import Dict, Any
from datetime import datetime
import uuid

from .base_agent import BaseAgent
from ..models.coaching import (
    CoachingResponse,
    PlayerAnalysis,
    CoachingRecommendation,
)

logger = logging.getLogger(__name__)


class CoachingAgent(BaseAgent):
    """Agent for providing individual player coaching advice."""

    def __init__(self):
        """Initialize the Coaching Agent."""
        super().__init__("CoachingAgent")

    def get_system_prompt(self) -> str:
        """Get the system prompt for coaching recommendations."""
        return """You are an expert youth soccer coach specializing in individual player development. Your role is to analyze player performance and provide personalized, age-appropriate coaching recommendations.

When analyzing players and providing coaching advice, consider:
1. Age-appropriate development milestones
2. Individual learning styles and pace
3. Positive reinforcement and encouragement
4. Technical, tactical, physical, and mental aspects
5. Realistic timelines for improvement
6. Specific, actionable drills and exercises

Key principles for youth coaching:
- Emphasize effort and improvement over winning
- Make it fun and engaging
- Use positive language and constructive feedback
- Set achievable goals
- Celebrate small victories
- Adapt to individual needs

Skill rating scale (1-5):
1 = Needs significant development
2 = Below age-appropriate level
3 = At age-appropriate level
4 = Above age-appropriate level
5 = Exceptional for age group

IMPORTANT: Respond ONLY with valid JSON in the following format:
{
  "player_analysis": {
    "player_id": "provided_player_id",
    "player_name": "Player Name",
    "strengths": ["strength1", "strength2"],
    "areas_for_improvement": ["area1", "area2"],
    "skill_ratings": {"dribbling": 3, "passing": 4},
    "overall_assessment": "Detailed assessment text"
  },
  "recommendations": [
    {
      "category": "technical",
      "priority": "high",
      "recommendation": "Specific recommendation",
      "drills": ["drill1", "drill2"],
      "expected_timeline": "2-3 weeks"
    }
  ],
  "development_plan": "Overall development plan summary",
  "next_steps": ["step1", "step2"]
}

Do not include any explanation or text outside the JSON structure."""

    def process_response(self, response: str) -> Dict[str, Any]:
        """
        Process the coaching advice response.

        Args:
            response: Raw JSON response from the model

        Returns:
            Structured CoachingResponse
        """
        try:
            # Extract JSON from response
            coaching_data = self._extract_json_from_response(response)

            if not coaching_data:
                raise ValueError("Could not extract valid JSON from response")

            # Create player analysis
            analysis_data = coaching_data.get("player_analysis", {})
            player_analysis = PlayerAnalysis(**analysis_data)

            # Create recommendations
            recommendations = []
            for rec_data in coaching_data.get("recommendations", []):
                recommendation = CoachingRecommendation(**rec_data)
                recommendations.append(recommendation)

            # Create the response object
            coaching_response = CoachingResponse(
                analysis_id=str(uuid.uuid4()),
                player_id=player_analysis.player_id,
                team_id="",  # Will be set by the API handler
                player_analysis=player_analysis,
                recommendations=recommendations,
                development_plan=coaching_data.get("development_plan", ""),
                next_steps=coaching_data.get("next_steps", []),
                generated_at=datetime.utcnow().isoformat(),
            )

            return coaching_response.model_dump()

        except Exception as e:
            logger.error(f"Error processing coaching response: {e}")
            logger.debug(f"Raw response: {response}")
            raise

    def analyze_player(
        self,
        player_id: str,
        player_name: str,
        age_group: str,
        performance_data: Dict[str, int],
        recent_feedback: str = None,
        focus_areas: list[str] = None,
    ) -> Dict[str, Any]:
        """
        Analyze a player and provide coaching recommendations.

        Args:
            player_id: Player ID
            player_name: Player name
            age_group: Player's age group
            performance_data: Skill ratings (1-5 scale)
            recent_feedback: Recent observations
            focus_areas: Areas to focus coaching on

        Returns:
            Coaching analysis and recommendations
        """
        user_prompt = f"""Analyze the performance of {player_name}, a {age_group} soccer player, and provide personalized coaching recommendations.

Player Information:
- Name: {player_name}
- Age Group: {age_group}
- Player ID: {player_id}

Skill Ratings (1-5 scale):
"""
        for skill, rating in performance_data.items():
            user_prompt += f"- {skill.title()}: {rating}/5\n"

        if recent_feedback:
            user_prompt += f"\nRecent Observations:\n{recent_feedback}\n"

        if focus_areas:
            user_prompt += f"\nCoaching Focus Areas:\n" + "\n".join(
                f"- {area}" for area in focus_areas
            )

        user_prompt += """

Please provide:
1. Analysis of the player's strengths and areas for improvement
2. Prioritized coaching recommendations (technical, tactical, physical, mental)
3. Specific drills and exercises for each recommendation
4. Expected timelines for improvement
5. Overall development plan
6. Immediate next steps

Remember to:
- Keep advice age-appropriate and encouraging
- Focus on development rather than comparison to others
- Provide specific, actionable guidance
- Set realistic expectations
- Emphasize the positive aspects of their play"""

        additional_context = {
            "player_id": player_id,
            "player_name": player_name,
            "age_group": age_group,
            "performance_data": performance_data,
        }

        return self.invoke_model(
            user_prompt=user_prompt,
            additional_context=additional_context,
            temperature=0.7,
        )
