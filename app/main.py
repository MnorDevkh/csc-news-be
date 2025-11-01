from fastapi import FastAPI

from app.api.v1 import routes_users

app = FastAPI(
    title="CSC News API",
    description="API for a simple news platform.",
    version="0.1.0"
)

app.include_router(routes_users.router, prefix="/api/v1/users", tags=["Users"])

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to CSC News API!"}