# Pitch Doctor ⚽

An AI-powered coaching assistant for youth soccer coaches, built with Amazon Bedrock AgentCore.

## Overview

Pitch Doctor helps youth soccer coaches by providing:
- **AI-Generated Practice Plans**: Age-appropriate training sessions tailored to your team's skill level
- **Formation Recommendations**: Strategic formation advice based on player strengths and game situations
- **Individual Coaching Advice**: Personalized player development recommendations based on performance feedback
- **Research-Backed Guidance**: Access to age-appropriate coaching methodologies and best practices

## Features

### 🎯 Practice Plan Generator
Generate comprehensive practice plans that include:
- Warm-up exercises
- Skill-specific drills
- Small-sided games
- Cool-down activities
- Equipment requirements
- Age-appropriate progressions

### 📋 Formation Advisor
Get intelligent formation recommendations considering:
- Player positions and strengths
- Age group tactical appropriateness
- Team size and composition
- Opponent analysis (optional)

### 👤 Individual Player Coaching
Receive personalized coaching advice based on:
- Player performance feedback
- Skill development tracking
- Age-specific milestones
- Position-specific training needs

### 🔬 AI-Powered Research
Agents continuously research and incorporate:
- Current youth soccer coaching best practices
- Age-appropriate development guidelines
- Tactical and technical innovations
- Positive coaching methodologies

## Technology Stack

### Frontend
- **Framework**: React with TypeScript
- **Hosting**: AWS S3 + CloudFront
- **UI Library**: Modern component library (TBD)

### Backend
- **Language**: Python 3.11+
- **Framework**: FastAPI
- **Compute**: AWS Lambda
- **API**: Amazon API Gateway

### AI/ML
- **Core**: Amazon Bedrock AgentCore
- **Models**: Claude (via Bedrock)
- **Agents**: Custom agents for practice planning, formation advice, and player coaching

### Data & Storage
- **Database**: Amazon DynamoDB
- **Storage**: Amazon S3
- **Authentication**: Amazon Cognito

### Infrastructure
- **IaC**: AWS CDK (Python)
- **Monitoring**: AWS CloudWatch

## Project Structure

```
pitch-doctor/
├── backend/                 # Backend API and Lambda functions
│   ├── src/
│   │   ├── agents/         # Bedrock AgentCore implementations
│   │   ├── api/            # API endpoints
│   │   ├── models/         # Data models
│   │   └── utils/          # Utility functions
│   ├── tests/
│   └── requirements.txt
├── frontend/               # React web application
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── utils/
│   ├── public/
│   └── package.json
├── infrastructure/         # AWS CDK infrastructure code
│   ├── lib/
│   ├── bin/
│   └── cdk.json
├── docs/                   # Additional documentation
└── scripts/                # Deployment and utility scripts
```

## Getting Started

### Prerequisites
- AWS Account with appropriate permissions
- AWS CLI configured
- Node.js 18+ and npm
- Python 3.11+
- AWS CDK CLI

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd pitch-doctor
```

2. Install backend dependencies:
```bash
cd backend
pip install -r requirements.txt
```

3. Install frontend dependencies:
```bash
cd frontend
npm install
```

4. Install infrastructure dependencies:
```bash
cd infrastructure
npm install
```

### Local Development

See individual component READMEs for detailed development instructions:
- [Backend Development](./backend/README.md)
- [Frontend Development](./frontend/README.md)
- [Infrastructure Setup](./infrastructure/README.md)

### Deployment

Deploy to AWS using CDK:
```bash
cd infrastructure
cdk deploy
```

## Architecture

See [ARCHITECTURE.md](./ARCHITECTURE.md) for detailed system architecture documentation.

## Security

- Authentication via AWS Cognito
- API security through API Gateway with JWT tokens
- Encryption at rest (DynamoDB, S3)
- Encryption in transit (HTTPS/TLS)
- IAM role-based access control

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

## License

[License information to be added]

## Support

For issues, questions, or suggestions, please open an issue in the GitHub repository.

## Acknowledgments

Built with Amazon Bedrock AgentCore to provide intelligent, context-aware coaching assistance for youth soccer development.
