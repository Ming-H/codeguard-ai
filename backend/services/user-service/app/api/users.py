"""User API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from libs.auth.dependencies import CurrentUserId

from ..schemas import APIResponse, UserResponse
from ..services.user_service import UserService

router = APIRouter()
user_service = UserService()


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    current_user_id: CurrentUserId,
) -> UserResponse:
    """Get current user information."""
    user = await user_service.get_user(current_user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return UserResponse.model_validate(user)


@router.put("/me", response_model=UserResponse)
async def update_current_user(
    current_user_id: CurrentUserId,
    name: str | None = None,
    avatar_url: str | None = None,
) -> UserResponse:
    """Update current user information."""
    user = await user_service.update_user(
        user_id=current_user_id,
        name=name,
        avatar_url=avatar_url,
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return UserResponse.model_validate(user)


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_current_user(
    current_user_id: CurrentUserId,
) -> None:
    """Delete current user account."""
    await user_service.delete_user(current_user_id)
