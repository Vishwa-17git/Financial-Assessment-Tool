@echo off
REM Quick start script for Financial Health Assessment Tool (Windows)

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  Financial Health Assessment Tool - Quick Start (Windows)  ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check if Docker is available
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not installed. Please install Docker for Windows.
    echo    https://docs.docker.com/get-docker/
    pause
    exit /b 1
)

echo 🐳 Starting services with Docker Compose...
echo.

REM Start services
docker-compose up -d

REM Wait for database to be ready
echo ⏳ Waiting for database to be ready (30 seconds)...
timeout /t 30 /nobreak

REM Run migrations
echo 📦 Running database migrations...
docker-compose exec backend bash -c "source venv/bin/activate && alembic upgrade head"

echo.
echo ✅ Services Started!
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  Access the application:                                   ║
echo ║                                                            ║
echo ║  🌐 Frontend:  http://localhost:3000                       ║
echo ║  🔌 Backend:   http://localhost:8000                       ║
echo ║  📚 API Docs:  http://localhost:8000/docs                  ║
echo ║                                                            ║
echo ║  To view logs:                                             ║
echo ║  - All: docker-compose logs -f                            ║
echo ║  - Backend: docker-compose logs -f backend                ║
echo ║  - Frontend: docker-compose logs -f frontend              ║
echo ║                                                            ║
echo ║  To stop: docker-compose down                             ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo Happy hacking! 🚀
echo.
pause
