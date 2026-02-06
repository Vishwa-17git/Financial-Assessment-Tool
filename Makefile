.help:
	@echo "Financial Health Assessment Tool - Development Commands"
	@echo ""
	@echo "Backend:"
	@echo "  make backend-setup     - Install backend dependencies"
	@echo "  make backend-dev       - Run backend development server"
	@echo "  make backend-test      - Run backend tests"
	@echo "  make backend-migrate   - Run database migrations"
	@echo ""
	@echo "Frontend:"
	@echo "  make frontend-setup    - Install frontend dependencies"
	@echo "  make frontend-dev      - Run frontend development server"
	@echo "  make frontend-build    - Build frontend for production"
	@echo "  make frontend-test     - Run frontend tests"
	@echo ""
	@echo "Database:"
	@echo "  make db-start          - Start PostgreSQL (Docker)"
	@echo "  make db-stop           - Stop PostgreSQL"
	@echo "  make db-reset          - Reset database to clean state"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-up         - Start all services with Docker Compose"
	@echo "  make docker-down       - Stop all services"
	@echo "  make docker-logs       - View Docker logs"
	@echo ""
	@echo "Utilities:"
	@echo "  make setup             - Initial setup (install all dependencies)"
	@echo "  make clean             - Clean build artifacts"

setup:
	@echo "Running initial setup..."
	python setup.py

backend-setup:
	cd backend && python -m venv venv
	cd backend && source venv/bin/activate && pip install -r requirements.txt
	cd backend && cp .env.example .env
	@echo "✅ Backend setup complete. Edit backend/.env with your secrets."

backend-dev:
	cd backend && source venv/bin/activate && uvicorn app:app --reload

backend-test:
	cd backend && source venv/bin/activate && pytest -v

backend-migrate:
	cd backend && source venv/bin/activate && alembic upgrade head

frontend-setup:
	cd frontend && npm install

frontend-dev:
	cd frontend && npm run dev

frontend-build:
	cd frontend && npm run build

frontend-test:
	cd frontend && npm test

db-start:
	docker run --name financial_health_db \
		-e POSTGRES_USER=healthcare \
		-e POSTGRES_PASSWORD=secure_password_123 \
		-e POSTGRES_DB=financial_health \
		-p 5432:5432 \
		-d postgres:15-alpine

db-stop:
	docker stop financial_health_db
	docker rm financial_health_db

db-reset:
	docker-compose down -v
	docker-compose up db -d

docker-up:
	docker-compose up -d
	@echo "✅ Services starting. Wait 30 seconds for database to be ready."
	@echo "   API: http://localhost:8000"
	@echo "   Frontend: http://localhost:3000"

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

docker-logs-backend:
	docker-compose logs -f backend

docker-logs-frontend:
	docker-compose logs -f frontend

clean:
	find . -name "__pycache__" -type d -exec rm -rf {} +
	find . -name "*.pyc" -delete
	find . -name ".coverage" -delete
	find . -name "dist" -type d -exec rm -rf {} +
	find . -name "build" -type d -exec rm -rf {} +
	find . -name "node_modules" -type d -exec rm -rf {} +
	cd frontend && rm -rf .next

logs-all:
	docker-compose logs -f

ps:
	docker-compose ps

.PHONY: help backend-setup backend-dev backend-test backend-migrate \
        frontend-setup frontend-dev frontend-build frontend-test \
        db-start db-stop db-reset \
        docker-up docker-down docker-logs setup clean logs-all ps
