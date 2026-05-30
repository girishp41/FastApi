from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from .. import database, models, utils, oauth2

router = APIRouter(tags=['Authentication'])

@router.post('/login')
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    
    # OAuth2PasswordRequestForm डिफ़ॉल्ट रूप से 'username' और 'password' लेता है
    # हम username के अंदर यूजर का ईमेल पास करेंगे
    user = db.query(models.User).filter(models.User.email == user_credentials.username).first()
    
    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="गलत ईमेल या पासवर्ड")
        
    # पासवर्ड चेक करें (utils.verify_password पुराना प्लेन और हैश पासवर्ड मैच करने का फंक्शन है)
    if not utils.verify_password(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="गलत ईमेल या पासवर्ड")
        
    # अगर सब सही है, तो यूजर की ID को टोकन के अंदर डाल दें
    access_token = oauth2.create_access_token(data={"user_id": user.id})
    
    # टोकन का स्टैंडर्ड रिस्पॉन्स फॉर्मेट वापस भेजें
    return {"access_token": access_token, "token_type": "bearer"}