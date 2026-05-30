from sqlalchemy import TIMESTAMP, Column, Integer, String, Boolean, text,ForeignKey
from .database import Base
from sqlalchemy.orm import relationship
class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, nullable=False, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    published = Column(Boolean, server_default='TRUE', default=True)
    Created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default= text('now()'))
    owner_id = Column(Integer, ForeignKey("users.id",ondelete="CASCADE"), nullable=False) # यह फील्ड यूजर के साथ रिलेशन बनाने के लिए है
    owner = relationship("User") # यह रिलेशनशिप यूजर मॉडल के साथ बनाता है ताकि हम पोस्ट के मालिक की जानकारी भी आसानी से प्राप्त कर सकें


# यह पायथन की क्लास है, लेकिन SQLAlchemy इसे डेटाबेस में 'users' टेबल बनाएगा
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False, index=True)
    email = Column(String, nullable=False, unique=True, index=True) # unique=True से एक ईमेल से दो अकाउंट नहीं बन पाएंगे
    password = Column(String, nullable=False) # यहाँ हैश किया हुआ पासवर्ड सेव होगा
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))


class Vote(Base):
    __tablename__ = "votes"

    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    post_id = Column(Integer, ForeignKey("posts.id", ondelete="CASCADE"), primary_key=True)
    # यहाँ पर user_id और post_id दोनों को primary_key=True दिया गया है ताकि एक ही यूजर एक ही पोस्ट पर एक से ज्यादा वोट न कर सके
