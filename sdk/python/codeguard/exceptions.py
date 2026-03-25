"""Exceptions for CodeGuard AI SDK."""


class CodeGuardError(Exception):
    """Base exception for CodeGuard AI SDK."""

    def __init__(self, message: str, code: str = None):
        self.message = message
        self.code = code or "UNKNOWN_ERROR"
        super().__init__(self.message)


class AuthenticationError(CodeGuardError):
    """Raised when authentication fails."""

    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, code="AUTHENTICATION_ERROR")


class NotFoundError(CodeGuardError):
    """Raised when a resource is not found."""

    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, code="NOT_FOUND")


class ValidationError(CodeGuardError):
    """Raised when validation fails."""

    def __init__(self, message: str = "Validation error"):
        super().__init__(message, code="VALIDATION_ERROR")


class RateLimitError(CodeGuardError):
    """Raised when rate limit is exceeded."""

    def __init__(self, retry_after: int = 60):
        super().__init__(
            f"Rate limit exceeded. Retry after {retry_after} seconds.",
            code="RATE_LIMIT_EXCEEDED",
        )
        self.retry_after = retry_after
