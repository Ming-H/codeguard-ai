"""Organization API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from libs.auth.dependencies import CurrentUserId

from ..models import UserRole
from ..schemas import (
    APIResponse,
    OrganizationCreate,
    OrganizationResponse,
    PaginatedResponse,
)
from ..services.org_service import OrganizationService

router = APIRouter()
org_service = OrganizationService()


@router.get("", response_model=APIResponse)
async def list_organizations(
    current_user_id: CurrentUserId,
    page: int = 1,
    page_size: int = 20,
) -> APIResponse:
    """List organizations for current user."""
    orgs, total = await org_service.list_user_organizations(
        user_id=current_user_id,
        page=page,
        page_size=page_size,
    )
    return APIResponse(
        data={
            "items": [OrganizationResponse.model_validate(org) for org in orgs],
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": (total + page_size - 1) // page_size,
            },
        }
    )


@router.post("", response_model=OrganizationResponse, status_code=status.HTTP_201_CREATED)
async def create_organization(
    current_user_id: CurrentUserId,
    org_data: OrganizationCreate,
) -> OrganizationResponse:
    """Create a new organization."""
    org = await org_service.create_organization(
        name=org_data.name,
        slug=org_data.slug,
        owner_id=current_user_id,
    )
    return OrganizationResponse.model_validate(org)


@router.get("/{org_id}", response_model=OrganizationResponse)
async def get_organization(
    current_user_id: CurrentUserId,
    org_id: str,
) -> OrganizationResponse:
    """Get organization details."""
    org = await org_service.get_organization(org_id, current_user_id)
    if not org:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organization not found",
        )
    return OrganizationResponse.model_validate(org)


@router.delete("/{org_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_organization(
    current_user_id: CurrentUserId,
    org_id: str,
) -> None:
    """Delete an organization."""
    await org_service.delete_organization(org_id, current_user_id)


# Member management
@router.get("/{org_id}/members", response_model=APIResponse)
async def list_members(
    current_user_id: CurrentUserId,
    org_id: str,
) -> APIResponse:
    """List organization members."""
    members = await org_service.list_members(org_id, current_user_id)
    return APIResponse(data=members)


@router.post("/{org_id}/members", status_code=status.HTTP_201_CREATED)
async def add_member(
    current_user_id: CurrentUserId,
    org_id: str,
    user_email: str,
    role: UserRole = UserRole.DEVELOPER,
) -> dict:
    """Add a member to organization."""
    await org_service.add_member(
        org_id=org_id,
        user_email=user_email,
        role=role,
        added_by=current_user_id,
    )
    return {"message": "Member added successfully"}


@router.delete("/{org_id}/members/{member_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_member(
    current_user_id: CurrentUserId,
    org_id: str,
    member_id: str,
) -> None:
    """Remove a member from organization."""
    await org_service.remove_member(
        org_id=org_id,
        member_id=member_id,
        removed_by=current_user_id,
    )


@router.put("/{org_id}/members/{member_id}/role")
async def update_member_role(
    current_user_id: CurrentUserId,
    org_id: str,
    member_id: str,
    role: UserRole,
) -> dict:
    """Update member role."""
    await org_service.update_member_role(
        org_id=org_id,
        member_id=member_id,
        new_role=role,
        updated_by=current_user_id,
    )
    return {"message": "Role updated successfully"}
