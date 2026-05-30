from datetime import datetime

from pydantic import BaseModel, EmailStr
from typing import Optional

# जब यूज़र नई पोस्ट बनाएगा, तो वह यह डेटा भेजेगा
class  PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True

# जब API यूज़र को पोस्ट वापस दिखाएगी (रिस्पॉन्स), तो ऐसा डेटा दिखेगा
class PostResponse(PostCreate):
    id: int
    owner_id: int
    owner:UserOut # यह रिलेशनशिप यूजर मॉडल के साथ बनाता है ताकि हम पोस्ट के मालिक की जानकारी भी आसानी से प्राप्त कर सकें
    Created_at: datetime

    class Config:
        from_attributes = True # (Pydantic v2 में) यह SQLAlchemy ऑब्जेक्ट को JSON में बदलने में मदद करता है




# 1. यूजर से इनपुट लेने के लिए स्कीमा
class UserCreate(BaseModel):
    email: EmailStr # EmailStr ऑटोमैटिकली चेक करता है कि ईमेल में @ और .com सही जगह पर हैं या नहीं
    password: str

# 2. यूजर को रिस्पॉन्स दिखाने के लिए स्कीमा (पासवर्ड छिपाने के लिए)
class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True

class Vote(BaseModel):
    post_id: int
    dir: int # 1 मतलब वोट डालना है, 0 मतलब वोट हटाना है