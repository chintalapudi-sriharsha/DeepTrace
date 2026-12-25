
from fastapi import APIRouter
from backend.app.api.research import router as research_router

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Welcome to DeepTrace!",
        "status": "Backend is running successfully"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "DeepTrace",
        "message": "Backend is working properly"
    }


@router.get("/info")
def project_info():
    return {
        "project": "DeepTrace",
        "description": "Autonomous Web Research and Intelligence Platform",
        "version": "1.0.0",
        "status": "Under Development"
    }
router.include_router(research_router)
