"""Scan Service - FastAPI application."""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from libs.common.logging import get_logger

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan handler."""
    logger.info("Starting Scan Service...")
    yield
    logger.info("Shutting down Scan Service...")


app = FastAPI(
    title="CodeGuard AI - Scan Service",
    description="Code scanning and vulnerability detection",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint."""
    return {"status": "healthy", "service": "scan-service"}


from .api import scans, vulnerabilities, rules

app.include_router(scans.router, prefix="/api/v1/scans", tags=["scans"])
app.include_router(vulnerabilities.router, prefix="/api/v1/vulnerabilities", tags=["vulnerabilities"])
app.include_router(rules.router, prefix="/api/v1/rules", tags=["rules"])
