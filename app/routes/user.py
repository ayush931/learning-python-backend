from fastapi import APIRouter, status

user_router = APIRouter(prefix="/user", tags=["user"])

@user_router.post("/register", status_code=status.HTTP_200_OK)
def register():
    return {
        "message": "Registered successfully"
    }

@user_router.post("/login", status_code=status.HTTP_200_OK)
def login():
    return {
        "message": "Login successfully"
    }