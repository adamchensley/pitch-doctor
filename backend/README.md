# Pitch Doctor - Backend

FastAPI-based backend service for Pitch Doctor, designed to run on AWS Lambda.

## Overview

The backend provides REST API endpoints for:
- Practice plan generation
- Formation recommendations
- Individual player coaching advice
- Team and player management

## Architecture

- **Framework**: FastAPI
- **Runtime**: Python 3.11
- **Deployment**: AWS Lambda with Mangum adapter
- **AI/ML**: Amazon Bedrock AgentCore

## Project Structure

```
backend/
├── src/
│   ├── agents/              # Bedrock AgentCore implementations
│   │   ├── __init__.py
│   │   ├── base_agent.py    # Base agent class
│   │   ├── practice_plan_agent.py
│   │   ├── formation_agent.py
│   │   └── coaching_agent.py
│   ├── api/                 # API endpoints
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── practice_plans.py
│   │   │   ├── formations.py
│   │   │   ├── coaching.py
│   │   │   └── teams.py
│   │   └── dependencies.py
│   ├── models/              # Pydantic models
│   │   ├── __init__.py
│   │   ├── team.py
│   │   ├── player.py
│   │   ├── practice_plan.py
│   │   └── coaching.py
│   └── utils/               # Utility functions
│       ├── __init__.py
│       ├── dynamodb.py
│       ├── s3.py
│       └── config.py
├── tests/                   # Test files
│   ├── __init__.py
│   ├── test_agents/
│   ├── test_api/
│   └── test_models/
└── main.py                  # FastAPI application entry point
```

## Setup

### Prerequisites
- Python 3.11 or higher
- AWS CLI configured with appropriate credentials
- Access to Amazon Bedrock

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Development

### Running Locally

```bash
cd backend
uvicorn main:app --reload
```

The API will be available at http://localhost:8000

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Testing

Run tests with pytest:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=src tests/
```

## Environment Variables

- `AWS_REGION`: AWS region (default: us-east-1)
- `DYNAMODB_TABLE_PREFIX`: Prefix for DynamoDB tables
- `BEDROCK_MODEL_ID`: Bedrock model ID for agents
- `LOG_LEVEL`: Logging level (default: INFO)

## API Endpoints

### Practice Plans
- `POST /api/practice-plans/generate` - Generate a new practice plan
- `GET /api/practice-plans/{plan_id}` - Get a specific practice plan
- `GET /api/practice-plans` - List practice plans for a team

### Formations
- `POST /api/formations/recommend` - Get formation recommendations
- `GET /api/formations/{formation_id}` - Get formation details

### Coaching
- `POST /api/coaching/analyze` - Analyze player performance
- `POST /api/coaching/recommend` - Get coaching recommendations

### Teams
- `POST /api/teams` - Create a team
- `GET /api/teams/{team_id}` - Get team details
- `PUT /api/teams/{team_id}` - Update team
- `POST /api/teams/{team_id}/players` - Add player to team

## Deployment

The backend is deployed to AWS Lambda via CDK. See the infrastructure documentation for deployment instructions.

## Contributing

1. Follow PEP 8 style guide
2. Use type hints for all functions
3. Write tests for new features
4. Run `black` and `flake8` before committing
