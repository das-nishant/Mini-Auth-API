from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from . import schema, service

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup")
def signup(user: schema.UserCreate, db: Session = Depends(get_db)):
    return service.create_user(db, user.email, user.password)

@router.post("/login")
def login(user: schema.UserLogin, db: Session = Depends(get_db)):
    db_user = service.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    return service.login_user(db_user)