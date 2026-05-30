from datetime import datetime, timedelta, timezone
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from . import database, models
# 1. अपने config मॉडल से settings को इम्पोर्ट करें
from .config import settings 

# OAuth2PasswordBearer बताता है कि टोकन किस URL (एंडपॉइंट) से मिलेगा
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# फंक्शन: नया JWT टोकन बनाने के लिए
def create_access_token(data: dict):
    to_encode = data.copy()
    
    # settings ऑब्जेक्ट से EXPIRE_MINUTES का इस्तेमाल करें
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    # settings से SECRET_KEY और ALGORITHM का इस्तेमाल करें
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


# फंक्शन: टोकन को वेरिफाई करके करंट यूजर का डेटा निकालने के लिए (FastAPI Dependency)
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="टोकन अमान्य है या एक्सपायर हो चुका है",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # settings से SECRET_KEY और ALGORITHM का इस्तेमाल करके डिकोड करें
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: int = payload.get("user_id")
        
        if user_id is None:
            raise credentials_exception
            
    except jwt.PyJWTError:
        raise credentials_exception
        
    # डेटाबेस से चेक करें कि क्या यह यूजर वाकई मौजूद है
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user is None:
        raise credentials_exception
        
    return user # यह सुरक्षित रूट को यूजर का पूरा ऑब्जेक्ट सौंप देगा