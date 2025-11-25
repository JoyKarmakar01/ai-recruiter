from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.dialects.postgresql import VECTOR

from app.db.base import Base


class JobEmbedding(Base):
    __tablename__ = "embeddings_job"

    job_id = Column(Integer, ForeignKey("jobs.id"), primary_key=True)
    vector = Column(VECTOR(1536))
    model_name = Column(String, nullable=False)


class CandidateEmbedding(Base):
    __tablename__ = "embeddings_candidate"

    candidate_id = Column(Integer, ForeignKey("candidates.id"), primary_key=True)
    vector = Column(VECTOR(1536))
    model_name = Column(String, nullable=False)
