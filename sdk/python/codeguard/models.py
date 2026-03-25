"""Data models for CodeGuard AI SDK."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List, Dict, Any


@dataclass
class Project:
    """Project model."""

    id: str
    org_id: str
    name: str
    description: Optional[str] = None
    repo_url: Optional[str] = None
    default_branch: str = "main"
    total_scans: int = 0
    open_vulnerabilities: int = 0
    security_score: float = 100.0
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Project":
        return cls(
            id=data.get("id", ""),
            org_id=data.get("org_id", ""),
            name=data.get("name", ""),
            description=data.get("description"),
            repo_url=data.get("repo_url"),
            default_branch=data.get("default_branch", "main"),
            total_scans=data.get("total_scans", 0),
            open_vulnerabilities=data.get("open_vulnerabilities", 0),
            security_score=data.get("security_score", 100.0),
            created_at=_parse_datetime(data.get("created_at")),
            updated_at=_parse_datetime(data.get("updated_at")),
        )


@dataclass
class Scan:
    """Scan model."""

    id: str
    project_id: str
    scan_type: str = "full"
    branch: str = ""
    commit_sha: str = ""
    status: str = "pending"
    progress: float = 0.0
    total_files: int = 0
    total_vulnerabilities: int = 0
    critical_count: int = 0
    high_count: int = 0
    medium_count: int = 0
    low_count: int = 0
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    created_at: Optional[datetime] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Scan":
        return cls(
            id=data.get("id", ""),
            project_id=data.get("project_id", ""),
            scan_type=data.get("scan_type", "full"),
            branch=data.get("branch", ""),
            commit_sha=data.get("commit_sha", ""),
            status=data.get("status", "pending"),
            progress=data.get("progress", 0.0),
            total_files=data.get("total_files", 0),
            total_vulnerabilities=data.get("total_vulnerabilities", 0),
            critical_count=data.get("critical_count", 0),
            high_count=data.get("high_count", 0),
            medium_count=data.get("medium_count", 0),
            low_count=data.get("low_count", 0),
            started_at=_parse_datetime(data.get("started_at")),
            finished_at=_parse_datetime(data.get("finished_at")),
            created_at=_parse_datetime(data.get("created_at")),
        )

    @property
    def is_complete(self) -> bool:
        return self.status in ("completed", "failed", "cancelled")

    @property
    def duration_seconds(self) -> Optional[int]:
        if self.started_at and self.finished_at:
            return int((self.finished_at - self.started_at).total_seconds())
        return None


@dataclass
class Vulnerability:
    """Vulnerability model."""

    id: str
    scan_id: str
    rule_id: str
    title: str
    description: str
    severity: str
    file_path: str
    start_line: int
    end_line: int
    snippet: str
    confidence: float = 1.0
    cwe_id: Optional[str] = None
    owasp_category: Optional[str] = None
    status: str = "open"
    created_at: Optional[datetime] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Vulnerability":
        return cls(
            id=data.get("id", ""),
            scan_id=data.get("scan_id", ""),
            rule_id=data.get("rule_id", ""),
            title=data.get("title", ""),
            description=data.get("description", ""),
            severity=data.get("severity", "info"),
            file_path=data.get("file_path", ""),
            start_line=data.get("start_line", 0),
            end_line=data.get("end_line", 0),
            snippet=data.get("snippet", ""),
            confidence=data.get("confidence", 1.0),
            cwe_id=data.get("cwe_id"),
            owasp_category=data.get("owasp_category"),
            status=data.get("status", "open"),
            created_at=_parse_datetime(data.get("created_at")),
        )


@dataclass
class ScanResult:
    """Scan result with pagination."""

    vulnerabilities: List[Vulnerability]
    total: int
    page: int
    page_size: int

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ScanResult":
        items = data.get("data", {}).get("items", [])
        pagination = data.get("data", {}).get("pagination", {})

        return cls(
            vulnerabilities=[Vulnerability.from_dict(v) for v in items],
            total=pagination.get("total", 0),
            page=pagination.get("page", 1),
            page_size=pagination.get("page_size", 20),
        )

    def __iter__(self):
        return iter(self.vulnerabilities)

    def __len__(self):
        return len(self.vulnerabilities)


@dataclass
class FixSuggestion:
    """Fix suggestion model."""

    id: str
    title: str
    description: str
    code_diff: str
    fixed_code: Optional[str] = None
    confidence: float = 0.8
    is_auto_applicable: bool = False
    explanation: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "FixSuggestion":
        return cls(
            id=data.get("id", ""),
            title=data.get("title", ""),
            description=data.get("description", ""),
            code_diff=data.get("code_diff", ""),
            fixed_code=data.get("fixed_code"),
            confidence=data.get("confidence", 0.8),
            is_auto_applicable=data.get("is_auto_applicable", False),
            explanation=data.get("explanation", ""),
        )


def _parse_datetime(value: Optional[str]) -> Optional[datetime]:
    """Parse ISO datetime string."""
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None
