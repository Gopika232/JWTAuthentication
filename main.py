from fastapi import FastAPI
from app.routes.auth import router

app = FastAPI(title="User Authentication API Using JWT")

app.include_router(router)


@app.get("/")
async def root():
    return {"message": "API Running"}