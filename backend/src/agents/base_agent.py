"""Base agent class for Amazon Bedrock AgentCore integration."""

import json
import logging
from typing import Dict, Any, Optional
from abc import ABC, abstractmethod

import boto3
from botocore.exceptions import ClientError

from ..utils.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


class BaseAgent(ABC):
    """Base class for all Bedrock agents."""

    def __init__(self, agent_name: str):
        """
        Initialize the base agent.

        Args:
            agent_name: Name of the agent for logging purposes
        """
        self.agent_name = agent_name
        self.bedrock_runtime = boto3.client(
            "bedrock-runtime", region_name=settings.bedrock_agent_runtime_region
        )
        self.model_id = settings.bedrock_model_id
        logger.info(f"Initialized {agent_name} with model {self.model_id}")

    @abstractmethod
    def get_system_prompt(self) -> str:
        """
        Get the system prompt for this agent.

        Returns:
            System prompt string
        """
        pass

    @abstractmethod
    def process_response(self, response: str) -> Dict[str, Any]:
        """
        Process the agent's response into a structured format.

        Args:
            response: Raw response from the model

        Returns:
            Structured response dictionary
        """
        pass

    def invoke_model(
        self,
        user_prompt: str,
        max_tokens: int = 4096,
        temperature: float = 0.7,
        additional_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Invoke the Bedrock model with the given prompt.

        Args:
            user_prompt: User's input prompt
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
            additional_context: Additional context to include

        Returns:
            Processed response from the agent
        """
        system_prompt = self.get_system_prompt()

        # Add additional context to system prompt if provided
        if additional_context:
            context_str = "\n\nAdditional Context:\n"
            context_str += json.dumps(additional_context, indent=2)
            system_prompt += context_str

        try:
            # Prepare the request for Claude via Bedrock
            request_body = {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": max_tokens,
                "temperature": temperature,
                "system": system_prompt,
                "messages": [{"role": "user", "content": user_prompt}],
            }

            logger.info(f"{self.agent_name}: Invoking Bedrock model")
            logger.debug(f"Request body: {json.dumps(request_body, indent=2)}")

            response = self.bedrock_runtime.invoke_model(
                modelId=self.model_id,
                body=json.dumps(request_body),
            )

            # Parse the response
            response_body = json.loads(response["body"].read())
            logger.debug(f"Response body: {json.dumps(response_body, indent=2)}")

            # Extract the generated text
            if "content" in response_body and len(response_body["content"]) > 0:
                generated_text = response_body["content"][0]["text"]
                logger.info(f"{self.agent_name}: Successfully generated response")

                # Process the response using the agent-specific method
                return self.process_response(generated_text)
            else:
                logger.error(f"{self.agent_name}: No content in response")
                raise ValueError("No content in model response")

        except ClientError as e:
            logger.error(f"{self.agent_name}: Bedrock API error: {e}")
            raise
        except Exception as e:
            logger.error(f"{self.agent_name}: Unexpected error: {e}")
            raise

    def _extract_json_from_response(self, text: str) -> Optional[Dict[str, Any]]:
        """
        Extract JSON from response text that may contain markdown code blocks.

        Args:
            text: Response text

        Returns:
            Parsed JSON or None
        """
        try:
            # First, try to parse the entire text as JSON
            return json.loads(text)
        except json.JSONDecodeError:
            # If that fails, look for JSON in markdown code blocks
            import re

            # Pattern to match JSON in markdown code blocks
            json_pattern = r"```(?:json)?\s*(\{.*?\})\s*```"
            matches = re.findall(json_pattern, text, re.DOTALL)

            if matches:
                try:
                    return json.loads(matches[0])
                except json.JSONDecodeError:
                    pass

            # If still no JSON, try to find any JSON object in the text
            json_pattern = r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}"
            matches = re.findall(json_pattern, text, re.DOTALL)

            for match in matches:
                try:
                    return json.loads(match)
                except json.JSONDecodeError:
                    continue

            logger.warning(f"{self.agent_name}: Could not extract JSON from response")
            return None
