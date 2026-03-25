"""Custom exceptions for CodeGuard AI."""

from typing import Any


class CodeGuardError(Exception):
    """Base exception for all CodeGuard errors."""

    def __init__(
        self,
        message: str,
        code: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        self.message = message
        self.code = code or "UNKNOWN_ERROR"
        self.details = details or {}
        super().__init__(self.message)

    def to_dict(self) -> dict[str, Any]:
        """Convert exception to dictionary for API responses."""
        return {
            "success": False,
            "error": {
                "code": self.code,
                "message": self.message,
                "details": self.details,
            },
        }


class ValidationError(CodeGuardError):
    """Raised when input validation fails."""

    def __init__(self, message: str, field: str | None = None) -> None:
        details = {"field": field} if field else {}
        super().__init__(message, code="VALIDATION_ERROR", details=details)


class AuthenticationError(CodeGuardError):
    """Raised when authentication fails."""

    def __init__(self, message: str = "Authentication failed") -> None:
        super().__init__(message, code="AUTHENTICATION_ERROR")


class AuthorizationError(CodeGuardError):
    """Raised when authorization fails."""

    def __init__(self, message: str = "Access denied") -> None:
        super().__init__(message, code="AUTHORIZATION_ERROR")


class NotFoundError(CodeGuardError):
    """Raised when a resource is not found."""

    def __init__(self, resource: str, identifier: str | None = None) -> None:
        message = f"{resource} not found"
        if identifier:
            message = f"{resource} with id '{identifier}' not found"
        super().__init__(message, code="NOT_FOUND")


class ConflictError(CodeGuardError):
    """Raised when a conflict occurs (e.g., duplicate resource)."""

    def __init__(self, message: str) -> None:
        super().__init__(message, code="CONFLICT")


class ScanError(CodeGuardError):
    """Raised when a scan operation fails."""

    def __init__(self, message: str, scan_id: str | None = None) -> None:
        details = {"scan_id": scan_id} if scan_id else {}
        super().__init__(message, code="SCAN_ERROR", details=details)


class LLMError(CodeGuardError):
    """Raised when an LLM operation fails."""

    def __init__(self, message: str, provider: str | None = None) -> None:
        details = {"provider": provider} if provider else {}
        super().__init__(message, code="LLM_ERROR", details=details)


class RateLimitError(CodeGuardError):
    """Raised when rate limit is exceeded."""

    def __init__(self, retry_after: int = 60) -> None:
        super().__init__(
            f"Rate limit exceeded. Retry after {retry_after} seconds.",
            code="RATE_LIMIT_EXCEEDED",
            details={"retry_after": retry_after},
        )
