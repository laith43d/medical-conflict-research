"""Pydantic models for API requests and responses."""
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator


class MedicineConflictRequest(BaseModel):
    """Request model for checking medicine conflicts."""
    
    medicines: List[str] = Field(
        ...,
        min_length=2,
        description="List of medicine names to check for conflicts"
    )
    
    @field_validator('medicines')
    @classmethod
    def validate_medicines(cls, v):
        """Validate that medicines list has at least 2 items and no empty strings."""
        if len(v) < 2:
            raise ValueError("At least 2 medicines are required for conflict checking")
        
        # Remove empty strings and strip whitespace
        cleaned = [med.strip() for med in v if med.strip()]
        
        if len(cleaned) < 2:
            raise ValueError("At least 2 valid medicine names are required")
        
        return cleaned


class ConflictDetail(BaseModel):
    """Details about a specific conflict between medicines."""
    
    medicines: List[str] = Field(
        ...,
        description="Names of medicines involved in this conflict"
    )
    severity: str = Field(
        ...,
        description="Severity level: low, moderate, high, or severe"
    )
    description: str = Field(
        ...,
        description="Description of the conflict and its effects"
    )
    recommendation: str = Field(
        ...,
        description="Recommended action or precaution"
    )


class MedicineConflictResponse(BaseModel):
    """Response model for medicine conflict check."""
    
    has_conflicts: bool = Field(
        ...,
        description="Whether any conflicts were found"
    )
    conflicts: List[ConflictDetail] = Field(
        default_factory=list,
        description="List of identified conflicts"
    )
    analysis_summary: str = Field(
        ...,
        description="Overall summary of the conflict analysis"
    )
    checked_medicines: List[str] = Field(
        ...,
        description="List of medicines that were checked"
    )


class ErrorResponse(BaseModel):
    """Error response model."""
    
    error: str = Field(..., description="Error message")
    details: Optional[str] = Field(None, description="Additional error details")
