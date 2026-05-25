.PHONY: dev docker-up docker-down

dev:
	.venv/bin/uvicorn main:app --reload --host 0.0.0.0 --port 8000

docker-build:
	docker compose build

docker-up:
	docker compose up -d

docker-down:
	docker compose down

kill-port:
	fuser -k 8000/tcp || true
