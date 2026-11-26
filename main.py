from fastapi import FastAPI

from app.routers.auth import router as auth_router


app = FastAPI(
    title="BraidsAI API",
    description="Backend API for the BraidsAI virtual braid recommendation platform",
    version="1.0.0"
)


app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to BraidsAI API",
        "status": "running"
    }