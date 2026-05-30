from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from sqlalchemy.orm import Session
from app import utils, oauth2
from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/vote",
    tags=["Votes"]
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    # 1. चेक करें कि पोस्ट मौजूद है या नहीं
    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="पोस्ट नहीं मिली।")

    # 2. चेक करें कि यूजर ने पहले से ही इस पोस्ट पर वोट किया है या नहीं
    existing_vote = db.query(models.Vote).filter(models.Vote.post_id == vote.post_id, models.Vote.user_id == current_user.id).first()

    if vote.dir == 1:  # अगर dir 1 है तो वोट डालना है
        if existing_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="आप पहले से ही इस पोस्ट पर वोट कर चुके हैं।")
        new_vote = models.Vote(post_id=vote.post_id, user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message": "वोट सफलतापूर्वक डाला गया।"}
    else:  # अगर dir 0 है तो वोट हटाना है
        if not existing_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="आपने इस पोस्ट पर कोई वोट नहीं दिया है।")
        db.delete(existing_vote)
        db.commit()
        return {"message": "वोट सफलतापूर्वक हटाया गया।"}