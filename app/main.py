from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import routes_users, routes_categorise, routes_bible, routes_chapter, routes_verse
from app.api.v1 import routes_auth, routes_articles
from app.database import init_db

app = FastAPI(
    title="CSC News API",
    description="API for a simple news platform.",
    version="0.1.0"
)
@app.on_event("startup")
async def on_startup():
    await init_db()
# Add CORS middleware to allow cross-origin requests
# This is necessary for your frontend to be able to communicate with the API
app.add_middleware(
    CORSMiddleware,
    # For development, allowing all origins is common.
    # For production, you should restrict this to your frontend's domain.
    # e.g., ["https://your-frontend-domain.com"]
    allow_origins=["*"],
    allow_credentials=True,
    # Allow all methods (GET, POST, etc.)
    allow_methods=["*"],
    # Allow all headers
    allow_headers=["*"],
)

app.include_router(routes_users.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(routes_articles.router, prefix="/api/v1/articles", tags=["Articles"])
app.include_router(routes_categorise.router, prefix="/api/v1/categories", tags=["Categories"])
app.include_router(routes_auth.router, prefix="/api/v1/auths", tags=["auth"])
app.include_router(routes_bible.router, prefix="/api/v1/bibles", tags=["Bible"])
app.include_router(routes_chapter.router, prefix="/api/v1/chapters", tags=["Chapters"])
app.include_router(routes_verse.router, prefix="/api/v1/verses", tags=["Verses"])


@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to CSC News API!"}
