from fastapi import FastAPI, Depends, HTTPException, status, Response, APIRouter
from sqlalchemy.orm import Session
from app import utils, oauth2
from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/users", 
    tags=["Users"]
)

# --- 1. CREATE USER (नया यूजर बनाना) ---
# URL: POST /users
# ध्यान दें: फंक्शन का नाम बदलकर 'create_user' कर दिया गया है
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    
    # 1. चेक करें कि क्या यह ईमेल पहले से ही रजिस्टर है
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="यह ईमेल पहले से ही रजिस्टर्ड है।"
        )

    # 2. यूजर के प्लेन पासवर्ड को हैश (सुरक्षित) करें
    hashed_password = utils.hash_password(user.password)
    user.password = hashed_password 

    # 3. नया यूजर ऑब्जेक्ट बनाएं और डेटाबेस में सेव करें
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# --- 2. READ ALL (सभी रजिस्टर्ड यूजर्स की लिस्ट पाना) ---
# URL: GET /users
@router.get("/", response_model=list[schemas.UserOut])
def get_all_users(
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(oauth2.get_current_user) # Type hint को models.User किया गया
):
    users = db.query(models.User).all()
    return users


# --- 3. READ ONE (किसी एक यूजर का डेटा उसकी ID से पाना) ---
# URL: GET /users/{id}
@router.get("/{id}", response_model=schemas.UserOut)
def get_user(
    id: int, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(oauth2.get_current_user) # Type hint को models.User किया गया
):
    user = db.query(models.User).filter(models.User.id == id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} was not found"
        )
        
    return user