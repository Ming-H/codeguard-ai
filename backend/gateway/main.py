"""API Gateway for CodeGuard AI."""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import httpx

from libs.common.logging import get_logger
from libs.common.exceptions import CodeGuardError

logger = get_logger(__name__)

# Service URLs
SERVICES = {
    "user": "http://localhost:8001",
    "scan": "http://localhost:8002",
    "billing": "http://localhost:8003",
}


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan handler."""
    logger.info("Starting API Gateway...")
    app.state.http_client = httpx.AsyncClient(timeout=30.0)
    yield
    await app.state.http_client.aclose()
    logger.info("Shutting down API Gateway...")


app = FastAPI(
    title="CodeGuard AI - API Gateway",
    description="Unified API Gateway for CodeGuard AI services",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check
@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint."""
    return {"status": "healthy", "service": "api-gateway"}


# Proxy routes to services
@app.api_route("/api/v1/auth/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_auth(request: Request, path: str) -> Response:
    """Proxy auth requests to user service."""
    return await proxy_request(request, "user", f"/api/v1/auth/{path}")


@app.api_route("/api/v1/users/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_users(request: Request, path: str) -> Response:
    """Proxy user requests to user service."""
    return await proxy_request(request, "user", f"/api/v1/users/{path}")


@app.api_route("/api/v1/organizations/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_organizations(request: Request, path: str) -> Response:
    """Proxy organization requests to user service."""
    return await proxy_request(request, "user", f"/api/v1/organizations/{path}")


@app.api_route("/api/v1/projects/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_projects(request: Request, path: str) -> Response:
    """Proxy project requests to user service."""
    return await proxy_request(request, "user", f"/api/v1/projects/{path}")


@app.api_route("/api/v1/scans/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_scans(request: Request, path: str) -> Response:
    """Proxy scan requests to scan service."""
    return await proxy_request(request, "scan", f"/api/v1/scans/{path}")


@app.api_route("/api/v1/vulnerabilities/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_vulnerabilities(request: Request, path: str) -> Response:
    """Proxy vulnerability requests to scan service."""
    return await proxy_request(request, "scan", f"/api/v1/vulnerabilities/{path}")


@app.api_route("/api/v1/rules/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_rules(request: Request, path: str) -> Response:
    """Proxy rules requests to scan service."""
    return await proxy_request(request, "scan", f"/api/v1/rules/{path}")


async def proxy_request(
    request: Request,
    service: str,
    path: str,
) -> Response:
    """Proxy request to backend service."""
    client: httpx.AsyncClient = request.app.state.http_client
    service_url = SERVICES.get(service)

    if not service_url:
        return JSONResponse(
            status_code=503,
            content={"error": f"Service {service} not available"},
        )

    # Build target URL
    url = f"{service_url}{path}"
    if request.url.query:
        url += f"?{request.url.query}"

    # Forward headers
    headers = dict(request.headers)
    headers.pop("host", None)

    try:
        # Make request to backend
        response = await client.request(
            method=request.method,
            url=url,
            headers=headers,
            content=await request.body(),
        )

        # Return response
        return Response(
            content=response.content,
            status_code=response.status_code,
            headers=dict(response.headers),
            media_type=response.headers.get("content-type"),
        )
    except httpx.RequestError as e:
        logger.error(f"Proxy error: {e}")
        return JSONResponse(
            status_code=503,
            content={"error": f"Service unavailable: {str(e)}"},
        )


# Error handlers
@app.exception_handler(CodeGuardError)
async def codeguard_error_handler(request: Request, exc: CodeGuardError) -> JSONResponse:
    """Handle CodeGuard errors."""
    return JSONResponse(
        status_code=400,
        content=exc.to_dict(),
    )


@app.exception_handler(Exception)
async def general_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle general errors."""
    logger.exception(f"Unhandled error: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "An internal error occurred",
            },
        },
    )


# Root endpoint
@app.get("/")
async def root() -> dict:
    """Root endpoint with API info."""
    return {
        "name": "CodeGuard AI API",
        "version": "0.1.0",
        "docs": "/docs",
        "health": "/health",
    }
