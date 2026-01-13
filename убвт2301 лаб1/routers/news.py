from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import SessionLocal
import models, schemas

router = APIRouter(prefix="/news", tags=["Новости"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.NewsResponse)
def create_news(news: schemas.NewsCreate, db: Session = Depends(get_db)):
    obj = models.News(**news.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/", response_model=List[schemas.NewsResponse])
def list_news(db: Session = Depends(get_db)):
    return db.query(models.News).all()

@router.get("/{news_id}", response_model=schemas.NewsResponse)
def get_news(news_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.News).get(news_id)
    if not obj:
        raise HTTPException(status_code=404)
    return obj

@router.put("/{news_id}", response_model=schemas.NewsResponse)
def update_news(news_id: int, data: schemas.NewsUpdate, db: Session = Depends(get_db)):
    obj = db.query(models.News).get(news_id)
    if not obj:
        raise HTTPException(status_code=404)
    for k, v in data.dict(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    return obj

@router.delete("/{news_id}")
def delete_news(news_id: int, db: Session = Depends(get_db)):
    obj = db.query(models.News).get(news_id)
    if not obj:
        raise HTTPException(status_code=404)
    db.delete(obj)
    db.commit()
    return {"status": "deleted"}
