from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.documents import router as documents_router

app = FastAPI(
    title="BharatLex AI",
    description="Indian Legal Document Intelligence System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to BharatLex AI!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "project": "BharatLex AI",
        "status": "healthy",
        "message": "All systems are operational"
    }