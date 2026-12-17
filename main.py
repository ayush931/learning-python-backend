from fastapi import FastAPI, status
from pydantic import BaseModel

from config import settings

from app.routes.health import health_router
from app.routes.user import user_router

app = FastAPI()


class LoginData(BaseModel):
    name: str
    email: str
    password: str
    phone: int

# http://localhost:8000/api/v1/health/
app.include_router(health_router, prefix=settings.API_PREFIX)
app.include_router(user_router, prefix=settings.API_PREFIX)

@app.get("/ping", status_code=status.HTTP_302_FOUND)  # route
def root():  # controller
    return {"message": "welcome to backend"}


# params
@app.post("/sum/{number1}/{number2}")
def add(number1: int, number2: int):
    return {"answer": number1 + number2}


# http://localhost:8000/phone?ram=16gb&storage=512gb&color=burgandi
# query
@app.post("/phone")
def phone(ram: str, storage: str, color: str):
    return {"ram": ram, "storage": storage, "color": color}


# body
@app.post("/login")
def login(data: LoginData):
    return {
        "message": "Login successfull",
        "name": data.name,
        "email": data.email,
        "password": data.password,
        "phone": data.phone,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.APP_ENV == "development",
    )
