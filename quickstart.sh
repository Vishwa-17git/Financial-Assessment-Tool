#!/bin/bash
# Quick start script for Financial Health Assessment Tool

echo "╔════════════════════════════════════════════════════════════╗"
echo "║  Financial Health Assessment Tool - Quick Start           ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check if Docker is available
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "   https://docs.docker.com/get-docker/"
    exit 1
fi

echo "🐳 Starting services with Docker Compose..."
echo ""

# Start services
docker-compose up -d

# Wait for database to be ready
echo "⏳ Waiting for database to be ready (30 seconds)..."
sleep 30

# Run migrations
echo "📦 Running database migrations..."
docker-compose exec -T backend bash -c \
    "source venv/bin/activate && alembic upgrade head"

# Check if services are running
echo ""
echo "✅ Services Started!"
echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║  Access the application:                                   ║"
echo "║                                                            ║"
echo "║  🌐 Frontend:  http://localhost:3000                       ║"
echo "║  🔌 Backend:   http://localhost:8000                       ║"
echo "║  📚 API Docs:  http://localhost:8000/docs                  ║"
echo "║  🗄️  Database:  localhost:5432                              ║"
echo "║                                                            ║"
echo "║  Default credentials:                                      ║"
echo "║  - Database user: healthcare                              ║"
echo "║  - Database password: secure_password_123                 ║"
echo "║                                                            ║"
echo "║  To view logs:                                             ║"
echo "║  - All: docker-compose logs -f                            ║"
echo "║  - Backend: docker-compose logs -f backend                ║"
echo "║  - Frontend: docker-compose logs -f frontend              ║"
echo "║                                                            ║"
echo "║  To stop:                                                  ║"
echo "║  - docker-compose down                                    ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Happy hacking! 🚀"
