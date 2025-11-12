lint:
	ruff format .
	ruff check --fix .

migrate:
	alembic upgrade head

build:
	docker build -f Dockerfile.api -t api:latest .
	docker build -f Dockerfile.bot -t bot:latest .

up:
	docker compose up -d

down:
	docker compose down

up_tdb:
	docker run -d -p "5431:5432" --rm --name tdb -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=tdb postgres