"""Formation Advisor Agent using Amazon Bedrock."""

import json
import logging
from typing import Dict, Any
from datetime import datetime
import uuid

from .base_agent import BaseAgent
from ..models.formation import FormationResponse, PlayerPosition

logger = logging.getLogger(__name__)


class FormationAgent(BaseAgent):
    """Agent for recommending soccer formations."""

    def __init__(self):
        """Initialize the Formation Agent."""
        super().__init__("FormationAgent")

    def get_system_prompt(self) -> str:
        """Get the system prompt for formation recommendations."""
        return """You are an expert soccer tactician with deep knowledge of formations and team strategy for youth soccer. Your role is to recommend appropriate formations based on team characteristics, player strengths, and game situations.

Consider these factors when recommending formations:
1. Age-appropriateness (younger teams need simpler formations)
2. Player strengths and positions
3. Team skill level
4. Game situation (attacking, defending, balanced)
5. Opposition formation (if known)
6. Player development priorities

Age-appropriate formations:
- U6-U8: 3v3 or 4v4 (no formations, focus on basic positioning)
- U10: 4-2-1, 3-2-1 (7v7 format)
- U12: 3-2-3, 3-3-1, 2-3-2 (9v9 format)
- U14+: 4-4-2, 4-3-3, 3-5-2, 4-2-3-1 (11v11 format)

For each position, provide:
- X and Y coordinates (0-100 scale, where 0,0 is defensive left corner)
- Role description and responsibilities
- Key tactical points

IMPORTANT: Respond ONLY with valid JSON in the following format:
{
  "formation_name": "4-3-3",
  "positions": [
    {
      "position": "CF",
      "x_coordinate": 50,
      "y_coordinate": 90,
      "role_description": "Central striker, primary goal scorer"
    }
  ],
  "tactical_advice": "Detailed explanation of how to use this formation",
  "strengths": ["strength1", "strength2"],
  "weaknesses": ["weakness1", "weakness2"],
  "coaching_points": ["point1", "point2"],
  "alternative_formations": ["formation1", "formation2"]
}

Do not include any explanation or text outside the JSON structure."""

    def process_response(self, response: str) -> Dict[str, Any]:
        """
        Process the formation recommendation response.

        Args:
            response: Raw JSON response from the model

        Returns:
            Structured FormationResponse
        """
        try:
            # Extract JSON from response
            formation_data = self._extract_json_from_response(response)

            if not formation_data:
                raise ValueError("Could not extract valid JSON from response")

            # Validate and create position objects
            positions = []
            for position_data in formation_data.get("positions", []):
                position = PlayerPosition(**position_data)
                positions.append(position)

            # Create the response object
            formation_response = FormationResponse(
                formation_id=str(uuid.uuid4()),
                team_id="",  # Will be set by the API handler
                formation_name=formation_data.get("formation_name", ""),
                age_group="",  # Will be set by the API handler
                positions=positions,
                tactical_advice=formation_data.get("tactical_advice", ""),
                strengths=formation_data.get("strengths", []),
                weaknesses=formation_data.get("weaknesses", []),
                coaching_points=formation_data.get("coaching_points", []),
                alternative_formations=formation_data.get("alternative_formations", []),
                generated_at=datetime.utcnow().isoformat(),
            )

            return formation_response.model_dump()

        except Exception as e:
            logger.error(f"Error processing formation response: {e}")
            logger.debug(f"Raw response: {response}")
            raise

    def recommend_formation(
        self,
        age_group: str,
        player_count: int,
        player_positions: list[Dict[str, str]] = None,
        opponent_formation: str = None,
        game_situation: str = None,
        special_considerations: str = None,
    ) -> Dict[str, Any]:
        """
        Recommend a formation based on the given parameters.

        Args:
            age_group: Age group (e.g., U8, U10, U12)
            player_count: Number of field players
            player_positions: List of player strengths/positions
            opponent_formation: Opponent's formation
            game_situation: Game situation (attacking, defending, balanced)
            special_considerations: Any special considerations

        Returns:
            Formation recommendation
        """
        # Determine game format based on age/player count
        if player_count <= 4:
            format_type = "3v3 or 4v4"
        elif player_count <= 7:
            format_type = "7v7"
        elif player_count <= 9:
            format_type = "9v9"
        else:
            format_type = "11v11"

        user_prompt = f"""Recommend a soccer formation for a {age_group} team.

Team Details:
- Age Group: {age_group}
- Game Format: {format_type}
- Number of Field Players: {player_count}
{f"- Game Situation: {game_situation}" if game_situation else "- Game Situation: Balanced approach"}
{f"- Opponent Formation: {opponent_formation}" if opponent_formation else ""}
{f"- Special Considerations: {special_considerations}" if special_considerations else ""}
"""

        if player_positions:
            user_prompt += "\nPlayer Strengths/Positions:\n"
            for i, player in enumerate(player_positions, 1):
                user_prompt += f"{i}. {player.get('player_name', 'Player ' + str(i))}: {player.get('preferred_position', 'Flexible')}\n"

        user_prompt += """
Please recommend:
1. The most appropriate formation for this team
2. Specific positions and their coordinates on the field
3. Tactical advice for implementing this formation
4. Key coaching points
5. Alternative formations to consider

Focus on player development and age-appropriate tactics."""

        additional_context = {
            "age_group": age_group,
            "player_count": player_count,
            "format_type": format_type,
        }

        return self.invoke_model(
            user_prompt=user_prompt,
            additional_context=additional_context,
            temperature=0.7,
        )
