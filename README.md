# Hello FastAPI

Simple “hello world” FastAPI service with Docker tooling and a minimal test suite.

## Local development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Visit http://localhost:8000 for the hello endpoint or http://localhost:8000/docs for the interactive Swagger UI.

## Run the tests

```bash
pytest
```

## Docker usage

### Build & run directly

```bash
docker build -t hello-fastapi .
docker run -p 8000:8000 hello-fastapi
```

### docker compose (live reload + volume mount)

```bash
docker compose up --build
```

The container listens on port 8000 and reloads automatically when files in `./app` change.
