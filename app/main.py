from fastapi import FastAPI

app = FastAPI(title="Hello FastAPI")


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    """Lightweight readiness endpoint for orchestrators and tests."""
    return {"status": "ok"}


@app.get("/", tags=["root"])
def read_root() -> dict[str, str]:
    """Hello world entrypoint."""
    return {"message": "Hello, FastAPI!"}
