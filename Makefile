
.DEFAULT_GOAL := help

COMPOSE := docker compose
BACKEND := backend
FRONTEND := frontend

.PHONY: help build up down restart rebuild logs ps \
        backend-shell frontend-shell test clean urls

help:
	@echo "House Price Prediction - Commands"
	@echo ""
	@echo "Docker:"
	@echo "  make build          Build images"
	@echo "  make up             Start services"
	@echo "  make down           Stop services"
	@echo "  make restart        Restart services"
	@echo "  make rebuild        Rebuild and start services"
	@echo "  make logs           Follow all logs"
	@echo "  make ps             Show running containers"
	@echo ""
	@echo "Development:"
	@echo "  make backend-shell  Open backend shell"
	@echo "  make frontend-shell Open frontend shell"
	@echo "  make test           Run backend tests"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean          Remove containers and orphans"
	@echo "  make urls           Show application URLs"

build:
	$(COMPOSE) build

up:
	$(COMPOSE) up -d

down:
	$(COMPOSE) down

restart:
	$(COMPOSE) restart

rebuild:
	$(COMPOSE) up -d --build

logs:
	$(COMPOSE) logs -f

ps:
	$(COMPOSE) ps

backend-shell:
	$(COMPOSE) exec $(BACKEND) bash

frontend-shell:
	$(COMPOSE) exec $(FRONTEND) bash

test:
	$(COMPOSE) exec $(BACKEND) pytest

clean:
	$(COMPOSE) down --remove-orphans

urls:
	@echo "Streamlit Dashboard: http://localhost:8501/dashboard"
	@echo "FastAPI:             http://localhost:8000"
	@echo "Swagger UI:          http://localhost:8000/docs"
