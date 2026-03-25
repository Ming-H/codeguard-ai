"""CodeGuard AI Python SDK."""

from .client import CodeGuardClient
from .models import (
    Project,
    Scan,
    Vulnerability,
    ScanResult,
    FixSuggestion,
)
from .exceptions import (
    CodeGuardError,
    AuthenticationError,
    NotFoundError,
    ValidationError,
)

__version__ = "0.1.0"
__all__ = [
    "CodeGuardClient",
    "Project",
    "Scan",
    "Vulnerability",
    "ScanResult",
    "FixSuggestion",
    "CodeGuardError",
    "AuthenticationError",
    "NotFoundError",
    "ValidationError",
]
