from fastapi import APIRouter, status

health_router = APIRouter(prefix="/health", tags=["health"])

@health_router.post("/", status_code=status.HTTP_200_OK)
def get_health():
    return {"message": "healthy"}

