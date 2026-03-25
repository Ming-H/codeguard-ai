"""Project API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from libs.auth.dependencies import CurrentUserId

from ..schemas import (
    APIResponse,
    ProjectCreate,
    ProjectResponse,
    ScanResponse,
)
from ..services.project_service import ProjectService

router = APIRouter()
project_service = ProjectService()


@router.get("", response_model=APIResponse)
async def list_projects(
    current_user_id: CurrentUserId,
    org_id: str | None = None,
    page: int = 1,
    page_size: int = 20,
) -> APIResponse:
    """List projects."""
    projects, total = await project_service.list_projects(
        user_id=current_user_id,
        org_id=org_id,
        page=page,
        page_size=page_size,
    )
    return APIResponse(
        data={
            "items": [ProjectResponse.model_validate(p) for p in projects],
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": (total + page_size - 1) // page_size,
            },
        }
    )


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(
    current_user_id: CurrentUserId,
    project_data: ProjectCreate,
) -> ProjectResponse:
    """Create a new project."""
    project = await project_service.create_project(
        org_id=project_data.org_id,
        name=project_data.name,
        description=project_data.description,
        created_by=current_user_id,
    )
    return ProjectResponse.model_validate(project)


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(
    current_user_id: CurrentUserId,
    project_id: str,
) -> ProjectResponse:
    """Get project details."""
    project = await project_service.get_project(project_id, current_user_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    return ProjectResponse.model_validate(project)


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(
    current_user_id: CurrentUserId,
    project_id: str,
    name: str | None = None,
    description: str | None = None,
) -> ProjectResponse:
    """Update project."""
    project = await project_service.update_project(
        project_id=project_id,
        user_id=current_user_id,
        name=name,
        description=description,
    )
    return ProjectResponse.model_validate(project)


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(
    current_user_id: CurrentUserId,
    project_id: str,
) -> None:
    """Delete project."""
    await project_service.delete_project(project_id, current_user_id)


# Repository management
@router.post("/{project_id}/repository")
async def connect_repository(
    current_user_id: CurrentUserId,
    project_id: str,
    provider: str,
    repo_url: str,
) -> dict:
    """Connect a repository to the project."""
    await project_service.connect_repository(
        project_id=project_id,
        user_id=current_user_id,
        provider=provider,
        repo_url=repo_url,
    )
    return {"message": "Repository connected successfully"}


@router.get("/{project_id}/repository")
async def get_repository(
    current_user_id: CurrentUserId,
    project_id: str,
) -> dict:
    """Get repository information."""
    repo_info = await project_service.get_repository(project_id, current_user_id)
    return repo_info


@router.delete("/{project_id}/repository", status_code=status.HTTP_204_NO_CONTENT)
async def disconnect_repository(
    current_user_id: CurrentUserId,
    project_id: str,
) -> None:
    """Disconnect repository from project."""
    await project_service.disconnect_repository(project_id, current_user_id)


# Branch management
@router.get("/{project_id}/branches")
async def list_branches(
    current_user_id: CurrentUserId,
    project_id: str,
) -> list[str]:
    """List repository branches."""
    branches = await project_service.list_branches(project_id, current_user_id)
    return branches


# Scan history
@router.get("/{project_id}/scans", response_model=APIResponse)
async def list_scans(
    current_user_id: CurrentUserId,
    project_id: str,
    page: int = 1,
    page_size: int = 20,
) -> APIResponse:
    """List project scans."""
    scans, total = await project_service.list_scans(
        project_id=project_id,
        user_id=current_user_id,
        page=page,
        page_size=page_size,
    )
    return APIResponse(
        data={
            "items": [ScanResponse.model_validate(s) for s in scans],
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": (total + page_size - 1) // page_size,
            },
        }
    )
