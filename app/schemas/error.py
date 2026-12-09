"""Error response schemas."""


from pydantic import BaseModel, Field


class ErrorDetail(BaseModel):
    """Schema for error detail."""

    field: str | None = Field(None, description="Field name that caused the error")
    message: str = Field(..., description="Error message")
    type: str | None = Field(None, description="Error type")


class ErrorResponse(BaseModel):
    """Schema for error response."""

    code: str = Field(..., description="Machine-readable error code")
    message: str = Field(..., description="Human-readable error message")
    details: list[ErrorDetail] | None = Field(None, description="List of error details")
    request_id: str | None = Field(None, description="Request ID for tracing")


class ErrorResponseWrapper(BaseModel):
    """Wrapper for error response."""

    error: ErrorResponse = Field(..., description="Error details")
