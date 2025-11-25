from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.user import User
from app.models.match import Match
from app.models.candidate import Candidate
from app.schemas.candidate import CandidateOut

router = APIRouter(prefix="/matches", tags=["matches"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user_dummy(db: Session = Depends(get_db)) -> User:
    return db.query(User).first()  # TEMP ONLY


@router.get("/job/{job_id}", response_model=List[CandidateOut])
def list_matches_for_job(
    job_id: int,
    min_score: float = Query(0),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user_dummy),
):
    q = (
        db.query(Match, Candidate)
        .join(Candidate, Candidate.id == Match.candidate_id)
        .filter(Match.job_id == job_id)
        .filter(Candidate.org_id == user.org_id)
        .filter(Match.total_score >= min_score)
        .order_by(Match.total_score.desc())
    )

    results: list[CandidateOut] = []
    for match, candidate in q.all():
        results.append(
            CandidateOut(
                id=candidate.id,
                full_name=candidate.full_name,
                email=candidate.email,
                total_experience_years=candidate.total_experience_years,
                current_location=candidate.current_location,
                total_score=match.total_score,
            )
        )
    return results
