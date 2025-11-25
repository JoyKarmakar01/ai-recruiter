import io

import boto3

from app.core.config import settings


def get_s3_client():
    return boto3.client(
        "s3",
        endpoint_url=settings.S3_ENDPOINT_URL,
        aws_access_key_id=settings.S3_ACCESS_KEY,
        aws_secret_access_key=settings.S3_SECRET_KEY,
    )


def upload_fileobj_to_s3(content: bytes, key: str, content_type: str | None = None) -> str:
    client = get_s3_client()
    fileobj = io.BytesIO(content)
    extra_args: dict = {}
    if content_type:
        extra_args["ContentType"] = content_type
    client.upload_fileobj(fileobj, settings.S3_BUCKET_NAME, key, ExtraArgs=extra_args)
    base = settings.S3_ENDPOINT_URL or ""
    return f"{base}/{settings.S3_BUCKET_NAME}/{key}"
