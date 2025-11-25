from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Float,
    Text,
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.base import Base


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    full_name = Column(String, nullable=False)
    email = Column(String, index=True)
    phone = Column(String)
    current_location = Column(String)
    total_experience_years = Column(Float)
    current_company = Column(String)
    resume_url = Column(Text)
    source = Column(String, default="upload")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    organization = relationship("Organization", backref="candidates")
