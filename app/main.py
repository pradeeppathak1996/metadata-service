from fastapi import FastAPI
from app.routes import datasets
from app.db import Base, engine
import time

app = FastAPI(title="Metadata Service")

@app.on_event("startup")
def startup():
    retries = 5
    while retries:
        try:
            Base.metadata.create_all(bind=engine)
            break
        except Exception:
            retries -= 1
            time.sleep(2)
app.include_router(datasets.router, prefix="/datasets")