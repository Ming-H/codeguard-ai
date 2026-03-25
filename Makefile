.PHONY: install dev test build clean

# Backend
install-backend:
	cd backend && uv sync

dev-backend:
	cd backend/user-service && uv run uvicorn app.main:app --reload --port 8001
	cd backend/scan-service && uv run uvicorn app.main:app --reload --port 8002

# Frontend
install-frontend:
	cd frontend && npm install

dev-frontend:
	cd frontend && npm run dev

# Docker
docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

# Test
test-backend:
	cd backend && uv run pytest

test-frontend:
	cd frontend && npm run test

# Build
build:
	docker build -t codeguard-ai:latest .

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name "node_modules" -exec rm -rf {} +
	find . -type d -name ".venv" -exec rm -rf {} +
