from datetime import datetime

from pydantic import BaseModel, EmailStr


class CandidateOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr | None
    total_experience_years: float | None
    current_location: str | None
    total_score: float | None = None  # for job-specific views

    class Config:
        from_attributes = True
