# Pitch Doctor - Frontend

React-based web application for Pitch Doctor coaching assistant.

## Overview

Modern, responsive web interface for:
- Generating practice plans
- Getting formation recommendations
- Analyzing player performance
- Managing teams and players

## Technology Stack

- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Router**: React Router
- **HTTP Client**: Axios
- **Hosting**: AWS S3 + CloudFront

## Prerequisites

- Node.js 18+ and npm
- Backend API deployed and running

## Installation

```bash
cd frontend
npm install
```

## Configuration

Create a `.env` file:

```env
VITE_API_URL=https://your-api-gateway-url.amazonaws.com/prod
```

## Development

```bash
# Start development server
npm run dev

# The app will be available at http://localhost:5173
```

## Building

```bash
# Build for production
npm run build

# Output will be in the `dist/` directory
```

## Deployment

### Deploy to S3

```bash
# Build the application
npm run build

# Upload to S3 (replace with your bucket name)
aws s3 sync dist/ s3://pitch-doctor-frontend-YOUR-ACCOUNT-ID --delete

# Invalidate CloudFront cache (replace with your distribution ID)
aws cloudfront create-invalidation --distribution-id YOUR-DISTRIBUTION-ID --paths "/*"
```

## Project Structure

```
frontend/
├── public/              # Static assets
├── src/
│   ├── components/      # React components
│   ├── pages/          # Page components
│   ├── services/       # API services
│   ├── utils/          # Utility functions
│   ├── App.tsx         # Main app component
│   └── main.tsx        # Entry point
├── index.html
├── package.json
└── vite.config.ts
```

## Features (To Be Implemented)

### Dashboard
- Overview of teams and recent activities
- Quick access to practice plans and formations

### Practice Plans
- Generate new practice plans with AI
- View and edit existing plans
- Filter by age group and skill level

### Formations
- Get formation recommendations
- Visual formation builder
- Save and share formations

### Player Management
- Add and manage players
- Track performance metrics
- View coaching recommendations

### Team Management
- Create and manage teams
- View team roster
- Team statistics

## Development Guidelines

- Use TypeScript for type safety
- Follow React best practices and hooks patterns
- Keep components small and reusable
- Use meaningful variable and function names
- Write clean, maintainable code

## Testing

(To be implemented)

```bash
npm run test
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

[License information]
