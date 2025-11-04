"""DynamoDB utility functions."""

import logging
from typing import Any, Dict, Optional
from datetime import datetime

import boto3
from botocore.exceptions import ClientError

from .config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


class DynamoDBClient:
    """DynamoDB client wrapper."""

    def __init__(self):
        """Initialize DynamoDB client."""
        self.dynamodb = boto3.resource("dynamodb", region_name=settings.aws_region)
        self.table_prefix = settings.dynamodb_table_prefix

    def _get_table_name(self, base_name: str) -> str:
        """Get full table name with prefix."""
        return f"{self.table_prefix}-{base_name}"

    def get_table(self, table_name: str):
        """Get DynamoDB table."""
        full_name = self._get_table_name(table_name)
        return self.dynamodb.Table(full_name)

    def put_item(self, table_name: str, item: Dict[str, Any]) -> bool:
        """Put item into DynamoDB table."""
        try:
            table = self.get_table(table_name)
            item["created_at"] = item.get("created_at", datetime.utcnow().isoformat())
            item["updated_at"] = datetime.utcnow().isoformat()
            table.put_item(Item=item)
            logger.info(f"Successfully put item into {table_name}")
            return True
        except ClientError as e:
            logger.error(f"Error putting item into {table_name}: {e}")
            return False

    def get_item(
        self, table_name: str, key: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """Get item from DynamoDB table."""
        try:
            table = self.get_table(table_name)
            response = table.get_item(Key=key)
            return response.get("Item")
        except ClientError as e:
            logger.error(f"Error getting item from {table_name}: {e}")
            return None

    def update_item(
        self,
        table_name: str,
        key: Dict[str, Any],
        update_expression: str,
        expression_values: Dict[str, Any],
    ) -> Optional[Dict[str, Any]]:
        """Update item in DynamoDB table."""
        try:
            table = self.get_table(table_name)
            # Add updated_at timestamp
            if ":updated_at" not in expression_values:
                update_expression += ", updated_at = :updated_at"
                expression_values[":updated_at"] = datetime.utcnow().isoformat()

            response = table.update_item(
                Key=key,
                UpdateExpression=update_expression,
                ExpressionAttributeValues=expression_values,
                ReturnValues="ALL_NEW",
            )
            return response.get("Attributes")
        except ClientError as e:
            logger.error(f"Error updating item in {table_name}: {e}")
            return None

    def query_items(
        self,
        table_name: str,
        key_condition_expression: str,
        expression_values: Dict[str, Any],
        index_name: Optional[str] = None,
    ) -> list[Dict[str, Any]]:
        """Query items from DynamoDB table."""
        try:
            table = self.get_table(table_name)
            query_params = {
                "KeyConditionExpression": key_condition_expression,
                "ExpressionAttributeValues": expression_values,
            }
            if index_name:
                query_params["IndexName"] = index_name

            response = table.query(**query_params)
            return response.get("Items", [])
        except ClientError as e:
            logger.error(f"Error querying items from {table_name}: {e}")
            return []

    def delete_item(self, table_name: str, key: Dict[str, Any]) -> bool:
        """Delete item from DynamoDB table."""
        try:
            table = self.get_table(table_name)
            table.delete_item(Key=key)
            logger.info(f"Successfully deleted item from {table_name}")
            return True
        except ClientError as e:
            logger.error(f"Error deleting item from {table_name}: {e}")
            return False
