#!/usr/bin/env node
import 'source-map-support/register';
import * as cdk from 'aws-cdk-lib';
import { PitchDoctorStack } from '../lib/pitch-doctor-stack';

const app = new cdk.App();

const env = {
  account: process.env.CDK_DEFAULT_ACCOUNT,
  region: process.env.CDK_DEFAULT_REGION || 'us-east-1',
};

new PitchDoctorStack(app, 'PitchDoctorStack', {
  env,
  description: 'Pitch Doctor - AI-powered youth soccer coaching assistant',
  tags: {
    Application: 'PitchDoctor',
    Environment: process.env.ENVIRONMENT || 'development',
  },
});

app.synth();
