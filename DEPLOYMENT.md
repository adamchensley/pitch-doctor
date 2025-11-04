# Pitch Doctor - Deployment Guide

Complete guide to deploying Pitch Doctor to AWS.

## Prerequisites

Before deploying, ensure you have:

1. **AWS Account** with appropriate permissions
2. **AWS CLI** installed and configured
   ```bash
   aws configure
   ```
3. **Node.js 18+** and npm
4. **Python 3.11+**
5. **AWS CDK CLI**
   ```bash
   npm install -g aws-cdk
   ```
6. **Docker** (for Lambda bundling)
7. **Amazon Bedrock Access** - Ensure Bedrock is enabled in your AWS account

## Step 1: Clone and Setup

```bash
# Clone the repository
git clone <repository-url>
cd pitch-doctor

# Install backend dependencies
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ..

# Install infrastructure dependencies
cd infrastructure
npm install
cd ..

# Install frontend dependencies
cd frontend
npm install
cd ..
```

## Step 2: Configure AWS Region

```bash
# Set your preferred AWS region
export AWS_REGION=us-east-1
export AWS_DEFAULT_REGION=us-east-1
```

## Step 3: Enable Amazon Bedrock

1. Go to AWS Console → Amazon Bedrock
2. Navigate to "Model access" in the left sidebar
3. Click "Manage model access"
4. Enable access to **Claude 3 Sonnet** (or your preferred model)
5. Wait for access to be granted (usually takes a few minutes)

## Step 4: Bootstrap CDK (First Time Only)

```bash
cd infrastructure
cdk bootstrap
```

This creates the necessary S3 bucket and IAM roles for CDK deployments.

## Step 5: Review Infrastructure

```bash
# Review what will be created
cd infrastructure
cdk diff
```

This shows all resources that will be created:
- 5 DynamoDB tables
- Lambda function for API
- API Gateway
- S3 bucket for frontend
- CloudFront distribution
- IAM roles and policies

## Step 6: Deploy Backend Infrastructure

```bash
# Deploy the CDK stack
cd infrastructure
cdk deploy

# Approve the IAM changes when prompted
# This will take 5-10 minutes
```

**Save the outputs!** You'll need:
- `ApiUrl` - API Gateway endpoint
- `FrontendBucketName` - S3 bucket for frontend
- `DistributionId` - CloudFront distribution ID
- `DistributionUrl` - CloudFront URL

## Step 7: Test the API

```bash
# Test the health endpoint
curl https://<your-api-url>/health

# Expected response:
# {"status":"healthy","version":"1.0.0","environment":"production"}
```

## Step 8: Test the AI Agents

### Test Practice Plan Generation

```bash
curl -X POST https://<your-api-url>/api/practice-plans/generate \
  -H "Content-Type: application/json" \
  -d '{
    "team_id": "test-team-1",
    "age_group": "U10",
    "skill_level": "intermediate",
    "duration": 60,
    "focus_areas": ["passing", "dribbling"],
    "player_count": 12,
    "available_equipment": ["balls", "cones", "goals"]
  }'
```

### Test Formation Recommendation

```bash
curl -X POST https://<your-api-url>/api/formations/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "team_id": "test-team-1",
    "age_group": "U12",
    "player_count": 9,
    "game_situation": "balanced"
  }'
```

## Step 9: Build Frontend

```bash
cd frontend

# Create .env file with API URL
echo "VITE_API_URL=https://<your-api-url>" > .env

# Build the application
npm run build
```

## Step 10: Deploy Frontend

```bash
# From the frontend directory
aws s3 sync dist/ s3://<your-frontend-bucket-name> --delete

# Invalidate CloudFront cache
aws cloudfront create-invalidation \
  --distribution-id <your-distribution-id> \
  --paths "/*"
```

## Step 11: Access Your Application

Open your browser to the CloudFront URL from the deployment outputs:
```
https://<distribution-id>.cloudfront.net
```

## Cost Estimates

Expected monthly costs (low usage):

| Service | Estimated Cost |
|---------|---------------|
| Lambda | $1-5 |
| DynamoDB | $2-10 |
| API Gateway | $1-5 |
| CloudFront | $1-5 |
| S3 | < $1 |
| Bedrock (Claude) | $5-20 (varies by usage) |
| **Total** | **$10-50/month** |

Costs scale with usage. Monitor via AWS Cost Explorer.

## Monitoring and Logs

### View Lambda Logs

```bash
# Via AWS CLI
aws logs tail /aws/lambda/pitch-doctor-api --follow

# Or in AWS Console
# CloudWatch → Log Groups → /aws/lambda/pitch-doctor-api
```

### View API Gateway Metrics

AWS Console → API Gateway → pitch-doctor-api → Dashboard

### View DynamoDB Metrics

AWS Console → DynamoDB → Tables → Select a table → Metrics

## Updating the Application

### Update Backend Code

```bash
cd infrastructure
cdk deploy
```

The Lambda function will automatically be updated with the latest backend code.

### Update Frontend

```bash
cd frontend
npm run build
aws s3 sync dist/ s3://<bucket-name> --delete
aws cloudfront create-invalidation --distribution-id <id> --paths "/*"
```

## Troubleshooting

### Lambda Timeout Errors

Increase timeout in `infrastructure/lib/pitch-doctor-stack.ts`:
```typescript
timeout: cdk.Duration.seconds(120),  // Increase from 60
```

Then redeploy: `cdk deploy`

### Bedrock Access Denied

1. Verify model access is enabled in Bedrock console
2. Check IAM role has `bedrock:InvokeModel` permission
3. Verify correct region and model ID

### API Returns 502 Error

Check Lambda logs:
```bash
aws logs tail /aws/lambda/pitch-doctor-api --follow
```

Common causes:
- Missing dependencies
- Python import errors
- DynamoDB permissions issues

### Frontend Not Loading

1. Check S3 upload was successful
2. Verify CloudFront invalidation completed
3. Check browser console for errors
4. Verify API URL in frontend `.env`

## Security Recommendations

### Production Deployment

1. **Enable AWS Cognito** for authentication
2. **Configure CORS** properly in API Gateway
3. **Use Custom Domain** for API and frontend
4. **Enable WAF** on CloudFront and API Gateway
5. **Set up CloudWatch Alarms** for monitoring
6. **Enable AWS CloudTrail** for audit logging
7. **Use Secrets Manager** for sensitive configuration
8. **Implement Rate Limiting** in API Gateway

### API Gateway Authentication

Update `infrastructure/lib/pitch-doctor-stack.ts` to add Cognito:
```typescript
// Add Cognito User Pool
const userPool = new cognito.UserPool(this, 'UserPool', {
  // configuration
});

// Add authorizer to API Gateway
const authorizer = new apigateway.CognitoUserPoolsAuthorizer(this, 'Authorizer', {
  cognitoUserPools: [userPool],
});
```

## Cleanup

To remove all resources:

```bash
cd infrastructure
cdk destroy
```

**Note**: DynamoDB tables have `RETAIN` policy and must be deleted manually if desired.

## Support

For issues or questions:
- Check CloudWatch Logs for errors
- Review AWS service quotas
- Consult AWS Bedrock documentation
- Open an issue in the repository

## Next Steps

1. Implement authentication with AWS Cognito
2. Build out full frontend features
3. Add more agent capabilities
4. Set up CI/CD pipeline
5. Configure custom domain
6. Add monitoring and alerting
7. Implement rate limiting
8. Add user feedback collection
