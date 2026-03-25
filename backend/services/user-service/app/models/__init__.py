"""User Service - Core user and organization models."""

from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING
from uuid import uuid4

from sqlalchemy import Boolean, DateTime, Enum as SQLEnum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from libs.database import Base, TimestampMixin

if TYPE_CHECKING:
    from .organization import Organization


class UserRole(str, Enum):
    """User roles within an organization."""

    OWNER = "owner"
    ADMIN = "admin"
    DEVELOPER = "developer"
    VIEWER = "viewer"


class PlanType(str, Enum):
    """Subscription plan types."""

    FREE = "free"
    PRO = "pro"
    ENTERPRISE = "enterprise"


class User(Base, TimestampMixin):
    """User model."""

    __tablename__ = "users"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    password_hash: Mapped[str | None] = mapped_column(String(255), nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)

    # OAuth providers
    github_id: Mapped[str | None] = mapped_column(String(100), nullable=True, unique=True)
    github_username: Mapped[str | None] = mapped_column(String(100), nullable=True)

    # Relationships
    organizations: Mapped[list["Organization"]] = relationship(
        "Organization", secondary="org_members", back_populates="members"
    )

    def __repr__(self) -> str:
        return f"<User {self.email}>"


class Organization(Base, TimestampMixin):
    """Organization model."""

    __tablename__ = "organizations"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    name: Mapped[str] = mapped_column(String(255))
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    plan: Mapped[PlanType] = mapped_column(
        SQLEnum(PlanType), default=PlanType.FREE
    )
    seats: Mapped[int] = mapped_column(default=1)
    scan_quota: Mapped[int] = mapped_column(default=100)

    # Relationships
    members: Mapped[list["User"]] = relationship(
        "User", secondary="org_members", back_populates="organizations"
    )
    projects: Mapped[list["Project"]] = relationship(
        "Project", back_populates="organization", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Organization {self.slug}>"


class OrgMember(Base):
    """Organization membership model."""

    __tablename__ = "org_members"

    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )
    org_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("organizations.id", ondelete="CASCADE"), primary_key=True
    )
    role: Mapped[UserRole] = mapped_column(SQLEnum(UserRole), default=UserRole.DEVELOPER)
    joined_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)


class Project(Base, TimestampMixin):
    """Project model."""

    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    org_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("organizations.id", ondelete="CASCADE"), index=True
    )
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Repository configuration
    repo_provider: Mapped[str | None] = mapped_column(String(50), nullable=True)
    repo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    repo_full_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    repo_webhook_id: Mapped[str | None] = mapped_column(String(100), nullable=True)
    default_branch: Mapped[str] = mapped_column(String(100), default="main")

    # Scan configuration
    languages: Mapped[list[str]] = mapped_column(default=list)
    excluded_paths: Mapped[list[str]] = mapped_column(default=list)

    # Statistics
    total_scans: Mapped[int] = mapped_column(default=0)
    open_vulnerabilities: Mapped[int] = mapped_column(default=0)
    security_score: Mapped[float] = mapped_column(default=100.0)

    # Relationships
    organization: Mapped["Organization"] = relationship(
        "Organization", back_populates="projects"
    )
    scans: Mapped[list["Scan"]] = relationship(
        "Scan", back_populates="project", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Project {self.name}>"


class Scan(Base, TimestampMixin):
    """Scan model."""

    __tablename__ = "scans"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    project_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("projects.id", ondelete="CASCADE"), index=True
    )

    # Scan configuration
    scan_type: Mapped[str] = mapped_column(String(20), default="full")
    branch: Mapped[str] = mapped_column(String(255))
    commit_sha: Mapped[str] = mapped_column(String(40))
    base_commit: Mapped[str | None] = mapped_column(String(40), nullable=True)

    # Status
    status: Mapped[str] = mapped_column(String(20), default="pending")
    progress: Mapped[float] = mapped_column(default=0.0)

    # Results
    total_files: Mapped[int] = mapped_column(default=0)
    scanned_files: Mapped[int] = mapped_column(default=0)
    total_vulnerabilities: Mapped[int] = mapped_column(default=0)
    critical_count: Mapped[int] = mapped_column(default=0)
    high_count: Mapped[int] = mapped_column(default=0)
    medium_count: Mapped[int] = mapped_column(default=0)
    low_count: Mapped[int] = mapped_column(default=0)

    # Timing
    started_at: Mapped[datetime | None] = mapped_column(nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(nullable=True)
    duration_seconds: Mapped[int | None] = mapped_column(nullable=True)

    # Relationships
    project: Mapped["Project"] = relationship("Project", back_populates="scans")
    vulnerabilities: Mapped[list["Vulnerability"]] = relationship(
        "Vulnerability", back_populates="scan", cascade="all, delete-orphan"
    )


class Severity(str, Enum):
    """Vulnerability severity levels."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class VulnStatus(str, Enum):
    """Vulnerability status."""

    OPEN = "open"
    CONFIRMED = "confirmed"
    FALSE_POSITIVE = "false_positive"
    FIXED = "fixed"
    IGNORED = "ignored"


class Vulnerability(Base, TimestampMixin):
    """Vulnerability model."""

    __tablename__ = "vulnerabilities"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4())
    )
    scan_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("scans.id", ondelete="CASCADE"), index=True
    )
    rule_id: Mapped[str] = mapped_column(String(100), index=True)

    # Basic info
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[str] = mapped_column(Text)
    severity: Mapped[Severity] = mapped_column(SQLEnum(Severity))
    confidence: Mapped[float] = mapped_column(default=1.0)

    # Location
    file_path: Mapped[str] = mapped_column(String(1000))
    start_line: Mapped[int] = mapped_column()
    end_line: Mapped[int] = mapped_column()
    column: Mapped[int | None] = mapped_column(nullable=True)

    # Code context
    snippet: Mapped[str] = mapped_column(Text)
    context_before: Mapped[str | None] = mapped_column(Text, nullable=True)
    context_after: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Classification
    cwe_id: Mapped[str | None] = mapped_column(String(20), nullable=True)
    owasp_category: Mapped[str | None] = mapped_column(String(50), nullable=True)
    vuln_type: Mapped[str] = mapped_column(String(100))

    # Status
    status: Mapped[VulnStatus] = mapped_column(
        SQLEnum(VulnStatus), default=VulnStatus.OPEN
    )
    assigned_to: Mapped[str | None] = mapped_column(String(36), nullable=True)
    fixed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    fixed_commit: Mapped[str | None] = mapped_column(String(40), nullable=True)

    # AI Analysis (stored as JSON)
    ai_analysis: Mapped[dict | None] = mapped_column(nullable=True)
    fix_suggestions: Mapped[list | None] = mapped_column(nullable=True)

    # Relationships
    scan: Mapped["Scan"] = relationship("Scan", back_populates="vulnerabilities")
