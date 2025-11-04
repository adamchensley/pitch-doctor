# Pitch Doctor - Infrastructure

AWS CDK infrastructure for Pitch Doctor application.

## Overview

This CDK application provisions all required AWS resources for Pitch Doctor:

- **DynamoDB Tables**: For storing teams, players, practice plans, formations, and coaching analyses
- **Lambda Function**: Backend API with FastAPI
- **API Gateway**: REST API endpoint
- **S3 Bucket**: Frontend hosting
- **CloudFront**: CDN for frontend distribution
- **IAM Roles**: Permissions for Lambda to access Bedrock and DynamoDB

## Prerequisites

- AWS CLI configured with appropriate credentials
- Node.js 18+ and npm
- AWS CDK CLI: `npm install -g aws-cdk`
- Docker (for Lambda bundling)

## Installation

```bash
cd infrastructure
npm install
```

## Configuration

Set AWS credentials and region:

```bash
export AWS_PROFILE=your-profile
export AWS_REGION=us-east-1
```

## Deployment

### Bootstrap CDK (First time only)

```bash
cdk bootstrap
```

### Deploy the Stack

```bash
# See what will be deployed
cdk diff

# Deploy
cdk deploy

# Or deploy with approval bypass
cdk deploy --require-approval never
```

### Deployment Output

After deployment, the stack will output:

- **ApiUrl**: The API Gateway endpoint URL
- **DistributionUrl**: CloudFront distribution URL for the frontend
- **FrontendBucketName**: S3 bucket name for frontend assets
- **DistributionId**: CloudFront distribution ID

## Stack Resources

### DynamoDB Tables

| Table Name | Partition Key | GSI |
|------------|--------------|-----|
| pitch-doctor-practice-plans | plan_id | team-id-index |
| pitch-doctor-formations | formation_id | team-id-index |
| pitch-doctor-coaching-analyses | analysis_id | player-id-index |
| pitch-doctor-teams | team_id | coach-id-index |
| pitch-doctor-players | player_id | team-id-index |

### Lambda Function

- **Runtime**: Python 3.11
- **Memory**: 512 MB
- **Timeout**: 60 seconds
- **Handler**: Mangum adapter for FastAPI

### API Gateway

- **Type**: REST API
- **Stage**: prod
- **CORS**: Enabled for all origins (configure for production)

### S3 + CloudFront

- **S3**: Frontend assets storage
- **CloudFront**: Global CDN distribution
- **Security**: Origin Access Control (OAC) for secure S3 access

## Development

### Testing Changes

```bash
# Compile TypeScript
npm run build

# Watch mode for development
npm run watch

# Synthesize CloudFormation template
npm run synth
```

### Updating the Stack

After making changes:

```bash
cdk diff    # Review changes
cdk deploy  # Deploy changes
```

## Destroy Stack

**WARNING**: This will delete all resources including databases.

```bash
cdk destroy
```

Note: Tables with `RETAIN` removal policy will not be deleted and must be removed manually if desired.

## Cost Considerations

Main costs:

- **Lambda**: Pay per invocation and compute time
- **DynamoDB**: On-demand billing (pay per request)
- **API Gateway**: Per API call
- **CloudFront**: Data transfer and requests
- **Bedrock**: Pay per model invocation

Estimate monthly cost: $10-50 for development, scales with usage.

## Security

- All DynamoDB tables use encryption at rest
- S3 bucket blocks public access
- CloudFront uses HTTPS only
- Lambda has minimal IAM permissions
- API Gateway can be configured with authentication (Cognito)

## Monitoring

- CloudWatch Logs for Lambda function
- API Gateway request/error metrics
- DynamoDB capacity metrics
- CloudFront distribution metrics

## Troubleshooting

### Lambda Timeout

If API requests are timing out:
- Increase Lambda timeout in `pitch-doctor-stack.ts`
- Check CloudWatch Logs for errors

### Bedrock Access Denied

Ensure:
- Bedrock is available in your region
- IAM role has `bedrock:InvokeModel` permission
- Model ID is correct in environment variables

### DynamoDB Access Errors

- Verify table names match the prefix
- Check IAM role has read/write permissions
- Ensure GSI names are correct

## Next Steps

1. Deploy the stack: `cdk deploy`
2. Note the API URL from the output
3. Build and deploy the frontend to S3
4. Test the API endpoints
5. Configure custom domain (optional)
6. Set up AWS Cognito for authentication (optional)
