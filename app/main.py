from fastapi import FastAPI
from app.routes.todo import router

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "FastAPI Todo API Running"}