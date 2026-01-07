from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from dotenv import load_dotenv
import os

from ..core.database import get_db
from ..schemas import user
from ..core.auth import authenticate_user, create_access_token, get_password_hash
from ..models.models import User

load_dotenv()

router = APIRouter(
    tags=['Authentication']
)

@router.post("/login", response_model=user.Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)

    if not user:
        raise HTTPException(status_code=401, detail='Invalid credentials')
    
    access_token_expires = timedelta(minutes=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30)))
    access_token = create_access_token(
        data={
            'sub': user.username,
        },
        expires_delta=access_token_expires
    )

    return {
        'access_token': access_token,
        'token_type': 'bearer'
    }

@router.post('/register', response_model=user.UserOut)
def register(user: user.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == user.username).first()

    if existing_user:
        raise HTTPException(status_code=400, detail='Username already exists')
    
    hashed_password = get_password_hash(user.password)
    db_user = User(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        password=hashed_password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user