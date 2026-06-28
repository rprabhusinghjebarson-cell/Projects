"""Minimal FastAPI app for demos and capstone prototypes."""

from fastapi import FastAPI

from src import __version__

app = FastAPI(
    title="IITM Pravartak Agentic AI",
    description="Starter API for Agentic AI experiments and capstone work.",
    version=__version__,
)


@app.get("/")
def root() -> dict[str, str]:
    """Return a small welcome payload."""
    return {"message": "IITM Pravartak Agentic AI API", "version": __version__}


@app.get("/health")
def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "ok"}
