from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.schemas.job import JobCreate, JobOut
from app.models.job import Job
from app.models.user import User
from app.workers.queue import enqueue_parse_jd

router = APIRouter(prefix="/jobs", tags=["jobs"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# TODO: implement proper current_user dependency using JWT
def get_current_user_dummy(db: Session = Depends(get_db)) -> User:
    return db.query(User).first()  # TEMP ONLY


@router.post("", response_model=JobOut)
def create_job(
    job_in: JobCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user_dummy),
):
    job = Job(
        org_id=user.org_id,
        title=job_in.title,
        jd_raw_text=job_in.jd_raw_text,
        location=job_in.location,
        min_experience_years=job_in.min_experience_years,
        max_experience_years=job_in.max_experience_years,
        industry=job_in.industry,
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    # enqueue JD parsing worker
    enqueue_parse_jd(job.id)

    return job


@router.get("", response_model=List[JobOut])
def list_jobs(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user_dummy),
):
    jobs = (
        db.query(Job)
        .filter(Job.org_id == user.org_id)
        .order_by(Job.created_at.desc())
        .all()
    )
    return jobs
