"""Rules API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from libs.auth.dependencies import CurrentUserId

from ...user_service.app.schemas import APIResponse
from ..services.rule_service import RuleService

router = APIRouter()
rule_service = RuleService()


@router.get("", response_model=APIResponse)
async def list_rules(
    current_user_id: CurrentUserId | None = None,
    language: str | None = None,
    severity: str | None = None,
    category: str | None = None,
    page: int = 1,
    page_size: int = 50,
) -> APIResponse:
    """List available security rules."""
    rules, total = await rule_service.list_rules(
        language=language,
        severity=severity,
        category=category,
        page=page,
        page_size=page_size,
    )
    return APIResponse(
        data={
            "items": rules,
            "pagination": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": (total + page_size - 1) // page_size,
            },
        }
    )


@router.get("/{rule_id}")
async def get_rule(
    current_user_id: CurrentUserId | None = None,
    rule_id: str = None,
) -> dict:
    """Get rule details."""
    rule = await rule_service.get_rule(rule_id)
    if not rule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rule not found",
        )
    return rule


@router.get("/categories")
async def list_categories() -> list[str]:
    """List rule categories."""
    categories = await rule_service.list_categories()
    return categories


@router.get("/languages")
async def list_languages() -> list[str]:
    """List supported languages."""
    languages = await rule_service.list_languages()
    return languages
