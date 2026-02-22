from fastapi import FastAPI
from app.api import bmi

app = FastAPI()

app.include_router(bmi.router)


@app.get("/")
def root():
    return {"message": "GravityFlow API is running"}
