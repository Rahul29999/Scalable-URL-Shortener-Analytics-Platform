import secrets
import string
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from .models import URLRecord

ALPHABET = string.ascii_letters + string.digits

def generate_code(length: int = 7) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(length))

def create_short_url(db: Session, original_url: str, custom_alias: str | None = None) -> URLRecord:
    attempts = 1 if custom_alias else 5
    for _ in range(attempts):
        code = custom_alias or generate_code()
        if db.scalar(select(URLRecord).where(URLRecord.code == code)):
            if custom_alias:
                raise ValueError("Alias already exists")
            continue
        record = URLRecord(code=code, original_url=original_url)
        db.add(record)
        try:
            db.commit()
            db.refresh(record)
            return record
        except IntegrityError:
            db.rollback()
            if custom_alias:
                raise ValueError("Alias already exists")
    raise RuntimeError("Could not allocate a unique short code; please retry")
