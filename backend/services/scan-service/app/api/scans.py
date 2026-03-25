"""Scan API endpoints."""

from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status

from libs.auth.dependencies import CurrentUserId

from ...user_service.app.schemas import APIResponse, ScanCreate, ScanResponse
from ..services.scan_service import ScanService

router = APIRouter()
scan_service = ScanService()


@router.post("", response_model=ScanResponse, status_code=status.HTTP_201_CREATED)
async def create_scan(
    current_user_id: CurrentUserId,
    scan_data: ScanCreate,
    background_tasks: BackgroundTasks,
) -> ScanResponse:
    """Create a new scan task."""
    scan = await scan_service.create_scan(
        project_id=scan_data.project_id,
        user_id=current_user_id,
        scan_type=scan_data.scan_type,
        branch=scan_data.branch,
        commit_sha=scan_data.commit_sha,
        base_commit=scan_data.base_commit,
    )

    # Start scan in background
    background_tasks.add_task(
        scan_service.execute_scan,
        scan_id=scan.id,
    )

    return ScanResponse.model_validate(scan)


@router.get("/{scan_id}", response_model=ScanResponse)
async def get_scan(
    current_user_id: CurrentUserId,
    scan_id: str,
) -> ScanResponse:
    """Get scan details."""
    scan = await scan_service.get_scan(scan_id, current_user_id)
    if not scan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scan not found",
        )
    return ScanResponse.model_validate(scan)


@router.delete("/{scan_id}", status_code=status.HTTP_204_NO_CONTENT)
async def cancel_scan(
    current_user_id: CurrentUserId,
    scan_id: str,
) -> None:
    """Cancel a running scan."""
    await scan_service.cancel_scan(scan_id, current_user_id)


@router.get("/{scan_id}/results", response_model=APIResponse)
async def get_scan_results(
    current_user_id: CurrentUserId,
    scan_id: str,
    severity: str | None = None,
    status_filter: str | None = None,
    page: int = 1,
    page_size: int = 20,
) -> APIResponse:
    """Get scan results (vulnerabilities)."""
    vulnerabilities, total = await scan_service.get_scan_results(
        scan_id=scan_id,
        user_id=current_user_id,
        severity=severity,
        status=status_filter,
        page=page,
        page_size=page_size,
    )
    return APIResponse(
        data={
            "items": vulnerabilities,
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": (total + page_size - 1) // page_size,
            },
        }
    )


@router.get("/{scan_id}/summary")
async def get_scan_summary(
    current_user_id: CurrentUserId,
    scan_id: str,
) -> dict:
    """Get scan summary statistics."""
    summary = await scan_service.get_scan_summary(scan_id, current_user_id)
    return summary
