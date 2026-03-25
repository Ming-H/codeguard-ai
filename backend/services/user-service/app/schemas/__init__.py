"""Pydantic schemas for API validation and serialization."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, EmailStr, Field

from ..models import PlanType, Severity, UserRole, VulnStatus


# Common
class PaginationParams(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)


class PaginatedResponse(BaseModel):
    total: int
    page: int
    page_size: int
    total_pages: int


# User schemas
class UserBase(BaseModel):
    email: EmailStr
    name: str = Field(..., min_length=1, max_length=255)


class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=100)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: str
    avatar_url: str | None = None
    is_active: bool = True
    is_verified: bool = False
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


# Organization schemas
class OrganizationBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    slug: str = Field(..., min_length=1, max_length=100, pattern=r"^[a-z0-9-]+$")


class OrganizationCreate(OrganizationBase):
    pass


class OrganizationResponse(OrganizationBase):
    id: str
    plan: PlanType
    seats: int
    scan_quota: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class OrgMemberResponse(BaseModel):
    user_id: str
    user_name: str
    user_email: str
    role: UserRole
    joined_at: datetime

    model_config = {"from_attributes": True}


# Project schemas
class ProjectBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: str | None = None


class ProjectCreate(ProjectBase):
    repo_url: str | None = None
    default_branch: str = "main"
    languages: list[str] = []
    excluded_paths: list[str] = []


class ProjectResponse(ProjectBase):
    id: str
    org_id: str
    repo_provider: str | None = None
    repo_url: str | None = None
    repo_full_name: str | None = None
    default_branch: str
    languages: list[str]
    total_scans: int
    open_vulnerabilities: int
    security_score: float
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# Scan schemas
class ScanCreate(BaseModel):
    project_id: str
    scan_type: str = "full"
    branch: str | None = None
    commit_sha: str | None = None
    base_commit: str | None = None


class ScanResponse(BaseModel):
    id: str
    project_id: str
    scan_type: str
    branch: str
    commit_sha: str
    status: str
    progress: float
    total_files: int
    scanned_files: int
    total_vulnerabilities: int
    critical_count: int
    high_count: int
    medium_count: int
    low_count: int
    started_at: datetime | None = None
    finished_at: datetime | None = None
    duration_seconds: int | None = None
    created_at: datetime

    model_config = {"from_attributes": True}


# Vulnerability schemas
class FixSuggestion(BaseModel):
    id: str
    title: str
    description: str
    code_diff: str
    fixed_code: str | None = None
    confidence: float
    is_auto_applicable: bool


class AIAnalysis(BaseModel):
    explanation: str
    attack_scenario: str
    impact: str
    root_cause: str
    data_flow: list[str] | None = None
    references: list[str] = []
    model: str
    tokens_used: int
    generated_at: datetime


class VulnerabilityResponse(BaseModel):
    id: str
    scan_id: str
    rule_id: str
    title: str
    description: str
    severity: Severity
    confidence: float
    file_path: str
    start_line: int
    end_line: int
    snippet: str
    cwe_id: str | None = None
    owasp_category: str | None = None
    vuln_type: str
    status: VulnStatus
    ai_analysis: AIAnalysis | None = None
    fix_suggestions: list[FixSuggestion] = []
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# API Response wrapper
class APIResponse(BaseModel):
    success: bool = True
    data: Any | None = None
    meta: dict[str, Any] = {}

    model_config = {"from_attributes": True}


class APIErrorResponse(BaseModel):
    success: bool = False
    error: dict[str, Any]
    meta: dict[str, Any] = {}
