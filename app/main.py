from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from .database import engine, SessionLocal
from . import models, schemas, utils

app = FastAPI(title="URL Shortener")

models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"message": "URL Shortener API is running"}


@app.post("/shorten", response_model=schemas.URLResponse)
def create_short_url(
    url: schemas.URLCreate,
    db: Session = Depends(get_db)
):
    short_code = utils.generate_short_code()

    db_url = models.URL(
        original_url=url.original_url,
        short_code=short_code
    )

    db.add(db_url)
    db.commit()
    db.refresh(db_url)

    return {
        "short_url": f"http://127.0.0.1:8000/{short_code}"
    }

@app.get("/{short_code}")
def redirect_to_original(
    short_code: str,
    db: Session = Depends(get_db)
):
    db_url = db.query(models.URL).filter(
        models.URL.short_code == short_code
    ).first()

    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")

    db_url.clicks += 1
    db.commit()

    return RedirectResponse(url=db_url.original_url)
