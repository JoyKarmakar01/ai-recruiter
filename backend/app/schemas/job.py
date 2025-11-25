from datetime import datetime

from pydantic import BaseModel


class JobCreate(BaseModel):
    title: str
    jd_raw_text: str
    location: str | None = None
    min_experience_years: int | None = None
    max_experience_years: int | None = None
    industry: str | None = None


class JobOut(BaseModel):
    id: int
    title: str
    location: str | None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
