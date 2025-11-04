# Pitch Doctor - System Architecture

## Overview
Pitch Doctor is an AI-powered web application designed to assist youth soccer coaches with practice planning, formation selection, and individual player coaching advice.

## Architecture Components

### 1. Frontend (React)
- **Technology**: React with TypeScript
- **Hosting**: AWS S3 + CloudFront
- **Features**:
  - Coach dashboard
  - Practice plan viewer/editor
  - Formation visualizer
  - Player performance tracker
  - Chat interface for AI coaching assistant

### 2. Backend API
- **Technology**: Python 3.11+ with FastAPI
- **Hosting**: AWS Lambda (with Function URLs or API Gateway)
- **Components**:
  - API Gateway REST API
  - Lambda functions for business logic
  - Authentication/Authorization (AWS Cognito)

### 3. Agentic Layer (Amazon Bedrock AgentCore)
- **Primary Service**: Amazon Bedrock AgentCore
- **Agent Types**:
  1. **Practice Plan Generator Agent**
     - Generates age-appropriate practice plans
     - Considers skill level, team size, available equipment
     - Researches best practices for youth soccer training

  2. **Formation Advisor Agent**
     - Recommends formations based on player strengths
     - Considers age group and competitive level
     - Provides tactical advice

  3. **Individual Coaching Agent**
     - Analyzes player performance data
     - Provides personalized coaching recommendations
     - Adapts advice based on player age and skill level

  4. **Research Agent**
     - Retrieves age-appropriate coaching methodologies
     - Stays updated on youth soccer best practices
     - Sources information from coaching databases

### 4. Data Layer
- **Primary Database**: Amazon DynamoDB
- **Tables**:
  - `Coaches` - Coach profiles and preferences
  - `Teams` - Team information and rosters
  - `Players` - Player profiles and performance metrics
  - `PracticePlans` - Generated and saved practice plans
  - `Sessions` - Conversation history with agents
  - `Feedback` - Player performance feedback data

### 5. Storage
- **Amazon S3**:
  - Frontend static assets
  - Practice plan templates
  - Coaching resource documents
  - Player performance reports

### 6. Infrastructure
- **IaC Tool**: AWS CDK (Python)
- **Services**:
  - AWS Lambda (Compute)
  - Amazon API Gateway (API Management)
  - Amazon DynamoDB (Database)
  - Amazon S3 (Storage)
  - Amazon CloudFront (CDN)
  - Amazon Cognito (Authentication)
  - Amazon Bedrock (AI/ML)
  - AWS CloudWatch (Monitoring & Logging)

## Data Flow

```
User (Coach)
    ↓
CloudFront → S3 (Frontend)
    ↓
API Gateway → Lambda Functions
    ↓
Amazon Bedrock AgentCore
    ↓
DynamoDB ← → Lambda ← → S3
```

## Security

- **Authentication**: AWS Cognito User Pools
- **Authorization**: IAM roles and policies
- **API Security**: API Gateway with JWT authentication
- **Data Encryption**:
  - At rest: DynamoDB and S3 encryption
  - In transit: HTTPS/TLS

## Agent Workflows

### Practice Plan Generation Flow
1. Coach provides team details (age, skill level, session duration)
2. API Gateway receives request → Lambda function
3. Lambda invokes Practice Plan Generator Agent (Bedrock AgentCore)
4. Agent researches age-appropriate drills and exercises
5. Agent generates structured practice plan
6. Result stored in DynamoDB
7. Response returned to coach

### Individual Coaching Flow
1. Coach submits player performance feedback
2. API processes and stores feedback in DynamoDB
3. Individual Coaching Agent analyzes performance data
4. Agent generates personalized coaching recommendations
5. Recommendations displayed to coach with actionable advice

## Scalability Considerations

- **Serverless Architecture**: Auto-scaling Lambda functions
- **DynamoDB On-Demand**: Automatic scaling for database
- **CloudFront CDN**: Global content delivery
- **Agent Rate Limiting**: Managed through Bedrock quotas

## Development Phases

### Phase 1: Foundation (Current)
- Set up AWS infrastructure with CDK
- Implement basic backend API
- Create initial Bedrock AgentCore integration
- Build simple frontend prototype

### Phase 2: Core Agents
- Implement Practice Plan Generator Agent
- Implement Formation Advisor Agent
- Implement Individual Coaching Agent

### Phase 3: Enhancement
- Add Research Agent for continuous learning
- Implement advanced player analytics
- Create coach collaboration features

### Phase 4: Production Ready
- Security hardening
- Performance optimization
- CI/CD pipeline
- Monitoring and alerting
