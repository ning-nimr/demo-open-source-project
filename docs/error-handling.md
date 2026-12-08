# API Error Handling

## Overview

The `error_handler.py` module provides comprehensive error handling for API operations.

## Error Types

| Error Class | HTTP Status | Description |
|-------------|-------------|-------------|
| `APIError` | - | Base class for all API errors |
| `ValidationError` | 400 | Input validation failed |
| `NotFoundError` | 404 | Resource not found |
| `RateLimitError` | 429 | Rate limit exceeded |
| `TimeoutError` | 408 | Request timed out |

## Usage

```python
from error_handler import handle_error, ValidationError, NotFoundError

try:
    # API call that may fail
    raise ValidationError("Invalid email format", "email")
except Exception as e:
    response = handle_error(e)
    print(response)
```

## Helper Functions

### safe_get(data, key, default=None)
Safely retrieve a value from a dictionary, handling None values gracefully.

### handle_error(error)
Convert any exception to a standardized API error response.

## Response Format

All errors return a JSON object with:
- `error`: Error type identifier
- `message`: Human-readable description
- Additional fields depending on error type (e.g., `field`, `retry_after`, `endpoint`)
