from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.user import User
from app.models.candidate import Candidate
from app.utils.s3_client import upload_fileobj_to_s3
from app.workers.queue import enqueue_parse_resume

router = APIRouter(prefix="/candidates", tags=["candidates"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user_dummy(db: Session = Depends(get_db)) -> User:
    return db.query(User).first()  # TEMP ONLY


@router.post("/upload")
async def upload_candidate_resume(
    file: UploadFile = File(...),
    job_id: int | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user_dummy),
):
    if file.content_type not in [
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ]:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    s3_key = f"resumes/{user.org_id}/{file.filename}"
    file_bytes = await file.read()
    url = upload_fileobj_to_s3(file_bytes, s3_key, content_type=file.content_type)

    candidate = Candidate(
        org_id=user.org_id,
        full_name="Unknown",  # will be updated by parser
        resume_url=url,
    )
    db.add(candidate)
    db.commit()
    db.refresh(candidate)

    enqueue_parse_resume(candidate.id, job_id)

    return {"candidate_id": candidate.id, "resume_url": url}
