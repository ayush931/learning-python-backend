from fastapi import FastAPI, status
from pydantic import BaseModel

from config import settings

app = FastAPI()

class LoginData(BaseModel):
    name: str
    email: str
    password: str
    phone: int

@app.get("/ping", status_code=status.HTTP_302_FOUND)  # route
def root():  # controller
    return {"message": "welcome to backend"}


@app.post("/health")
def get_health():
    return {"message": "backend is healthy"}

# params
@app.post("/sum/{number1}/{number2}")
def add(number1: int, number2: int):
    return {"answer": number1+number2}

# http://localhost:8000/phone?ram=16gb&storage=512gb&color=burgandi
#query
@app.post("/phone")
def phone(
    ram: str,
    storage: str,
    color: str
):
    return {
        "ram": ram,
        "storage": storage,
        "color": color
    }

# body
@app.post("/login")
def login(data: LoginData):
    return {
        "message": "Login successfull",
        "name": data.name,
        "email": data.email,
        "password": data.password,
        "phone": data.phone
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.APP_ENV == "development"
    )