from typing import Any
from pydantic import BaseModel, Field, field_validator

class LogRequest(BaseModel):
    log_text: str = Field(..., description="Raw application log content to be analyzed")

    @field_validator("log_text")
    @classmethod
    def validate_log_text(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("log_text cannot be empty or only whitespace")
        if len(stripped) > 10000:
            raise ValueError("log_text cannot exceed 10000 characters")
        return stripped

class AnalysisResult(BaseModel):
    error_summary: str = Field(..., description="High-level summary of the parsed errors")
    root_cause: str = Field(..., description="Identified root cause of the error or warning")
    fix_suggestion: str = Field(..., description="Actionable, clear suggestions to resolve the issue")
    severity: str = Field(..., description="Issue severity: low, medium, high, or critical")
    affected_services: str = Field(..., description="Comma-separated or single names of impacted services")

    @field_validator("severity")
    @classmethod
    def validate_severity(cls, v: str) -> str:
        allowed = {"low", "medium", "high", "critical"}
        val = v.lower().strip()
        if val not in allowed:
            raise ValueError("severity must be one of: 'low', 'medium', 'high', 'critical'")
        return val

class AnalysisRecord(BaseModel):
    id: str = Field(..., description="Unique record identifier, mapping to Supabase UUID")
    log_text: str = Field(..., description="Original raw log text submitted for analysis")
    error_summary: str = Field(..., description="AI generated summary of the log errors")
    root_cause: str = Field(..., description="AI generated root cause of the logged errors")
    fix_suggestion: str = Field(..., description="AI generated resolution steps for the logs")
    severity: str = Field(..., description="Severity level parsed for this analysis record")
    affected_services: str = Field(..., description="Services affected by the logged errors")
    created_at: str = Field(..., description="ISO timestamp when the analysis was logged")

class APIResponse(BaseModel):
    success: bool = Field(..., description="Indicates if the API request succeeded")
    message: str = Field(..., description="Developer or user-facing response message")
    data: Any = Field(None, description="Payload containing response objects or data lists")
