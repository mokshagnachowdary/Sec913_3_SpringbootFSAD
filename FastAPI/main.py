from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class LoginRequest(BaseModel):
    username: str
    password: str

@app.get("/products")
def get_products():
    return [
        {"id": 1, "name": "Laptop 1", "price": 14242.99},
        {"id": 2, "name": "Mobile 2", "price": 153539.99},
        {"id": 3, "name": "Tablet 3", "price": 63635.99}
    ]

@app.post("/login")
def login(data: LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        return {
            "UserStatus": 1,
            "UserRole": 1,
            "UserPendingTasks": 1
        }
    if data.username == "student" and data.password == "student123":
        return {
            "UserStatus": 1,
            "UserRole": 2,
            "UserPendingTasks": 0
        }
    if data.username == "staff" and data.password == "staff123":
        return {
            "UserStatus": 1,
            "UserRole": 3,
            "UserPendingTasks": 2
        }

    raise HTTPException(status_code=401, detail="Invalid credentials")