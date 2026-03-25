"""Authentication API endpoints."""

from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from libs.auth import create_access_token, create_refresh_token, get_password_hash, verify_password
from libs.auth.dependencies import CurrentUserId
from libs.common.config import settings
from libs.common.exceptions import AuthenticationError

from ..schemas import TokenResponse, UserCreate, UserResponse
from ..services.auth_service import AuthService

router = APIRouter()
auth_service = AuthService()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate) -> UserResponse:
    """Register a new user."""
    user = await auth_service.create_user(
        email=user_data.email,
        name=user_data.name,
        password=user_data.password,
    )
    return UserResponse.model_validate(user)


@router.post("/login", response_model=TokenResponse)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> TokenResponse:
    """Login with email and password."""
    user = await auth_service.authenticate_user(
        email=form_data.username,
        password=form_data.password,
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(
        data={"sub": user.id, "email": user.email}
    )
    refresh_token = create_refresh_token(
        data={"sub": user.id}
    )

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        expires_in=settings.access_token_expire_minutes * 60,
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    refresh_token: str,
) -> TokenResponse:
    """Refresh access token."""
    try:
        payload = verify_password(refresh_token, token_type="refresh")
        user_id = payload.get("sub")
        if not user_id:
            raise AuthenticationError("Invalid token payload")

        user = await auth_service.get_user_by_id(user_id)
        if not user:
            raise AuthenticationError("User not found")

        new_access_token = create_access_token(
            data={"sub": user.id, "email": user.email}
        )
        new_refresh_token = create_refresh_token(
            data={"sub": user.id}
        )

        return TokenResponse(
            access_token=new_access_token,
            refresh_token=new_refresh_token,
            expires_in=settings.access_token_expire_minutes * 60,
        )
    except AuthenticationError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )


@router.get("/oauth/github")
async def github_oauth_redirect() -> dict:
    """Redirect to GitHub OAuth authorization."""
    if not settings.github_client_id:
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            detail="GitHub OAuth is not configured",
        )
    # TODO: Implement GitHub OAuth flow
    return {
        "redirect_url": f"https://github.com/login/oauth/authorize?client_id={settings.github_client_id}&redirect_uri={settings.github_callback_url}&scope=user:email"
    }


@router.get("/oauth/github/callback")
async def github_oauth_callback(code: str) -> TokenResponse:
    """Handle GitHub OAuth callback."""
    # TODO: Implement GitHub OAuth callback
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="GitHub OAuth callback not implemented yet",
    )


@router.post("/logout")
async def logout(current_user_id: CurrentUserId) -> dict:
    """Logout current user."""
    # TODO: Implement token blacklisting
    return {"message": "Successfully logged out"}
