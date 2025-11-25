from sqlalchemy import Column, Integer, ForeignKey, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.db.base import Base


class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=False)

    total_score = Column(Float)
    skill_score = Column(Float)
    experience_score = Column(Float)
    project_score = Column(Float)
    tool_score = Column(Float)
    semantic_score = Column(Float)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    job = relationship("Job", backref="matches")
    candidate = relationship("Candidate", backref="matches")
