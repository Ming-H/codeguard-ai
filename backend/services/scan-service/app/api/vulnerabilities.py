"""Vulnerability API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from libs.auth.dependencies import CurrentUserId

from ...user_service.app.schemas import APIResponse, VulnerabilityResponse
from ..services.vulnerability_service import VulnerabilityService

router = APIRouter()
vuln_service = VulnerabilityService()


@router.get("/{vuln_id}", response_model=VulnerabilityResponse)
async def get_vulnerability(
    current_user_id: CurrentUserId,
    vuln_id: str,
) -> VulnerabilityResponse:
    """Get vulnerability details."""
    vuln = await vuln_service.get_vulnerability(vuln_id, current_user_id)
    if not vuln:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vulnerability not found",
        )
    return VulnerabilityResponse.model_validate(vuln)


@router.post("/{vuln_id}/analyze")
async def analyze_vulnerability(
    current_user_id: CurrentUserId,
    vuln_id: str,
) -> dict:
    """Request AI deep analysis of vulnerability."""
    analysis = await vuln_service.analyze_vulnerability(vuln_id, current_user_id)
    return analysis


@router.get("/{vuln_id}/fixes")
async def get_fix_suggestions(
    current_user_id: CurrentUserId,
    vuln_id: str,
) -> list:
    """Get AI-generated fix suggestions."""
    fixes = await vuln_service.get_fix_suggestions(vuln_id, current_user_id)
    return fixes


@router.put("/{vuln_id}/status")
async def update_vulnerability_status(
    current_user_id: CurrentUserId,
    vuln_id: str,
    new_status: str,
    assigned_to: str | None = None,
) -> dict:
    """Update vulnerability status."""
    await vuln_service.update_status(
        vuln_id=vuln_id,
        user_id=current_user_id,
        new_status=new_status,
        assigned_to=assigned_to,
    )
    return {"message": "Status updated successfully"}


@router.post("/{vuln_id}/comments")
async def add_comment(
    current_user_id: CurrentUserId,
    vuln_id: str,
    content: str,
) -> dict:
    """Add a comment to vulnerability."""
    comment = await vuln_service.add_comment(
        vuln_id=vuln_id,
        user_id=current_user_id,
        content=content,
    )
    return comment
