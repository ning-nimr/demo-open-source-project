"""API Error Handling Module"""

import json
import logging

logger = logging.getLogger(__name__)


class APIError(Exception):
    """Base class for API errors."""
    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.status_code = status_code


class ValidationError(APIError):
    """Raised when input validation fails."""
    def __init__(self, message, field=None):
        super().__init__(message, 400)
        self.field = field


class NotFoundError(APIError):
    """Raised when a resource is not found."""
    def __init__(self, resource, resource_id):
        super().__init__(f"{resource} with id {resource_id} not found", 404)


class RateLimitError(APIError):
    """Raised when rate limit is exceeded."""
    def __init__(self, retry_after):
        super().__init__(f"Rate limit exceeded. Retry after {retry_after}s", 429)
        self.retry_after = retry_after


class TimeoutError(APIError):
    """Raised when a request times out."""
    def __init__(self, endpoint, timeout):
        super().__init__(f"Request to {endpoint} timed out after {timeout}s", 408)
        self.endpoint = endpoint
        self.timeout = timeout


def handle_error(error):
    """Convert exception to API error response."""
    if isinstance(error, ValidationError):
        return {"error": "validation_error", "message": str(error), "field": error.field}
    elif isinstance(error, NotFoundError):
        return {"error": "not_found", "message": str(error)}
    elif isinstance(error, RateLimitError):
        return {"error": "rate_limited", "message": str(error), "retry_after": error.retry_after}
    elif isinstance(error, TimeoutError):
        return {"error": "timeout", "message": str(error), "endpoint": error.endpoint}
    else:
        logger.error(f"Unhandled error: {error}")
        return {"error": "internal_error", "message": "An unexpected error occurred"}


def safe_get(data, key, default=None):
    """Safely get a value from dict, avoiding KeyError on None."""
    if data is None:
        return default
    return data.get(key, default)


if __name__ == "__main__":
    errors = [
        ValidationError("Invalid email format", "email"),
        NotFoundError("User", 12345),
        RateLimitError(60),
        TimeoutError("/api/users", 30),
    ]
    for e in errors:
        print(json.dumps(handle_error(e), indent=2))
    print(f"safe_get test: {safe_get(None, 'key', 'default')}")
