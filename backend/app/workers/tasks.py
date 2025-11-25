from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.candidate import Candidate
from app.models.job import Job
from app.models.match import Match
from app.models.embedding import CandidateEmbedding, JobEmbedding
from app.core.config import settings  # noqa: F401  # placeholder for future use


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def parse_resume_task(candidate_id: int, job_id: int | None = None):
    """Extract text, parse candidate info, compute embedding, and optionally create match."""
    db = SessionLocal()
    try:
        candidate = db.query(Candidate).get(candidate_id)
        if not candidate:
            return

        # TODO: download resume from candidate.resume_url
        # TODO: extract text, parse name/email/skills/projects
        # TODO: update candidate & candidate_skills/projects
        # TODO: generate embedding and store in CandidateEmbedding

        if job_id:
            _recompute_match_for_pair(db, job_id, candidate_id)

        db.commit()
    finally:
        db.close()


def parse_jd_task(job_id: int):
    """Parse JD, extract requirements, compute job embedding and recompute matches."""
    db = SessionLocal()
    try:
        job = db.query(Job).get(job_id)
        if not job:
            return

        # TODO: call LLM to structure JD (skills, tools, exp)
        # TODO: store job_required_skills
        # TODO: generate embedding and store in JobEmbedding

        # TODO: optionally trigger matching for existing candidates
        db.commit()
    finally:
        db.close()


def _recompute_match_for_pair(db: Session, job_id: int, candidate_id: int):
    """Very simple placeholder for scoring logic."""
    job = db.query(Job).get(job_id)
    candidate = db.query(Candidate).get(candidate_id)
    if not job or not candidate:
        return

    # TODO: compute proper scoring with skills/tools/experience/embeddings
    total_score = 50.0  # dummy

    match = (
        db.query(Match)
        .filter(Match.job_id == job_id, Match.candidate_id == candidate_id)
        .first()
    )
    if not match:
        match = Match(job_id=job_id, candidate_id=candidate_id)
        db.add(match)

    match.total_score = total_score
    db.flush()
