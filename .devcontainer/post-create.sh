#!/bin/bash

# Post-create script that runs after the dev container is created
# This installs dependencies for both frontend and backend

set -e

echo "🚀 Setting up SQ DevOps Assignment development environment..."

# Navigate to frontend and install dependencies
if [ -d "frontend" ]; then
    echo "📦 Installing frontend dependencies..."
    cd frontend
    npm install
    cd ..
    echo "✅ Frontend dependencies installed"
fi

# Install Playwright browsers for E2E testing
if [ -d "frontend" ]; then
    echo "🎭 Installing Playwright browsers..."
    cd frontend
    npx playwright install --with-deps chromium
    cd ..
    echo "✅ Playwright browsers installed"
fi

# Build backend (skip tests for faster setup)
if [ -d "backend" ]; then
    echo "🏗️  Building backend..."
    cd backend
    ./gradlew build -x test
    cd ..
    echo "✅ Backend built successfully"
fi

echo ""
echo "✨ Development environment is ready!"
echo ""
echo "📚 Quick Start:"
echo "  Backend:  cd backend && ./gradlew bootRun"
echo "  Frontend: cd frontend && npm run dev"
echo ""
echo "🧪 Testing:"
echo "  Backend:  cd backend && ./gradlew test"
echo "  Frontend: cd frontend && npm test"
echo ""
