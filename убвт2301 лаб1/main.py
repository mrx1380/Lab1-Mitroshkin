from fastapi import FastAPI
from database import engine
import models
from routers.news import router as news_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API новостного портала")
app.include_router(news_router)
