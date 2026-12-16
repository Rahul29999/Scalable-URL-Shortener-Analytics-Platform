from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy import select
from .database import Base, engine, get_db
from .models import URLRecord
from .schemas import URLCreate
from .services import create_short_url
from .cache import cache
from .config import BASE_URL

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Scalable URL Shortener & Analytics", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/urls", status_code=201)
def shorten(request: URLCreate, db: Session = Depends(get_db)):
    try:
        record = create_short_url(db, str(request.url), request.custom_alias)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc))
    cache.set(record.code, record.original_url)
    return {"code": record.code, "short_url": f"{BASE_URL.rstrip('/')}/{record.code}", "original_url": record.original_url}

@app.get("/{code}")
def redirect(code: str, request: Request, db: Session = Depends(get_db)):
    original = cache.get(code)
    record = None
    if original is None:
        record = db.scalar(select(URLRecord).where(URLRecord.code == code))
        if not record:
            raise HTTPException(status_code=404, detail="Short URL not found")
        original = record.original_url
        cache.set(code, original)
    if record is None:
        record = db.scalar(select(URLRecord).where(URLRecord.code == code))
    if not record:
        raise HTTPException(status_code=404, detail="Short URL not found")
    record.click_count += 1
    db.commit()
    return RedirectResponse(url=original, status_code=307)

@app.get("/api/urls/{code}")
def analytics(code: str, db: Session = Depends(get_db)):
    record = db.scalar(select(URLRecord).where(URLRecord.code == code))
    if not record:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return {"code": record.code, "original_url": record.original_url, "click_count": record.click_count, "created_at": record.created_at}

@app.delete("/api/urls/{code}")
def delete_url(code: str, db: Session = Depends(get_db)):
    record = db.scalar(select(URLRecord).where(URLRecord.code == code))
    if not record:
        raise HTTPException(status_code=404, detail="Short URL not found")
    db.delete(record)
    db.commit()
    cache.delete(code)
    return {"code": code, "deleted": True}
