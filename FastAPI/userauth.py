# pip install fastapi uvicorn sqlalchemy psycopg2-binary

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# ================= DATABASE =================
DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/Taskhub1"

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ================= MODEL =================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(Integer)
    pending_task = Column(Integer)

# ================= FASTAPI =================
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================= REQUEST MODELS =================
class LoginRequest(BaseModel):
    username: str
    password: str

class UserCreate(BaseModel):
    username: str
    password: str
    role: int
    pending_task: int

# ================= ROUTES =================

@app.get("/")
def root():
    return {"message": "API Running Successfully"}

# ================= LOGIN =================
@app.post("/login")
def login(data: LoginRequest):
    db = SessionLocal()

    try:
        # 🔥 Normalize input (IMPORTANT FIX)
        input_username = data.username.strip()
        input_password = data.password.strip()

        # DEBUG
        all_users = db.query(User).all()
        print("---- USERS IN DB ----")
        for u in all_users:
            print(f"[{u.username}] | [{u.password}]")
        print("INPUT:", f"[{input_username}]", f"[{input_password}]")

        # 🔥 FIX: use normalized comparison
        user = db.query(User).filter(
            User.username == input_username,
            User.password == input_password
        ).first()

    finally:
        db.close()

    if user:
        return {
            "UserStatus": 1,
            "UserRole": user.role,
            "UserPendingTask": user.pending_task
        }
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

# ================= REGISTER =================
@app.post("/add_user")
def add_user(user: UserCreate):
    db = SessionLocal()

    try:
        username = user.username.strip()
        password = user.password.strip()

        existing_user = db.query(User).filter(
            User.username == username
        ).first()

        if existing_user:
            raise HTTPException(status_code=400, detail="Username already exists")

        new_user = User(
            username=username,
            password=password,
            role=user.role,
            pending_task=user.pending_task
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    finally:
        db.close()

    return {
        "message": "User added successfully",
        "user_id": new_user.id
    }

from sqlalchemy import text

from sqlalchemy import text

@app.get("/check")
def check():
    db = SessionLocal()
    try:
        db_name = db.execute(text("SELECT current_database()")).fetchone()[0]
        users = db.execute(text("SELECT username, password FROM users")).fetchall()

        return {
            "database": db_name,
            "users": [dict(row._mapping) for row in users]
        }

    except Exception as e:
        return {"error": str(e)}

    finally:
        db.close()