from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from . import schema, service
from app.core.security import verify_token
from .service import get_user_by_email
from app.core.limiter import limiter

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup")
@limiter.limit("3/minute")
def signup(request: Request, user: schema.UserCreate, db: Session = Depends(get_db)):
    return service.create_user(db, user.email, user.password)

@router.post("/login")
@limiter.limit("5/minute")
def login(request: Request, user: schema.UserLogin, db: Session = Depends(get_db)):
    db_user = service.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    return service.login_user(db_user)

@router.get("/me")
@limiter.limit("10/minute")
def get_me(request: Request, email: str = Depends(verify_token), db: Session = Depends(get_db)):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user